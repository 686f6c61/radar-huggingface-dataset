# BuilderHelm/nemotron-3-diarization-coreml

## Resumen

Nemotron 3 Diarization Core ML es una conversión a Core ML del modelo `nvidia/Nemotron-3-Diarization` de NVIDIA, un sistema de diarización de hablantes en streaming con capacidad para hasta 8 interlocutores simultáneos. La conversión la firma BuilderHelm y está empaquetada para su uso con la librería BuilderHelmAudio en macOS 14+ e iOS 17+, ejecutándose íntegramente en dispositivo sobre Apple Neural Engine (ANE) o GPU. El modelo original es un transformer de 31 capas con RoPE de aproximadamente 100 millones de parámetros y una resolución de salida de 10 ms, basado en la arquitectura Sortformer.

El problema que resuelve es la diarización de hablantes (identificar quién habla y cuándo) en tiempo real y sin conexión, algo crítico para transcripción de reuniones, subtitulado y análisis de audio en dispositivos Apple. La conversión ofrece siete presets que cubren desde diarización offline de alta velocidad (1.142× tiempo real en M5) hasta streaming en vivo con latencia de 1,04 s, con opciones monoliticas en FP16 y versiones split-graph con cuantización W8A8 que ocupan la mitad de espacio (95 MB) y se ejecutan al 100 % en ANE.

Es relevante ahora porque demuestra que un modelo de diarización de NVIDIA puede desplegarse de forma eficiente en hardware de consumo Apple, con memoria acotada O(1) para reuniones largas (111,7 MB de huella física para una hora de audio) y sin depender de la nube, lo que facilita aplicaciones de privacidad y latencia reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con RoPE, basado en Sortformer (diarización en streaming) |
| Parametros totales | ~100 M (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (buffer de streaming configurable: FIFO de 40 o 264 frames; latencia según chunk + right context) |
| Tipos de cuantizacion | FP16 (presets monoliticos), W8A8 (presets split-graph con cuantización de activaciones y pesos) |
| Idiomas soportados | No disponible (la diarización es independiente del idioma, pero no se especifican idiomas) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Core ML `.mlmodelc` (compilado), con blobs binarios auxiliares (`learnable_sil_emb.bin`, `pre_encode_proj_t.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 31 capas con embeddings rotatorios (RoPE) diseñado para diarización de hablantes en streaming, con una resolución de salida de 10 ms y capacidad para hasta 8 hablantes. La arquitectura sigue el paradigma Sortformer, que procesa audio en chunks con un contexto derecho (right context) y mantiene un estado interno (FIFO y caché de hablantes) para la coherencia entre segmentos. El modelo original fue entrenado por NVIDIA; no se dispone de detalles sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

La conversión a Core ML introduce varias optimizaciones técnicas: los presets monoliticos usan FP16 con entrada/salida FP16 y empaquetado de estado sin gather (gather-free state packing), mientras que los presets split-graph dividen el grafo para ejecutar solo el transformer W8A8 en ANE, dejando el pre-encode, el apilado de features y las máscaras en CPU host vía Accelerate. La cuantización W8A8 se calibra sobre habla densa multihablante y se aplica a operaciones lineales y convolucionales. Los presets comparten el mismo checkpoint upstream (`nvidia/Nemotron-3-Diarization@52a43267`) y difieren únicamente en la forma del buffer de streaming y la partición del grafo.

## Capacidades

- Diarización de hablantes en streaming con hasta 8 interlocutores simultáneos.
- Detección de actividad de voz (VAD) integrada, con pipeline `voice-activity-detection`.
- Procesamiento por chunks con latencia configurable desde 1,04 s hasta 30,40 s según preset.
- Ejecución totalmente en dispositivo: ANE o GPU en Apple Silicon, sin conexión a red.
- Memoria acotada O(1) para audio largo: una hora de audio usa 111,7 MB de huella física en preset `offline`.
- Soporte de sesiones de streaming aisladas por flujo (`makeStreamingSession()`), adecuado para múltiples fuentes de audio concurrentes.
- Integración con la librería BuilderHelmAudio en Swift para macOS 14+ e iOS 17+.
- No se especifican capacidades de tool calling, agentes, multilingüismo explícito ni otras modalidades (visión, audio generativo).

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el preset `offline` procesa una hora de audio en 3,13 s en M5 con memoria acotada, ideal para post-procesar grabaciones y asignar turnos de palabra.
- Streaming en vivo para subtitulado: el preset `fast` ofrece latencia de 1,04 s con FIFO compacto de 40 frames, adecuado para mostrar quién habla en tiempo real durante videoconferencias.
- Aplicaciones móviles de notas de voz: el preset `c128-split-w8a8` (95 MB, 100 % ANE) cabe en iOS 17+ y permite diarizar entrevistas o reuniones en el propio dispositivo sin enviar audio a la nube.
- Análisis de llamadas de atención al cliente: con 8 hablantes soportados y resolución de 10 ms, se pueden separar agentes y clientes en grabaciones multicanal y calcular tiempos de habla por participante.
- Investigación en ciencias sociales: la diarización offline de alta velocidad (1.142× RT) permite procesar grandes corpus de audio en lotes con hardware Apple, facilitando estudios de interacción conversacional.
- Integración en pipelines de accesibilidad: el streaming de baja latencia (1,04 s) y la ejecución en ANE habilitan subtitulado en directo con identificación de hablante en dispositivos Apple sin conexión.
- Edición de pódcasts y vídeo: la diarización por turnos permite separar pistas de voz automáticamente y aplicar procesado por hablante (ecualización, compresión) en flujos de postproducción.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se evaluaron en AMI ES2004a (Mix-Headset, 17,5 minutos, 4 hablantes, referencias XML oficiales de AMI). La tabla siguiente resume los presets:

| Preset | Peso | Audio/llamada | Latencia | Cómputo | RTFx (M5) | DER AMI (0,25 s) | DER AMI (0 s) | Huella física |
|---|---|---|---|---|---|---|---|---|
| `offline` | 199 MB | 27,20 s | 30,40 s | GPU | 1.142× | 30,88 % | 34,53 % | 108 MB |
| `c128-split-w8a8` | 95 MB | 10,24 s | 10,56 s | ANE | 506× | 30,90 % | 34,49 % | 44 MB |
| `fast128` | 199 MB | 10,24 s | 10,56 s | ANE | 422× | 30,95 % | 34,56 % | 25 MB |
| `fast32-split-w8a8` | 95 MB | 2,56 s | 2,88 s | ANE | 235× | 30,74 % | 34,40 % | 21 MB |
| `fast32` | 199 MB | 2,56 s | 2,88 s | ANE | 198× | 30,74 % | 34,42 % | 45 MB |
| `fast` | 199 MB | 0,72 s | 1,04 s | ANE | 65× | 31,00 % | 34,74 % | 43 MB |
| `low` | 199 MB | 0,72 s | 1,04 s | ANE | 24× | 31,03 % | 34,70 % | 27 MB |

Nota: la model card indica que NVIDIA reporta ~9,25–9,75 % DER usando referencias de alineación forzada en las 16 reuniones de test de AMI; los valores de la tabla usan segmentos XML crudos de AMI y no son directamente comparables. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM/espacio: los presets monoliticos FP16 ocupan 199 MB de pesos; los split W8A8 ocupan 95 MB. La huella física en ejecución va de 21 MB a 108 MB según preset.
- GPU recomendadas: Apple Silicon M1–M5 (ANE o GPU). El preset `offline` requiere GPU porque excede el límite de secuencia de ANE; el resto puede ejecutarse en ANE.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon (M1 o superior) y en dispositivos iOS 17+ compatibles con ANE.
- Opciones de despliegue: Core ML nativo, librería BuilderHelmAudio (Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: desde 1,04 s de latencia en streaming (`fast`, `low`) hasta 30,40 s en `offline`; throughput de hasta 1.142× tiempo real en M5 con `offline`. El preset `c128-split-w8a8` alcanza 506× RT en ANE con 95 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/streaming | DER (AMI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization Core ML (este) | ~100 M | Streaming, chunks de 0,72–27,2 s; 8 hablantes | 30,74–31,03 % (XML crudo) | OpenMDW-1.1 | Hugging Face (Core ML) |
| nvidia/Nemotron-3-Diarization (original) | ~100 M | Streaming, 8 hablantes | ~9,25–9,75 % (alineación forzada) | No disponible en la información | Hugging Face (NVIDIA) |
| pyannote/speaker-diarization-3.1 | No disponible | Offline, pipeline por etapas | No disponible en la información | No disponible en la información | Hugging Face |
| NeMo Sortformer (NVIDIA) | No disponible | Streaming, hasta 4 hablantes | No disponible en la información | No disponible en la información | NVIDIA NeMo |

La comparativa con alternativas es limitada porque no se dispone de datos de rendimiento de otros modelos en la información proporcionada. El modelo original de NVIDIA reporta un DER mucho menor con referencias de alineación forzada, pero la metodología difiere de la usada en esta conversión.

## Limitaciones y advertencias

- El DER reportado en AMI ES2004a (30,74–31,03 %) usa segmentos XML crudos y no es directamente comparable con el ~9,25–9,75 % de NVIDIA con alineación forzada; el rendimiento real puede variar según la calidad de las referencias.
- La diarización está limitada a 8 hablantes simultáneos; escenarios con más interlocutores pueden degradar la precisión.
- El preset `offline` solo funciona en GPU (no en ANE) por exceder el límite de secuencia; en dispositivos iOS puede no estar disponible.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; no se detallan restricciones específicas en la información disponible.
- Riesgo de confusión entre hablantes con voces similares o solapamientos frecuentes, inherente a los sistemas de diarización.
- No se especifican sesgos conocidos ni limitaciones de idioma; la diarización es en principio independiente del idioma, pero no hay validación multilingüe en la información.
- La conversión depende de la librería BuilderHelmAudio y de Core ML; no es portable a otros runtimes sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/nemotron-3-diarization-coreml
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Paper referenciado (arXiv:2507.18446): https://arxiv.org/abs/2507.18446
- Perfil del autor: https://huggingface.co/BuilderHelm
