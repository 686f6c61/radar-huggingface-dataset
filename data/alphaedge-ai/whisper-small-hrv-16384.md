# alphaedge-ai/whisper-small-hrv-16384

## Resumen

`alphaedge-ai/whisper-small-hrv-16384` es una version recortada (trimmed) de `openai/whisper-small`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI publicado en 2022. El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario para especializar el modelo en croata (codigo de idioma `hr`), reduciendo el vocabulario de 51.865 a 16.384 tokens y el numero de parametros de 241.734.912 a 214.485.504 (un 11,27% menos).

El objetivo es obtener un modelo de transcripcion de voz mas ligero en memoria y almacenamiento, manteniendo un rendimiento similar al original para el idioma croata. El recorte se realizo minando los tokens mas frecuentes en 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante para desarrolladores que necesitan desplegar ASR en croata en entornos con recursos limitados (edge, movil, contenedores pequenos) y que no requieren soporte multilingue amplio. El modelo se distribuye con licencia Apache 2.0 y en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 214.485.504 (original: 241.734.912) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos, propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | croata (`hr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,4 GB, pipeline `automatic-speech-recognition`, libreria `transformers`, 26 descargas, 0 likes, region `eu`, endpoints compatibles.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder transformer de Whisper, disenada para transcripcion de audio con ventanas de 30 segundos y muestreo a 16 kHz. No se ha reentrenado el modelo desde cero: la modificacion consiste en reducir el vocabulario del tokenizer y ajustar las matrices de embedding y de proyeccion de salida para eliminar los tokens poco relevantes para el croata.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los 16.384 tokens mas frecuentes para el idioma objetivo. Segun la model card, el modelo recortado deberia comportarse de forma similar al original en croata, pero puede degradarse en otros idiomas porque se han eliminado tokens que no son frecuentes en el idioma seleccionado. No se indica en la informacion disponible si hubo ajuste fino adicional tras el recorte, ni datos sobre RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en croata (`hr`) a partir de audio muestreado a 16 kHz.
- Generacion de transcripciones con la API de pipeline de `transformers` (`automatic-speech-recognition`).
- Soporte de la tarea de transcripcion (`task: transcribe`) y, por herencia de Whisper, la posibilidad de traduccion, aunque no se documenta en la model card.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidad multilingue muy limitada: el vocabulario recortado esta optimizado para croata y puede degradarse en otros idiomas.

## Casos de uso

- Transcripcion de reuniones y llamadas en croata: el modelo puede procesar audio de 16 kHz y generar transcripciones con una huella de memoria reducida, adecuado para servicios internos de actas automaticas en empresas croatas.
- Subtitulado de contenido audiovisual en croata: integrable en pipelines de postproduccion para generar subtitulos automaticos con un modelo de 214 millones de parametros que cabe en GPU de gama media.
- Atencion al cliente por voz: transcripcion de llamadas entrantes en croata para alimentar sistemas de analitica o enrutamiento, aprovechando el menor consumo de memoria frente a Whisper small original.
- Despliegue en edge o contenedores ligeros: al reducir el tamano del repositorio a 0,4 GB y el numero de parametros un 11,27%, es viable en entornos con almacenamiento y RAM limitados.
- Investigacion en ASR de bajos recursos: util como punto de partida para experimentos de trimming o cuantizacion en croata, con una base Apache 2.0 permisiva.
- Prototipado rapido con `transformers`: la API de pipeline permite integrar el modelo en pocas lineas de codigo para demos o pruebas de concepto de transcripcion en croata.
- Procesamiento por lotes de archivos de audio: al ser un modelo pequeno, permite procesar grandes volumenes de audio en CPU o GPU modestas sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,86 GB, y en fp16 alrededor de 0,43 GB, sin contar activaciones ni cache.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, es compatible con GPU consumer como RTX 3060, RTX 4070 o superiores, y con GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por su tamano reducido (0,4 GB de repositorio) es apto para GPU de gama media y baja.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-hrv-16384 | 214.485.504 | 16.384 | croata | Apache 2.0 | 30 s (Whisper) |
| openai/whisper-small | 241.734.912 | 51.865 | multilingue | Apache 2.0 | 30 s (Whisper) |
| whisper-small (otras variantes trimmed) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base `openai/whisper-small`: el recortado reduce un 11,27% los parametros y un 68,41% el vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en croata; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en el idioma objetivo.
- No se han publicado benchmarks que confirmen que el rendimiento en croata sea equivalente al del modelo original.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido, acentos marcados o segmentos largos.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion previa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion.
- El modelo tiene muy pocas descargas (26) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan procesos de cuantizacion ni formatos alternativos (GGUF, ONNX) en la informacion disponible.
- La fecha de creacion (2026-05-29) y actualizacion (2026-12-14) indican un modelo reciente con poca trayectoria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hrv-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
