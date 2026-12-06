# Motubrain/MotuBrain2.0-LIBERO-Plus

## Resumen

MotuBrain2.0-LIBERO-Plus es una política robótica de tipo world-action model (WAM) desarrollada por Motubrain, especializada en manipulación robótica dentro del benchmark LIBERO-Plus. Se trata de un ajuste fino (fine-tune) y posterior destilación del modelo base Motubrain2.0-Base sobre 1.712 demostraciones de LIBERO, orientado a predecir secuencias de comandos de robot de siete dimensiones a partir de instrucciones en lenguaje natural e imágenes de cámara externa y de muñeca.

El modelo resuelve el problema de control visuomotor generalizado: dado un par de observaciones RGB de 512 × 512 píxeles y una instrucción textual, genera un chunk de 24 × 7 acciones (incrementos de traslación y rotación normalizados más comando de pinza). Su relevancia radica en su robustez frente a perturbaciones del entorno: alcanza un 95,1 % de éxito global en LIBERO-Plus, superando a alternativas como PICA-WAM o π₀.₅, con un rendimiento especialmente alto bajo cambios de iluminación (99,8 %), disposición (90,2 %) y cámara (94,5 %).

Con 19.523.591.223 parámetros (aproximadamente 19,5 mil millones) y un tamaño de repositorio de 39 GB, el modelo emplea una arquitectura de difusión basada en DiT combinada con un decodificador de video latente, destilada para requerir solo cuatro pasos de denoising por chunk de acción. Está publicado bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) con DiT para acciones y decodificador de video latente; destilado con consistencia |
| Parametros totales | 19.523.591.223 (~19,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por instrucción de texto e historial de 5 frames) |
| Tipos de cuantizacion | BF16 (recomendado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo parte de Motubrain2.0-Base, un world-action model que combina un transformer de difusión (DiT) para la generación de acciones con un decodificador de video latente basado en Wan2.2-TI2V-5B. La política nativa devuelve tres salidas: `action` (acciones DiT de 24 × 7 con 7 canales activos), `video` (latencias de video predichas) y `decoded_action` (24 × 7 con máscara de validez `decoded_valid`). El encoder de texto empleado es T5Gemma-9B (google/t5gemma-9b-9b-prefixlm-it), cargado por separado, y el modelo de profundidad es DA3-LARGE-1.1.

El proceso de entrenamiento consistió en un fine-tune de 60.000 pasos sobre 1.712 demostraciones de LIBERO (suites Spatial, Object, Goal y Long), generando un modelo profesor. Posteriormente se destiló durante 3.000 iteraciones con las mismas demostraciones, obteniendo un estudiante que usa cuatro pasos de consistencia por chunk de acción. Se aplicó data augmentation con color jitter en ambas vistas, recortes aleatorios en la vista externa y dropout de cámara. El modelo consume la instrucción como texto plano y no requiere estado del robot. La evaluación se realizó exclusivamente sobre LIBERO-Plus, con 10.030 variantes retenidas.

## Capacidades

- Predicción de comandos de robot de 7 dimensiones (traslación, rotación y pinza) a partir de instrucciones en lenguaje natural e imágenes RGB.
- Procesamiento de dos vistas de cámara simultáneas: cámara externa (view ID 0) y cámara de muñeca derecha (view ID 2), a 512 × 512 píxeles.
- Uso de historial visual: primer frame del episodio más cuatro frames anteriores espaciados 3 frames (`causal_5_to_2`, stride 3).
- Generación de video latente predicho como salida auxiliar (`video`).
- Decodificación con sampler de consistencia en 4 pasos, con control explícito de `video-shift` y `action-shift`.
- Robustez frente a perturbaciones de iluminación, fondo, ruido, disposición y cambios de cámara.
- No requiere estado del robot como entrada.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo general; el modelo está especializado en control robótico.

## Casos de uso

- Manipulación robótica en simulación LIBERO-Plus: ejecución de tareas de manipulación con el robot Franka Panda, aplicando el chunk de 24 × 7 acciones y ejecutando los primeros 12 pasos antes de reobservar. Adecuado por su 95,1 % de éxito global en el benchmark.
- Evaluación de robustez ante cambios de iluminación: el modelo mantiene un 99,8 % de éxito bajo perturbaciones de luz, lo que lo hace útil para validar políticas en entornos con condiciones de iluminación variables.
- Investigación en destilación de políticas visuomotoras: sirve como referencia de estudiante destilado con 4 pasos de consistencia frente a profesores de mayor coste computacional.
- Benchmarking de world-action models: comparación directa con PICA-WAM, InternW0-Δ, Qwen-RobotManip, π₀.₅ y otros, usando el mismo protocolo de LIBERO-Plus.
- Desarrollo de pipelines de inferencia offline: integración mediante `python -m motubrain2.inference` con perfil de robot y observación grabada, útil para pruebas reproducibles.
- Validación de contratos de E/S robóticos: el modelo define un contrato claro de observaciones, perfil y normalización, útil para ingeniería de sistemas de control.
- Generación de video latente para análisis de predicción: la salida `video` permite inspeccionar la representación interna del modelo sobre el futuro visual.

## Benchmarks y rendimiento

Resultados en LIBERO-Plus (porcentaje de éxito por perturbación):

| Metodo | Global | Robot | Lenguaje | Luz | Fondo | Ruido | Disposicion | Camara |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Motubrain 2.0-WAM** | **95,1** | 94,2 | 93,4 | **99,8** | 98,3 | 97,3 | **90,2** | **94,5** |
| PICA-WAM | 93,3 | 91,7 | **95,3** | 98,0 | 99,3 | 96,6 | 88,4 | 86,7 |
| InternW0-Δ | 92,8 | 91,1 | 92,9 | 95,8 | 99,4 | 94,0 | 88,4 | 90,6 |
| Qwen-RobotManip | 91,4 | 83,9 | 86,5 | 98,6 | **99,9** | **97,9** | 87,5 | 89,9 |
| InternVLA-A1.5 | 84,8 | 55,1 | 86,9 | 96,4 | 98,2 | 95,6 | 85,2 | 83,1 |
| π₀.₅ | 84,4 | 73,6 | 80,8 | 96,2 | 94,1 | 89,0 | 84,5 | 78,4 |
| ABot-M0.5 | 83,4 | 87,4 | 88,6 | 94,0 | 89,7 | 75,5 | 85,2 | 70,5 |
| LingBot-VA | 80,7 | 93,9 | 84,1 | 92,3 | 80,1 | 75,6 | 79,3 | 62,9 |
| LaWAM | 77,7 | **96,5** | 85,2 | 93,6 | 94,0 | 68,3 | 83,5 | 33,8 |
| X-VLA | 71,4 | 89,7 | 75,7 | 88,2 | 96,0 | 62,7 | 71,8 | 23,4 |
| OpenVLA-OFT | 69,6 | 31,9 | 79,5 | 88,7 | 93,3 | 75,8 | 74,2 | 56,4 |
| OpenWAM-α | 69,2 | 76,1 | 88,0 | 97,0 | 87,1 | 39,8 | 77,5 | 33,8 |
| π₀ | 53,6 | 6,0 | 58,8 | 85,0 | 81,4 | 79,0 | 68,9 | 13,8 |

El modelo completa 9.538 de 10.030 variantes retenidas. Lidera en global, luz, disposición y cámara; PICA-WAM lidera en lenguaje, Qwen-RobotManip en fondo y ruido, y LaWAM en perturbación de robot.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~19,5 B parámetros; en BF16 requiere aproximadamente 39 GB solo para pesos, más los modelos auxiliares (T5Gemma-9B, Wan2.2 VAE, DA3-LARGE), por lo que se recomienda al menos 80 GB de VRAM en total.
- GPU recomendadas: A100 80 GB, H100 80 GB; no cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 sin cuantización agresiva no documentada.
- Cabe en consumer GPU: no en BF16; no se documentan opciones de cuantización para reducir requisitos.
- Opciones de despliegue: inferencia offline mediante `python -m motubrain2.inference` con el extra `geometry`; requiere máquina CUDA con soporte BF16. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo usa 4 pasos de consistencia por chunk de acción, lo que reduce el coste frente a samplers de difusión completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-Plus global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motubrain 2.0-LIBERO-Plus | ~19,5 B | no disponible | 95,1 % | cc-by-nc-sa-4.0 | Hugging Face |
| PICA-WAM | no disponible | no disponible | 93,3 % | no disponible | no disponible |
| InternW0-Δ | no disponible | no disponible | 92,8 % | no disponible | no disponible |
| Qwen-RobotManip | no disponible | no disponible | 91,4 % | no disponible | no disponible |
| π₀.₅ | no disponible | no disponible | 84,4 % | no disponible | no disponible |

Motubrain 2.0-LIBERO-Plus lidera el global y destaca en robustez de cámara y disposición, aunque PICA-WAM le supera en lenguaje y Qwen-RobotManip en fondo y ruido. La licencia CC BY-NC-SA 4.0 limita el uso comercial frente a alternativas con licencias más permisivas (no verificadas en la información disponible).

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Especializado exclusivamente en el robot Franka Panda en simulación LIBERO-Plus; no se documenta transferencia a robots físicos ni a otros entornos.
- Requiere el encoder T5Gemma-9B con acceso aprobado en Hugging Face (`hf auth login`), lo que añade una dependencia externa y un paso de autenticación.
- Requiere cargar modelos auxiliares adicionales (Wan2.2-TI2V-5B VAE, DA3-LARGE-1.1), incrementando la complejidad y los requisitos de memoria.
- No requiere estado del robot, lo que puede limitar la precisión en tareas que dependan de la propiocepción.
- El historial visual está limitado a 5 frames (`causal_5_to_2`, stride 3), lo que restringe la memoria temporal a corto plazo.
- Riesgo de alucinación en la generación de video latente y en acciones fuera de la distribución de LIBERO; no se documentan métricas de calibración.
- Sesgos conocidos: no documentados; el entrenamiento se limita a 1.712 demostraciones de LIBERO, lo que puede introducir sesgos hacia las tareas y condiciones de esas suites.
- Idiomas soportados no disponibles; las instrucciones se usan como texto plano sin evaluación multilingüe documentada.
- Solo se evaluó en LIBERO-Plus; no hay resultados en otros benchmarks de manipulación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Motubrain/Motubrain2.0-LIBERO-Plus
- Modelo base: https://huggingface.co/Motubrain/Motubrain2.0-Base
- Codigo Motubrain: https://github.com/shengshu-ai/Motubrain-2.0
- Benchmark LIBERO-Plus: https://github.com/sylvestf/LIBERO-plus
- Dataset LIBERO-fastwam: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
- Informe de evaluacion: https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/evaluation.md#libero-plus
- Documentacion de uso: https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/usage.md
- Encoder T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- DA3-LARGE-1.1: https://huggingface.co/depth-anything/DA3-LARGE-1.1
