# JustANormalTinkerer/hayai-ocr-v28-stage3

## Resumen

hayai-ocr-v28-stage3 es un modelo alojado en Hugging Face por el usuario JustANormalTinkerer, orientado por nomenclatura a tareas de reconocimiento optico de caracteres (OCR). Se distribuye en formato safetensors con 165.424.465 parametros totales segun los metadatos del Hub, lo que lo situa en la categoria de modelos de tamano medio (aproximadamente 165 millones de parametros) y con un peso de repositorio de 1,3 GB.

El modelo se publica con la etiqueta `custom_code`, lo que indica que su arquitectura requiere codigo personalizado para cargarse (habitualmente mediante `trust_remote_code=True` en la libreria Transformers). La denominacion "stage3" sugiere que forma parte de un proceso de entrenamiento por fases, aunque no se ha publicado informacion detallada sobre el pipeline.

Su relevancia actual es limitada pero identificable: es un modelo reciente (creado el 25 de diciembre de 2026 y actualizado el 29 de diciembre de 2026) con un numero de descargas bajo (35) y sin likes, lo que indica un proyecto en fase temprana o experimental sin validacion comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `custom_code`; requiere codigo personalizado) |
| Parametros totales | 165.424.465 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura en los metadatos disponibles. El tag `custom_code` indica que el modelo no utiliza una clase estandar de Transformers, por lo que su carga requiere la inclusion del codigo del repositorio. Con 165,4 millones de parametros, el modelo es compatible con arquitecturas transformer de tamano medio o con arquitecturas especializadas para vision (como detectores o reconocedores OCR basados en CNN + transformer).

Tampoco hay informacion sobre el proceso de entrenamiento: no se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La denominacion "stage3" sugiere multiples fases, pero no hay documentacion que lo confirme.

## Capacidades

- Reconocimiento optico de caracteres (inferido por el nombre del modelo, no confirmado por documentacion).
- No hay informacion publicada sobre soporte de tool calling, agentes, razonamiento multietapa o capacidades multilingues.
- No se confirma soporte de vision, audio ni modo thinking.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo se emplearia para extraer texto de imagenes de documentos, aunque la ausencia de benchmarks y de documentacion impide confirmar su precision en este escenario.
- Procesamiento de formularios: posible aplicacion en pipelines de extraccion de campos, pendiente de validacion con datos reales.
- Integracion en sistemas de archivo: un desarrollador podria integrarlo via `trust_remote_code` en una libreria Transformers para tareas de OCR, siempre que el codigo del repositorio sea auditado.
- Experimentacion e investigacion: su tamano (165M) permite pruebas en GPUs de gama media y sirve como base para experimentos academicos de OCR.
- Prototipado rapido: al ser un modelo pequeno en safetensors, puede cargarse rapido en entornos de desarrollo para pruebas puntuales.
- No se recomienda para casos de uso en produccion sin una evaluacion previa de precision, licencia y estabilidad del codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 165M de parametros en fp16, aproximadamente 0,33 GB solo de pesos; en fp32, unos 0,66 GB. El overhead de activaciones y de la arquitectura personalizada es desconocido.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM deberia poder cargar el modelo en fp16 (p. ej. GTX 1650, RTX 3060, RTX 4090). No hay datos de rendimiento en A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de modelos recientes, dado el tamano reducido.
- Opciones de despliegue: no disponible documentacion de soporte en vLLM, llama.cpp, Ollama o TGI; el tag `custom_code` indica que la carga se realizara previsiblemente mediante Transformers con codigo remoto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable: el modelo carece de benchmarks publicados, licencia definida y documentacion de arquitectura. Alternativas genericas de OCR disponibles en el ecosistema abierto (como modelos basados en PaddleOCR, TrOCR o Donut) no se pueden comparar numericamente sin datos de rendimiento del modelo evaluado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayai-ocr-v28-stage3 | 165,4M | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas OCR compara bles | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de licencia publicada: no es posible determinar si se permite uso comercial, modificacion o redistribucion. El uso en produccion es arriesgado sin aclaracion del autor.
- Sin documentacion de arquitectura, idiomas soportados ni datos de entrenamiento: no se puede evaluar sesgos, cobertura linguistica ni calidad del dataset.
- El tag `custom_code` implica que cargar el modelo ejecuta codigo arbitrario del repositorio; debe auditarse antes de su uso en entornos sensibles.
- Riesgo de alucinacion y de errores de reconocimiento inherente a cualquier modelo OCR, agravado por la falta de benchmarks.
- Numero de descargas bajo (35) y cero likes: sin validacion comunitaria que respalde el rendimiento.
- Modelo reciente y en fase temprana ("stage3"), susceptible de cambios o retirada.
- No hay informacion sobre longitud de contexto, cuantizacion ni compatibilidad con frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v28-stage3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
