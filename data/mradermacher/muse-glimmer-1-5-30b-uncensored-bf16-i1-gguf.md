# mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16, un modelo multimodal de vision-lenguaje de aproximadamente 27.850 millones de parametros. El modelo original pertenece a la familia Muse-Glimmer 1.5 de DealignAI y se distribuye con la licencia comunitaria dealignai-community-v0.3, con la particularidad de ser una variante "uncensored" orientada a reducir los filtros de rechazo del modelo base.

El repositorio proporciona cuantizaciones de tipo imatrix (prefijo i1) en un amplio rango de precisiones, desde IQ1_S (6,6 GB) hasta Q5_K_S (19,4 GB), lo que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo mediante llama.cpp y derivados. El modelo declara soporte para razonamiento, vision-lenguaje, tool calling y conversacion multilingue en nueve idiomas (ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes).

Su relevancia actual radica en que permite desplegar localmente un modelo multimodal de gran tamano con cuantizacion agresiva, aunque con las salvedades propias de un modelo "uncensored" y de una licencia comunitaria no estandar que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; modelo multimodal vision-lenguaje) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, entre otras; versiones estaticas en repositorio separado |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (license: other) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal de vision-lenguaje (tags vision-language, multimodal) con capacidad de razonamiento y tool calling, construido sobre la libreria transformers. El numero de parametros (27,85 B) sugiere un transformer de gran tamano, pero no se especifica si emplea atencion densa o algun esquema disperso.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La variante "UNCENSORED" implica un proceso de ajuste orientado a eliminar o reducir las capas de rechazo del modelo original, pero no se documenta la metodologia concreta. Las cuantizaciones de este repositorio emplean imatrix (matriz de importancia) para mejorar la calidad de las precisiones bajas, una tecnica habitual en llama.cpp que pondera los tensores segun su impacto en la salida.

## Capacidades

- Generacion de texto conversacional en nueve idiomas.
- Razonamiento (etiquetado como "reasoning"; la model card menciona etiquetas think, sin detallar su formato).
- Capacidad vision-lenguaje: procesamiento de imagenes junto con texto (los ficheros mmproj, si existen, se ubican en el repositorio estatico).
- Tool calling / function calling.
- Razonamiento multi-paso y uso en agentes (segun los tags del modelo).
- Modo "uncensored": menor tendencia a rechazar peticiones, orientado a usos sin filtros.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local multilingue: el modelo cubre nueve idiomas y puede gestionar dialogos multi-turno en equipos de sobremesa con GPU de 24 GB usando cuantizaciones Q4_K_M (17 GB) o Q5_K_S (19,4 GB), sin depender de APIs externas.
- Analisis de imagenes en local: al ser un modelo vision-lenguaje, permite describir, clasificar o extraer informacion de imagenes en flujos de trabajo privados donde no se pueden enviar datos a servicios en la nube; requiere cargar el fichero mmproj del repositorio estatico.
- Automatizacion con tool calling: integrable en pipelines que necesiten invocar funciones o APIs externas, por ejemplo extraccion estructurada de datos o consultas a bases de datos, aprovechando el soporte declarado de function calling.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos "uncensored" frente a sus versiones alineadas, comparando tasas de rechazo y calidad en tareas sensibles en entornos controlados.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (8-14 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o incluso en CPU con llama.cpp, a costa de perdida de calidad.
- Prototipado de agentes multi-paso: el modelo puede encadenar razonamiento y llamadas a herramientas para tareas como planificacion o resolucion de problemas, siempre que se valide su fiabilidad en el caso concreto.
- Generacion de codigo asistida: aunque no se documentan benchmarks de codigo, el soporte de tool calling y razonamiento lo hace apto para asistentes de programacion locales en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF): IQ1_S ~6,6 GB; IQ2_M ~9,9 GB; IQ3_M ~12,9 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB. A estas cifras hay que sumar el espacio para el contexto KV y, en su caso, el proyector multimodal (mmproj).
- GPU recomendadas: para Q4_K_M o Q5_K_S, GPUs de 24 GB como RTX 3090/4090 o A10G; para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2 a Q4_K_M en GPUs de 12-24 GB; las precisiones Q5 y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI si la arquitectura lo soporta (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED (este, GGUF i1) | ~27,85 B | no disponible | dealignai-community-v0.3 | Hugging Face (mradermacher) |
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 (base) | ~27,85 B | no disponible | dealignai-community-v0.3 | Hugging Face (dealignai) |
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF (cuantizaciones estaticas) | ~27,85 B | no disponible | dealignai-community-v0.3 | Hugging Face (mradermacher) |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan comparar el rendimiento frente a modelos de la misma categoria (por ejemplo, otros modelos multimodal de ~30 B). La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La variante "uncensored" reduce los filtros de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, danino o sesgado; no es adecuada para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo de ~28 B cuantizado, la precision puede degradarse notablemente en cuantizaciones IQ1/IQ2.
- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS) sacrifican calidad de forma significativa; la propia model card las etiqueta como "for the desperate" o "very low quality".
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- La licencia dealignai-community-v0.3 es una licencia comunitaria no estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- No se documenta la metodologia de entrenamiento ni el dataset, lo que dificulta evaluar sesgos conocidos y la procedencia de los datos.
- El soporte de vision requiere ficheros mmproj adicionales ubicados en el repositorio estatico; sin ellos, las capacidades multimodales no estan disponibles.
- El tamano del repositorio (303,4 GB) refleja el conjunto completo de cuantizaciones; cada usuario debe descargar solo el fichero que necesite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-i1-GGUF
- Modelo base: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-UNCENSORED-BF16-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
