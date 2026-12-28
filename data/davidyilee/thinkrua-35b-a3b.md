# DavidYiLee/THINKRUA-35B-A3B

## Resumen

THINKRUA-35B-A3B es un modelo de visión-lenguaje (VLM) de pesos abiertos orientado a razonamiento encarnado y agentes robóticos, desarrollado por DavidYiLee. Está construido mediante ajuste fino supervisado sobre Qwen4-35B-A3B, un modelo MoE híbrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atención dispersa, con 256 expertos enrutados top-8 más un experto compartido y 3,126 mil millones de parámetros activos en operaciones GEMM.

Su relevancia radica en que un único checkpoint opera en dos modos bajo un arnés XML sin reglas denominado UniHarness: modo política, con deliberación explícita mediante etiquetas think y llamadas estructuradas a herramientas robóticas (grasp, place, press, pour, move_to_target, execute_actions, measure, note), y modo grounding, con localización compacta de objetos o partes en formato JSON. El entrenamiento se realizó exclusivamente con datos de simulación de un solo robot (Sim-Exam / Dual Piper), sin escenas, activos ni cinemáticas de los benchmarks de evaluación RoboTwin 2.0 ni RoboDojo.

El modelo se publica bajo licencia Apache 2.0, con 55.964.637.075 parámetros en los pesos completos según los metadatos del Hub, un tamaño de repositorio de 111,9 GB y soporte declarado únicamente para inglés. La fecha de publicación es el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido de 40 capas: 30 Gated DeltaNet + 10 Sparse Attention |
| Parametros totales | 55.964.637.075 (metadatos del Hub); denominación comercial 35B |
| Parametros activos | 3,126 mil millones en operaciones GEMM (256 expertos enrutados top-8 + 1 experto compartido) |
| Longitud de contexto | Hasta 128K (configuración de servicio con `--max-model-len 131072`; tope de 80K en historial de pensamiento acotado k = 3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, con codificador de visión y alineador multimodal congelados durante el ajuste; se actualizaron el 93,70 % de los pesos de lenguaje y MoE. La tabla de embeddings PLE de n-gramas de 41 GB se mantuvo en CPU y se preservó bit a bit respecto al modelo base. La verificación de exportación confirmó la configuración oficial de Qwen4-35B-A3B (`full_attention`, `partial_rotary_factor = 0.25`) y que los 128 de 128 shards de `ngram_embedding` PLE eran no nulos (desviación estándar media 0,2463) e idénticos bit a bit al base.

El corpus consta de 318.724 filas curadas (5,07 mil millones de tokens Qwen4, sin reescritura por LLM), procedentes exclusivamente de simulación de robot único (Sim-Exam / Dual Piper): 201.634 filas de política de doble protocolo depurada (`loss_scale = 1.0`, 90,1 % de la contribución efectiva de gradiente); 82.000 filas de grounding con máscaras GT de 16 bits (41.000 × 2, `loss_scale = 17.2`, 4,0 %); 28.500 filas de replay de pensamiento de VLM encarnado (`loss_scale = 1.0`, 3,9 %); y 6.590 filas de replay de razonamiento y llamadas a herramientas XML (`loss_scale = 1.4`, 2,0 %). El grounding se entrenó estrictamente con máscaras de segmentación ground-truth sin pérdida de 16 bits del simulador. La optimización cubrió 2,0 épocas (2.799 pasos, lote global 64, empaquetado de 57.344 tokens, LR coseno de 2e-5 a 2e-6, 5 % de warmup, `weight_decay = 0.01`, `moe_aux_loss_coeff = 1e-3`).

## Capacidades

- Razonamiento encarnado con deliberación explícita en modo política (`enable_thinking=True`), usando etiquetas think con historial de pensamiento multi-turno acotado (k = 3, tope de 80K de contexto).
- Llamadas estructuradas a herramientas robóticas en XML: `grasp`, `place`, `press`, `pour`, `move_to_target`, `execute_actions`, `measure` y `note`.
- Grounding visual compacto en modo no pensante (`enable_thinking=False`): localización de objetos o partes en JSON de ~10 tokens con confirmación de seis vías.
- Comprensión imagen-texto (pipeline `image-text-to-text`) y entrada de vídeo deshabilitada por defecto en la configuración de servicio recomendada (`--limit-mm-per-prompt '{"video":0}'`).
- Soporte nativo de tool calling y parser de razonamiento de Qwen4 en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`).
- Capacidades de agente de múltiples pasos en bucle cerrado sobre entornos de manipulación robótica.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Control de manipulación robótica en bucle cerrado: el modelo emite llamadas XML a `grasp`, `place` o `pour` tras deliberar con etiquetas think, integrándose en un arnés de ejecución que traduce cada herramienta en primitivas del robot; es adecuado porque el entrenamiento se centró en política de doble protocolo sobre simulación de robot único.
- Localización rápida de objetos para agarre: en modo grounding produce un objeto JSON de ~10 tokens con la parte u objeto señalado y confirmación de seis vías, útil para pipelines de percepción de baja latencia que no requieren cadena de razonamiento.
- Agentes robóticos zero-shot entre morfologías: el modelo se diseñó para agentes robot-use con generalización cross-embodiment, por lo que puede desplegarse en robots no vistos durante el entrenamiento sin reglas específicas por plataforma.
- Automatización de tareas de laboratorio o cocina simulada: las herramientas `measure`, `pour` y `press` permiten secuencias multi-paso con medición intermedia, aprovechando el historial de pensamiento acotado para replanificar tras cada observación.
- Evaluación y benchmarking en simulación: puede servirse con vLLM y conectarse a entornos Sim-Exam para comparar políticas antes de transferir a hardware real.
- Asistente de razonamiento visual para robótica: con `enable_thinking=True` y contexto de hasta 80K, el modelo mantiene el hilo de una tarea larga con observaciones intermedias y notas (`note`) que sirven de memoria de trabajo.
- Integración en pipelines de investigación con tool calling: el soporte de parser qwen4 en vLLM facilita orquestar el modelo como agente que invoca herramientas externas más allá de las robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 111,9 GB en safetensors, por lo que en precisión completa se necesitan al menos dos GPU de 80 GB para el despliegue con paralelismo tensorial.
- GPU recomendadas: la configuración oficial de vLLM usa `--tensor-parallel-size 2` con `--gpu-memory-utilization 0.88`, compatible con pares de A100 80 GB, H100 80 GB o equivalentes.
- GPU de consumo: no disponible; el tamaño de pesos y el requisito de dos GPU para el despliegue de referencia descartan GPUs de consumo de 24 GB en precisión completa.
- Opciones de despliegue: vLLM >= 0.35 con soporte de Qwen4 híbrido DeltaNet + Sparse Attention, backend de prefill `--gdn-prefill-backend triton`, caché de prefijos activada y `--mm-encoder-tp-mode data`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| THINKRUA-35B-A3B | 55,96B totales / 3,126B activos | Hasta 128K en servicio; 80K en historial de pensamiento | VLM de razonamiento encarnado y agentes robot-use | Apache 2.0 | Hugging Face (DavidYiLee/THINKRUA-35B-A3B) |
| Qwen4-35B-A3B | No disponible | No disponible | VLM base multimodal | No disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| RoboTwin 2.0 | No disponible | No disponible | Benchmark de evaluación robótica | No disponible | No disponible |
| RoboDojo | No disponible | No disponible | Benchmark de evaluación robótica | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos de la comparativa en la información proporcionada; Qwen4-35B-A3B se incluye por ser el modelo base del ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; al tratarse de un VLM con modo de razonamiento explícito, conviene validar las llamadas a herramientas en producción.
- Limitaciones de idioma: solo se declara inglés; no hay soporte verificado de castellano u otros idiomas.
- Limitaciones de dominio: el entrenamiento procede exclusivamente de simulación de robot único (Sim-Exam / Dual Piper), sin escenas ni cinemáticas de RoboTwin 2.0 ni RoboDojo; la transferencia a hardware real (sim2real) no está validada en la información disponible.
- Contexto: el modo política acota el historial de pensamiento a k = 3 y 80K de contexto, por debajo del máximo de 128K configurable en servicio.
- Vídeo: la entrada de vídeo se deshabilita en la configuración recomendada de vLLM (`video: 0`).
- Licencia: Apache 2.0 permiten uso comercial, pero el modelo deriva de Qwen4-35B-A3B; conviene revisar las condiciones del modelo base.
- Estado de publicación: el repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, sin validación externa conocida.
- Requisito de infraestructura: el despliegue de referencia exige dos GPU de 80 GB y vLLM >= 0.35 con soporte específico de Qwen4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidYiLee/THINKRUA-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark de grounding congelado: https://huggingface.co/DavidYiLee/THINKRUA-Frozen-Grounding-5K
- Corpus SFT curado (318K): https://huggingface.co/DavidYiLee/THINKRUA-SFT-318K
- Imágenes SFT 01: https://huggingface.co/DavidYiLee/THINKRUA-SFT-Images-01
- Imágenes SFT 02: https://huggingface.co/DavidYiLee/THINKRUA-SFT-Images-02
- Imágenes SFT 03: https://huggingface.co/DavidYiLee/THINKRUA-SFT-Images-03
- Pool de tareas Sim-Exam: https://huggingface.co/DavidYiLee/THINKRUA-Sim-Exam-Tasks
- Activos Sim-Exam: https://huggingface.co/DavidYiLee/THINKRUA-Sim-Exam-Assets
- Código y pipelines: repositorio `Research128`, rama `release`, con los módulos `sim2real_train`, `simpleharness`, `simpleharness-env`, `simpleharness-data`, `simpleharness-train`, `simpleharness-eval` y `simpleharness-ops` (sin URL verificada en la información disponible).
