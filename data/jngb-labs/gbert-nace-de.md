# jngb-labs/gbert-nace-de

## Resumen

gbert-nace-de es un modelo de clasificación de texto en alemán desarrollado por jngb-labs que asigna un código de actividad económica NACE Rev. 2.1 (en Alemania, WZ 2025) a partir del objeto social (*Unternehmensgegenstand*) de una empresa registrado en el Registro Mercantil alemán (*Handelsregister*). El modelo resuelve un problema concreto de acceso a datos: en Alemania el código oficial de actividad económica de cada empresa no es público por secreto estadístico, mientras que el objeto social sí lo es como texto libre.

El modelo se construye mediante destilación sobre deepset/gbert-base, un transformer BERT de 110,4 millones de parámetros, y se distribuye con licencia MIT. Su relevancia práctica radica en que ofrece una estimación abierta y reproducible de la clasificación sectorial, con tasas de acierto declaradas por el autor para cuatro niveles de granularidad de la taxonomía NACE, lo que permite filtrar, contar y analizar empresas alemanas por sector sin depender de proveedores comerciales de datos.

El contexto de uso es específico: textos de objeto social de empresas alemanas (media de 185 caracteres, con fórmulas jurídicas habituales), en un único idioma (alemán), con una ventana de contexto heredada de gbert-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base), destilado desde deepset/gbert-base |
| Parametros totales | 110.395.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no declaradas por el autor) |
| Idiomas soportados | Alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de deepset/gbert-base, un transformer encoder tipo BERT con 110,4 millones de parámetros, adaptado a clasificación de texto multi-etiqueta jerárquica sobre la taxonomía NACE Rev. 2.1 / WZ 2025 (secciones de 22 letras, divisiones de 2 dígitos, grupos de 3 dígitos y clases de 4 dígitos). El entrenamiento se realizó por destilación, según indica la etiqueta `distillation` de la model card, pero no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino adicionales (RLHF/DPO no aplica en un modelo de clasificación) ni los hiperparámetros del proceso.

La innovación técnica más destacable es el propio planteamiento del problema: convertir un texto jurídico libre y heterogéneo (el objeto social redactado por notarios) en una etiqueta estructurada de una taxonomía oficial, con métricas declaradas para cuatro niveles de granularidad. El modelo está preparado para despliegue con text-embeddings-inference y es compatible con endpoints.

## Capacidades

- Clasificación de texto en alemán: asigna códigos NACE Rev. 2.1 / WZ 2025 a partir de descripciones de actividad empresarial.
- Predicción jerárquica en cuatro niveles: sección (22 letras), división (2 dígitos), grupo (3 dígitos) y clase (4 dígitos).
- Procesamiento de textos de objeto social del Registro Mercantil alemán, incluidos textos con fórmulas jurídicas habituales ("sowie alle damit zusammenhängenden Geschäfte").
- No dispone de generación de texto, razonamiento conversacional, tool calling, capacidades de agente, visión, audio ni modo de pensamiento (etiquetas think no mencionadas).
- Capacidad multilingüe: solo alemán.

## Casos de uso

- Análisis sectorial de empresas alemanas: clasificar en lote los objetos sociales extraídos del portal handelsregister.de (documentos AD o SI en XML) para contar cuántas empresas hay por sector, por ejemplo cuántas panaderías o fabricantes de maquinaria operan en una región, usando la salida a nivel de división o grupo.
- Enriquecimiento de bases de datos comerciales: añadir un código WZ 2025 estimado a registros de empresas que solo contienen el texto del objeto social, con la tasa de acierto declarada como referencia de calidad para decidir si se usa como filtro o como campo informativo.
- Filtrado y búsqueda de proveedores: seleccionar empresas de un sector concreto (por ejemplo, comercio minorista de productos sanitarios, código 47.74) a partir de un volcado del registro, sin comprar códigos a un proveedor de datos.
- Investigación económica y estudios de mercado: construir muestras sectoriales reproducibles a partir de datos públicos del Handelsregister, documentando el error de clasificación por nivel jerárquico (0,824 en sección frente a 0,626 en clase).
- Detección de empresas holding y sociedades patrimoniales: identificar objetos sociales del tipo "Erwerb, Halten und Verwalten von Beteiligungen" (código 64.21) para separar sociedades de tenencia de empresas operativas.
- Preprocesado para pipelines de compliance o KYC: asignar un sector preliminar a empresas nuevas o poco documentadas a partir de su objeto social registral, como señal previa a una revisión manual.
- Automatización de altas en sistemas internos: en un CRM o ERP, sugerir el código de actividad al dar de alta una empresa alemana a partir del texto copiado del registro, con revisión humana en los niveles de grupo y clase.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy, sección (22 letras) | 0,824 |
| Accuracy, división (2 dígitos) | 0,753 |
| Accuracy, grupo (3 dígitos) | 0,668 |
| Accuracy, clase (4 dígitos) | 0,626 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 110,4 millones de parámetros; en fp32 ocupa aproximadamente 0,44 GB de pesos y en fp16 aproximadamente 0,22 GB, más el overhead de activaciones y del tokenizador. El tamaño del repositorio es de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; cabe holgadamente en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna y también en CPU para cargas por lotes.
- Opciones de despliegue: transformers, text-embeddings-inference (compatible con endpoints), y en general cualquier runtime que soporte safetensors y BERT; no se declaran conversiones a GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gbert-nace-de | 110,4 M | No disponible | Clasificación NACE/WZ 2025 en alemán | MIT | Hugging Face (jngb-labs) |
| deepset/gbert-base | 110,4 M | No disponible | Modelo base BERT alemán (encoder) | MIT | Hugging Face (deepset) |
| Modelos de clasificación sectorial comerciales | No disponible | No disponible | Asignación de códigos de actividad | Propietaria | Proveedores de datos (de pago) |

gbert-nace-de es un ajuste específico de deepset/gbert-base para una tarea concreta; frente al modelo base, aporta la cabeza de clasificación y las métricas de la tarea, mientras que el modelo base es un encoder genérico sin capacidad de clasificación sectorial. No se dispone de datos públicos de otros modelos comparables en la misma tarea.

## Limitaciones y advertencias

- Es una estimación abierta, no el código oficial: en Alemania el código de actividad económica no es público por secreto estadístico y el Registro Mercantil no lo contiene; el modelo infiere el código a partir del texto del objeto social.
- El objeto social describe lo que la empresa está autorizada a hacer, que no siempre coincide con lo que hace en la práctica.
- Precisión limitada en los niveles más finos: el accuracy declarado baja de 0,824 en sección a 0,626 en clase de 4 dígitos, por lo que los niveles de grupo y clase requieren revisión humana en usos críticos.
- Solo alemán: no soporta otros idiomas ni textos fuera del dominio del Registro Mercantil alemán.
- Riesgo de alucinación en el sentido de asignar un código plausible pero incorrecto cuando el objeto social es ambiguo, muy genérico o contiene múltiples actividades.
- Sesgos potenciales derivados del corpus de entrenamiento (empresas registradas en Alemania, redacción notarial típica) no cuantificados en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero el autor no ofrece garantías sobre la exactitud de las clasificaciones.
- No se declaran cuantizaciones ni formatos alternativos a safetensors, lo que limita su uso en entornos que solo admiten GGUF.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/jngb-labs/gbert-nace-de
- Modelo base: https://huggingface.co/deepset/gbert-base
- Portal del Registro Mercantil alemán: https://www.handelsregister.de
- Portal Unternehmensregister: https://www.unternehmensregister.de
- Statistikregistergesetz: https://www.gesetze-im-internet.de/statregg/BJNR130010998.html
- § 16 Bundesstatistikgesetz: https://www.gesetze-im-internet.de/bstatg_1987/__16.html
- § 3 GmbHG: https://www.gesetze-im-internet.de/gmbhg/__3.html
- § 23 AktG: https://www.gesetze-im-internet.de/aktg/__23.html
- § 10 GmbHG: https://www.gesetze-im-internet.de/gmbhg/__10.html
- § 43 Handelsregisterverordnung: https://www.gesetze-im-internet.de/hdlregvfg/__43.html
