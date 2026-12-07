# Melkor01/SenseNova-RoboRSI-27B-MLX-4bit

## Resumen

SenseNova-RoboRSI-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal SenseNova-RoboRSI-27B, desarrollado por SenseNova y empaquetado por el usuario Melkor01 para su ejecución local en Apple Silicon. El modelo base es un vision-language model de 27 356 millones de parámetros construido sobre la arquitectura qwen3_5, orientado a robótica encarnada (embodied AI): combina habilidades VLA (vision-language-action), generación de poses de pinza mediante el paradigma Code as Policy y supervisión de objetivos de efector final a través de VLA2Agent, con un error mediano de 51,6 mm en XYZ.

La relevancia de esta ficha concreta reside en que permite ejecutar un modelo de robótica de 27B en un Mac con 24 GB de memoria unificada, algo imposible con los pesos en bfloat16. Emplea cuantización afín MLX de 4 bits con group_size=64 (498 matrices cuantizadas, 4,695 bits por peso efectivos) y preserva el codificador visual en bfloat16 sin cuantizar. El contexto alcanza los 262 144 tokens, adecuado para trazas largas de robótica.

Se distribuye bajo licencia Apache 2.0, soporta inglés y chino, y está pensado para transferencia zero-shot desde simulación a brazos robóticos físicos Piper y Piper X. Su pipeline es image-text-to-text y requiere mlx-vlm 0.8.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5, vision-language model multimodal (transformer) |
| Parametros totales | 27 356 728 560 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (256K) |
| Tipos de cuantizacion | MLX afín 4 bits, group_size=64, 4,695 bpw; codificador visual en bfloat16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 3 shards, 14,97 GB) |

## Arquitectura y entrenamiento

El modelo base SenseNova-RoboRSI-27B deriva de Qwen3.8-27B y emplea la arquitectura qwen3_5 en configuración multimodal: un codificador visual acoplado a un transformer de lenguaje de 27B. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación central descrita es el bucle de Recursive Self-Improvement (RSI) conjunto entre modelo y Harness: el sistema genera políticas en forma de código (Code as Policy) para producir poses de pinza, y VLA2Agent supervisa objetivos de efector final con un error mediano de 51,6 mm en XYZ. Este esquema permite transferencia zero-shot de simulación a hardware físico (brazos Piper y Piper X).

Esta variante concreta no reentrena el modelo: aplica cuantización afín MLX de 4 bits sobre 498 matrices con group_size=64, manteniendo los 333 tensores del codificador visual en bfloat16 nativo (sin NaNs según la verificación del autor). El proceso se realizó con mlx-vlm 0.8.1. El chat template original define por defecto un esfuerzo de razonamiento "xhigh" cuando no se especifica; para bucles de control locales se recomienda reducirlo a "medium" o desactivar el modo thinking. No se documentan detalles de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes (image-text-to-text).
- Comprensión de escenas visuales para planificación de manipulación robótica.
- Generación de políticas como código (Code as Policy) para poses de pinza y planes de brazo.
- Supervisión de objetivos de efector final (VLA2Agent) con precisión de coordenadas reportada.
- Razonamiento multi-paso y uso como agente dentro del Harness SenseNova-RoboRSI.
- Soporte de tool calling / function calling a través de la API compatible con OpenAI que expone mlx_vlm.server.
- Modo thinking configurable mediante esfuerzo de razonamiento (xhigh por defecto, medium recomendado para control).
- Capacidades multilingües limitadas a inglés y chino.
- Detección de riesgos de colisión y verificación de estabilidad en tareas de agarre (según ejemplos de la model card).

## Casos de uso

- Planificación de manipulación en laboratorio: dado un image del espacio de trabajo, el modelo genera un plan de 3 pasos para colocar un objeto sobre otro y verifica la estabilidad antes de soltar; encaja por su contexto de 256K para incluir trazas e imágenes previas.
- Prototipado de políticas Code as Policy: el modelo emite código de política que se ejecuta contra un simulador o un brazo Piper, lo que permite iterar sin reentrenar y aprovechar la transferencia zero-shot descrita.
- Detección de riesgos de colisión: inspección de imágenes de la mesa de trabajo para listar riesgos antes de un agarre, usando el codificador visual en bfloat16 para preservar detalle espacial.
- Agente integrado en Harness: servir el modelo con mlx_vlm.server y conectarlo a SenseNova-RoboRSI mediante variables OPENAI_BASE_URL y MODEL_NAME para bucles de auto-mejora recursiva.
- Asistencia en investigación de robótica encarnada: ejecución local en Mac para experimentar con VLA2Agent y medir errores de efector final sin depender de GPUs en la nube.
- Evaluación de modelos multimodales en Apple Silicon: banco de pruebas para comparar precisión de coordenadas entre las variantes 4, 6 y 8 bits del mismo modelo.
- Generación de instrucciones de control de bajo nivel para brazos de 6-7 grados de libertad a partir de descripciones en lenguaje natural e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un error mediano de 51,6 mm en XYZ para la supervisión VLA2Agent del modelo base, pero no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni métricas de robótica estándar para esta conversión cuantizada.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB para contexto corto; 32-64 GB o más para trazas de robótica de horizonte largo.
- Hardware: Apple Silicon Mac (M1 a M5); no ejecutable en GPU NVIDIA con este formato.
- Tamaño en disco: 14,97 GB (3 shards safetensors); el repo completo ocupa 16,2 GB.
- No cabe en GPUs de consumo con 8-12 GB; requiere Mac con memoria unificada suficiente.
- Despliegue: mlx-vlm >= 0.8.0 (CLI mlx_vlm.generate y servidor mlx_vlm.server con API compatible OpenAI en el puerto 8080).
- Python 3.11 o superior; dependencias pillow y huggingface_hub[hf_xet].
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de mayor precisión: variantes 6 bits (21,23 GB) y 8 bits (27,49 GB) del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-RoboRSI-27B-MLX-4bit (este) | 27,36B | 256K | 4,695 bpw MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| SenseNova-RoboRSI-27B-MLX-6bit | 27,36B | 256K | 6,661 bpw MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| SenseNova-RoboRSI-27B-MLX-8bit | 27,36B | 256K | 8,627 bpw MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| SenseNova-RoboRSI-27B (base) | 27,36B | 256K | bfloat16 | Apache 2.0 | Hugging Face, GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es la precisión de pesos y el tamaño en disco.

## Limitaciones y advertencias

- Solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantización a 4 bits puede degradar la precisión de coordenadas del efector final frente al modelo base; el autor recomienda 6 u 8 bits para mayor exactitud.
- Riesgo de alucinación en la generación de planes de manipulación y código de política; requiere validación en simulación antes de ejecutar en hardware físico.
- El esfuerzo de razonamiento por defecto es "xhigh", lo que aumenta la latencia; debe ajustarse a "medium" o desactivarse para bucles de control en tiempo real.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es portable a CUDA, vLLM, llama.cpp ni Ollama.
- El modelo base está orientado a brazos Piper y Piper X; la transferencia a otros robots no está garantizada.
- Sesgos específicos no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Conversión mantenida por un autor comunitario (Melkor01), no por SenseNova; sin garantías de soporte oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B
- Variante 6 bits: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-8bit
- README en chino: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-4bit/blob/main/README_CN.md
- Repositorio del Harness: https://github.com/OpenSenseNova/SenseNova-RoboRSI
- Imagen teaser del modelo base: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B/resolve/main/assets/roborsi-27b-teaser.png
