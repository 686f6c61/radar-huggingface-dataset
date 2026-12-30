# litetune/pi05-libero-litert

## Resumen

π0.5 LIBERO for LiteRT es una conversión a formato LiteRT (`.tflite`) del checkpoint `lerobot/pi05_libero_finetuned_v044`, un modelo de vision-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence y ajustado en LeRobot sobre las tareas del benchmark LIBERO. El modelo recibe una instrucción en lenguaje natural, la estado del robot (8 valores) y dos imágenes de cámara, y devuelve un bloque de 50 acciones de 7 valores mediante flow matching.

El repositorio, publicado por litetune, distribuye la política en cuatro precisiones (fp32, fp16, int8 e int4) y descompone cada una en cuatro grafos separados (`embed`, `vision`, `prefix` y `head`) que se ejecutan en CPU y, con aceleración completa, en GPU. Está pensado para despliegue en dispositivo ("on-device") en entornos robóticos, e incluye mediciones de fidelidad numérica frente a la política float original, así como una evaluación de éxito en LIBERO que compara la versión int8 (0,9725) con la política float en torch (0,9600).

La relevancia actual radica en que permite ejecutar una política VLA de unos 2,8 mil millones de parámetros (gemma_2b como backbone de lenguaje más un experto de acciones gemma_300m) en hardware local con cuantización de 4 y 8 bits, lo que abre la puerta a control robótico de baja latencia sin depender de servidores externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en PaliGemma: gemma_2b como modelo de lenguaje + gemma_300m como experto de acciones, con flow matching y decodificación de 50 acciones |
| Parámetros totales | No indicado de forma explícita; el modelo base se construye sobre gemma_2b + gemma_300m (≈2,8 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el prompt se tokeniza y se rellena por la derecha a 200 tokens |
| Tipos de cuantización | fp32, fp16, int8, int4 |
| Idiomas soportados | No disponibles (las instrucciones en lenguaje natural se tokenizan con el tokenizer de `google/paligemma-3b-pt-224`) |
| Licencia | gemma |
| Formato de pesos | LiteRT / TFLite (`.tflite`), cuatro grafos por carpeta (`embed`, `vision`, `prefix`, `head`), más `policy_preprocessor.json` y `policy_postprocessor.json` con sus `.safetensors` |

## Arquitectura y entrenamiento

El modelo base es `lerobot/pi05_libero_finetuned_v044`, un ajuste fino de LeRobot de `lerobot/pi05_libero_base` sobre el dataset `HuggingFaceVLA/libero`. π0.5 es un modelo VLA de Physical Intelligence entrenado conjuntamente con demostraciones de robots y datos multimodales a gran escala para obtener generalización en entornos abiertos. La arquitectura combina el alias `gemma_2b` de PaliGemma como torre de lenguaje y un experto de acciones de tipo `gemma_300m`; la cabeza de acción genera un chunk de 50 acciones de 7 valores cada una mediante flow matching en 10 pasos. El modelo procesa dos cámaras (cada una rescaleada con padding a 224×224), un estado de robot de 8 valores codificado en el prompt como 256 bins, y una instrucción tokenizada y rellenada por la derecha hasta 200 tokens.

La conversión a LiteRT, realizada por litetune, separa la inferencia en cuatro grafos: `embed` (embebe los tokens del prompt), `vision` (procesa una cámara), `prefix` (modelo de lenguaje que devuelve claves y valores) y `head` (experto de acciones con los 10 pasos de flow matching integrados en un único grafo). El repositorio no documenta detalles adicionales sobre los datos de entrenamiento originales (número de tokens, composición exacta del dataset, uso de RLHF/DPO) ni sobre innovaciones de decodificación especulativa.

## Capacidades

- Control robótico guiado por lenguaje: traduce una instrucción en lenguaje natural y observaciones visuales en una secuencia de 50 acciones articuladas de 7 dimensiones.
- Integración multimodal: procesa dos cámaras simultáneas y un estado de robot de 8 valores junto con el texto de la instrucción.
- Generación de acciones por flow matching determinista: dada la misma semilla de ruido, produce las mismas acciones.
- Ejecución en dispositivo: los cuatro grafos funcionan en CPU y, con aceleración completa, en GPU mediante LiteRT.
- Compatibilidad con el protocolo LIBERO de LeRobot para evaluación de tareas.
- Cuantización agresiva a int4 (2,06 GB) e int8 (3,30 GB) manteniendo éxito de tarea en LIBERO.
- Procesamiento previo y posterior incluido en el repositorio (`policy_preprocessor.json`, `policy_postprocessor.json`) para normalizar estado y desnormalizar acciones.

No se documentan capacidades de razonamiento multilingüe general, tool calling, agentes de múltiples pasos ni generación de código o matemáticas; el modelo está especializado en control robótico.

## Casos de uso

- Control robótico de manipulación en laboratorio: el modelo se usaría para generar bloques de 50 acciones a partir de instrucciones como "coge la taza" y de dos vistas de cámara, con la ventaja de ejecutarse en CPU/GPU local sin depender de la nube.
- Robótica de bajo coste en dispositivo: con la cuantización int4 (2,06 GB) puede desplegarse en equipos compactos con GPU integrada, reduciendo el coste de hardware frente a servidores con GPU dedicada.
- Evaluación de políticas VLA en LIBERO: el repositorio incluye una receta verificada para ejecutar las cuatro suites de LIBERO (40 tareas × 10 episodios) y comparar el éxito del modelo cuantizado frente a la política float en torch.
- Investigación reproducible en robótica: los cuatro grafos separados y los parámetros de preprocesado documentados permiten reproducir exactamente las acciones y comparar fidelidad numérica entre precisiones (fp32 ≈ 1e-5, int8 ≈ 0,0118 de diferencia media).
- Integración en pipelines de LeRobot: el modelo mantiene los archivos de procesador de LeRobot, de modo que puede sustituir a la política float en flujos de inferencia existentes sin reescribir el preprocesado.
- Prototipado de aplicaciones de robótica móvil: la ejecución en CPU con `ai-edge-litert` 2.4.1 permite probar políticas de manipulación en Raspberry Pi, portátiles o estaciones sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad de acciones frente a la política float en torch (unidades de acción normalizadas, media / máxima diferencia sobre 10 chunks de acción de 2 episodios retenidos):

| Carpeta | Apple M5 Pro CPU | Apple M5 Pro Metal GPU | NVIDIA L4, LiteRT GPU |
|---|---|---|---|
| fp32/ | 2,9e-7 / 3,6e-6 | 2,7e-7 / 2,9e-6 | 4,3e-7 / 7,9e-6 |
| fp16/ | 3,8e-5 / 3,2e-4 | 3,8e-5 / 3,2e-4 | 3,8e-5 / 3,1e-4 |
| int8/ | 0,0118 / 0,128 | 4,5e-3 / 0,087 | 4,6e-3 / 0,085 |
| int4/ | 0,0366 / 0,424 | 0,0345 / 0,510 | 0,0346 / 0,525 |

Evaluación de éxito en LIBERO (protocolo de LeRobot: 4 suites, 40 tareas × 10 episodios, 400 episodios por lado, emparejados por tarea y semilla, con los archivos int8 de la receta `dynamic_wi8_flat16_afp32`):

| Modelo | Éxito en LIBERO | Diferencia |
|---|---|---|
| int8 LiteRT (CPU) | 0,9725 | −0,0125 ± 0,0177 (95 %, McNemar, 13/400 episodios discordantes) |
| float en torch | 0,9600 | referencia |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, porque el modelo está especializado en control robótico y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM/tamaño en disco según precisión: fp32 12,51 GB, fp16 7,31 GB, int8 3,30 GB, int4 2,06 GB por carpeta completa (cuatro grafos).
- GPU recomendadas: NVIDIA L4 verificada con el acelerador GPU de LiteRT; Apple M5 Pro verificada con Metal GPU. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no verificada explícitamente; la versión int4 (2,06 GB) es la candidata más plausible para GPUs consumer, pero el autor no publica pruebas en tarjetas de consumo.
- Despliegue: `ai-edge-litert` 2.4.1 vía `Interpreter` o `CompiledModel`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son formatos y runtimes para modelos de lenguaje, no para esta política).
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a las páginas de mediciones de litetune.dev.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | LIBERO | Licencia | Formato |
|---|---|---|---|---|---|---|
| pi05-libero-litert (este) | VLA cuantizado LiteRT | ≈2,8 B (gemma_2b + gemma_300m) | Prompt de 200 tokens | 0,9725 éxito (int8) | gemma | TFLite (fp32/fp16/int8/int4) |
| lerobot/pi05_libero_finetuned_v044 | VLA float (modelo base) | ≈2,8 B | Prompt de 200 tokens | 0,9600 éxito (float torch) | no disponible en la información | safetensors / PyTorch |
| lerobot/pi05_libero_base | VLA base π0.5 para LIBERO | ≈2,8 B | no disponible | no disponible | no disponible | safetensors / PyTorch |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `gemma`: el uso comercial está sujeto a los términos de la licencia de Gemma, que deben revisarse antes de producir.
- Especialización estrecha: el modelo está ajustado para tareas LIBERO y control robótico; no debe esperarse rendimiento en lenguaje general, código o matemáticas.
- Ventana de contexto limitada: el prompt se rellena a 200 tokens, por lo que las instrucciones y el estado del robot deben caber en ese límite.
- Normalización obligatoria: las acciones de salida están normalizadas y requieren `policy_postprocessor.json` y su `.safetensors`; omitir el postprocesado produce acciones incorrectas.
- Cuantización int4 con mayor deriva: la diferencia máxima frente a la política float llega a 0,525 en NVIDIA L4, frente a 0,128 en int8; conviene validar la tarea concreta antes de elegir int4 en producción.
- Determinismo dependiente del ruido: la misma semilla produce las mismas acciones, pero distribuciones de ruido distintas pueden dar trayectorias distintas.
- Idiomas no declarados: la model card no especifica qué idiomas entiende el tokenizer de PaliGemma en el contexto de instrucciones LIBERO.
- Riesgo de alucinación en control: como política generativa, puede producir trayectorias no válidas ante instrucciones fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Los datos de benchmarks se limitan a LIBERO e inferencia de fidelidad; no hay evaluación en tareas robóticas fuera de ese benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/pi05-libero-litert
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Modelo base original: https://huggingface.co/lerobot/pi05_libero_base
- Dataset LIBERO: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Página del modelo en litetune: https://litetune.dev/models/robots/pi05
- Mediciones en LIBERO: https://litetune.dev/measurements#a-robot-policy-π05-in-libero
- Mediciones en Mac (CPU, Metal GPU, WebGPU): https://litetune.dev/measurements#π05-on-a-mac-cpu-metal-gpu-and-webgpu
- Mediciones en Linux (acelerador GPU de LiteRT): https://litetune.dev/measurements#π05-on-linux-literts-gpu-accelerator
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Sitio de litetune: https://litetune.dev
- Tokenizer: https://huggingface.co/google/paligemma-3b-pt-224
