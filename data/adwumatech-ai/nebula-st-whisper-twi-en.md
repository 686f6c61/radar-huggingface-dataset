# adwumatech-ai/nebula-st-whisper-twi-en

## Resumen

`nebula-st-whisper-twi-en` es un modelo de traduccion de voz (speech translation) desarrollado por `adwumatech-ai` que convierte audio en twi (akan) en texto en ingles. Se construye como un fine-tuning de `openai/whisper-small` (242 millones de parametros) y se distribuye bajo licencia CC BY 4.0 con el pipeline `automatic-speech-recognition`. La version actual es la 0.3.0 (tag `v0.3.0`).

El modelo resuelve un hueco concreto: la escasez de sistemas de traduccion automatica de voz para idiomas de Ghana con recursos limitados. Frente a un Whisper generico, que no cubre twi de forma fiable, este checkpoint ha sido entrenado de extremo a extremo sobre el corpus MGhana-ST (shards de twi akuapim y asante) mas grabaciones de radio y YouTube con traducciones verificadas por humanos.

Es relevante ahora porque demuestra que un modelo de 242M parametros, desplegable en movil con cuantizacion int8 (aproximadamente 290 MB), puede ofrecer traduccion twi-ingles en entornos con hardware modesto. Sus metricas son honestas y modestas (BLEU 7,98 en test, chrF 19,70), lo que lo situa como una base experimental mas que como un sistema listo para produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con front end convolucional), fine-tuning parcial de `openai/whisper-small` |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; audio largo se divide en ventanas de 30 s |
| Tipos de cuantizacion | int8 (mencionado en la model card: descarga movil de aproximadamente 290 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | tw (twi/akan: akuapim y asante) como entrada; en (ingles) como salida |
| Licencia | CC BY 4.0 (con restricciones adicionales por datos de entrenamiento sin licencia declarada) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 6,1 GB, 229 descargas, 1 like, creado el 2026-11-22 y actualizado el 2026-12-22. El repo incluye el script `whisper_st.py` y un `manifest.json` con comprobaciones SHA-256.

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small` y aplica un fine-tuning parcial: se congelan las 8 capas inferiores del encoder, el front end convolucional y los embeddings; se entrenan las 4 capas superiores del encoder y el decoder preentrenado completo. La decodificacion arranca con el prefijo fijo `<|startoftranscript|><|translate|><|notimestamps|>`, sin token de idioma, lo que fuerza la tarea de traduccion a ingles.

Los datos de entrenamiento provienen de los shards de twi de MGhana-ST (seis shards `akuapim-twi` y seis `asanti-twi`, todos CC BY 4.0), mas grabaciones de la emisora Peace FM filtradas para voz limpia (`peace_fm` y `peace_fm_r1`, con traducciones verificadas por humanos) y grabaciones de YouTube con traducciones humanas no publicadas. Los splits de MGhana-ST se hacen por plantilla de prompt, de modo que ninguna plantilla de validacion o test aparece en entrenamiento; tres grabaciones quedan totalmente fuera del entrenamiento. No se documenta el numero total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de voz twi (akuapim y asante) a texto en ingles, de extremo a extremo.
- Reconocimiento de voz sobre audio en twi con salida traducida al ingles.
- Procesamiento de audio largo mediante segmentacion en ventanas de 30 segundos.
- Decodificacion con beam search (tamano 4) y evaluacion multi-referencia con `sacrebleu` (BLEU y chrF).
- Carga con verificacion de integridad (SHA-256 del `manifest.json`).
- Interfaz de linea de comandos (`python whisper_st.py translate --model <model_dir> clip.wav`) y API Python (`whisper_st.load_model`, `whisper_st.translate_waveform`).
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento.

## Casos de uso

- Traduccion de locuciones radiofonicas: el modelo se entreno con grabaciones de Peace FM filtradas para voz limpia, por lo que es adecuado para transcribir y traducir boletines o entrevistas en twi a ingles para archivo o subtitulado.
- Subtitulado de contenido en twi para audiencias internacionales: integrado en un pipeline que segmenta el audio en ventanas de 30 s y aplica `translate_waveform` con beam search, genera subtitulos en ingles para videos de YouTube.
- Atencion al ciudadano en servicios publicos de Ghana: despliegue en movil (aproximadamente 290 MB en int8) para traducir consultas habladas en twi a ingles en mostradores o call centers con conectividad limitada.
- Investigacion linguistica y creacion de corpus: uso como generador de pseudo-etiquetas para ampliar datasets twi-ingles, con revision humana posterior, dado que el propio proyecto ya emplea este flujo.
- Prototipado de asistentes de voz bilingues: base para sistemas de dictado o busqueda por voz en twi donde la salida se procesa en ingles (por ejemplo, motores de busqueda o bases de datos en ingles).
- Evaluacion comparativa de speech translation de bajos recursos: referencia reproducible con splits por plantilla de prompt y scripts de evaluacion (`scripts/eval.py`) para comparar tecnicas de fine-tuning en idiomas africanos.
- Filtrado y clasificacion de archivo audiovisual: transcripcion traducida para indexar contenido en twi en sistemas de gestion documental que operan en ingles.

## Benchmarks y rendimiento

Evaluacion con `scripts/eval.py`, beam search de tamano 4, BLEU y chrF multi-referencia con `sacrebleu`:

| Split | BLEU | chrF | Segmentos | Que mide |
|---|---|---|---|---|
| test | 7,98 | 19,70 | 1058 | Split de test de MGhana-ST: plantillas de prompt nunca vistas en entrenamiento |
| val | 15,29 | 23,55 | 591 | Split de validacion de MGhana-ST: plantillas de prompt nunca vistas en entrenamiento |

El autor advierte que son puntuaciones honestas sobre frases no vistas y que cabe esperar traducciones parcialmente correctas de frases cotidianas cortas. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241,7M de parametros, en fp32 serian aproximadamente 1 GB de pesos, y en int8 aproximadamente 290 MB (dato de la model card para la descarga movil).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, aunque el autor no lo especifica.
- Cabe en GPU consumer: si, dado el tamano del modelo; no se detallan modelos concretos.
- Opciones de despliegue: el repo incluye `whisper_st.py` (API Python y CLI) y carga via `huggingface_hub.snapshot_download`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nebula-st-whisper-twi-en` | 241,7M | Ventanas de 30 s | BLEU 7,98 / chrF 19,70 (test MGhana-ST) | CC BY 4.0 (con caveats) | Hugging Face |
| `openai/whisper-small` | 244M | Ventanas de 30 s | No disponible en la informacion; no cubre twi de forma fiable | Apache 2.0 | Hugging Face |
| Otros modelos de speech translation twi-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la informacion proporcionada alternativas publicas equivalentes para traduccion de voz twi-ingles.

## Limitaciones y advertencias

- Solo cubre twi (akuapim y asante); no soporta otras variantes del akan ni otros idiomas de Ghana.
- Debil en discurso de formato largo (long-form speech); el audio se trocea en ventanas de 30 s, lo que puede degradar la coherencia entre segmentos.
- Riesgo de alucinacion y de traducciones parcialmente incorrectas: BLEU 7,98 en test indica calidad limitada; el autor recomienda esperar aciertos parciales en frases cortas.
- Licencia: los pesos son CC BY 4.0, pero el entrenamiento incluye grabaciones de YouTube y de Peace FM sin licencia declarada; el autor pide consultar antes de uso comercial o redistribucion.
- Los datos de Peace FM no tienen licencia especificada; el propietario aprobo su uso para entrenamiento y publicacion el 2026-12-11 y 2026-12-22 respectivamente, pero la situacion legal de esos datos sigue siendo incierta.
- No se documentan sesgos especificos, aunque el dominio de entrenamiento (radio y YouTube) puede sesgar el rendimiento hacia ese tipo de audio.
- No apto para produccion critica sin evaluacion adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adwumatech-ai/nebula-st-whisper-twi-en
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset MGhana-ST: https://huggingface.co/datasets/adwumatech-ai/mghana-st
- Fuente de datos Peace FM: https://huggingface.co/datasets/adwumatech-ai/mghana-st (referenciada en la model card; no se proporciona enlace directo adicional)
