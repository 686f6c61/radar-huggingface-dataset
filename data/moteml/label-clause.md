# moteml/label-clause

## Resumen

MoteML label-clause 0.1.0 es un modelo especializado en extraccion de clausulas contractuales, concretamente las que determinan la finalizacion y renovacion de un contrato. Lo desarrolla MoteML y se distribuye como parte de la libreria `moteml` bajo licencia Apache 2.0. Su proposito es procesar carpetas de contratos en PDF o Word y generar una hoja con una fila por contrato y campo, indicando el valor extraido, una marca de confianza y los tres parrafos mas probables donde se encuentra la clausula, junto con sus paginas.

El modelo aborda un problema practico de revision legal: en lugar de que un revisor lea un contrato completo, el sistema le senala los tres parrafos candidatos. Los campos extraidos siguen las definiciones del dataset CUAD: Document Name, Parties, Agreement Date, Effective Date, Expiration Date, Renewal Term, Notice Period To Terminate Renewal, Termination For Convenience, Cap On Liability y Governing Law. Esta disenado para ejecutarse en CPU (etiqueta `cpu` en los tags) y procesa aproximadamente 30 paginas en 1,5 segundos por nucleo.

La relevancia actual radica en que automatiza una tarea repetitiva de revision contractual con un coste computacional muy bajo, sin necesidad de GPU, y con un enfoque transparente sobre sus limitaciones: el propio autor documenta que no alcanza su umbral de calidad predefinido (79,0% frente al 80% exigido) y que las marcas de confianza "sure" estan desactivadas en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la libreria `moteml`, orientado a extraccion de clausulas; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el modelo almacena hashes de sus caracteristicas de palabras, no texto) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo de extraccion basado en reglas o un hibrido). Se sabe que pertenece a la libreria `moteml`, que se ejecuta en CPU y que el fichero del modelo almacena hashes de sus caracteristicas de palabras en lugar del texto original, lo que sugiere un enfoque de representacion basado en features lexicas o hashing.

El entrenamiento se realizo sobre dos fuentes. La primera es CUAD v1 (Contract Understanding Atticus Dataset), con 408 contratos de entrenamiento etiquetados por abogados. La segunda son 73 contratos publicos fuera de presentaciones SEC: 60 terminos de GSA schedule de proveedores y 13 contratos del condado de Cook (Illinois). Las etiquetas de estos 73 contratos provienen de dos modelos de IA (Gemini y Qwen, con Grok sustituyendo a Gemini en 14 contratos), conservandose solo donde ambos coincidian; en 12 contratos de CUAD etiquetados por abogados, esas marcas coincidentes resultaron correctas en aproximadamente el 85% de los casos. Los parrafos que repetian texto de test fueron eliminados.

## Capacidades

- Extraccion de clausulas contractuales relacionadas con renovacion y finalizacion de contratos.
- Procesamiento de contratos en PDF y Word (.docx): 37 de 37 PDFs leidos y 10 de 10 .docx publicos leidos en las pruebas.
- Extraccion de 10 campos definidos por CUAD: Document Name, Parties, Agreement Date, Effective Date, Expiration Date, Renewal Term, Notice Period To Terminate Renewal, Termination For Convenience, Cap On Liability y Governing Law.
- Localizacion de los tres parrafos mas probables que contienen cada clausula, con numero de pagina.
- Generacion de una hoja CSV con una fila por contrato y campo, incluyendo valor y marca de revision.
- Deteccion de PDFs escaneados sin capa de texto, marcandolos como "needs OCR".
- Ejecucion en CPU sin necesidad de GPU.
- Soporte de idioma ingles unicamente.

## Casos de uso

- Revision de renovaciones contractuales: el modelo identifica Renewal Term y Notice Period To Terminate Renewal en contratos de proveedores, permitiendo a un equipo legal revisar fechas de renovacion automatica sin leer el documento completo. Es adecuado porque reduce la lectura a tres parrafos por campo.
- Gestion de contratos con administraciones publicas: con un 75,8% de acierto entre los tres parrafos en contratos de ciudades y estados de EE. UU., el modelo sirve para triaje inicial de acuerdos de software y servicios publicos antes de revision humana.
- Analisis de terminos GSA de proveedores: con un 90,7% de acierto entre los tres parrafos en terminos GSA, es util para equipos de compras que revisan condiciones de proveedores tecnologicos.
- Extraccion de clausulas de responsabilidad: Cap On Liability alcanza un 91,9% de acierto en la localizacion de la clausula correcta entre los tres parrafos, lo que permite localizar rapidamente limites de responsabilidad en procesos de due diligence.
- Deteccion de terminacion por conveniencia: con un 81,1% de acierto, el modelo senala las clausulas que permiten a una parte resolver el contrato unilateralmente, util en evaluaciones de riesgo contractual.
- Clasificacion masiva de contratos en pipelines documentales: al procesar 30 paginas en 1,5 segundos por nucleo de CPU, puede integrarse en flujos de ingestion documental para clasificar y priorizar contratos antes de la revision legal.
- Identificacion de ley aplicable: Governing Law se extrae con un 65,5% de acierto end-to-end y un 93,1% de localizacion entre los tres parrafos, util para determinar jurisdiccion en carteras de contratos.

## Benchmarks y rendimiento

Evaluacion sobre 37 contratos publicos fuera de presentaciones SEC (23 acuerdos de ciudades y estados de EE. UU. y 14 terminos GSA de proveedores), etiquetados con definiciones CUAD y verificados por un segundo lector:

| Metrica | Resultado |
|---|---|
| Clausula correcta entre los 3 parrafos mostrados (10 campos) | 79,0% |
| Clausula correcta en el primer parrafo | 69,2% |
| Contratos de ciudades y estados (entre 3) | 75,8% |
| Terminos GSA de proveedores (entre 3) | 90,7% |
| Termination for convenience (entre 3) | 81,1% |
| Cap on liability (entre 3) | 91,9% |
| Valores marcados "sure" correctos | 86,4% (19 de 22) |

Rendimiento por campo (valor correcto end-to-end frente a reglas solas):

| Campo | Contratos con valor | Valor correcto end-to-end | Reglas solas | Marcados sure |
|---|---|---|---|---|
| Agreement Date | 11 | 0,0% | 63,6% | 0 (0 correctos) |
| Effective Date | 11 | 9,1% | 63,6% | 0 (0 correctos) |
| Expiration Date | 16 | 43,8% | 87,5% | 0 (0 correctos) |
| Renewal Term | 13 | 46,2% | 61,5% | 0 (0 correctos) |
| Notice Period To Terminate Renewal | 8 | 50,0% | 100,0% | 0 (0 correctos) |
| Governing Law | 29 | 65,5% | 69,0% | 22 (19 correctos) |

Localizacion de clausula por campo (37 contratos publicos):

| Campo | Contratos con la clausula | Primer parrafo | Entre 3 |
|---|---|---|---|
| Document Name | 35 | 37,1% | 62,9% |
| Parties | 35 | 71,4% | 82,9% |
| Agreement Date | 15 | 6,7% | 6,7% |
| Effective Date | 29 | 69,0% | 86,2% |
| Expiration Date | 32 | 75,0% | 93,8% |
| Renewal Term | 13 | 76,9% | 84,6% |
| Notice Period To Terminate Renewal | 9 | 100,0% | 100,0% |
| Termination For Convenience | 20 | 75,0% | 85,0% |
| Cap On Liability | 20 | 95,0% | 95,0% |
| Governing Law | 29 | 86,2% | 93,1% |

En los contratos de test de CUAD (presentaciones SEC, 101 leidos de sus PDFs), el parrafo correcto aparece primero en el 91,1% de los casos (la version solo-CUAD obtuvo 91,4%). En una primera comprobacion sobre el test de CUAD con distinta puntuacion, el RoBERTa-base de CUAD quedo primero con 87,0% frente a 85,3%, a 37 segundos por contrato frente a 0,03 segundos. En los 37 contratos publicos, el RoBERTa-base de CUAD encontro el primer parrafo en el 63,7% frente al 69,2% de este modelo. La version solo-CUAD de este modelo obtuvo 79,1% entre 3 y 65,2% en el primero sobre los mismos 37 contratos.

Metricas de lectura: 37 de 37 PDFs leidos; 94,8% de las clausulas etiquetadas mantenidas integras en un parrafo; 1,5 segundos por 30 paginas en un nucleo de CPU. Word: 10 de 10 .docx publicos leidos, 100,0% de encabezados y secciones numeradas inician un parrafo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU (etiqueta `cpu` en los tags del repositorio).
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en consumer GPU: no aplica, ya que el despliegue es en CPU.
- Opciones de despliegue: la libreria `moteml` mediante `pip install "moteml[contracts]"` y el comando `moteml run contract-renewals contracts/ --out renewals.csv`.
- Latencia y throughput: 1,5 segundos por 30 paginas en un nucleo de CPU; 0,03 segundos por contrato en la comparacion con RoBERTa-base de CUAD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (entre 3 parrafos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoteML label-clause 0.1.0 | no disponible | no disponible | 79,0% en 37 contratos publicos; 91,1% primer parrafo en test CUAD | Apache 2.0 | Hugging Face (`moteml/label-clause`) |
| CUAD RoBERTa-base | RoBERTa-base (no se detalla el numero exacto) | no disponible | 63,7% primer parrafo en 37 contratos publicos; 87,0% primer parrafo en test CUAD | no disponible en la informacion | no disponible en la informacion |
| Version solo-CUAD de MoteML label-clause | no disponible | no disponible | 79,1% entre 3 y 65,2% primer parrafo en 37 contratos publicos; 91,4% primer parrafo en test CUAD | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Los PDFs escaneados sin capa de texto se listan como "needs OCR"; esta version no incluye OCR (5 de 42 PDFs publicos del test).
- Las etiquetas provienen de Claude con definiciones CUAD, verificadas por un segundo lector independiente, no por abogados.
- Las fechas establecidas fuera del documento (por una orden de compra o una firma no presente en el texto) no pueden leerse; la clausula si se muestra.
- Agreement Date: en contratos fechados solo por sus firmas (la mayoria de contratos gubernamentales del test), la fecha esta en el bloque de firmas y el localizador de clausulas no la encuentra (6,7% entre los 3 parrafos en contratos de test que la tienen). La hoja indica en esa fila: "check this: read the signature block".
- Los PDFs cuya capa de texto no son palabras (codificacion de fuente rota) se listan como "needs OCR", igual que los escaneados.
- Las marcas "sure" estan desactivadas en esta version: en los contratos publicos, los valores marcados sure fueron correctos el 86,4% de las veces, por debajo del 90% que exige la release. Todas las celdas dicen "check this".
- El modelo no alcanza su umbral de calidad predefinido (79,0% frente al 80% exigido); se publica por decision del propietario con la razon indicada (Agreement Date).
- Solo soporta ingles.
- No es asesoramiento legal: la hoja senala clausulas a un revisor; una persona decide.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al usar el modelo debe acreditarse CUAD (CC BY 4.0, The Atticus Project).
- El modelo almacena hashes de sus caracteristicas de palabras, no texto; los ficheros de entrenamiento adicionales no se distribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-clause
- Dataset de benchmark: https://huggingface.co/datasets/moteml/contract-renewals-bench
- CUAD (Contract Understanding Atticus Dataset): https://www.atticusprojectai.org/cuad
- Referencia CUAD: Hendrycks et al. 2021 (citado en la model card)
