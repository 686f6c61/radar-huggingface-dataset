# BuilderHelm/nemotron-3-diarization-coreml

## Resumen

Nemotron 3 Diarization Core ML es una conversión a Core ML del modelo NVIDIA Nemotron 3 Diarization, un sistema de diarización de hablantes en streaming (Sortformer) de aproximadamente 100 millones de parámetros y arquitectura Transformer de 31 capas con RoPE. Lo publica BuilderHelm AI y está diseñado para ejecutarse en Apple Silicon (macOS 14+ e iOS 17+), tanto en Neural Engine como en GPU, con resolución de salida de 10 ms y capacidad de hasta 8 hablantes simultáneos.

El modelo resuelve la diarización de hablantes (identificar quién habla y cuándo) en tiempo real y en modo offline sobre dispositivos Apple, sin depender de servicios en la nube. Su relevancia radica en que la variante W8A8 split-graph ejecuta el 100 % del Transformer en Neural Engine con la mitad de tamaño (97,5 MB frente a 190 MB en FP16), alcanzando 506× tiempo real (2,07 s para 17,5 minutos de audio) con 43,8 MB de huella física máxima, mientras que la variante offline en GPU llega a 1.150× tiempo real (3,13 s por hora de audio).

Se distribuye como 7 presets compilados (5 monolíticos FP16 y 2 split-graph W8A8) que comparten los pesos originales de `nvidia/Nemotron-3-Diarization` y difieren únicamente en la geometría de chunk de streaming y el particionado del grafo. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con RoPE (streaming Sortformer) |
| Parametros totales | ~100 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de streaming por FIFO: 40 o 264 frames según preset) |
| Tipos de cuantizacion | W8A8 (split-graph, ANE) y FP16 (monolítico) |
| Idiomas soportados | No disponible (tarea independiente del idioma) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Core ML (`.mlmodelc`) más `pre_encode_proj_t.bin` y `learnable_sil_emb.bin` en builds split |

Detalles adicionales de los presets:

| Preset | Precision | Audio por llamada | Latencia | Compute | Tamano |
|---|---|---:|---:|---|---:|
| `c128-split-w8a8` | W8A8 (split) | 10,24 s | 10,56 s | ANE | 97,5 MB |
| `fast32-split-w8a8` | W8A8 (split) | 2,56 s | 2,88 s | ANE | 97,5 MB |
| `offline` | FP16 | 27,20 s | 30,40 s | GPU | 190 MB |
| `fast128` | FP16 | 10,24 s | 10,56 s | ANE | 190 MB |
| `fast32` | FP16 | 2,56 s | 2,88 s | ANE | 190 MB |
| `fast` | FP16 | 0,72 s | 1,04 s | ANE | 190 MB |
| `low` | FP16 | 0,72 s | 1,04 s | ANE | 190 MB |

La latencia se calcula como `(chunk + right_context) × 80 ms`. Los builds split incluyen `pre_encode_proj_t.bin` (2,00 MB) y `learnable_sil_emb.bin` (2 KB).

## Arquitectura y entrenamiento

El modelo subyacente es un Sortformer en streaming de NVIDIA: un Transformer de 31 capas con RoPE y ~100 M de parámetros que produce salidas de diarización a resolución de 10 ms, con soporte para hasta 8 hablantes. La conversión a Core ML mantiene los pesos originales (`nvidia/Nemotron-3-Diarization@52a43267`) y reorganiza el grafo en dos variantes: monolítica (FP16) y split-graph (W8A8), esta última particionada para ejecutar el 100 % del Transformer en el Apple Neural Engine.

No se dispone en la información proporcionada de datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO. La innovación técnica destacable de esta conversión es el particionado split-graph con cuantización W8A8 que reduce el payload a la mitad y mantiene precisión equivalente a FP16 en el benchmark AMI ES2004a (DER de 30,90 % / 30,74 %, 4/4 hablantes). El modelo incluye además detección de actividad de voz (voice-activity-detection) como pipeline asociado.

## Capacidades

- Diarización de hablantes en streaming y en modo offline, con hasta 8 hablantes simultáneos.
- Resolución temporal de 10 ms en las salidas de diarización.
- Detección de actividad de voz (VAD) como parte del pipeline.
- Ejecución en dispositivo (on-device) en Apple Silicon, con aceleración en Neural Engine y GPU.
- Dos modos de operación: diarización de ficheros en memoria acotada O(1) y sesiones de streaming aisladas por flujo.
- Múltiples presets con distintos compromisos de latencia (desde 1,04 s hasta 30,40 s) y throughput.
- No se mencionan capacidades de generación de texto, razonamiento, código, visión ni tool calling: es un modelo específico de audio.

## Casos de uso

- Transcripción de reuniones en macOS: el preset `c128-split-w8a8` permite diarizar ficheros de audio en memoria acotada O(1) y con 97,5 MB de descarga, integrándose en aplicaciones de notas de reunión que necesitan separar intervinientes sin enviar audio a la nube.
- Streaming en tiempo real en iOS: `fast32-split-w8a8` ofrece 2,88 s de latencia con ejecución 100 % en Neural Engine, adecuado para apps de grabación o asistencia en directo que etiquetan hablantes mientras se captura el audio.
- Procesamiento por lotes de grandes volúmenes en Mac: el preset `offline` en GPU alcanza 1.150× tiempo real (3,13 s por hora de audio), útil para diarizar archivos de entrevistas, podcasts o grabaciones de call center en pipelines batch.
- Atención al cliente y análisis de llamadas: la diarización con hasta 8 hablantes y VAD permite segmentar conversaciones telefónicas y medir tiempos de habla por agente antes de pasar el texto a un sistema de análisis.
- Subtitulado y edición de vídeo: la resolución de 10 ms y la salida por hablante facilitan la generación de pistas de subtítulos diferenciadas por interlocutor en editores de vídeo para macOS.
- Investigación en procesamiento de audio: los 7 presets permiten comparar configuraciones de latencia y precisión (FP16 frente a W8A8) sobre el mismo modelo base, útil para estudios de eficiencia en dispositivos.
- Aplicaciones de accesibilidad: la ejecución local en iOS 17+ permite etiquetar hablantes en tiempo real en apps de transcripción para personas con discapacidad auditiva sin coste de servidor.

## Benchmarks y rendimiento

Los únicos datos de precisión publicados en la información disponible son sobre AMI ES2004a:

| Metrica | Valor |
|---|---|
| DER en AMI ES2004a (W8A8 split) | 30,90 % / 30,74 % |
| Hablantes detectados | 4 / 4 |
| Throughput `c128-split-w8a8` | 506× tiempo real (2,07 s para 17,5 min de audio) |
| Huella fisica maxima `c128-split-w8a8` | 43,8 MB |
| Throughput `offline` (GPU) | 1.150× tiempo real (3,13 s por hora de audio) |
| Huella fisica maxima `offline` | 111,7 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de diarización) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 97,5 MB de descarga para los presets W8A8 split (más 2 MB de `pre_encode_proj_t.bin`); 190 MB para los presets FP16 monolíticos. Huella física máxima en ejecución de 43,8 MB (W8A8) y 111,7 MB (offline).
- GPU recomendadas: Apple Silicon con Neural Engine (validado en un Mac con M5 físico, modos `CPU_AND_NE` y `ALL`). Los presets `offline` requieren GPU.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon (macOS 14+) y en dispositivos iOS 17+.
- Opciones de despliegue: Core ML con la librería Swift BuilderHelmAudio (carga de presets, diarización de ficheros y sesiones de streaming). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: latencias por preset entre 1,04 s (`fast`, `low`), 2,88 s (`fast32`, `fast32-split-w8a8`), 10,56 s (`fast128`, `c128-split-w8a8`) y 30,40 s (`offline`); throughput de hasta 506× tiempo real en ANE y 1.150× en GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de diarización (parámetros, contexto, rendimiento, licencia) para establecer una comparativa fiable. La única referencia disponible es el modelo base `nvidia/Nemotron-3-Diarization`, del que esta conversión hereda los pesos y la arquitectura (~100 M parámetros, 31 capas, hasta 8 hablantes, 10 ms de resolución), diferenciándose en el formato Core ML, la cuantización W8A8 y la ejecución en Neural Engine.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la diarización puede producir asignaciones erróneas de hablante en audio con solapamiento o ruido; el único dato de precisión disponible es el DER de ~30,7-30,9 % en AMI ES2004a.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la ventana de streaming está acotada por la FIFO (40 o 264 frames según preset) y la latencia depende del preset elegido.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse los términos de esta licencia antes de uso comercial, así como las condiciones del modelo base de NVIDIA.
- Caveats para producción: los presets están compilados para macOS 14+ e iOS 17+; la validación se ha realizado únicamente en un Mac con M5 físico (`CPU_AND_NE` y `ALL`), por lo que el rendimiento en otros chips Apple Silicon no está verificado en la información disponible. El preset `offline` es solo para GPU. Los builds split requieren descargar también `pre_encode_proj_t.bin` y `learnable_sil_emb.bin`.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/nemotron-3-diarization-coreml
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio Swift: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- Paper de referencia: https://arxiv.org/abs/2507.18446
