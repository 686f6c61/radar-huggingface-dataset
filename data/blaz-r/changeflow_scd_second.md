# blaz-r/changeflow_scd_second

## Resumen

Changeflow SCD Second es un modelo de deteccion de cambios (change detection) en imagenes de teledeteccion, publicado por el usuario blaz-r en Hugging Face. Forma parte del proyecto ChangeFlow, cuyo codigo y documentacion acompanan al modelo. El repositorio contiene pesos en formato safetensors con 323.692.445 parametros (aproximadamente 324 millones) y un tamano total de 1,4 GB. Por su naturaleza y tamano, se trata de un modelo de vision por computador orientado a comparar pares de imagenes de satelite o aereas y segmentar las zonas que han cambiado entre ambas.

El modelo se distribuye mediante la integracion PyTorchModelHubMixin de Hugging Face, lo que permite cargarlo directamente desde el Hub con codigo Python. La model card es minima: no incluye descripcion de la arquitectura, datos de entrenamiento, licencia ni idiomas, y solo enlaza al repositorio de GitHub, al paper (arXiv 2605.15375) y a la documentacion del proyecto. El pipeline no esta declarado en el Hub y el modelo acumula muy pocas descargas (4) y ningun "like" en el momento de la consulta, lo que sugiere una publicacion reciente o de nicho.

Su relevancia radica en el contexto de la teledeteccion aplicada: la deteccion automatica de cambios entre imagenes multitemporales es una tarea central para monitorizacion de cultivos, urbanismo, deforestacion o evaluacion de danos. Al estar integrado en un framework abierto (ChangeFlow) con paper asociado, resulta util para investigadores que quieran reproducir o extender el trabajo, aunque la ausencia de documentacion en la model card limita su evaluacion rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para deteccion de cambios; detalles en el paper arXiv 2605.15375) |
| Parametros totales | 323.692.445 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card. El modelo pertenece a la categoria de deteccion de cambios (change detection) en imagenes de teledeteccion, segun las etiquetas del repositorio (`change-detection`, `remote-sensing`). El numero de parametros (unos 324 millones) es compatible con una red neuronal convolucional profunda o un transformer de vision de tamano medio, pero no se confirma en la informacion proporcionada.

Tampoco se detallan los datos de entrenamiento (numero de imagenes, composicion del dataset, resolucion, regiones geograficas), ni si se emplearon tecnicas de aumento de datos, funciones de perdida especificas o ajuste fino. Toda esta informacion deberia consultarse en el paper asociado (https://arxiv.org/abs/2605.15375) y en la documentacion del proyecto (https://blaz-r.github.io/changeflow_cd/).

## Capacidades

- Deteccion de cambios en pares de imagenes de teledeteccion: el modelo compara dos imagenes de la misma zona en momentos distintos y produce una prediccion de las areas modificadas.
- Segmentacion binaria o multitemporal de cambios (la naturaleza exacta de la salida no se especifica en la model card).
- Integracion con el ecosistema Hugging Face mediante `PyTorchModelHubMixin`, lo que permite cargar el modelo con `from_pretrained`.
- Uso dentro del framework ChangeFlow, con codigo de referencia disponible en GitHub.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general, audio ni modo "thinking".
- No se documentan capacidades multilingues (es un modelo de vision).

## Casos de uso

- Monitorizacion de cultivos y agricultura de precision: comparando imagenes de satelite de distintas fechas, el modelo puede senalar parcelas que han cambiado de estado (cosecha, regadio, danos), lo que permite a las cooperativas priorizar inspecciones de campo.
- Deteccion de deforestacion y cambios de uso del suelo: a partir de pares de imagenes multitemporales, se pueden generar mapas de alerta temprana de perdida de cobertura vegetal para organismos ambientales.
- Planificacion y control urbanistico: comparar ortofotos de un municipio en dos anos para detectar nuevas construcciones o ampliaciones no declaradas, apoyando a las oficinas de disciplina urbanistica.
- Evaluacion de danos tras catastrofes: comparar imagenes previas y posteriores a un incendio, inundacion o terremoto para estimar la superficie afectada y priorizar la respuesta de emergencia.
- Gestion de infraestructuras lineales: monitorizacion de carreteras, vias ferreas o tendidos electricos mediante pares de imagenes para detectar cambios en el entorno (deslizamientos, nueva vegetacion, obras).
- Investigacion academica en teledeteccion: servir como linea base reproducible dentro del framework ChangeFlow para comparar nuevas tecnicas de deteccion de cambios, gracias al paper y al codigo publicados.
- Control de calidad en cartografia: deteccion de discrepancias entre actualizaciones sucesivas de un mapa base y la realidad observada en imagenes recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 323,7 millones de parametros en precision FP32, los pesos ocupan aproximadamente 1,3 GB; en FP16, unos 0,65 GB. A ello hay que sumar la memoria de activaciones, que depende de la resolucion de las imagenes de entrada y del tamano de lote.
- GPU recomendadas: una GPU de consumo con 8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070) deberia ser suficiente para inferencia en FP16 con lotes pequenos. Para lotes grandes o resoluciones altas, se recomienda RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, se puede cargar con la libreria `transformers`/`huggingface_hub` (via el mixin) o directamente con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con otros modelos de deteccion de cambios. La model card no incluye resultados de benchmarks ni referencias a modelos alternativos, y no se han identificado en la informacion proporcionada modelos comparables con los que contrastar parametros, contexto o rendimiento. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- La model card no documenta la licencia, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio de GitHub o el paper antes de usarlo en produccion.
- No se especifican sesgos conocidos; al tratarse de un modelo de teledeteccion, es probable que su rendimiento dependa de la region geografica, el sensor y la estacionalidad de los datos de entrenamiento, pero esto no esta confirmado.
- Riesgo de alucinacion en el sentido de falsos positivos o falsos negativos en la deteccion de cambios: sin benchmarks publicados no se puede cuantificar la fiabilidad.
- Limitaciones de contexto o idioma: no aplica en el sentido textual, pero se desconoce la resolucion de imagen soportada y el rango temporal entre pares de imagenes.
- El repositorio tiene muy pocas descargas y ningun "like", por lo que no hay evidencia de uso comunitario ni de validacion independiente.
- La ausencia de pipeline declarado en el Hub puede complicar la carga automatica con la API de `transformers`; sera necesario seguir la documentacion del proyecto ChangeFlow.
- No se documentan requisitos de preprocesado (normalizacion, recorte, alineacion de imagenes), lo que puede provocar errores si se usa sin seguir el codigo de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaz-r/changeflow_scd_second
- Codigo en GitHub: https://github.com/blaz-r/changeflow
- Paper: https://arxiv.org/abs/2605.15375
- Documentacion del proyecto: https://blaz-r.github.io/changeflow_cd/
- Documentacion de PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
