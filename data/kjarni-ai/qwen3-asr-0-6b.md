# kjarni-ai/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripcion, lo que le permite transcribir audio en 30 idiomas (entre ellos el espanol) y 22 dialectos del chino, ademas de identificar automaticamente el idioma detectado en la grabacion.

La ficha corresponde a la publicacion `kjarni-ai/Qwen3-ASR-0.6B`, un rehosting sin modificaciones del modelo original de Qwen (revision `7f1569a48a89f3e3f4dc3a5c9d28bddd903bc76c` de `Qwen/Qwen3-ASR-0.6B-hf`), pensado para ejecutarse localmente mediante la libreria nativa Kjarni sin Python, PyTorch, vLLM ni CUDA. El modelo ocupa aproximadamente 1,6 GB y se descarga en el primer uso.

Su relevancia radica en que ofrece transcripcion multilingue offline con un modelo de menos de 0,8 mil millones de parametros, ejecutable en CPU y en GPU de AMD, Intel, Apple y NVIDIA a traves de Vulkan, Metal o DirectX 12, lo que reduce las barreras de despliegue en entornos sin stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (según model card) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 1 minuto; con timestamps, de hasta 15 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; ademas 22 dialectos del chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes: un codificador de audio que procesa la senal de entrada y un modelo de lenguaje Qwen3 que genera el texto de la transcripcion. La model card indica que el modelo es capaz de nombrar el idioma que escucha, lo que sugiere una tarea de deteccion de idioma integrada en el pipeline de transcripcion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este rehosting remite a la documentacion original de Qwen para esos detalles. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo transcribe pero no traduce.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas y 22 dialectos del chino.
- Deteccion automatica del idioma hablado, con opcion de fijar el idioma manualmente (por ejemplo, `language="zh"`).
- Procesamiento de audio en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio.
- Generacion de subtitulos en formato SRT mediante la interfaz de linea de comandos de Kjarni.
- Soporte de marcas de tiempo (timestamps) con segmentos de hasta 15 segundos.
- Lectura de formatos WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Ejecucion en CPU y en GPU mediante Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA).
- Integracion en Python, Rust, C#, C++23 y Go a traves de la libreria Kjarni.
- No soporta traduccion de audio a otro idioma distinto del original.

## Casos de uso

- Subtitulado automatico de video: el modelo puede generar archivos SRT a partir de grabaciones en cualquiera de los 30 idiomas soportados mediante `kjarni transcribe --format srt`, lo que resulta adecuado para pipelines de postproduccion que necesitan subtitulos sin depender de servicios en la nube.
- Transcripcion de reuniones y llamadas: con fragmentos de hasta un minuto y deteccion automatica de idioma, es util para actas de reuniones multilingues en entornos corporativos con requisitos de privacidad, ya que la ejecucion es completamente offline.
- Atencion al cliente con voz: puede integrarse en sistemas de telefonia o VoIP para convertir grabaciones de llamadas en texto estructurado antes de pasarlo a un sistema de analisis o a un LLM.
- Accesibilidad y documentacion clinica: transcripcion de notas de voz de profesionales sanitarios o de contenido para personas con discapacidad auditiva, aprovechando que el modelo no requiere CUDA ni Python y puede desplegarse en equipos modestos.
- Investigacion linguistica y corpus: generacion de transcripciones en 30 idiomas y 22 dialectos del chino para construir corpus etiquetados, con la ventaja de que el modelo identifica el idioma de cada grabacion.
- Integracion en aplicaciones de escritorio o moviles: al existir bindings en Rust, C#, C++23 y Go, el modelo puede embeberse en aplicaciones nativas que necesiten transcripcion local sin runtime de Python.
- Procesamiento por lotes de archivos de audio: la lectura nativa de multiples formatos sin ffmpeg simplifica pipelines de conversion masiva de archivos de audio a texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este rehosting remite a la documentacion original de Qwen para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo pesa aproximadamente 1,6 GB en disco, por lo que la huella en memoria es del orden de esa cifra mas el overhead de inferencia.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona que funciona en GPU de AMD, Intel, Apple y NVIDIA mediante Vulkan, Metal o DirectX 12, sin CUDA.
- Cabe en GPU de consumo: si, al tratarse de un modelo de menos de 0,8 mil millones de parametros y 1,6 GB; la model card cita como referencia una NVIDIA RTX A2000 (GPU profesional de gama de entrada), donde un clip de 15 segundos tarda aproximadamente un segundo.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++23, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: en CPU Intel Core i7-13700, un clip de 15 segundos tarda aproximadamente cuatro segundos; en GPU NVIDIA RTX A2000, aproximadamente un segundo. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. La model card no incluye tablas de comparacion con otros modelos ASR, y no se han encontrado benchmarks publicados en el material disponible.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce; no debe usarse para traduccion automatica de audio.
- No genera marcas de tiempo por palabra; con timestamps activados, los segmentos son de hasta 15 segundos.
- El procesamiento de audio largo se realiza en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio, lo que puede introducir imprecisiones en los limites de segmento.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de Qwen para condiciones adicionales.
- Este repositorio es un rehosting sin modificaciones del modelo original; para detalles de entrenamiento, benchmarks y uso previsto, la model card remite a la documentacion de Qwen.
- La libreria Kjarni es el unico runtime documentado en esta ficha; no se confirma compatibilidad con otros frameworks de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Version transformers-format del original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio Qwen3-ASR en GitHub: https://github.com/QwenLM/Qwen3-ASR
- Guia de Kjarni sobre Qwen3-ASR: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de speech-to-text en Python: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
