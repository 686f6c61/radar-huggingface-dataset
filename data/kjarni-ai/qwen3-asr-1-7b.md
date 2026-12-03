# kjarni-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio concreto, publicado por kjarni-ai, es un espejo byte a byte del modelo original en formato transformers, reempaquetado para ejecutarse con la libreria nativa Kjarni sin necesidad de Python, PyTorch, vLLM ni CUDA. El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripcion, sumando aproximadamente 2.038 millones de parametros.

El modelo resuelve transcripcion multilingue en 30 idiomas (entre ellos espanol, ingles, chino, arabe, hindi, japones y coreano), ademas de 22 dialectos chinos, y es capaz de identificar automaticamente el idioma que escucha. Su relevancia actual radica en que permite desplegar ASR de alta calidad en entornos offline y en hardware muy variado, incluidas GPU de AMD, Intel y Apple mediante Vulkan, Metal o DirectX 12, sin depender del ecosistema CUDA.

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors lo hacen apto para uso comercial e integracion en productos. Este repositorio no introduce cambios en los pesos: solo sustituye la model card original por una guia de uso con Kjarni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transformer) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 1 minuto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes: un codificador de audio que convierte la senal de voz en representaciones, y un modelo de lenguaje Qwen3 que genera el texto de la transcripcion a partir de esas representaciones. Con unos 2.000 millones de parametros, es la variante grande de la familia Qwen3-ASR (la otra es de menor tamano y menor precision segun la model card). El modelo transcribe pero no traduce.

Los detalles de entrenamiento (numero de tokens de audio, composicion del dataset, uso de RLHF o DPO) no se recogen en la informacion disponible de este repositorio; la model card remite a la documentacion oficial de Qwen para esos datos. La innovacion practica destacable en este empaquetado es la integracion con Kjarni: inferencia nativa sin runtime de Python, soporte de aceleracion por GPU mediante Vulkan, Metal y DirectX 12, y lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg. El procesamiento de audio largo se realiza en fragmentos de hasta un minuto, cortados en los puntos de menor energia sonora.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas y 22 dialectos chinos.
- Deteccion automatica del idioma de entrada, con opcion de fijarlo manualmente (por ejemplo, `language="zh"`).
- Generacion de subtitulos en formato SRT desde la linea de comandos.
- Procesamiento de audios largos mediante segmentacion en fragmentos de hasta un minuto.
- Soporte de marcas de tiempo opcional (fragmentos de maximo 15 segundos, cada uno un segmento).
- Lectura de multiples formatos de audio sin dependencias externas (WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4, AAC).
- API disponible en varios lenguajes: linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Ejecucion en CPU o GPU (Vulkan, Metal, DirectX 12) sin CUDA.
- No realiza traduccion: solo transcribe en el idioma original.

## Casos de uso

- Subtitulado automatico de video: el modelo puede generar archivos SRT directamente con `--format srt`, lo que lo hace adecuado para pipelines de publicacion de contenido en multiples idiomas sin intervencion manual.
- Transcripcion de reuniones y actas: con deteccion automatica de idioma y soporte de audio largo por fragmentos, permite procesar grabaciones de varias horas y producir texto estructurado por segmentos.
- Atencion al cliente por voz: integrado mediante la API de Python o Rust, puede convertir llamadas o mensajes de voz en texto para su analisis posterior, funcionando en servidores sin GPU NVIDIA.
- Archivado y busqueda de contenido audiovisual: la transcripcion offline permite indexar bibliotecas de audio y video sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.
- Despliegue en hardware heterogeneo: gracias al soporte de Vulkan, Metal y DirectX 12, puede ejecutarse en equipos con GPU AMD, Intel o Apple, lo que facilita su adopcion en flotas de portatiles y estaciones de trabajo no NVIDIA.
- Aplicaciones de accesibilidad: transcripcion en tiempo real o por lotes de audio para personas con discapacidad auditiva, con la ventaja de funcionar completamente offline y sin coste por llamada a API.
- Investigacion linguistica multilingue: la cobertura de 30 idiomas y 22 dialectos chinos permite recopilar y analizar corpus de habla en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion oficial de Qwen para datos de evaluacion. El unico dato de rendimiento concreto aportado es que, en una NVIDIA RTX A2000, un clip de 15 segundos tarda aproximadamente dos segundos en transcribirse.

## Requisitos de hardware

- El repositorio ocupa 4,1 GB, lo que corresponde aproximadamente al tamano de los pesos en safetensors (unos 2.000 millones de parametros).
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo, se situa en el orden de varios GB, aunque la model card no detalla cifras por cuantizacion.
- GPU recomendadas: cualquier GPU compatible con Vulkan, Metal o DirectX 12 (NVIDIA, AMD, Intel, Apple). El dato de latencia aportado corresponde a una NVIDIA RTX A2000.
- Cabe en GPU de consumo: si, segun el soporte declarado de Vulkan/Metal/DirectX 12, aunque no se especifican modelos concretos ni VRAM minima.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No requiere PyTorch, vLLM ni CUDA.
- Latencia y throughput: aproximadamente 2 segundos para un clip de 15 segundos en una RTX A2000; el resto de cifras no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (este repo) | ~2.038 M | no disponible (fragmentos de 1 min) | 30 + 22 dialectos | Apache 2.0 | safetensors |
| Qwen3-ASR (variante menor) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas ASR open source (Whisper, etc.) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo transcribe pero no traduce: no genera traducciones a otro idioma.
- El procesamiento de audio largo se realiza por fragmentos de hasta un minuto, lo que puede introducir cortes en la continuidad de la transcripcion.
- Las marcas de tiempo son aproximadas: el modelo no cronometra sus palabras y, con timestamps activados, cada segmento abarca como maximo 15 segundos.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como todo modelo de lenguaje, puede generar texto plausible pero incorrecto en audio con ruido o acentos no representados.
- La cobertura linguistica es amplia pero finita: 30 idiomas y 22 dialectos chinos; idiomas fuera de esa lista no estan soportados.
- Este repositorio es un espejo no oficial: Kjarni y este hosting no estan afiliados ni respaldados por Alibaba ni por el equipo Qwen. Para produccion, conviene contrastar con el repositorio oficial.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de Qwen para condiciones adicionales de uso responsable.
- No se especifican requisitos minimos de VRAM ni cuantizaciones soportadas, lo que dificulta planificar despliegues con restricciones de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-1.7B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Version transformers del original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Repositorio GitHub de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Documentacion de Kjarni: https://kjarni.ai
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
