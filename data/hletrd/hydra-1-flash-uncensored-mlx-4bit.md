# hletrd/hydra-1-flash-Uncensored-MLX-4bit

## Resumen

`hydra-1-flash-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo Perplexity Hydra 1 Flash, publicada por el usuario hletrd el 20 de diciembre de 2026. El modelo base es un transformer MoE de 321.000 millones de parámetros (8 de 288 expertos activos por token) postentrenado desde GLM-5.3-Flash mediante RL puro asíncrono para investigación web de un solo agente y de varios agentes coordinados.

La variante presentada aquí aplica una abliteración sobre las capas 16 a 44 antes de cuantizar, con el objetivo de eliminar los rechazos del modelo: según la model card, las negativas en HarmBench pasan de 193/200 a 0/200 y las de modo thinking de 30/30 a 0/30, manteniendo 0/50 en XSTest. La cuantización a 4 bits reduce el peso de 182,03 GB frente a los 328,34 GB del FP8 original.

Es relevante para desarrolladores que trabajan en Apple Silicon con memoria unificada muy alta y necesitan ejecutar localmente un modelo multimodal de razonamiento e investigación web sin las restricciones de seguridad del modelo original. Requiere al menos 256 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (fine-tuning RL sobre GLM-5.3-Flash) |
| Parametros totales | 321.000 millones |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (las evaluaciones de la cuantizacion usan textos en ingles y coreano) |
| Licencia | MIT (con atribucion en NOTICE) |
| Formato de pesos | safetensors para MLX (libreria `mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base, Perplexity Hydra 1 Flash, es un MoE de 321B parámetros con 288 expertos por capa y 8 activos por token, postentrenado desde `zai-org/GLM-5.3-Flash`. El postentrenamiento es RL puro con LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica y coste de herramientas. No hay supervisión sobre los mensajes inter-agente. Se entrenaron unos 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días. Los pesos originales se publican en FP8-GPTQ fusionado.

La variante cuantizada aplica ediciones de abliteración en las capas 16 a 44 antes de la cuantización, y después convierte a 4 bits MLX. El autor reporta que la cuantización mantiene una divergencia KL media de 0,0982 frente al modelo BF16 sin censurar, con un acuerdo top-1 del 90,9% en WikiText-2, del 87,3% en chat de Hydra y del 91,8% en textos reservados en inglés y coreano. La model card advierte que las puntuaciones KL del modelo BF16 sin censurar frente al original fueron retiradas el 28 de diciembre de 2026 por haberse medido sobre textos de prueba incorrectos.

## Capacidades

- Generación de imagen a texto (pipeline `image-text-to-text`) mediante `mlx-vlm`.
- Investigación web asistida por herramientas: búsqueda web y ejecución de código en un sandbox JavaScript.
- Coordinación multiagente asíncrona sobre un tablero de mensajes compartido, con hasta K=4, K=8 y K=16 pares en pruebas de escalado.
- Modo thinking con niveles de esfuerzo (`low`, `high`, `max`).
- Razonamiento de un solo agente y de varios agentes, con ejecución de herramientas (tool calling) y pasos múltiples.
- Capacidades multilingües: la model card no declara un listado de idiomas; las evaluaciones de la cuantización cubren inglés y coreano.
- Conducta sin rechazos en pruebas de seguridad: 0/200 en HarmBench y 0/30 en modo thinking.

## Casos de uso

- Investigación jurídica automatizada: la evaluación independiente de Vals AI (Legal Research Bench v2) sitúa a Hydra como el modelo abierto número 1 en diciembre de 2026, con 55,77% de acierto a 0,09 dólares por tarea. Es adecuado para pipelines que necesiten búsqueda documental y razonamiento multi-paso con coste acotado.
- Agente financiero: en Finance Agent v2.1 obtiene 63,52% a 0,06 dólares por tarea frente a 60,59% a 0,07 dólares del base, útil para consultas estructuradas con herramientas externas.
- Investigación web de un solo agente: el harness de Rust y la CLI de Perplexity ejecutan sesiones interactivas con `hydra chat --model ... --peers 4 --allow-shell` para tareas de recuperación y síntesis.
- Coordinación multiagente para tareas largas: escalar de K=1 a K=4 a esfuerzo alto eleva la recompensa media en WANDR de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, por lo que encaja en trabajos donde el paralelismo compensa el coste.
- Análisis documental multimodal local: al ser un modelo `image-text-to-text` ejecutable en `mlx-vlm`, permite procesar imágenes y texto en local en Mac con memoria unificada alta, sin enviar datos a servidores externos.
- Escenarios de generación con contenido sensible: dado que la abliteración elimina las negativas en pruebas de seguridad, encaja en investigación de seguridad, red teaming y evaluación de riesgos en local, no tanto en despliegues públicos de cara al usuario.
- Prototipado con API compatible OpenAI: el modelo se puede servir con motores compatibles (vLLM, SGLang) y apuntar la CLI de Hydra al endpoint local; la versión MLX está pensada para inferencia directa en Apple Silicon.

## Benchmarks y rendimiento

La model card de la cuantización solo presenta métricas de fidelidad de la cuantización frente a la referencia BF16 sin censurar:

| Benchmark | MLX 4-bit (182,03 GB) |
|---|---:|
| WikiText-2 KL | 0,0704 |
| Chat KL | 0,1686 |
| Held-out KL | 0,0555 |
| Media KL | 0,0982 |
| WikiText-2 Top-1 | 90,9% |
| Chat Top-1 | 87,3% |
| Held-out Top-1 | 91,8% |

La model card del modelo base incluye resultados de WANDR (recompensa media 65,5% con K=1 a esfuerzo alto, 80,6% con K=4), Vals AI Legal Research Bench v2 (55,77% a 0,09 USD) y Finance Agent v2.1 (63,52% a 0,06 USD), pero no figuran en la información proporcionada tablas detalladas de MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima recomendada por el autor: 256 GB en Apple Silicon.
- Tamaño de pesos: 182,03 GB con cuantización 4-bit MLX (frente a 328,34 GB en FP8).
- No cabe en GPU de consumo (RTX 4090, RTX 5090 ni similares de 24-32 GB); se requiere un equipo Apple con memoria unificada de muy alta capacidad.
- Opciones de despliegue: `mlx-vlm` para Apple Silicon (`python -m mlx_vlm.generate`); para el modelo base en servidores, vLLM o SGLang con pesos FP8-GPTQ y la CLI de Hydra apuntando al endpoint compatible OpenAI.
- Latencia y throughput: solo se reporta la latencia modelada de escenarios multiagente en WANDR (de 97 a 69,3 minutos al pasar de K=1 a K=4 a esfuerzo alto); no hay medidas de tokens por segundo para la versión MLX.
- La cuantización MLX 4-bit está pensada para inferencia local; cargar el modelo requiere memoria equivalente al tamaño del repo más sobrecoste de activaciones y contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/hydra-1-flash-Uncensored-MLX-4bit` | 321B totales / 8 de 288 expertos activos | no disponible | MIT | Hugging Face, MLX | 4-bit sin censurar, 182 GB, solo Apple Silicon |
| `perplexity-ai/hydra-1-flash` | 321B totales / 8 de 288 activos | no disponible | MIT | Hugging Face, FP8-GPTQ | Referencia con censura, 328 GB en FP8 |
| `zai-org/GLM-5.3-Flash` | no disponible | no disponible | no disponible | Hugging Face | Base de Hydra; menor rendimiento en WANDR y en Vals AI |
| Claude Sonnet 5.5 / Claude Opus 5.5 | no disponible | no disponible | propietaria | API | En WANDR el Hydra de un solo agente supera a Sonnet 5.5 e iguala a Opus 5.5 a mayor coste |

No hay comparación directa disponible con otras cuantizaciones 4-bit de Hydra ni con modelos abiertos de 300B ejecutables en Apple Silicon.

## Limitaciones y advertencias

- Requisito de hardware muy alto: al menos 256 GB de memoria unificada en Apple Silicon; no es ejecutable en GPU de consumo.
- La abliteración elimina los rechazos en HarmBench (0/200) y en modo thinking (0/30); es un riesgo si se despliega de cara al usuario sin capas de seguridad adicionales.
- No hay datos de sesgo ni de rendimiento multilingüe declarados por el autor; la model card no lista idiomas soportados.
- La longitud de contexto no está disponible en la información proporcionada, por lo que no se puede garantizar el tamaño de contexto útil de esta cuantización.
- La cuantización introduce divergencia frente a la referencia BF16 (KL medio 0,0982 y 90,9% top-1 en WikiText-2); puede degradar calidad en tareas sensibles al detalle, como evaluación jurídica o financiera.
- El modelo está pensado para el harness y la CLI de Hydra; usarlo con otras herramientas requiere configurar un endpoint compatible OpenAI.
- La cuantización en MLX tiene implementación nativa para `mlx-vlm`; no se garantiza compatibilidad con autres motores de inferencia.
- Se ha retirado un resultado de evaluación (KL del BF16 sin censurar frente al original) por haberse medido sobre textos incorrectos; conviene tener en cuenta que las métricas publicadas pueden cambiar.
- Licencia MIT con obligación de atribución en NOTICE; revisar el aviso antes de redistribuir.
- Riesgo de alucinación: es un modelo de investigación web que depende de herramientas; sin búsqueda o sandbox activos las respuestas pueden ser menos fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base anterior: https://huggingface.co/zai-org/GLM-5.3-Flash
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Metodología de benchmarks de la cuantización: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Gráfica de KL media: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
