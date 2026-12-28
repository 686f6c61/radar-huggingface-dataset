# facebook/stem-fission

## Resumen

Stem Fission es un modelo de separacion de fuentes musicales desarrollado por Meta (publicado bajo la organizacion `facebook` en Hugging Face). Toma una mezcla musical completa y la descompone en cuatro pistas (stems): voces, bateria, bajo y "otros" instrumentos. El repositorio incluye tres variantes: `v1-Large` (modelo por defecto, 1034M de parametros), `v1-Small` (444M) y `dereverb-v1-Large` (909M), este ultimo orientado a eliminar reverberacion de voces aisladas.

Segun la model card, en el momento de su publicacion el modelo alcanza resultados de vanguardia (state-of-the-art) en calidad de separacion: oyentes humanos puntuan sus salidas de forma equivalente, de media, a los stems reales (ground truth). El modelo se distribuye con licencia MIT tanto en codigo como en pesos, lo que facilita su uso comercial y su integracion en pipelines de produccion de audio. La inferencia se realiza mediante un paquete Python instalable desde el repositorio de GitHub `facebookresearch/stem-fission`, y el modelo se enmarca en el pipeline `audio-to-audio` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el titulo del paper sugiere uso de embeddings pre-aprendidos; arquitectura concreta no detallada) |
| Parametros totales | 1034M (`v1-Large`), 444M (`v1-Small`), 909M (`dereverb-v1-Large`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona bf16 para estimacion de VRAM) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT (codigo y pesos); los encoders derivan de PupuM2D, tambien MIT |
| Formato de pesos | `.pt` (PyTorch); encoders en `stem-fission-*-encoder-*.pt` |
| Tamano del repositorio | 9.5 GB |
| Pipeline | `audio-to-audio` |
| Stems de salida | `vocals`, `drums`, `bass`, `other` (`dereverb`: `vocals`, `reverb`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. El titulo del paper asociado, "Stem Fission: Source Separation Using Pre-learned Embeddings", indica que el enfoque se basa en el uso de embeddings pre-aprendidos para la separacion de fuentes. Los pesos de los encoders de audio derivan del proyecto PupuM2D, lo que sugiere que el modelo reutiliza representaciones preentrenadas de audio como base para la tarea de separacion.

No se dispone de informacion sobre el numero de tokens o horas de audio empleadas en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de audio-to-audio). Tampoco se detallan innovaciones tecnicas concretas mas alla del uso de embeddings pre-aprendidos mencionado en el titulo. El modelo se distribuye en tres variantes con distinto compromiso entre calidad y coste computacional: `v1-Large` como opcion por defecto, `v1-Small` para entornos con menos recursos y `dereverb-v1-Large` especializado en la eliminacion de reverberacion de voces aisladas.

## Capacidades

- Separacion de fuentes musicales en cuatro stems: voces, bateria, bajo y otros instrumentos.
- Eliminacion de reverberacion de voces aisladas mediante la variante `dereverb-v1-Large`, que produce dos salidas: `vocals` y `reverb`.
- Procesamiento de audio completo (canciones) como entrada, con salida en formato audio-to-audio.
- Calidad de salida validada por oyentes humanos, equiparable a los stems originales (ground truth) segun la model card.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente de procesamiento de audio.
- No se documenta soporte multilingue ni capacidades de "thinking mode", audio generativo o sintesis.

## Casos de uso

- Produccion musical y remezclas: el modelo permite obtener stems separados de una mezcla para remezclar, reeditar o rebalancear una cancion sin acceso a las pistas originales. La variante `v1-Large` ofrece la maxima calidad para este escenario.
- Karaoke y eliminacion de voces: extraer la pista de voces o aislar el acompanamiento instrumental para generar versiones karaoke o pistas de acompanamiento a partir de grabaciones existentes.
- Limpieza de grabaciones vocales: la variante `dereverb-v1-Large` permite reducir la reverberacion de voces aisladas, util en postproduccion de podcast, locucion o grabaciones caseras con acustica deficiente.
- Entrenamiento de modelos de audio: los stems separados sirven como datos etiquetados para entrenar otros modelos de transcripcion, deteccion de instrumentos o analisis musical.
- Muestreo y produccion de beats: extraer la pista de bateria o de bajo de una cancion para reutilizarla como sample o loop en nuevas producciones.
- Analisis musical y musicologia computacional: separar fuentes para estudiar armonia, ritmo o estructura de una pieza de forma aislada por instrumento.
- Despliegue en entornos con recursos limitados: la variante `v1-Small` (444M parametros, 1.8 GB de almacenamiento, 4 GB de VRAM en bf16) permite ejecutar separacion de fuentes en equipos con GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card unicamente indica que, en el momento de su publicacion, el modelo es state-of-the-art y que oyentes humanos puntuan la calidad de sus salidas de forma equivalente, de media, a los stems reales (ground truth). No se proporcionan metricas objetivas como SDR, SIR o SAR.

## Requisitos de hardware

- VRAM estimada en bf16 (segun la model card): 7 GB para `v1-Large` (1034M) y `dereverb-v1-Large` (909M); 4 GB para `v1-Small` (444M).
- Almacenamiento necesario: 4.1 GB (`v1-Large`), 1.8 GB (`v1-Small`), 3.6 GB (`dereverb-v1-Large`); el repositorio completo ocupa 9.5 GB.
- GPU recomendadas: no se especifican modelos concretos. Por requisitos de VRAM, `v1-Small` cabe en GPUs consumer con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060); `v1-Large` requiere al menos 7 GB, por lo que cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Opciones de despliegue: la model card solo documenta la instalacion via `pip install git+https://github.com/facebookresearch/stem-fission` y el uso por linea de comandos (`stem-fission song.wav`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni benchmarks ni especificaciones de alternativas como Demucs, Spleeter o HTDemucs). La model card solo afirma que Stem Fission es state-of-the-art en el momento de su publicacion, sin ofrecer comparativas numericas con otros sistemas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stem Fission `v1-Large` | 1034M | No disponible | SOTA segun el autor (sin metricas) | MIT | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al operar sobre audio musical, podria heredar sesgos de los datos de entrenamiento (por ejemplo, menor rendimiento en generos o instrumentos poco representados).
- Riesgo de artefactos o alucinacion auditiva: en separacion de fuentes es habitual que aparezcan residuos o "bleeding" entre stems; la model card no cuantifica este fenomeno.
- No se especifican limitaciones de duracion de audio, frecuencia de muestreo ni formato de entrada admitido.
- No se documenta el rendimiento en idiomas o voces no presentes en el entrenamiento; el modelo es independiente del idioma, pero la calidad en voces no occidentales no esta verificada.
- La licencia MIT permite uso comercial sin restricciones, pero los encoders derivan de PupuM2D y estan cubiertos por su propia licencia MIT; conviene conservar las atribuciones correspondientes.
- La model card advierte de que los pesos se descargan en el primer uso, lo que implica conectividad y espacio en disco en el momento de la ejecucion.
- El modelo no proporciona metricas objetivas publicadas (SDR/SIR/SAR), por lo que la evaluacion en produccion deberia realizarse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/facebook/stem-fission
- Repositorio de inferencia: https://github.com/facebookresearch/stem-fission
- Paper (arXiv): https://arxiv.org/abs/2612.27694
- Proyecto PupuM2D (encoders): https://github.com/sizigi/PupuM2D
