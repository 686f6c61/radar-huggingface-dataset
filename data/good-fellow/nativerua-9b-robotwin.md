# Good-Fellow/NativeRUA-9B-RoboTwin

## Resumen

NativeRUA-9B-RoboTwin es un modelo de lenguaje y visión (VLM) orientado a robótica encarnada, desarrollado por Good-Fellow como parte del proyecto Native-RUA. Se trata de un checkpoint de manipulación bimanual post-entrenado a partir de Good-Fellow/NativeRUA-9B-CPT (construido sobre Qwen3.5-9B) mediante cuatro rondas de SFT sobre datos limpios y Step-GRPO. El modelo resuelve el problema de generar instrucciones de control robótico a partir de observaciones visuales RGB puras, sin profundidad ni módulos externos de percepción.

Su relevancia radica en la generalización zero-shot: entrenado exclusivamente con escenas de mesa limpias, transfiere a escenas con texturas, iluminación, desorden y fondos aleatorizados. Con 9.400 millones de parámetros, ventana de contexto de 49.152 tokens y licencia Apache 2.0, se posiciona como una alternativa open source a políticas VLA propietarias para tareas de manipulación bimanual en RoboTwin 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-9B con ViT congelado |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 49.152 tokens (max_model_len recomendado) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con un ViT congelado que procesa las vistas RGB (cabeza y muñecas izquierda y derecha). La entrada es exclusivamente RGB puro: `depth=False`, `skills=False`, sin SAM 3 ni GraspNet. El post-entrenamiento se realizó en cuatro rondas de SFT con datos limpios seguido de Step-GRPO (optimización de política por refuerzo con pasos), sin escenas aleatorizadas en el entrenamiento. El checkpoint base NativeRUA-9B-CPT incorporó pre-entrenamiento continuado con 127.000 ejemplos de VQA con cadena de pensamiento y código robótico multi-benchmark.

La innovación principal es el régimen clean-only: el modelo aprende a generalizar a condiciones aleatorizadas sin exposición previa a ellas, lo que reduce la brecha sim-a-real y elimina la dependencia de módulos de percepción externos. La decodificación recomendada es greedy (`temperature=0.0`) con `max_model_len=49152`.

## Capacidades

- Generación de acciones de manipulación bimanual a partir de imágenes RGB (vistas de cabeza y muñecas).
- Razonamiento visual y espacial para tareas de mesa (50 tareas de RoboTwin 2.0).
- Generalización zero-shot a texturas, iluminación, desorden y fondos aleatorizados.
- Cadena de pensamiento (CoT) en VQA robótica, heredada del CPT.
- Generación de código robótico multi-benchmark.
- Interacción conversacional en inglés (pipeline image-text-to-text).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá del bucle de control robótico.

## Casos de uso

- Manipulación bimanual en simulación RoboTwin 2.0: el modelo actúa como política de control cerrado recibiendo RGB y emitiendo acciones, con 63,2 % de éxito medio en 10.000 episodios.
- Transferencia zero-shot a escenas aleatorizadas: útil para evaluar robustez antes de desplegar en entornos reales con iluminación y fondos variables, sin reentrenar.
- Investigación en VLA (vision-language-action): como baseline open source comparable a π0.5 u OLA-Geo en protocolos oficiales de 100 semillas.
- Generación de código de control robótico: el CPT subyacente produce código para distintos benchmarks, reutilizable en pipelines de simulación.
- Evaluación de políticas clean-only: referencia para medir la brecha entre entrenamiento limpio y generalización, con 0/50 tareas de éxito cero.
- Servido con vLLM: el checkpoint BF16 se sirve vía `serve_vllm.sh` con `max_model_len=49152`, integrándose en orquestadores de evaluación closed-loop.
- Análisis de VQA robótica con CoT: el modelo razona sobre escenas y responde preguntas visuales en inglés.

## Benchmarks y rendimiento

Evaluación en RoboTwin 2.0 (50 tareas bimanuales, 100 semillas, 10.000 episodios, decodificación greedy, media macro):

| Metodo | Modalidad | Modulos externos | Clean (%) | Zero-Shot Rand. (%) | Avg. (%) |
|---|---|---|---|---|---|
| π0.5 (VLA, Clean-Only) | RGB | Ninguno | 70,7 | 46,0 | 58,3 |
| OLA-Geo (WAM, Clean-Only) | RGB | Ninguno | 83,0 | 33,6 | 58,3 |
| RoboHarness-RL (9B, Clean-Only) | RGB-D | SAM 3, GraspNet | 44,0 | 38,0 | 41,0 |
| nanoAstra-9B (Direct Primitives) | RGB | Ninguno | -- | 17,8 | -- |
| NativeRUA-9B-RoboTwin | RGB | Ninguno | 70,8 | 55,6 | 63,2 |

Destaca 55,6 % en escenas aleatorizadas zero-shot (+9,6 pp sobre π0.5, +22,0 pp sobre OLA-Geo) y 0/50 tareas con éxito cero.

## Requisitos de hardware

- VRAM estimada: ~18,8 GB en BF16 para pesos; con overhead de contexto de 49.152 tokens se recomienda ≥24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) en BF16 ajustado o cuantización no documentada.
- Cabe en consumer GPU: sí en RTX 4090 con BF16 y contexto reducido; no se documentan cuantizaciones GGUF/INT4.
- Despliegue: vLLM (recomendado, `serve_vllm.sh`), transformers; no se documenta llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean (%) | Zero-Shot Rand. (%) | Avg. (%) | Licencia |
|---|---|---|---|---|---|---|
| NativeRUA-9B-RoboTwin | 9,4 B | 49.152 | 70,8 | 55,6 | 63,2 | Apache 2.0 |
| π0.5 | no disponible | no disponible | 70,7 | 46,0 | 58,3 | no disponible |
| OLA-Geo | no disponible | no disponible | 83,0 | 33,6 | 58,3 | no disponible |
| RoboHarness-RL 9B | 9 B | no disponible | 44,0 | 38,0 | 41,0 | no disponible |

## Limitaciones y advertencias

- Entrenado solo en inglés; no se documenta soporte multilingüe.
- Entrenamiento clean-only: aunque generaliza zero-shot, no se han publicado resultados en entornos reales fuera de simulación.
- Depende de vistas RGB concretas (cabeza y muñecas); no usa profundidad ni habilidades explícitas.
- Riesgo de alucinación en instrucciones de control no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y sus términos deben verificarse por separado.
- Sin cuantizaciones publicadas (GGUF/INT4), lo que limita el despliegue en hardware con menos de 24 GB.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/Good-Fellow/NativeRUA-9B-RoboTwin
- Modelo base CPT: https://huggingface.co/Good-Fellow/NativeRUA-9B-CPT
- Dataset: https://huggingface.co/datasets/Good-Fellow/NativeRUA-Dataset
- Colección: https://huggingface.co/collections/Good-Fellow/nativerua
- Paper: https://arxiv.org/abs/2612.28879
- Project page: https://wzdthu.github.io/NativeRUA/
- GitHub: https://github.com/WZDTHU/NativeRUA
- Checkpoints relacionados: NativeRUA-9B-RoboDojo, NativeRUA-9B-Libero
