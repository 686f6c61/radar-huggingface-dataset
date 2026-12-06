# loom-ai-org/canary-1b-v2-loom

## Resumen

Canary 1B v2 Loom es una exportación del modelo de reconocimiento automático del habla (ASR) y traducción de voz de NVIDIA, `nvidia/canary-1b-v2`, empaquetado en formato GGUF para el motor loom.cpp por el usuario `loom-ai-org`. El modelo original forma parte de la familia NeMo Canary de NVIDIA y cubre 25 idiomas europeos, con capacidades tanto de transcripción como de traducción directa de voz a texto. Esta variante no modifica los pesos: solo cambia el contenedor, de los ficheros originales de NeMo a un único GGUF autodescriptivo que incluye topologías de grafo, tokenizador y script de control embebido.

Con aproximadamente 973 millones de parámetros (según los safetensors del repositorio), se sitúa en la gama de modelos ASR de tamaño medio, lo que permite despliegue en hardware modesto si se compara con sistemas de reconocimiento de gran escala. Su relevancia actual radica en que acerca un modelo ASR multilingüe de calidad a entornos donde el ecosistema loom.cpp es preferible a NeMo, por ejemplo para inferencia en C++ o para integrar ASR en pipelines ya construidos sobre ese motor.

La licencia es CC-BY-4.0, heredada del modelo base, lo que permite uso comercial con atribución. El repositorio ocupa 15,6 GB y contiene un único fichero GGUF. La información pública disponible sobre benchmarks específicos de esta exportación es limitada; los datos de rendimiento deben referenciarse a los del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base NeMo Canary; encoder-decoder de ASR/traducción de voz) |
| Parametros totales | 973.410.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrenado con clips de hasta 40 s de audio |
| Tipos de cuantizacion | No disponible (el repositorio contiene un único GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (un único fichero `canary-1b-v2.gguf` autodescriptivo con grafo, tokenizador y driver embebidos) |

## Arquitectura y entrenamiento

El modelo subyacente es `nvidia/canary-1b-v2`, un sistema ASR y de traducción de voz de NVIDIA NeMo. La model card de esta exportación no detalla la arquitectura interna (tipo de encoder, decoder, atención, etc.), por lo que ese dato debe consultarse en la documentación del modelo base. Lo que sí se especifica es el comportamiento de inferencia: el modelo trabaja sobre audio mono a 16 kHz y fue entrenado con clips de hasta 40 segundos.

La exportación a loom.cpp no altera los pesos; los mismos parámetros del modelo original se reempaquetan en un GGUF que incluye las topologías de grafo, el tokenizador y un script de control (driver) que define los argumentos aceptados por el motor. Para audio de más de 40 s, el fichero instruye a loom para segmentar en ventanas solapadas de 30-40 s, decodificar cada una y coser las transcripciones en las zonas de solape, replicando el comportamiento de `transcribe()` de NeMo. Esta segmentación requiere loom 1.0.0-rc14 o superior; en versiones anteriores (rc13 y previas) el audio largo se decodifica en una sola pasada con degradación severa (en 79 s de LibriSpeech devolvió 116 de 181 palabras). No se dispone de información sobre composición del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 25 idiomas europeos.
- Traducción directa de voz a texto: el parámetro `target_language` define el idioma de salida y por defecto es inglés, de modo que audio en alemán sin objetivo explícito se devuelve traducido al inglés.
- Control explícito del idioma de entrada mediante `language` (no hay detección automática; por defecto inglés).
- Procesamiento de audio largo mediante ventanas solapadas y cosido de transcripciones (a partir de loom 1.0.0-rc14).
- Modo streaming: `model.speech2text.stream()` permite empujar audio por fragmentos (por ejemplo, un segundo a la vez) y leer la transcripción a medida que crece; `update.revised` indica si texto previo ha cambiado y `finish()` decodifica el resto.
- API de alto nivel por tarea (`model.speech2text.infer`) y acceso a la capa inferior (`model.infer`) para pasar argumentos directamente al driver embebido.
- No se documentan capacidades de tool calling, agentes, visión ni audio-vision; es un modelo específico de voz a texto.

## Casos de uso

- Transcripción de reuniones y notas de voz: con el modo streaming se puede enviar audio de micrófono en fragmentos de un segundo y mostrar la transcripción en tiempo real, útil para actas o subtítulos aproximados en directo.
- Subtitulado multilingüe de contenido: usando `language` para el idioma del audio y `target_language` para el de salida, se puede transcribir y traducir en una sola pasada (por ejemplo, audio en español a subtítulos en inglés) sin pipeline de traducción separado.
- Atención al cliente con voz: transcripción de llamadas grabadas en cualquiera de los 25 idiomas soportados para alimentar sistemas de análisis, búsqueda o clasificación de incidencias.
- Archivado y búsqueda de audio corporativo: conversión de grabaciones largas a texto (con la segmentación automática de ventanas solapadas) para indexar y buscar por contenido en repositorios de audio.
- Integración en aplicaciones C++ o entornos loom.cpp: al ser un GGUF con driver embebido, encaja en productos que ya usan el motor loom y necesitan ASR sin añadir dependencias de Python o NeMo en producción.
- Investigación en ASR multilingüe: modelo de ~1B parámetros con licencia permisiva y pesos abiertos, adecuado como línea base reproducible o para experimentos de ajuste fino sobre los 25 idiomas cubiertos.
- Prototipado rápido con loom-py: la instalación vía `pip install -U "loom-py-rt[hub]>=1.0.0"` y la API `model.speech2text.infer(audio)` permiten validar un caso de uso de voz a texto en pocas líneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta exportación. La model card no incluye métricas (WER, BLEU u otras) y los resultados de búsqueda web no aportan datos del modelo base. Para cifras de referencia debe consultarse la documentación de `nvidia/canary-1b-v2` en Hugging Face; no se reproducen aquí por no estar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~973 M parámetros, el peso en precisión completa ronda los 3,9 GB (fp32) o ~1,9 GB en fp16; a ello hay que sumar memoria para el encoder de audio, el estado de decodificación y el búfer de ventanas solapadas. El repositorio ocupa 15,6 GB, lo que sugiere que el GGUF puede incluir pesos en mayor precisión o metadatos adicionales; no se detalla.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es apto para GPUs consumer con suficiente VRAM; no se confirma compatibilidad con modelos concretos (RTX 4090, A100, H100) en la información disponible.
- ¿Cabe en GPU consumer? Probable por el número de parámetros, pero no confirmado en la documentación.
- Opciones de despliegue: loom.cpp (motor nativo) y loom-py (`loom-py-rt` en PyPI, con extra `hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base `nvidia/canary-1b-v2` es el punto de comparación natural (mismos pesos, distinto formato de despliegue: NeMo frente a loom.cpp), pero no se dispone de cifras comparativas de velocidad o calidad en esta ficha.

## Limitaciones y advertencias

- Audio largo: el modelo fue entrenado con clips de hasta 40 s. Más allá de eso depende de la segmentación en ventanas solapadas, que requiere loom 1.0.0-rc14 o superior; en versiones anteriores la calidad cae drásticamente (ejemplo documentado: 116 de 181 palabras en 79 s de LibriSpeech).
- Sin timestamps: NeMo obtiene marcas temporales de un segundo modelo CTC incluido en el `.nemo` que no se ha exportado; aquí `segments` es un único intervalo que cubre todo el clip.
- Sin detección automática de idioma: `language` debe indicarse y por defecto es inglés; audio en otro idioma sin especificarlo puede transcribirse mal.
- Comportamiento de traducción por defecto: `target_language` también es inglés por defecto, de modo que audio no inglés sin objetivo explícito se devuelve traducido, no transcrito. Es un comportamiento que puede sorprender en producción.
- Riesgo de alucinación y errores en audio con ruido, acentos no cubiertos o solapes de hablantes: no cuantificado en la información disponible.
- Sesgos: no documentados en la model card; al ser un modelo entrenado sobre corpus de voz, pueden aparecer sesgos lingüísticos y demográficos heredados del modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que cumplir las condiciones de atribución al modelo original de NVIDIA y a esta exportación.
- Dependencia del ecosistema loom: la API y el driver embebido son específicos de loom.cpp/loom-py; migrar a otro runtime requeriría volver al modelo base en formato NeMo.
- Madurez: el repositorio tiene pocas descargas (79) y ningún like en el momento de la consulta; conviene validar en el caso de uso concreto antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/canary-1b-v2-loom
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
