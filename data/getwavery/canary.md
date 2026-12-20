# getwavery/canary

## Resumen

Canary 1B v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA Corporation y redistribuido aquí en formato GGUF por el usuario getwavery para su uso con la librería transcribe.cpp (empleada por Wavery Studio). El modelo base es nvidia/canary-1b-v2, un modelo de aproximadamente 980 millones de parámetros orientado a transcripción de audio multilingüe en 25 idiomas europeos.

Esta ficha corresponde a una cuantización Q8_0 de 8 bits generada por el proyecto handy-computer (commit `692af661b140183b60e44f55ad03c59e1e77d078`) a partir del modelo original de NVIDIA (commit `87bc526`). El archivo GGUF ocupa 1.144.290.016 bytes (aproximadamente 1,1 GB) y se distribuye sin modificaciones adicionales por parte de getwavery.

La relevancia de esta versión radica en que permite ejecutar un modelo ASR multilingüe de calidad en entornos ligeros mediante transcribe.cpp, con un único archivo de pesos y una ventana máxima de 400 segundos de audio por petición. No obstante, al tratarse de una redistribución con 0 descargas y 0 likes, y sin datos de benchmarks publicados en la información disponible, debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base nvidia/canary-1b-v2; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 980.046.848 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como contexto de texto; límite de audio: 400 segundos por petición |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | GGUF (un único archivo: `canary-1b-v2-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base nvidia/canary-1b-v2 (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento, número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO). Lo que sí se indica es que el modelo es un sistema de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) con aproximadamente 980 millones de parámetros.

La versión distribuida en este repositorio es una cuantización a 8 bits (Q8_0) realizada por el proyecto transcribe.cpp (handy-computer) a partir de los pesos originales de NVIDIA. Los pesos no fueron reentrenados tras la cuantización, por lo que, según advierte la propia model card, la versión cuantizada puede transcribir de forma distinta a los pesos originales. El archivo se redistribuye sin cambios por parte de getwavery, y el fichero NOTICE del repositorio registra las modificaciones realizadas.

## Capacidades

- Transcripción de audio a texto en 25 idiomas europeos (búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano).
- Procesamiento de audio de hasta 400 segundos por petición.
- Ejecución mediante la librería transcribe.cpp en formato GGUF.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se indica soporte de visión ni de otras modalidades distintas del audio.
- No se proporcionan marcas de tiempo a nivel de palabra ni de segmento para este modelo en transcribe.cpp.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo puede procesar hasta 400 segundos de audio por petición en cualquiera de los 25 idiomas soportados, lo que permite transcribir conversaciones de trabajo en entornos europeos con varios idiomas.
- Subtitulado y generación de actas en entornos corporativos: integrado en un pipeline que divida el audio en fragmentos de menos de 400 segundos, el modelo puede alimentar sistemas de generación de actas o subtítulos en 25 idiomas europeos.
- Atención al cliente con grabaciones: permite transcribir grabaciones de llamadas para su posterior análisis de calidad o búsqueda, siempre que se respete el límite de 400 segundos por petición y se trocee el audio si es necesario.
- Procesamiento de contenido audiovisual en medios: transcripción de entrevistas, podcasts o vídeos en idiomas europeos para indexación y búsqueda textual, usando el formato GGUF con transcribe.cpp.
- Sistemas de accesibilidad: generación de transcripciones en tiempo casi real o diferido para personas con discapacidad auditiva, aprovechando la cobertura de 25 idiomas.
- Investigación en ASR multilingüe: el modelo sirve como punto de partida para experimentos de evaluación de cuantización Q8_0 frente a los pesos originales de NVIDIA, dado que la model card advierte de posibles diferencias en la transcripción.
- Despliegue en entornos con recursos limitados: al ser un único archivo GGUF de 1,1 GB, puede integrarse en aplicaciones de escritorio o servidores modestos que usen transcribe.cpp, sin necesidad de infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF Q8_0 ocupa aproximadamente 1,1 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más el overhead de la librería transcribe.cpp.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se especifica; por el tamaño del archivo (1,1 GB) es plausible que quepa en GPUs de consumo con al menos 2 GB de VRAM, pero este dato no está confirmado en la información disponible.
- Opciones de despliegue: transcribe.cpp (librería indicada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite de audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/canary (esta ficha) | 980.046.848 | 400 s de audio por petición | CC-BY-4.0 | GGUF (Q8_0) | Hugging Face, 0 descargas |
| nvidia/canary-1b-v2 (modelo base) | no disponible en la información | no disponible en la información | CC-BY-4.0 | no disponible en la información | Hugging Face (referenciado como base) |
| handy-computer/canary-1b-v2-gguf (origen de la conversión) | no disponible en la información | no disponible en la información | CC-BY-4.0 (heredada) | GGUF | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantización Q8_0 puede producir transcripciones distintas a las del modelo original de NVIDIA; los pesos no fueron reentrenados tras la cuantización.
- No se proporcionan marcas de tiempo a nivel de palabra ni de segmento en transcribe.cpp para este modelo, lo que limita su uso en aplicaciones que requieran alineación temporal fina.
- Límite estricto de 400 segundos de audio por petición; audios más largos deben trocearse.
- Cobertura lingüística limitada a 25 idiomas europeos; no se indica soporte para otros idiomas.
- La licencia CC-BY-4.0 exige atribución a NVIDIA Corporation y el cumplimiento de las condiciones de la licencia; es apta para uso comercial siempre que se respete la atribución.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-20), por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Ni NVIDIA ni handy-computer respaldan Wavery Studio, según indica la model card.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real frente a otros sistemas ASR no está verificado.
- Riesgo de alucinación en transcripciones: no se documenta en la información proporcionada, pero es un riesgo habitual en modelos ASR y debe validarse en el caso de uso concreto.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/canary
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Conversión GGUF de origen: https://huggingface.co/handy-computer/canary-1b-v2-gguf
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
