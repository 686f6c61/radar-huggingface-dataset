# milk-labs/skim-0.5_cohere-transcribe-2.0-nano

## Resumen

Skim 0.5.3 es una versión cuantizada a 4 bits de Cohere Transcribe 2.0 Nano, publicada por milk-labs. El modelo realiza reconocimiento automático de voz (ASR) en inglés y devuelve transcripciones con marcas de tiempo a nivel de palabra, pensado para ejecutarse en CPU o CUDA sin necesidad de GPU dedicada ni servicios de inferencia alojados.

El modelo parte de Cohere Transcribe 2.0 Nano (456 millones de parámetros) y aplica cuantización int4 con capas empaquetadas, reduciendo el peso a 289 MB en SafeTensors o 220 MB en formato compacto. Esta reducción lo hace viable para transcripción offline en portátiles, navegadores (vía WebGPU/ZeroGPU) y entornos con memoria limitada, manteniendo la salida de timestamps por palabra.

La relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y soporte de marcas temporales por palabra, lo que facilita casos de uso como subtitulado, búsqueda por palabra en audio y pipelines de transcripción local sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Cohere Transcribe 2.0 Nano, con capas empaquetadas para cuantización int4) |
| Parámetros totales | 456 M (según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 (4-bit), con pesos empaquetados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (289,19 MB) y formato compacto `.r2z` (219,94 MB) |

## Arquitectura y entrenamiento

Skim 0.5.3 es una cuantización int4 de Cohere Transcribe 2.0 Nano, un modelo de reconocimiento automático de voz basado en transformer. La cuantización empaqueta las capas lineales en 4 bits y requiere código personalizado (`modeling_skim.py`) para cargar los pesos empaquetados en el pipeline de Transformers. El modelo conserva la arquitectura del original, pero no se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

La versión 0.5.3 introduce una protección contra repetición descontrolada (runaway repetition) durante la decodificación, sin modificar los formatos de pesos. El proceso de decodificación produce texto y timestamps por palabra, con tiempos en segundos desde el inicio de cada grabación. El modelo base Cohere Transcribe 2.0 Nano no expone en la información proporcionada detalles sobre innovaciones técnicas adicionales como decodificación especulativa o attention lineal.

## Capacidades

- Reconocimiento automático de voz en inglés con transcripción de audio a texto.
- Generación de marcas de tiempo a nivel de palabra (word timestamps), útiles para subtitulado y localización de palabras en audio.
- Ejecución en CPU o CUDA sin requerir GPU dedicada.
- Procesamiento offline: el CLI procesa grabaciones localmente y el reproductor web puede mantener el audio en el navegador.
- Soporte de audio en varios formatos de entrada: rutas locales, bytes WAV/FLAC codificados, arrays NumPy mono a 16 kHz o diccionarios con `array` y `sampling_rate`.
- Integración con el pipeline `automatic-speech-recognition` de Transformers (requiere `trust_remote_code=True`).
- Protección contra repetición descontrolada en la decodificación (versión 0.5.3).
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Subtitulado y generación de borradores de caption: el modelo devuelve timestamps por palabra, lo que permite construir archivos SRT/VTT directamente a partir de la salida JSON del CLI o del pipeline.
- Búsqueda por palabra en archivos de audio: al disponer de intervalos por palabra, se puede localizar en qué segundo aparece un término concreto en una grabación larga.
- Transcripción offline en portátil: con 289 MB en SafeTensors y ejecución en CPU, es adecuado para procesar grabaciones en entornos sin conexión o con requisitos de privacidad.
- Procesamiento por lotes en servidores sin GPU: el pipeline acepta listas de grabaciones y las transcribe secuencialmente, útil para pipelines de ingesta de audio en CPU.
- Integración en aplicaciones web: el reproductor de Skim procesa grabaciones de hasta 30 minutos en ventanas cortas, con opción "On device" para mantener el audio en el navegador.
- Prototipado rápido de ASR en Python: el paquete `milk_asr` incluye loader, verificación de hashes SHA-256 y una demo sin necesidad de cuenta de Hugging Face ni GPU.
- Extracción de transcripciones para análisis de reuniones o notas de voz en inglés, con la ventaja de que los tiempos por palabra facilitan la alineación con otros metadatos.

## Benchmarks y rendimiento

La model card menciona una evaluación emparejada sobre siete datasets (`REGRESSION.md`) y un benchmark original, pero no se incluyen en la información proporcionada los valores numéricos de WER ni comparativas con otros modelos. La métrica declarada en los tags es `wer`.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 289 MB en SafeTensors (4-bit) y puede ejecutarse en CPU, por lo que el requisito de memoria es bajo (del orden de cientos de MB a ~1 GB incluyendo overhead, estimación no confirmada en la información).
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de CPU y CUDA.
- Cabe en GPU consumer: sí, por el tamaño reducido (289 MB de pesos), aunque no se detallan GPUs concretas compatibles.
- Opciones de despliegue: paquete `milk_asr` (CLI y API Python), pipeline de Transformers con `trust_remote_code=True`, reproductor web en Hugging Face Spaces (ZeroGPU u on-device), notebook de Jupyter.
- Latencia y throughput: no disponibles en la información proporcionada. Se menciona que la demo en CPU produce 14 intervalos de palabra para un ejemplo sintético, sin cifras de latencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables. La comparativa se limita a lo declarado:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Skim 0.5.3 (este modelo) | 456 M (base) | No disponible | Inglés | Apache 2.0 | SafeTensors int4 / compacto `.r2z` |
| Cohere Transcribe 2.0 Nano (base) | 456 M | No disponible | Inglés | No disponible en la información | No disponible en la información |
| Alternativas ASR de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cuantización int4 puede degradar la precisión respecto al modelo base; no se aportan cifras de WER comparativas en la información disponible.
- Requiere código personalizado (`modeling_skim.py`) para usar el pipeline de Transformers, lo que implica ejecutar código remoto con `trust_remote_code=True`; se recomienda revisar el código o usar el paquete `milk_asr`.
- La longitud de contexto no está documentada; el reproductor web procesa grabaciones de hasta 30 minutos en ventanas cortas, pero no se especifica el límite por ventana.
- Riesgo de repetición descontrolada mitigado en la versión 0.5.3, pero no eliminado necesariamente en todos los casos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Cohere Transcribe 2.0 Nano.
- No se documentan sesgos conocidos ni comportamiento en dominios específicos (audio con ruido, acentos, etc.).
- El modelo está orientado a transcripción, no a tareas generativas ni de razonamiento; no debe usarse fuera de su ámbito ASR.

## Enlaces

- Hugging Face: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo en navegador: https://huggingface.co/spaces/milk-labs/skim
- Notebook: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/Try-Skim.ipynb
- Evaluación de regresión: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/REGRESSION.md
- Código de modelado: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/modeling_skim.py
- Requisitos: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/requirements.txt
- Script de exportación: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/export_pipeline.py
- Pesos SafeTensors: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/model.safetensors
- Pesos compactos: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/weights/model.r2z
- Ejemplo de audio: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/milk_asr/example.flac
