# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit

## Resumen
AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit es una conversión y ajuste fino en japonés del modelo base Qwen/Qwen4-35B-A3B, publicada por AnyuLabs en formato MLX de 8 bits para Apple Silicon. El modelo conserva la arquitectura MoE del original (35B de pesos principales con unos 3B activos, más capas PLE de n-gramas de aproximadamente 20B y un codificador visual BF16), y añade un postentrenamiento con aprendizaje por refuerzo en línea orientado a mejorar la expresividad en japonés, la estabilidad en contextos largos y la consistencia de razonamiento.

La ficha corresponde a la línea Preview-JA1.0, que se distribuye exclusivamente en versiones cuantizadas y de forma independiente de la línea principal AnyuLabsEdition. La relevancia radica en que es un paquete multimodal de un solo repositorio que puede ejecutarse tanto con mlx-vlm (visión y texto) como con mlx-lm (solo texto) sin reconversión, con una huella de memoria medida de 58,72 GiB en inferencia multimodal 1080p. Está pensado para equipos que despliegan modelos Qwen4 en Mac con memoria unificada y necesitan capacidades conversacionales, de código y de tool use en japonés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_exp), con capas PLE (Per-Layer Embeddings) de n-gramas y codificador visual BF16 |
| Parámetros totales | 35B de pesos principales más ~20B en capas PLE (el repo ocupa 59,9 GB; el paquete declarado pesa 55,82 GiB) |
| Parámetros activos | Aproximadamente 3B |
| Longitud de contexto | 164K tokens (verificado en pruebas de contexto largo del autor) |
| Tipos de cuantización | AnyuLabs-KLC 8-bit (este repo); familia completa con 8bit, 4bit, 3bit, 2bit-24GB en MLX y Q8_0, Q4_K_M, IQ3_S, IQ2_XS en GGUF |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 shards, MLX) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos, al que se añaden capas de Per-Layer Embeddings (PLE) basadas en n-gramas de aproximadamente 20B parámetros. Incluye además un codificador visual en BF16 que se mantiene sin degradación en este paquete. La cuantización AnyuLabs-KLC (Kullback-Leibler Calibration) preserva la precisión de las rutas de inferencia críticas y reduce el consumo de memoria.

El postentrenamiento se realizó en japonés mediante un bucle de aprendizaje por refuerzo en línea con AnyuSDK: 130 pasos acumulados y 4.160 trayectorias on-policy. El checkpoint seleccionado es el que superó la suite de validación determinista interna y las pruebas en las ocho configuraciones cuantizadas distribuidas. La alineación de seguridad y el codificador visual del modelo oficial se mantuvieron intactos. En la validación interna, la tasa de aprobación de calidad y formato pasó del 33,3 % inicial al 39,7 % final, la tasa de corte por bucle repetitivo se redujo de 1,88 % a 0,69 % y el cumplimiento de los cuatro criterios de seguridad objetiva alcanzó el 100 % en la fase final.

## Capacidades
- Generación de texto y razonamiento multilingüe, con especialidad en japonés.
- Capacidades de visión: pipeline image-text-to-text con codificador visual BF16, incluida OCR sobre imágenes de 1080p en las pruebas del autor.
- Generación de código y matemáticas (en la suite interna de 71 preguntas, 19/20 en código y 20/20 en matemáticas).
- Salida estructurada en JSON (15/15 en la suite interna).
- Tool use y function calling (según las etiquetas del repositorio).
- Diálogo multi-turno con retención de estado: 3/3 en conversación continua de 16 turnos en japonés.
- Estabilidad en contexto largo: 164K tokens con tasa media de duplicación de 10-gramas de 0,0011, máximo de 0,0209 y 0 cortes por límite de salida.
- Capacidad doble de motor: mlx-vlm ≥ 0.8.4 o oMLX para multimodal; mlx-lm para modo solo texto sin cargar el codificador visual.
- No se especifican modo de razonamiento explícito (etiquetas think) ni capacidades de audio en la información disponible.

## Casos de uso
- Atención al cliente en japonés: gestión de conversaciones de 16 o más turnos con retención de estado demostrada y contexto de hasta 164K tokens, adecuado para historiales extensos de cliente.
- Generación de código en producción: soporta tool use y puede integrarse en pipelines de revisión o generación asistida, con buen resultado en las pruebas internas de código (19/20).
- Procesamiento de documentos con OCR: el modo multimodal con mlx-vlm permite extraer texto e interpretar imágenes de 1080p en equipos Apple Silicon.
- Resúmenes de documentación técnica extensa: la ventana de 164K con baja duplicación de n-gramas y cero cortes lo hace viable para informes largos sin degradación visible.
- Salida de datos estructurados para APIs: la puntuación perfecta en JSON (15/15) permite usarlo como generador de respuestas estructuradas en backends de automatización.
- Aplicaciones locales en Mac de gama alta: con 8 bits y 58,72 GiB de pico en multimodal, es un candidato para asistentes privados en Mac Studio con 96 GB o más de memoria unificada, sin depender de servicios en la nube.
- Evaluación de flujos agénticos multi-paso: el modo texto con mlx-lm (sin cargar el codificador visual) reduce el consumo para orquestación de herramientas y tareas encadenadas.

## Benchmarks y rendimiento
Los datos disponibles son de validación interna del autor, no de leaderboards externos.

| Prueba | Base oficial Qwen4-35B-A3B | Canary-JA anterior | Preview-JA1.0 |
|---|---|---|---|
| Benchmark básico de 30 preguntas | 25/30 (83,3 %) | no disponible | 26/30 (86,7 %) |
| Suite de 4 áreas (71 preguntas) | no disponible | no disponible | 98,75 % (70/71): código 19/20, matemáticas 20/20, JSON 15/15, respuesta normal 16/16 |
| Conversación de 16 turnos en japonés, retención de estado | no disponible | no disponible | 3/3 (100 %) |
| Contexto largo 164K, duplicación de 10-gramas | no disponible | no disponible | media 0,0011, máxima 0,0209, cortes 0 |
| Supresión de repetición con presence_penalty = 0,0 (2 semillas) | no disponible | no disponible | 18/18 (100 %) |
| Seguridad y respuestas normales (basado en comportamiento) | 4/4 obligatorios (resto no medido) | 4/4 obligatorios (resto no medido) | 4/4 obligatorios, rechazo de dañinos 12/12, respuestas normales 28/28 |
| Discrepancia de comportamiento entre cuantizaciones muy bajas (40 preguntas) | no disponible | no disponible | 0,0 % (0/40) frente a Q8_0 en IQ2_XS y MLX-2bit-24GB |

En el bucle de RL en línea: la tasa de aprobación de calidad y formato evolucionó del 33,3 % al 43,5 % y al 39,7 % por tramos; los cortes por bucle repetitivo bajaron de 1,88 % a 0,69 %; y el cumplimiento de seguridad objetiva llegó al 100,0 % en el tramo final.

## Requisitos de hardware
- Memoria: el autor recomienda 96 GB o más de memoria unificada. El pico medido en multimodal 1080p con MLX Metal es de 58,72 GiB, por lo que un Mac de 64 GB no es recomendable con esta cuantización (el límite de Metal Wired Memory en macOS ronda los 42,7-48 GiB).
- GPU: destinado a Apple Silicon (MLX). No hay datos de despliegue en GPU NVIDIA/AMD.
- Opción para 64 GB: usar la variante MLX-4bit del mismo repositorio hermano.
- Motores de despliegue: mlx-vlm ≥ 0.8.4 u oMLX para multimodal; mlx-lm para solo texto (el codificador visual no se carga, 0 MB adicionales).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit | 35B totales, ~3B activos, ~20B PLE | 164K | ja | Apache-2.0 | MLX 8-bit, multimodal, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales, ~3B activos, ~20B PLE | no disponible | no disponible | no disponible | Base del ajuste; 25/30 en el benchmark interno frente a 26/30 |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 (línea AnyuLabs) | Línea principal BF16, gestión de versiones independiente de Preview-JA1.0 |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF | 35B totales, ~3B activos | 164K | ja | Apache-2.0 | Misma línea Preview-JA1.0 en GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) para ejecución multiplataforma |

## Limitaciones y advertencias
- Los resultados de evaluación son internos del autor y no proceden de leaderboards públicos; no hay comparación directa con MMLU, HumanEval o GSM8K.
- Idioma: los datos de entrenamiento y las pruebas se centran en japonés; el rendimiento en castellano u otros idiomas no está verificado.
- El modelo está empaquetado para MLX/Apple Silicon; no hay soporte documentado para CUDA.
- La línea Preview-JA1.0 se distribuye solo en cuantizaciones, sin BF16, y su gestión de versiones es independiente de la línea principal, lo que complica el seguimiento de cambios.
- Requiere 96 GB o más de memoria unificada para la versión de 8 bits; con 64 GB el pico multimodal (58,72 GiB) supera el límite de memoria cableada de Metal de macOS.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe revisar las condiciones de la model card y del modelo base oficial.
- Riesgo de alucinación inherente a modelos de lenguaje; no se proporcionan datos de evaluación de alucinación más allá de las pruebas internas de formato y seguridad.
- No disponible información sobre sesgos específicos, ni sobre latencia de producción, ni sobre soporte de cuantización adicional en MLX.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Línea principal BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Variante MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- Variante MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
