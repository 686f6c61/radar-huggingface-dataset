# anantk/llada_moe_countdown_adapter_capr

## Resumen

CAPR Countdown es un adaptador LoRA especializado en la tarea de razonamiento Countdown, construido sobre el modelo de difusión de lenguaje LLaDA-MoE-7B-A1B-Instruct de inclusionAI. Lo publica el usuario anantk como artefacto de investigación asociado al artículo *Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models*, que introduce el método CAPR (Cached-Amortized Path Refinement). No es un modelo independiente: requiere cargar los pesos base por separado.

El adaptador aplica un ajuste fino de bajo rango (rank 128, alpha 64, BF16) sobre un transformer de difusión con arquitectura Mixture-of-Experts. La tarea Countdown consiste en alcanzar un número objetivo combinando operandos con operaciones aritméticas, un problema de razonamiento multi-paso que sirve como banco de pruebas para evaluar la planificación de trayectorias de decodificación en modelos de difusión.

Su relevancia es fundamentalmente metodológica: demuestra que el refinamiento de trayectorias con aprendizaje por refuerzo puede mejorar el razonamiento en modelos de difusión de lenguaje, un paradigma alternativo a la generación autorregresiva. El repositorio incluye estado auxiliar del crítico y metadatos de validación, pero está pensado como release de inferencia, no como bundle de reanudación de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión MoE (LLaDA-MoE-7B-A1B-Instruct) |
| Parametros totales | 7B en el modelo base (adaptador LoRA: rank 128, alpha 64) |
| Parametros activos | 1B (A1B) en el modelo base MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | en |
| Licencia | MIT (adaptador); modelo base MIT para LLaDA dense, Apache-2.0 para LLaDA-MoE |
| Formato de pesos | safetensors (PEFT LoRA); incluye `capr_state.json` y `td_value_head.pt` |

## Arquitectura y entrenamiento

El adaptador se monta sobre LLaDA-MoE-7B-A1B-Instruct, un modelo de difusión de lenguaje con arquitectura Mixture-of-Experts (7B totales, 1B activos). A diferencia de los transformers autorregresivos, la generación se realiza mediante decodificación por difusión: el modelo parte de ruido y refina iterativamente bloques de tokens. El adaptador LoRA (rank 128, alpha 64, dtype BF16) ajusta la política para la tarea Countdown mediante el método CAPR, que combina refinamiento de trayectorias con aprendizaje por refuerzo y un crítico de valor (`td_value_head.pt`) entrenado de forma auxiliar.

El protocolo de evaluación del artículo usa decodificación de difusión de trayectoria única, temperatura 0, longitud de bloque 32 y un número de pasos de denoising igual a la mitad de la longitud de generación. El repositorio excluye deliberadamente particiones del optimizador, estado del scheduler/RNG, argumentos de entrenamiento serializados, logs y el snapshot grande de anclaje de competencia; por tanto, no permite reanudar el entrenamiento de forma exacta. El número de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Razonamiento aritmético multi-paso restringido a la tarea Countdown (alcanzar un objetivo numérico con operandos y operaciones).
- Generación mediante decodificación por difusión (no autorregresiva convencional); `model.generate()` estándar no implementa el protocolo correcto.
- Ajuste especializado de política vía LoRA sobre el modelo base MoE.
- Soporte de estado auxiliar CAPR (crítico de valor) para flujos de investigación compatibles.
- Idioma: únicamente inglés.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking según la información disponible.
- No es un checkpoint multitarea de propósito general: está especializado en Countdown.

## Casos de uso

- Investigación en decodificación por difusión: reproducir los resultados del artículo sobre LLaDA-MoE y comparar protocolos de decodificación (trayectoria única frente a multi-rollout/search) usando el evaluador del repositorio de código.
- Estudio de aprendizaje por refuerzo sobre modelos de difusión: analizar cómo el refinamiento de trayectorias (CAPR) afecta a la precisión en tareas de razonamiento, aprovechando el crítico de valor incluido.
- Benchmark de razonamiento aritmético: emplear Countdown como banco de pruebas controlado para medir pass@1 a distintos presupuestos de tokens generados (256 frente a 512).
- Base para adaptadores especializados: servir como punto de partida para experimentos que apliquen LoRA sobre LLaDA-MoE en otras tareas de razonamiento, reutilizando el pipeline PEFT documentado.
- Validación de infraestructura de difusión: probar entornos Linux/CUDA fijados en el repositorio de código para verificar que el stack de decodificación por difusión funciona antes de escalar a otros checkpoints CAPR.
- Docencia y divulgación: ilustrar las diferencias entre generación autorregresiva y por difusión con un caso concreto y métricas publicadas.

## Benchmarks y rendimiento

Resultados reportados en el artículo para este checkpoint (pass@1 determinista, decodificación de trayectoria única, temperatura 0, longitud de bloque 32):

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Zero-shot determinista pass@1 (%) | 68,8 | 72,7 |

No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- El adaptador pesa 2,5 GB en el repositorio, pero requiere cargar el modelo base LLaDA-MoE-7B-A1B-Instruct en BF16 (aproximadamente 14 GB de pesos, más overhead de activaciones y del crítico auxiliar).
- VRAM estimada para inferencia en BF16: del orden de 16-24 GB, dependiendo de la longitud de generación y del número de pasos de denoising; no hay cifras oficiales publicadas.
- GPU recomendadas: A100 o H100 para el protocolo completo; una RTX 4090 (24 GB) puede ser suficiente en BF16 si se ajusta el presupuesto de tokens, aunque no está confirmado en la documentación.
- Despliegue: el repositorio indica un entorno Linux/CUDA fijado y el evaluador del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (la decodificación por difusión no encaja en los pipelines autorregresivos habituales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAPR Countdown (este) | 7B totales / 1B activos (base) + LoRA | no disponible | Countdown | MIT (adaptador) | Hugging Face |
| LLaDA-MoE-7B-A1B-Instruct | 7B / 1B activos | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| LLaDA dense | no disponible | no disponible | Propósito general | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables para alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base LLaDA-MoE-7B-A1B-Instruct no funciona.
- Especializado exclusivamente en Countdown; no debe usarse como modelo de propósito general ni multitarea.
- Solo inglés.
- Puede producir razonamiento incorrecto; el autor advierte explícitamente contra su uso como autoridad no supervisada en entornos de alto riesgo.
- Los resultados dependen de prompts, parser, partición del dataset, calendario de decodificación y presupuesto de tokens.
- `trust_remote_code=True` ejecuta código del repositorio base; conviene revisarlo y fijar una revisión concreta.
- El archivo `td_value_head.pt` es un artefacto PyTorch auxiliar: cargarlo solo desde fuentes de confianza con un loader weights-only.
- No es un bundle exacto de reanudación de entrenamiento (faltan optimizador, scheduler/RNG, logs y snapshot de anclaje).
- Licencia del adaptador MIT, pero los pesos base conservan sus términos upstream (MIT para LLaDA dense, Apache-2.0 para LLaDA-MoE); verificar antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/anantk/llada_moe_countdown_adapter_capr
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- Código y evaluación: https://github.com/infusion-zero-edit/CAPR
- Colección de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
