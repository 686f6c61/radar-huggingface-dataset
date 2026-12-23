# kjarni-ai/Qwen3-ForcedAligner-0.6B

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineacion forzada (forced alignment) desarrollado originalmente por Qwen (Alibaba) y redistribuido sin modificaciones por kjarni-ai para su uso dentro del runtime local Kjarni. Su tarea consiste en recibir un audio junto con su transcripcion y devolver las marcas temporales de inicio y fin de cada palabra, con una resolucion de 80 ms. No es un modelo de transcripcion: asume que ya existe el texto y se limita a sincronizarlo con la senal de voz.

El modelo se apoya en la arquitectura Qwen3 y cuenta con 917.728.896 parametros de pesos segun los metadatos del Hub, empaquetados en un repositorio de 1,8 GB en formato safetensors. La libreria `kjarni` lo carga de forma automatica cuando un transcriptor Qwen3-ASR solicita timestamps por palabra o diarizacion de hablantes, ejecutandose en CPU. Su relevancia actual radica en que cubre una necesidad habitual en pipelines de ASR (subtitulado, edicion de video, analisis de reuniones) sin depender de servicios en la nube.

La ficha se centra en el artefacto publicado por kjarni-ai, que es identico al modelo original de Qwen; los datos de arquitectura y entrenamiento no detallados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, segun el modelo base Qwen/Qwen3-ForcedAligner-0.6B-hf); detalles internos no disponibles |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es (timestamps por palabra en zh, yue, en, fr, de, it, pt, ru y es; en otros idiomas los segmentos no llevan palabras) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | kjarni |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B-hf |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-ForcedAligner-0.6B-hf de Qwen y se publica sin cambios por kjarni-ai. La model card no describe la arquitectura interna mas alla de la referencia al modelo base Qwen3, ni detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

El dato operativo mas relevante es la resolucion temporal: el alineador devuelve marcas de inicio y fin por palabra en pasos de 80 ms. Segun la model card, los tiempos producidos por Kjarni coinciden con los del alineador de `transformers` en los clips de prueba del autor. El modelo se ejecuta en CPU dentro de Kjarni y se descarga en el primer uso.

## Capacidades

- Alineacion forzada de audio y transcripcion: dado un audio y su texto, devuelve `start` y `end` por palabra en segundos.
- Resolucion temporal de 80 ms por marca.
- Timestamps por palabra en chino, cantonés, ingles, frances, aleman, italiano, portugues, ruso y espanol.
- Integracion con Qwen3-ASR para anadir marcas temporales y diarizacion de hablantes a transcripciones existentes.
- Ejecucion local y offline en CPU mediante la libreria Kjarni.
- API disponible en linea de comandos, Python, Rust, C# (C++23) y Go.
- No realiza transcripcion por si mismo: requiere el texto de entrada.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado automatico: tras transcribir con Qwen3-ASR, el alineador aporta los tiempos por palabra necesarios para generar subtitulos SRT o VTT sincronizados, con precision de 80 ms.
- Edicion de video y podcasts: permite localizar el instante exacto de cada palabra para cortar, censurar o insertar graficos sobre el texto hablado sin revision manual.
- Analisis de reuniones y diarizacion: combinado con la peticion de hablantes del transcriptor, asigna tiempos a cada intervencion y facilita la generacion de actas con marcas temporales.
- Busqueda sobre audio: indexar transcripciones con timestamps por palabra permite saltar al segundo exacto donde se pronuncia un termino en un archivo largo.
- Accesibilidad y karaoke: resaltado sincronizado de texto en reproductores o interfaces educativas gracias a los limites de inicio y fin de cada palabra.
- Pipelines offline en CPU: al ejecutarse en CPU y descargarse una sola vez (1,8 GB), encaja en entornos sin GPU o con requisitos de privacidad donde no se puede enviar audio a la nube.
- Control de calidad de ASR: comparar los tiempos del alineador con los del transcriptor ayuda a detectar desincronizaciones o segmentos problematicos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de calidad es la afirmacion de la model card de que los tiempos de Kjarni coinciden con los del alineador de `transformers` en sus clips de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 917.728.896 parametros en safetensors (aproximadamente 1,8 GB de pesos en precision de almacenamiento), la inferencia en CPU es la modalidad documentada.
- GPU recomendadas: no disponibles; la model card indica ejecucion en CPU dentro de Kjarni.
- GPU de consumo: no se documenta compatibilidad ni requisitos; al ejecutarse en CPU no depende de una GPU concreta.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++23 y Go); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Qwen3-ForcedAligner-0.6B | 917.728.896 | no disponible | Alineacion forzada con timestamps por palabra | Apache 2.0 | Hugging Face, runtime Kjarni |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | no disponible en la informacion | no disponible | Alineacion forzada con timestamps por palabra | Apache 2.0 (segun la model card) | Hugging Face |
| Otros alineadores (p. ej. basados en CTC o wav2vec2) | no disponible | no disponible | Alineacion forzada | no disponible | no disponible |

La comparativa se limita al modelo original de Qwen, del que este artefacto es una copia sin cambios; no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No transcribe: necesita el texto de la transcripcion como entrada; un error en el texto se propaga a la alineacion.
- Cobertura idiomatica parcial: los timestamps por palabra solo estan garantizados en zh, yue, en, fr, de, it, pt, ru y es; en el resto de idiomas los segmentos quedan sin palabras.
- Resolucion temporal limitada a 80 ms, insuficiente para aplicaciones que requieran precision de fotograma.
- No se documentan sesgos, tasas de alucinacion ni comportamiento con audio ruidoso o con solapamiento de hablantes.
- No se detalla la longitud maxima de audio ni de contexto soportada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El artefacto es una redistribucion; las garantias y el mantenimiento dependen tanto de Qwen como de kjarni-ai.
- El modelo se carga de forma implicita desde Kjarni (a partir de la version 0.9.3) y se descarga en el primer uso, lo que requiere conectividad inicial o aprovisionamiento previo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Runtime Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo (Qwen): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
