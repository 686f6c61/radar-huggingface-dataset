# master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF

## Resumen

QunYou-Qwen3.5-9B-Uncensored-GGUF es una cuantización GGUF de un ajuste fino de la serie Qwen3.5 de 9B, publicado por el usuario master-is-six. El modelo parte de Qwen/Qwen3.5-9B y de un ajuste intermedio propio (Jumping-Omni-Qwen3.5-9B-Uncensored), y está orientado a conversación de personaje (persona) en chino, roleplay y tareas multimodales de imagen-texto, con un ajuste que elimina los rechazos por defecto (abliterated/uncensored).

El pipeline declarado es image-text-to-text y el repositorio incluye pesos GGUF cuantizados y un proyector multimodal (mmproj) en F16, lo que permite ejecutar inferencia con visión en llama.cpp, LM Studio, KoboldCpp u Ollama. El modelo se distribuye bajo licencia Apache 2.0 y soporta chino e inglés.

Su relevancia radica en que ofrece un VLM de ~9B ejecutable en GPU de consumo (8 GB de VRAM con Q4_K_M), con ventana de contexto configurable hasta 32.768 tokens según el script de lanzamiento incluido, y con un perfil de personalidad muy específico para comunidades de roleplay en chino. El autor advierte explícitamente de contenido NSFW y 18+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-9B; pipeline image-text-to-text con proyector multimodal mmproj) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el script de lanzamiento con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (pesos principales, 5,29 GiB); mmproj en F16 (875,6 MiB) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, KoboldCpp, Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos del entrenamiento en la información proporcionada: no se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo es un ajuste fino (finetune) sobre Qwen/Qwen3.5-9B y sobre master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, con etiquetas que indican ajuste "abliterated" (eliminación de rechazos) y especialización en persona/roleplay en chino.

La innovación destacable es la integración multimodal mediante un proyector mmproj en F16 que acompaña a los pesos cuantizados, permitiendo entrada de imagen y texto en el mismo runtime GGUF. El autor menciona además una técnica denominada "Differential-NSP" en la versión v6.1 de la serie (en un repositorio distinto), pero no se describe su funcionamiento en la información disponible. El script de lanzamiento recomienda desactivar el modo de razonamiento (`enable_thinking=False`, `--reasoning-budget 0`), lo que sugiere que el modelo base emplea etiquetas think que aquí se desactivan.

## Capacidades

- Generación de texto conversacional en chino e inglés con perfil de persona y roleplay.
- Entrada multimodal imagen-texto (VLM) mediante el proyector mmproj en F16.
- Modo de razonamiento del modelo base (etiquetas think), desactivable por configuración.
- Ajuste "uncensored"/abliterated que elimina los rechazos por defecto.
- Compatibilidad con endpoints y runtimes GGUF (llama.cpp, Ollama, LM Studio, KoboldCpp).
- Soporte de conversación multi-turno con contexto de hasta 32.768 tokens.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Roleplay y chat de personaje en chino: el modelo está ajustado con un system prompt de persona específico (群友老哥) y parámetros de muestreo recomendados (Temperature 0.65, Top-P 0.88, Min-P 0.05, Repeat Penalty 1.08), adecuado para comunidades de ACG y conversación informal.
- Descripción y análisis de imágenes en local: gracias al proyector mmproj F16 y al pipeline image-text-to-text, puede recibir una imagen y generar comentarios sobre su contenido con 32.768 tokens de contexto.
- Investigación sobre modelos sin rechazos: útil para estudiar el comportamiento de modelos abliterated en entornos controlados de evaluación, tal como declara el autor.
- Despliegue en equipos de consumo: con Q4_K_M (5,29 GiB) más mmproj (875,6 MiB) cabe en GPU de 8 GB de VRAM, permitiendo prototipado local con llama-server.
- Generación creativa y narrativa en chino: el ajuste de persona y la ausencia de rechazos por defecto lo orientan a ficción y escritura creativa.
- Integración en LM Studio o KoboldCpp para pruebas de VLM: el repositorio incluye instrucciones paso a paso para habilitar soporte de visión y cargar el mmproj.
- Evaluación comparativa de cuantizaciones GGUF: al estar disponible en Q4_K_M con mmproj separado, sirve para medir calidad y latencia en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen de radar denominada "6-Axis Verified Benchmark Summary Radar", pero no se proporcionan los valores numéricos de dichos ejes en el texto disponible.

## Requisitos de hardware

- VRAM estimada: ~6,2 GB para pesos Q4_K_M (5,29 GiB) más mmproj F16 (875,6 MiB), sin contar caché KV; el autor indica que la versión v6.1 cabe en 8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPU de consumo de 8 GB o más (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GB, RTX 4070/4080, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, KoboldCpp y Ollama (etiqueta `ollama` en los tags). El repositorio incluye `launch_qunyou_9b_v53_server.sh`.
- Configuración recomendada en llama-server: `-fa on -ctk q8_0 -ctv q8_0 -c 32768 --cache-reuse 256 --reasoning-budget 0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QunYou-Qwen3.5-9B-Uncensored-GGUF | ~8,95B | 32.768 tokens (config.) | Apache 2.0 | GGUF en Hugging Face | Ajuste uncensored con persona china y mmproj F16 |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible en la info | No disponible en la info | Hugging Face | Modelo base oficial; sin ajuste de persona ni uncensored |
| QunYou v6.1-Qwen3.5-9B-GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face | Versión posterior del mismo autor, Q4_K_M 5,83 GB + mmproj-bf16 |
| QunYou v6.1-Gemma-4-12B-GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face | Variante de 12B del mismo autor, Q4_K_M 7,38 GB + mmproj-bf16 |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y 18+: la model card advierte explícitamente "Not For All Audiences" y que el ajuste elimina los rechazos por defecto; no es apto para entornos de producción orientados a público general.
- Responsabilidad legal y ética: el autor declara que no respalda actividades ilegales o dañinas y que el usuario asume toda la responsabilidad sobre prompts y salidas.
- Idiomas limitados: solo chino e inglés; no se documenta soporte de español ni de otros idiomas.
- Sesgos de persona: el ajuste está orientado a una persona concreta de comunidad china (ACG/群友), con un system prompt muy específico; fuera de ese contexto el comportamiento puede ser inconsistente.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; el modo de razonamiento se recomienda desactivado, lo que puede reducir la precisión en tareas complejas.
- Contexto: 32.768 tokens es la configuración del script, no necesariamente el máximo del modelo base; no se confirma el límite nativo.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido NSFW y la ausencia de rechazos pueden incumplir políticas de plataformas o requisitos regulatorios.
- Cuantización Q4_K_M: introduce pérdida de precisión frente a pesos completos; el mmproj en F16 mitiga el impacto en visión, pero no se aportan métricas de degradación.
- Fecha de creación indicada en metadatos: 2026-12-11; los datos de descargas (2.151) y likes (5) reflejan un uso reducido.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/QunYou-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ajuste intermedio: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Versión v6.1 9B: https://huggingface.co/master-is-six/QunYou-v6.1-Qwen3.5-9B-GGUF
- Versión v6.1 12B: https://huggingface.co/master-is-six/QunYou-v6.1-Gemma-4-12B-GGUF
- README en chino: README.zh-CN.md (en el repositorio del modelo)
- Script de lanzamiento: launch_qunyou_9b_v53_server.sh (en el repositorio del modelo)
