# kjarni-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba, con aproximadamente 2.000 millones de parametros. Combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripcion, e incluye deteccion automatica del idioma hablado. Esta version concreta, publicada por kjarni-ai en Hugging Face, es una copia byte a byte del release original de Qwen en formato transformers, reempaquetada para ejecutarse localmente con la libreria Kjarni (Rust, con bindings para Python, C#, C++, Go y CLI) sin necesidad de Python, PyTorch, vLLM ni CUDA.

El modelo cubre 30 idiomas (entre ellos espanol, ingles, chino, arabe, hindi, japones, coreano, aleman y frances) mas 22 dialectos chinos, y es la variante mas grande y precisa de las dos que publico Qwen en la familia Qwen3-ASR. Su relevancia actual radica en que ofrece transcripcion multilingue de alta calidad en un tamano que cabe en GPU de consumo y que puede desplegarse en entornos sin stack de Python, usando aceleracion por Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA).

La licencia es Apache 2.0, lo que permite uso comercial. El repositorio ocupa 4,1 GB y el modelo se descarga en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (ASR) |
| Parametros totales | 2.038.052.480 (aprox. 2,04 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 1 minuto; con timestamps, hasta 15 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos componentes: un codificador de audio que convierte la senal de voz en representaciones, y un modelo de lenguaje Qwen3 de aproximadamente 2.000 millones de parametros que genera el texto de la transcripcion. El modelo es capaz de identificar el idioma que escucha y devolverlo junto con la transcripcion, y permite fijar manualmente el idioma mediante el codigo correspondiente. No traduce: solo transcribe en el idioma original.

El entrenamiento, la composicion del dataset y los detalles de alineacion (RLHF/DPO) no se describen en la informacion proporcionada; la model card de kjarni-ai remite a la model card original de Qwen y al repositorio Qwen3-ASR para esos datos. La innovacion practica de este empaquetado es la integracion con Kjarni, que permite inferencia nativa sin runtime de Python ni CUDA, con lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg. Los audios largos se procesan en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio.

## Capacidades

- Transcripcion de voz a texto en 30 idiomas y 22 dialectos chinos.
- Deteccion automatica del idioma hablado, devuelto como codigo junto al texto.
- Fijacion manual del idioma de entrada (por ejemplo, `language="zh"`).
- Procesamiento de audios largos mediante segmentacion automatica en fragmentos de hasta 60 segundos.
- Generacion de subtitulos en formato SRT mediante la CLI de Kjarni.
- Soporte de marcas de tiempo opcionales: con timestamps activados, los segmentos son de hasta 15 segundos.
- Lectura de multiples formatos de audio sin dependencias externas (WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4, AAC).
- Ejecucion en CPU o GPU (Vulkan, Metal, DirectX 12), sin CUDA.
- API multiplataforma: CLI, Python, Rust, C#, C++ y Go.
- No soporta traduccion entre idiomas.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingues: el modelo detecta el idioma y procesa grabaciones largas en fragmentos, generando texto en el idioma original sin necesidad de configurar el idioma de antemano.
- Generacion de subtitulos para video: la CLI de Kjarni exporta directamente SRT con marcas de tiempo de hasta 15 segundos por segmento, util para pipelines de subtitulado.
- Atencion al cliente y analisis de llamadas: transcripcion offline de grabaciones en espanol, ingles y otros 28 idiomas para extraer texto indexable y alimentar sistemas de analitica o busqueda.
- Despliegue en entornos sin Python ni CUDA: al ejecutarse con Kjarni en CPU o GPU via Vulkan/Metal/DirectX 12, encaja en aplicaciones de escritorio, servidores sin NVIDIA o equipos con GPU AMD, Intel o Apple.
- Integracion en aplicaciones nativas en Rust, C#, C++ o Go: los bindings permiten incorporar transcripcion local a software de escritorio sin empaquetar un runtime de Python ni PyTorch.
- Procesamiento de contenido en dispositivos con privacidad: al ser offline y descargarse en local, permite transcribir audio sensible sin enviar datos a servicios en la nube.
- Accesibilidad y dictado: transcripcion en tiempo casi real para herramientas de dictado o subtitulado en directo; en una RTX A2000 un clip de 15 segundos tarda unos 2 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de Qwen y al repositorio Qwen3-ASR para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,1 GB en pesos safetensors, por lo que la carga completa requiere del orden de 4 GB de memoria.
- GPU recomendadas: no hay lista oficial; la model card cita una NVIDIA RTX A2000 como ejemplo, donde un clip de 15 segundos tarda aproximadamente 2 segundos.
- Cabe en GPU de consumo: si, al tratarse de un modelo de unos 2.000 millones de parametros y 4,1 GB de pesos; no se especifican modelos concretos.
- Aceleracion: Vulkan, Metal o DirectX 12 (AMD, Intel, Apple y NVIDIA), sin CUDA.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 2 segundos por clip de 15 segundos en RTX A2000; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-1.7B (kjarni-ai) | 2,04 mil millones | 30 + 22 dialectos chinos | Apache 2.0 | Hugging Face, via Kjarni |
| Qwen3-ASR (variante pequena de Qwen) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo menciona que Qwen3-ASR-1.7B es la variante mas grande y precisa de las dos que publico Qwen; no se detallan datos de la segunda ni de modelos de otros proveedores.

## Limitaciones y advertencias

- No traduce: transcribe en el idioma original, no genera traducciones.
- No proporciona marcas de tiempo por palabra; con timestamps activados, los segmentos son de hasta 15 segundos.
- Los audios largos se procesan en fragmentos de hasta un minuto, lo que puede afectar a la coherencia en transcripciones muy largas.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alulcinacion en la transcripcion: no se documenta; al ser un modelo ASR, los errores tipicos serian omisiones o sustituciones de palabras, no evaluados en la informacion disponible.
- Cobertura limitada a 30 idiomas y 22 dialectos chinos; otros idiomas no estan soportados.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El repositorio es una copia no oficial de Qwen: kjarni-ai no esta afiliado ni respaldado por Alibaba ni por el equipo Qwen.
- La libreria Kjarni es necesaria para el uso descrito; no se documenta compatibilidad con otros runtimes (transformers, vLLM, etc.) en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Release transformers de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Repositorio Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Guia de Kjarni: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
