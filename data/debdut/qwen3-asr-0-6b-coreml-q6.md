# debdut/qwen3-asr-0.6b-coreml-q6

## Resumen

`debdut/qwen3-asr-0.6b-coreml-q6` es una conversion a CoreML del modelo de reconocimiento automatico del habla `Qwen/Qwen3-ASR-0.6B` de Alibaba Qwen, publicada por el usuario debdut. El artefacto combina un pipeline hibrido para Apple Silicon: un pre-encoder y dos encoders ejecutados en la Neural Engine (ANE) en precision W8A16, y un decoder cuantizado en `q6` que se ejecuta sobre Metal. El modelo original tiene 0,6 mil millones de parametros y esta orientado a transcripcion de audio multilingue.

La relevancia de esta publicacion es de despliegue, no de investigacion: permite ejecutar un ASR de 0,6B en hardware Apple (Mac con chip M-series, iPhone/iPad) sin GPU dedicada, con una ventana de audio de 32 segundos y un rendimiento medido de 0,078 s por ventana de encoder, lo que equivale a 412x de tiempo real (RTFx). El repositorio ocupa 1,1 GB.

La informacion disponible es escasa: la model card solo documenta el empaquetado CoreML, los idiomas soportados y una metrica de rendimiento. No hay datos sobre licencia, pipeline, datos de entrenamiento ni benchmarks completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (Qwen3-ASR); empaquetado CoreML hibrido ANE (pre-encoder + 2x encoder) + Metal (decoder) |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 32,00 s documentada) |
| Tipos de cuantizacion | W8A16 en encoders (ANE); `q6` en decoder (Metal) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk) + 22 dialectos chinos |
| Licencia | no disponible |
| Formato de pesos | CoreML (`pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc`) + `decoder_metal.bin` |

## Arquitectura y entrenamiento

El modelo base `Qwen3-ASR-0.6B` es un sistema de reconocimiento automatico del habla de tipo encoder-decoder. Esta publicacion no redistribuye los pesos en formato original: los convierte a un bundle CoreML dividido en tres componentes. El `pre_encode.mlmodelc` y los dos `encoder_ane_*.mlmodelc` se ejecutan en la Neural Engine con cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits), mientras que el decoder se ejecuta sobre Metal con cuantizacion `q6`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original mas alla de lo implicito en su arquitectura encoder-decoder. La unica metrica de referencia proporcionada es la del modelo MLX `q6` usado como comparacion: WER 27,07 % y CER 10,22 %.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 30 idiomas y 22 dialectos chinos.
- Procesamiento de ventanas de audio de hasta 32,00 segundos por pasada de encoder.
- Ejecucion nativa en Apple Silicon aprovechando Neural Engine (encoders) y GPU Metal (decoder).
- Carga del bundle en 8,86 s segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- No se documenta capacidad de traduccion, diarizacion de hablantes ni puntuacion automatica.

## Casos de uso

- Transcripcion de reuniones en local en Mac: el modelo procesa ventanas de 32 s con 412x RTFx, lo que permite transcribir grabaciones largas en tiempo muy inferior al real sin enviar audio a la nube.
- Subtitulado de video en aplicaciones macOS: al ejecutarse sobre ANE y Metal, puede integrarse en apps nativas que generan subtitulos en 30 idiomas sin depender de servicios externos.
- Dictado por voz en apps de escritorio: la carga de 8,86 s y la inferencia rapida permiten un flujo de dictado con latencia baja en equipos Apple Silicon.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el soporte de 30 idiomas y 22 dialectos chinos lo hace adecuado para normalizar corpus de audio multilingues antes de entrenar otros modelos.
- Asistentes de voz embebidos en dispositivos Apple: el empaquetado CoreML permite desplegar el ASR en iPhone o iPad aprovechando la Neural Engine, sin GPU dedicada.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en aplicaciones nativas de Apple, con la ventaja de que el audio no sale del dispositivo.
- Analisis de llamadas o atencion al cliente en local: transcripcion de grabaciones en varios idiomas para extraer texto y alimentar pipelines de analisis, con la cautela de que la licencia no esta documentada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de carga | 8,86 s |
| Encoder (ventana de 32,00 s) | 0,078 s |
| Encoder RTFx | 412,0x |
| WER (referencia MLX `q6`) | 27,07 % |
| CER (referencia MLX `q6`) | 10,22 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de ASR y no de generacion de texto. Los unicos datos son los de rendimiento del empaquetado CoreML y las metricas WER/CER del modelo MLX `q6` de referencia.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 1,1 GB; en Apple Silicon la memoria unificada debe alojar el bundle completo, por lo que se recomienda al menos 4 GB de RAM disponible para el modelo.
- GPU recomendadas: chips Apple M-series (M1 o superior) con Neural Engine; no aplica a GPU NVIDIA o AMD porque el formato es CoreML.
- Cabe en hardware consumer Apple: si, en Mac con chip M-series y en dispositivos iPhone/iPad compatibles con CoreML y ANE.
- Opciones de despliegue: coremltools (Python), frameworks nativos de Apple (CoreML, Vision) y el endpoint LocalHub documentado en la model card. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no estar en formatos GGUF o safetensors.
- Latencia y throughput: encoder a 0,078 s por ventana de 32 s (412x RTFx); carga de 8,86 s. No se documenta latencia del decoder ni throughput end-to-end.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/qwen3-asr-0.6b-coreml-q6 | 0,6B | 32 s de audio | WER 27,07 % / CER 10,22 % (ref. MLX q6) | no disponible | Hugging Face (CoreML) |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio | no disponible en esta ficha | MIT (segun documentacion publica) | Hugging Face |
| Whisper small (OpenAI) | 244M | 30 s de audio | no disponible en esta ficha | MIT (segun documentacion publica) | Hugging Face |

La comparativa se limita a modelos de ASR de tamano similar o inferior. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no documentada: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base `Qwen/Qwen3-ASR-0.6B` antes de desplegar en produccion.
- Formato exclusivo CoreML: no es portable a GPU NVIDIA, AMD ni a entornos Linux sin Apple Silicon; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Ventana de audio limitada a 32,00 s por pasada de encoder: audios mas largos requieren segmentacion previa.
- WER del 27,07 % en la referencia MLX `q6`: es una tasa de error alta para muchos casos de uso en produccion, especialmente en idiomas distintos del chino e ingles; conviene validar por idioma.
- Riesgo de alucinacion en ASR: los modelos encoder-decoder pueden generar texto plausible en segmentos de silencio o ruido; se recomienda deteccion de voz (VAD) previa.
- Sesgos no documentados: no hay informacion sobre sesgos por idioma, acento, genero o dialecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La model card no documenta el pipeline de inferencia completo ni el formato de entrada exacto del decoder Metal.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/qwen3-asr-0.6b-coreml-q6
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- coremltools: https://github.com/apple/coremltools
