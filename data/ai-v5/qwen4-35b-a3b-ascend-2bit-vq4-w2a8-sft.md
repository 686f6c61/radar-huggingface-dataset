# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT es un checkpoint de generacion de texto publicado por el usuario ai-v5, derivado por ajuste fino supervisado (SFT) del modelo base ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8, que a su vez parte del modelo Qwen4-35B-A3B de Qwen. El modelo conserva el formato de cuantizacion post-entrenamiento VQ4 de su predecesor, con un promedio de 2,356 bits por peso en los expertos enrutados, lo que reduce de forma agresiva el coste de almacenamiento y de memoria frente a un checkpoint en BF16.

El objetivo declarado del autor es demostrar que un ajuste fino de parametros completos de 64 pasos sobre una base ya cuantizada a muy baja precision puede mejorar de manera sustancial una tarea concreta (validez silogistica en SemEval-2026 Task 11) sin degradar de forma significativa el rendimiento general medido en MMLU-Pro. El resultado es un artefacto de investigacion que combina una arquitectura de mezcla de expertos (MoE) con un esquema de cuantizacion mixto W2A8 en la rama VQ4 de los expertos y BF16 en el resto de ramas.

Es relevante ahora porque documenta un flujo de trabajo reproducible de cuantizacion extrema seguida de SFT sobre aceleradores Ascend, un terreno poco cubierto en la literatura abierta, y porque publica intervalos de confianza pareados en lugar de solo cifras puntuales. El modelo es solo de texto, soporta ingles y chino, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con expertos enrutados cuantizados en formato VQ4 |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | A3B indica aproximadamente 3B de parametros activos por token (no confirmado de forma independiente en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4 con promedio de 2,356 bits por peso en expertos enrutados; rama VQ4 W2 con activaciones MXFP8 (W2A8); resto de ramas de expertos en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos heredado de Qwen4-35B-A3B. La innovacion principal no esta en la arquitectura sino en el esquema de cuantizacion: los expertos enrutados se almacenan en un formato vectorial de 4 niveles (VQ4) que promedia 2,356 bits por peso, mientras que en la ruta de inferencia evaluada la rama W2 de dichos expertos opera con activaciones MXFP8 (W2A8) y el resto de ramas de los expertos utilizan multiplicacion de matrices en BF16. Esta mezcla permite comprimir el checkpoint hasta un repositorio de 56,1 GB frente al peso que tendria un modelo de 35B en BF16.

El entrenamiento consiste en 64 pasos de ajuste fino supervisado de parametros completos partiendo del checkpoint VQ4-PTQ. Se aplico un calentamiento de ocho pasos y una tasa de aprendizaje de 3e-6 para los parametros no expertos. La model card no detalla la composicion del dataset de SFT ni el numero de tokens utilizados, y tampoco menciona fases de RLHF o DPO. El autor reporta que en el conjunto de test retenido de SemEval 36 respuestas pasaron de incorrectas a correctas y 3 en sentido contrario, con un cambio en MMLU-Pro de -0,22 puntos porcentuales y un intervalo de confianza pareado del 95% de [-0,70, +0,27].

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento logico y silogistico: el ajuste fino se orienta explicitamente a la tarea de validez silogistica de SemEval-2026 Task 11, donde el modelo alcanza un 95,81% de acierto.
- Respuesta a preguntas de conocimiento general y razonamiento multidisciplinar, evaluado mediante MMLU-Pro con seleccion por puntuacion del siguiente token.
- Capacidad de seleccion entre opciones de respuesta (formato de eleccion multiple) segun la metodologia de evaluacion empleada.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de la generacion autoregresiva estandar.
- No se documenta modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades; el checkpoint es explicitamente solo de texto.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos de la model card.

## Casos de uso

- Verificacion de validez silogistica en pipelines de evaluacion logica: el modelo esta ajustado especificamente para decidir si un silogismo es valido, con un 95,81% de acierto en el test de SemEval, por lo que puede integrarse como componente de un sistema de evaluacion automatica de argumentos formales.
- Investigacion sobre cuantizacion extrema seguida de SFT: sirve como referencia reproducible para estudiar como afecta el ajuste fino de parametros completos a un modelo ya cuantizado a 2,356 bits por peso, comparando con el checkpoint VQ4-PTQ original.
- Despliegue con restricciones severas de memoria: al ocupar 56,1 GB en safetensors y usar expertos de 2 bits, es adecuado para entornos donde un modelo de 35B en BF16 no cabria, siempre que el hardware soporte el formato VQ4 y las rutas MXFP8/BF16 descritas.
- Evaluacion comparativa de tecnicas de cuantizacion en aceleradores Ascend: el modelo documenta un flujo de trabajo sobre hardware Ascend, util para equipos que validan stacks de inferencia no basados en GPU NVIDIA.
- Generacion de texto bilingue ingles-chino en tareas de razonamiento acotado: apropiado para prototipos donde se requiera cobertura de ambos idiomas y no se necesite contexto muy largo ni multimodalidad.
- Banco de pruebas para metrologia de evaluacion: la publicacion de intervalos de confianza pareados y de conteos por item (150/191 frente a 183/191; 6.351/12.032 frente a 6.325/12.032) lo convierte en un caso util para disenar protocolos de evaluacion estadisticamente rigurosos.

## Benchmarks y rendimiento

| Benchmark | VQ4-PTQ | Full SFT | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 (191 items, generacion greedy) | 78,53% (150/191) | 95,81% (183/191) | +17,28 pp |
| MMLU-Pro (12.032 items, puntuacion del siguiente token) | 52,78% (6.351/12.032) | 52,57% (6.325/12.032) | -0,22 pp (IC 95% pareado [-0,70, +0,27]) |

En SemEval las respuestas no parseables se contabilizan como incorrectas. En MMLU-Pro se elige la opcion con mayor puntuacion del siguiente token entre las disponibles. Los prompts y el criterio de puntuacion se mantuvieron fijos en cada comparacion pareada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 56,1 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos, mas el overhead de activaciones y del runtime. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo esta asociado a aceleradores Ascend segun su identificador, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. Un checkpoint de 56,1 GB no cabe en GPUs de consumo de 24 GB sin tecnicas adicionales de offloading o particionado, que no se documentan.
- Opciones de despliegue: no se especifican en la model card. El formato VQ4 con ramas MXFP8 y BF16 requiere un runtime que soporte dicho esquema; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT (este) | 35B (A3B activos) | no disponible | Apache 2.0 | Hugging Face | SFT de 64 pasos sobre VQ4-PTQ; MMLU-Pro 52,57% |
| Qwen4-35B-A3B (upstream) | 35B (A3B activos) | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar; sin datos de benchmark en esta ficha |
| ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 (VQ4-PTQ) | 35B (A3B activos) | no disponible | Apache 2.0 | Hugging Face | Base cuantizada sin SFT; SemEval 78,53%, MMLU-Pro 52,78% |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- Solo texto e idiomas ingles y chino; no hay soporte documentado para otras lenguas ni para vision o audio.
- Longitud de contexto no documentada, lo que impide planificar casos de uso que dependan de ventanas largas.
- La cuantizacion a 2,356 bits por peso en los expertos puede introducir degradaciones no medidas en tareas distintas de SemEval y MMLU-Pro; el autor solo reporta esos dos benchmarks.
- El ajuste fino se realizo sobre un conjunto orientado a silogistica; existe riesgo de sobreajuste a ese formato y de degradacion en otras tareas de razonamiento no evaluadas.
- Riesgo de alucinacion inherente a los modelos generativos; la model card advierte explicitamente de que las salidas pueden ser inexactas, incompletas o sesgadas.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- El modelo se publica como artefacto de investigacion; el autor recomienda validar de forma independiente antes de confiar en sus salidas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones aplicables al modelo base upstream Qwen4-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El esquema de cuantizacion mixto (VQ4 con W2A8 y BF16) puede no ser compatible con runtimes de inferencia estandar, lo que limita su despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT
- Modelo base (VQ4-PTQ): https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11 (repositorio): https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
