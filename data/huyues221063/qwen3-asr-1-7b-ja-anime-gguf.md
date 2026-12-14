# huyues221063/qwen3-asr-1.7b-ja-anime-GGUF

## Resumen

Qwen3-ASR-1.7B-JA-Anime-Galgame-GGUF es una redistribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame-hf, un ajuste fino del Qwen3-ASR-1.7B orientado a voz de anime y videojuegos japoneses (galgames). Lo publica el usuario huyues221063 y su unico valor anadido respecto al modelo original es la conversion de safetensors a GGUF y la cuantizacion, sin reentrenamiento ni cambios de arquitectura, vocabulario o capacidades.

El modelo combina un encoder de audio estilo Whisper de 24 capas (dimensión 1024, 16 cabezas), un proyector MLP de dos capas (1024 -> GELU -> 2048) y un decodificador LLM Qwen3 de 28 capas (d=2048, 16 cabezas de consulta y 8 de clave/valor, activacion SwiGLU) con un vocabulario de 151.936 tokens BPE. Los pesos completos suman 2.349.243.536 parametros (unos 2,35 mil millones), lo que explica que el repositorio ocupe 4,0 GB entre las dos cuantizaciones disponibles.

Su relevancia es practica: permite ejecutar un ASR especializado en japones coloquial de ficcion (anime, galgame) en hardware modesto mediante el runtime CrispASR, con cuantizaciones Q4_K (~1,3 GB) y Q8_0 (~2,5 GB). Esta pensado para transcripcion de audio japones, aunque el modelo base declara soporte de mas de 30 idiomas y esta etiquetado para ja, en y zh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio tipo Whisper (24 capas, d=1024, 16 cabezas) + proyector MLP (1024 -> GELU -> 2048) + decodificador LLM Qwen3 (28 capas, d=2048, 16Q/8KV, SwiGLU) |
| Parametros totales | 2.349.243.536 (~2,35 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (~1,3 GB), Q8_0 (~2,5 GB); se menciona tambien F16 como paso intermedio de conversion |
| Idiomas soportados | ja, en, zh (etiquetas del repo); el modelo base declara mas de 30 idiomas con rendimiento reforzado en japones de anime y videojuegos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-ASR-1.7B sin modificaciones: un encoder de audio de 24 capas y 16 cabezas con dimension 1024 que procesa la senal acustica, un proyector MLP de dos capas que mapea las representaciones de audio al espacio del decodificador, y un decodificador de lenguaje Qwen3 de 28 capas con atencion agrupada (16 cabezas de consulta, 8 de clave/valor) y SwiGLU. El vocabulario es de 151.936 tokens con tokenizacion BPE tipo GPT-2.

Este repositorio no entrena nada: solo convierte los pesos safetensors del modelo base a GGUF y aplica cuantizacion. El ajuste fino original (sobre voz de anime y galgame) lo realizo el autor upstream jaykwok, y los datos de entrenamiento, el numero de tokens y si hubo RLHF o DPO no se documentan en la informacion disponible; la propia model card remite a la del modelo base. No hay innovaciones tecnicas propias de esta redistribucion mas alla del empaquetado para CrispASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de transcripcion de audio.
- Rendimiento reforzado en japones de ficcion: voz de personajes de anime y galgame, con entonacion y registro coloquial.
- Soporte multilingue declarado: ja, en y zh en las etiquetas del repositorio, y mas de 30 idiomas segun el modelo base.
- Ejecucion local mediante el runtime CrispASR con backend qwen3.
- Dos niveles de calidad/consumo de memoria segun la cuantizacion (Q4_K o Q8_0).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado de anime y series japonesas: el ajuste fino sobre voz de personajes permite transcribir dialogos con registro coloquial y nombres propios de ficcion que los ASR genericos suelen fallar.
- Localizacion de videojuegos tipo galgame: transcripcion de pistas de voz para generar guiones de traduccion y archivos de subtitulos, con la ventaja de un modelo de ~1,3 GB en Q4_K que cabe en cualquier portatil.
- Archivado y busqueda de contenido de nicho: indexacion de audio de fansubs, podcasts o streams japoneses para busqueda por texto, ejecutando la inferencia en local sin enviar el audio a servicios en la nube.
- Prototipado de pipelines ASR: al ser GGUF y funcionar con CrispASR, sirve para validar rapidamente una cadena de transcripcion (conversion, cuantizacion, inferencia) antes de invertir en infraestructura mayor.
- Herramientas de accesibilidad para contenido japones: generacion de subtitulos para material audiovisual que carece de ellos, con soporte adicional de en y zh para contenido mixto.
- Investigacion en ASR especializado: punto de partida reproducible para comparar el efecto del ajuste fino en dominios de ficcion frente al Qwen3-ASR generico, gracias a la licencia Apache 2.0 y a la disponibilidad de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para Q4_K y 2,5 GB para Q8_0, mas el overhead del runtime y los buffers de audio.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder ejecutar la variante Q4_K; Q8_0 requiere 4-6 GB.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 si se procesan lotes grandes de audio, aunque el tamano del modelo hace que el cuello de botella sea mas el encoder de audio que la VRAM.
- Despliegue: el runtime documentado es CrispASR (backend qwen3); al ser GGUF, es compatible en principio con herramientas del ecosistema llama.cpp, aunque la model card solo valida CrispASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-JA-Anime-Galgame (este, GGUF) | ~2,35 B | No disponible | ja, en, zh (+30 declarados) | Apache 2.0 | GGUF |
| jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame-hf (upstream) | ~2,35 B | No disponible | ja, en, zh (+30 declarados) | Apache 2.0 | safetensors |
| OpenAI Whisper large-v3 | 1,55 B | 30 s por ventana | ~99 idiomas | MIT | safetensors, GGUF via terceros |
| Qwen3-ASR-1.7B (base sin ajuste) | ~2,35 B | No disponible | multiidioma | Apache 2.0 | safetensors |

La comparacion con Whisper es orientativa por categoria (ASR multilingue de tamano medio); no se dispone de metricas comparativas publicadas para este ajuste fino.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo nuevo: hereda integramente los sesgos, errores y limitaciones del modelo base jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame-hf.
- El ajuste fino esta orientado a voz de ficcion japonesa; el rendimiento en habla espontanea real, acentos regionales o audio con ruido puede degradarse respecto al Qwen3-ASR generico.
- Riesgo de alucinacion en transcripcion: como todo ASR basado en LLM, puede generar texto plausible que no corresponde al audio, especialmente en silencios, musica o habla solapada.
- La longitud de contexto de audio no esta documentada; no se debe asumir capacidad para archivos largos sin troceado previo.
- El soporte de en y zh proviene de las etiquetas y del modelo base; no hay evidencia publicada de calidad en esos idiomas tras el ajuste en japones.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio no otorga derechos adicionales a los del modelo upstream; cualquier duda sobre datos de entrenamiento o copyright debe dirigirse al autor original.
- Bajo el Reglamento (UE) 2024/1689, el proveedor del modelo sigue siendo el autor upstream; esta redistribucion no asume esa responsabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huyues221063/qwen3-asr-1.7b-ja-anime-GGUF
- Modelo base (upstream): https://huggingface.co/jaykwok/Qwen3-ASR-1.7B-JA-Anime-Galgame-hf
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
