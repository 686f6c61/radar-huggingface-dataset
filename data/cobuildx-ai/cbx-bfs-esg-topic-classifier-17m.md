# CobuildX-AI/cbx-bfs-esg-topic-classifier-17M

## Resumen

cbx-bfs-esg-topic-classifier-17M es un clasificador de texto en ingles especializado en tematica ESG (ambiental, social y de gobernanza), desarrollado por CobuildX-AI. Recibe un pasaje de prosa —un parrafo de memoria anual, una declaracion proxy, una nota de prensa regulatoria o una noticia financiera— y devuelve tres salidas: el conjunto de temas ESG que el pasaje trata de forma sustantiva (hasta 15 posibles), el tema principal y la orientacion del pasaje (adverso, positivo, neutro o mixto).

El modelo parte del encoder Ettin de 17M de parametros (jhu-clsp/ettin-encoder-17m) y anade tres cabezas de clasificacion. Con 16.806.435 parametros reales y un repositorio de 0,1 GB, esta pensado para inferencia de bajo coste en CPU o GPU, con un contexto maximo de 512 tokens. Resulta relevante para equipos que necesitan etiquetar grandes volumenes de documentos financieros y regulatorios sin depender de modelos generativos grandes ni de APIs externas.

La version publicada se complementa con una variante de 68M parametros del mismo autor. La licencia es Apache-2.0 y el modelo esta disponible unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin, base jhu-clsp/ettin-encoder-17m) con tres cabezas de clasificacion |
| Parametros totales | 16.806.435 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (el texto mas largo se trunca) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo Ettin de 17M de parametros con tres cabezas: una multi-etiqueta para los 15 temas ESG, una de tema principal y una de orientacion (adverso, positivo, neutro, mixto). El umbral por defecto de la cabeza multi-etiqueta es 0,63, ajustado sobre validacion para micro F1; es configurable para priorizar recall o precision. La implementacion carga el checkpoint sobre `meta` y asigna los pesos en CPU antes de mover el modelo al dispositivo elegido. Se leen como maximo 512 tokens y el pipeline devuelve un indicador `truncated` cuando el pasaje excede esa longitud.

El entrenamiento uso 12.030 pasajes para entrenamiento y validacion: 10.870 pasajes reales en ingles de 2019 a 2026 (presentaciones 10-K, 20-F y proxy de unas 1.200 empresas en SEC EDGAR, comunicados del Departamento de Justicia, la SEC, la Reserva Federal y la FDIC de EE. UU., GOV.UK y la Comision Europea) mas 1.160 pasajes generados con nombres inventados para temas con pocos ejemplos y negativos dificiles. En la mitad de los pasajes de entrenamiento se enmascararon nombres de agencias y tribunales; aplicar ese enmascaramiento en test cambia el micro F1 en 0,001, lo que indica que el modelo no depende de esas entidades. Las etiquetas siguen una guia de anotacion escrita (la model card la menciona pero no se detalla en la informacion disponible). No se indica en la informacion disponible si hubo RLHF, DPO u otra fase de alineacion.

## Capacidades

- Clasificacion multi-etiqueta de tematica ESG sobre 15 categorias: cinco ambientales (E01-E05), seis sociales (S01-S06) y cuatro de gobernanza (G01-G04).
- Identificacion del tema principal del pasaje, con la etiqueta `N00` cuando no hay tema.
- Clasificacion de orientacion: `adverse` (danos, infracciones, alegaciones, sanciones), `positive` (medidas o resultados concretos), `neutral` (politicas, declaraciones de riesgo, normativa explicada) y `mixed`.
- Distincion entre mencionar un tema y tratarlo de forma sustantiva: un tema solo se activa si el pasaje dice algo relevante sobre el.
- Procesamiento por lotes: `classify` acepta una lista de pasajes ademas de un unico texto.
- Umbral de decision ajustable para equilibrar precision y recall.
- Inferencia en CPU o GPU.
- No soporta tool calling, agentes, vision ni audio; es un modelo de extraccion de caracteristicas y clasificacion, no generativo.

## Casos de uso

- Cribado de memorias anuales y presentaciones 10-K: dividir el documento en parrafos y clasificar cada uno con el modelo para construir un mapa de temas ESG por empresa y ejercicio, aprovechando que el entrenamiento incluyo presentaciones 10-K, 20-F y proxy de unas 1.200 companias.
- Monitorizacion de comunicados regulatorios: procesar las notas de prensa del Departamento de Justicia, la SEC, la Reserva Federal, la FDIC, GOV.UK o la Comision Europea y detectar automaticamente eventos adversos (sanciones, infracciones) frente a medidas positivas, con la etiqueta de orientacion como filtro de alerta.
- Analisis de riesgo de contraparte en credito: clasificar notas de credito y pasajes de informes financieros para identificar exposiciones a temas como emisiones (E01), seguridad de producto (S04) o corrupcion (G02) antes de conceder financiacion.
- Deteccion de greenwashing: combinar la orientacion `neutral` o `positive` con la ausencia de temas sustantivos en pasajes que solo nombran conceptos ESG, y revisar los casos de integridad de reporting (G03) para senalar posibles afirmaciones sin respaldo.
- Enriquecimiento de bases de datos documentales: etiquetar grandes volumenes de texto con 15 temas y una orientacion para habilitar busquedas facetadas y paneles de seguimiento ESG, con un coste de inferencia bajo al ser un modelo de 17M de parametros.
- Investigacion academica y periodismo de datos: clasificar corpus de comunicados y noticias regulatorias de 2019 a 2026 para estudiar la evolucion de la divulgacion ESG por sector o jurisdiccion, con la ventaja de que el modelo corre en CPU y no requiere servicios externos.
- Filtrado previo en pipelines de analisis: usar el clasificador como primera etapa barata que descarte pasajes irrelevantes antes de enviarlos a un modelo mayor o a un revisor humano, gracias a la salida `N00` para pasajes sin tema.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. El conjunto principal son empresas no vistas en entrenamiento y comunicados de agencias de 2025-2026 (1.761 pasajes); el segundo son dos reguladores nunca vistos en entrenamiento (autoridad de competencia del Reino Unido y agencia de seguridad de producto de EE. UU., 363 pasajes); el tercero es texto de reglas del Federal Register de EE. UU. (439 pasajes). Se incluye como referencia una regresion logistica con TF-IDF entrenada con los mismos datos.

| Conjunto de test | Micro F1 | Macro F1 | Falsa alarma | Precision tema principal | Precision orientacion | TF-IDF micro F1 |
|---|---:|---:|---:|---:|---:|---:|
| Empresas reservadas y comunicados 2025-2026 (1.761) | 0,799 | 0,790 | 0,103 | 0,847 | 0,916 | 0,810 |
| Dos reguladores no vistos (363) | 0,695 | 0,557 | 0,449 | 0,614 | 0,573 | 0,619 |
| Reglas del Federal Register (439) | 0,664 | 0,633 | 0,174 | 0,676 | 0,950 | 0,705 |

F1 por tema en el conjunto principal: E01 0,772; E02 0,769; E03 0,859; E04 0,861; E05 0,766; S01 0,731; S02 0,824; S03 0,740; S04 0,857; S05 0,869; S06 0,800; G01 0,794; G02 0,771; G03 0,739; G04 0,692.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 16,8M de parametros en fp32 el modelo ocupa aproximadamente 67 MB, y en fp16 unos 34 MB, sin contar activaciones ni el tokenizador.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no necesita A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada son suficientes.
- Cabe en cualquier GPU de consumo y en CPU. La model card indica explicitamente que funciona en CPU o GPU.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference y endpoints compatibles segun los tags del repositorio. Tambien es viable exportarlo a ONNX para servir en CPU, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no se publican cifras en la informacion disponible. Por el tamano del modelo y el limite de 512 tokens, se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-bfs-esg-topic-classifier-17M | 16,8M | 512 tokens | Clasificacion ESG multi-etiqueta + orientacion | Apache-2.0 | Hugging Face |
| cbx-bfs-esg-topic-classifier-68M (mismo autor) | 68M (segun model card) | no disponible | Misma tarea, mayor tamano | no disponible | Hugging Face (mencionado) |
| TF-IDF + regresion logistica (referencia de la model card) | no aplica | no aplica | Clasificacion multi-etiqueta clasica | no aplica | Entrenable con los mismos datos |

No se dispone en la informacion proporcionada de otros clasificadores ESG comparables de terceros con parametros y contexto documentados.

## Limitaciones y advertencias

- Solo procesa ingles; no se ha entrenado ni evaluado en otros idiomas.
- Limite de 512 tokens: los documentos largos deben dividirse en parrafos. El modelo marca `truncated` cuando corta texto.
- No esta entrenado con tablas, figuras, encabezados ni listas de numeros; ese tipo de contenido queda fuera de su dominio.
- Rendimiento degradado en generos y dominios no vistos: en los dos reguladores no vistos el micro F1 cae a 0,695 y la falsa alarma sube a 0,449, y la precision de orientacion baja a 0,573. En reglas del Federal Register el micro F1 es 0,664.
- Riesgo de falsos positivos en pasajes que solo mencionan un tema sin tratarlo; el umbral de 0,63 se ajusto para micro F1 y puede requerir recalibracion segun el caso de uso.
- El tema con peor F1 es G04 (finanzas e inversion responsable, 0,692) y el conjunto de orientacion es mas fragil fuera del dominio de entrenamiento.
- No se documentan sesgos especificos en la informacion disponible; al entrenarse con documentos corporativos y regulatorios de EE. UU., Reino Unido y la UE, puede reflejar sesgos de esas fuentes y de la guia de anotacion.
- Licencia Apache-2.0: permite uso comercial, pero la model card remite a su seccion "Intended use and disclaimer", que no se detalla en la informacion disponible; conviene revisarla antes de desplegar en produccion.
- Es un modelo de clasificacion, no generativo: no produce explicaciones ni justifica sus etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-esg-topic-classifier-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
