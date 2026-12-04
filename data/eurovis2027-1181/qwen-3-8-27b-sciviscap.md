# EuroVis2027-1181/Qwen-3.8-27B-SciVisCap

## Resumen

Qwen-3.8-27B-SciVisCap es un adaptador LoRA publicado por el usuario EuroVis2027-1181 sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es especializar un modelo multimodal de tipo image-text-to-text en la generacion de pies de figura (captioning) de visualizaciones cientificas (SciVis), es decir, graficos, diagramas de flujo, mapas de calor, renders volumetricos y figuras similares propias de articulos de investigacion.

El adaptador se entrena sobre el dataset SciVisCap, tambien publicado por el mismo autor, y esta pensado para integrarse en flujos de trabajo academicos donde se necesita describir figuras de forma automatica y consistente con la terminologia de la visualizacion cientifica. Al ser un adaptador PEFT (LoRA con rango 8 y alpha 32), no contiene los pesos completos del modelo: requiere cargar Qwen3.8-27B por separado y aplicar el adaptador encima.

La relevancia actual del modelo es limitada pero concreta: no compite en capacidades generales, sino que demuestra un caso de especializacion estrecha mediante LoRA sobre un modelo grande. Su repo ocupa 0,3 GB, coherente con un adaptador de bajo rango, y se distribuye bajo licencia Apache 2.0. No hay informacion publica sobre benchmarks, idiomas soportados ni evaluacion cuantitativa del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,3 GB; el modelo base Qwen3.8-27B no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia usada en entrenamiento; el contexto del modelo base no se especifica) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text. La arquitectura concreta del modelo base (transformer denso o MoE, mecanismo de atencion, encoder visual) no se detalla en la informacion disponible. El adaptador es un LoRA de rango 8 y alpha 32, lo que implica una actualizacion de bajo rango sobre las capas del modelo base, con un factor de escala efectivo de 4 (alpha/rango).

El entrenamiento se realizo durante 3 epocas sobre el dataset SciVisCap, con batch size 8, learning rate 1e-4 con schedule coseno y warmup ratio 0.1, longitud maxima de secuencia de 8.192 tokens y mediante la libreria Unsloth. No se especifica el numero de ejemplos del dataset, la composicion exacta ni si hubo etapas de RLHF o DPO. Tampoco se indica que modulos del modelo base se adaptaron (q_proj, v_proj, etc.) ni si se congelo el encoder visual.

## Capacidades

- Generacion de pies de figura para visualizaciones cientificas: descripcion de graficos, diagramas, mapas de calor y figuras de articulos.
- Entrada image-text-to-text: acepta imagenes junto con instrucciones textuales para producir descripciones.
- Conversacion multi-turno: el pipeline declarado es conversacional, aunque no se documenta la calidad en dialogos largos.
- Especializacion en terminologia de visualizacion cientifica derivada del dataset SciVisCap.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas o codigo para este adaptador.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion automatica de pies de figura en articulos cientificos: el adaptador puede recibir la imagen de una figura y producir un caption con vocabulario de SciVis, reduciendo el trabajo manual en la redaccion de papers.
- Indexacion y busqueda de figuras en repositorios academicos: generar descripciones textuales de figuras permite construir indices semánticos sobre bibliotecas de imagenes cientificas.
- Accesibilidad de publicaciones: producir texto alternativo para figuras de articulos, ayudando a cumplir requisitos de accesibilidad en revistas y plataformas.
- Revision asistida de manuscritos: comprobar de forma automatica si el pie de figura describe adecuadamente el contenido visual, marcando discrepancias para revision humana.
- Catalogacion de paneles de conferencias: describir figuras de posters y presentaciones para generar resumenes o material promocional.
- Docencia y materiales didacticos: generar explicaciones de graficos y diagramas para apuntes o cursos de visualizacion de datos.
- Preprocesado de datasets multimodales: usar el adaptador para etiquetar figuras cientificas a gran escala antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB y puede cargarse en cualquier equipo que ya ejecute el modelo base.
- El requisito real lo marca Qwen3.8-27B: con 27.000 millones de parametros, en FP16 necesita aproximadamente 54 GB de VRAM solo para pesos, mas memoria para el encoder visual y el KV cache.
- En cuantizacion de 8 bits, la estimacion ronda los 27-30 GB de VRAM; en 4 bits, alrededor de 14-16 GB, lo que podria permitir su ejecucion en una RTX 4090 (24 GB) con cuantizacion agresiva.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o dos RTX 4090 para configuraciones intermedias.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre transformers; para servicio en produccion puede combinarse con vLLM o TGI si soportan el modelo base y la carga de adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-3.8-27B-SciVisCap | Adaptador LoRA sobre 27B | 8.192 tokens (entrenamiento) | Captioning de figuras SciVis | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.8-27B (base) | 27B | No disponible | Multimodal general | No disponible en la informacion | Hugging Face |
| Alternativas de captioning cientifico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de captioning de visualizacion cientifica en la documentacion proporcionada.

## Limitaciones y advertencias

- Adaptador muy especializado: su rendimiento fuera del dominio de figuras SciVis probablemente degrada las capacidades generales del modelo base; no se ha evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta justificar su uso en produccion.
- Cero descargas y publicacion reciente (diciembre de 2026): no hay validacion por parte de la comunidad.
- El modelo base Qwen3.8-27B no esta descrito en detalle en la informacion disponible, por lo que se desconocen sus sesgos y limitaciones heredadas.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano.
- Riesgo de alucinacion en la descripcion de figuras: los modelos de captioning pueden inventar elementos no presentes en la imagen, especialmente con graficos complejos.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base Qwen3.8-27B antes de desplegarlo en produccion.
- Longitud de contexto de entrenamiento limitada a 8.192 tokens: figuras con descripciones muy largas o prompts extensos pueden truncarse.
- No se documenta el dataset SciVisCap en detalle (tamano, procedencia, posibles sesgos de dominio).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EuroVis2027-1181/Qwen-3.8-27B-SciVisCap
- Dataset SciVisCap: https://huggingface.co/datasets/EuroVis2027-1181/SciVisCap
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria Unsloth: https://github.com/unslothai/unsloth
