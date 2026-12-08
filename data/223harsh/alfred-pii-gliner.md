# 223Harsh/alfred-pii-gliner

## Resumen

ALFRED PII GLiNER es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en textos del sector bancario y financiero. Lo desarrolla el usuario 223Harsh como parte de ALFRED (Agentic Ledger For Regulated Enterprise Decisions), un proyecto presentado en el hackathon GDG "Agentic AI in companies" de Turin en noviembre de 2026. Se construye mediante fine-tuning del modelo base urchade/gliner_multi_pii-v1, un GLiNER multilingue orientado a PII, y anade especializacion en formatos regulatorios italianos como el codice fiscale, la partita IVA, el IBAN o documentos de identidad.

El modelo resuelve un problema concreto: la deteccion de PII en documentacion bancaria italiana y en ingles antes de que el texto llegue a un LLM, de modo que se pueda aplicar pseudonimizacion conforme al RGPD. Su enfoque combina el modelo neuronal con reglas deterministas (validacion mod-97 de IBAN, checksum del codice fiscale, algoritmo de Luhn para tarjetas, validacion de CAP, etc.), lo que eleva la recall de caracteres hasta el 100% en documentos bancarios sinteticos retenidos y al 96,1% en formatos bancarios dificiles.

Es relevante ahora porque la mayoria de soluciones de anonimizacion dependen de servicios en la nube, mientras que este modelo esta disenado para ejecutarse en local sobre CPU (unos 24 ms por documento), con licencia Apache-2.0 y pesos publicos. Eso lo hace adecuado para entornos regulados donde los datos no pueden salir de la infraestructura del banco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot basado en transformer encoder, token-classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch (libreria gliner); tamano del repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLiNER del modelo base urchade/gliner_multi_pii-v1: un encoder transformer que realiza clasificacion de tokens condicionada por las etiquetas de entidad proporcionadas en tiempo de inferencia, lo que permite definir dinamicamente el conjunto de tipos de PII a detectar sin reentrenar. El fine-tuning se realizo sobre 4.000 documentos bancarios italianos sinteticos (clientes ficticios generados con Faker) mas 3.000 filas del dataset publico gretelai/synthetic_pii_finance_multilingual (Apache-2.0).

Las etiquetas entrenadas son: person, tax code (codice fiscale), VAT number (partita IVA), IBAN, card number, email, phone, address, date of birth, identity document number, customer id y loan id. No se menciona en la informacion disponible el uso de RLHF, DPO ni el numero total de tokens de entrenamiento. La innovacion principal no esta en la arquitectura sino en el pipeline: el modelo se combina con reglas deterministas (IBAN mod-97, codice fiscale, P.IVA, CIE, direcciones con CAP, Luhn, terminos de salud) que se ejecutan antes de que ningun LLM vea el texto, lo que incrementa la recall y reduce falsos negativos en formatos regulatorios.

## Capacidades

- Deteccion de entidades PII en texto: personas, codigo fiscal, numero de IVA, IBAN, numeros de tarjeta, email, telefono, direccion, fecha de nacimiento, numero de documento de identidad, ID de cliente e ID de prestamo.
- Clasificacion de tokens condicionada por etiquetas: permite especificar en inferencia que tipos de entidad buscar (zero-shot sobre el conjunto de etiquetas).
- Soporte bilingue ingles e italiano, con especial enfasis en formatos regulatorios italianos.
- Integracion con reglas deterministas de validacion (mod-97, Luhn, checksums) para reforzar la deteccion.
- Ejecucion en CPU con latencia aproximada de 24 ms por documento, apta para pipelines previos a LLM.
- Capacidad de ensemble con openai/privacy-filter para maximizar recall en formatos desconocidos.
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Preprocesamiento de documentos bancarios antes de un LLM: el modelo detecta IBAN, codice fiscale, partita IVA y numeros de tarjeta en contratos y extractos, permitiendo pseudonimizar el texto antes de enviarlo a un modelo generativo, con latencia de ~24 ms por documento en CPU.
- Cumplimiento del RGPD en pipelines internos: al ejecutarse on-prem y con licencia Apache-2.0, permite anonimizar o pseudonimizar datos personales sin sacarlos de la infraestructura del banco, manteniendo el mapeo en una boveda protegida.
- Atencion al cliente automatizada: integrado como filtro previo en un chatbot bancario, redacta PII de las conversaciones multi-turno antes de que el historial se almacene o se procese por un LLM.
- Enmascarado de logs y trazas de aplicaciones: se puede aplicar sobre registros de sistemas financieros para eliminar identificadores de cliente, emails y telefonos antes de enviarlos a herramientas de observabilidad o soporte.
- Procesamiento de documentacion de prestamos: detecta loan id, customer id y datos personales en expedientes de credito, facilitando la pseudonimizacion de expedientes para analisis interno o auditoria.
- Generacion de datasets sinteticos anonimizados: combinado con las reglas deterministas, permite construir corpus de entrenamiento o evaluacion libres de PII real a partir de documentos bancarios.
- Validacion de formularios y onboarding digital: deteccion de IBAN o codice fiscale mal formados mediante la combinacion de modelo y checksums, como paso de control de calidad en la captura de datos.

## Benchmarks y rendimiento

Resultados de recall de caracteres de PII publicados en la model card (modelo + reglas frente a GLiNER base y OpenAI privacy-filter):

| Conjunto de evaluacion | GLiNER base | Este modelo | OpenAI privacy-filter |
|---|---|---|---|
| Documentos bancarios sinteticos retenidos (600) | 82,0% | 100% | 94,2% |
| Formatos bancarios dificiles (600) | 78,2% | 96,1% | 94,2% |
| Gretel finance test, fuera de distribucion (400) | 86,8% | 93,0% | 68,6% |
| Nemotron-PII finance (400) | 75,1% | 73,9% | 94,7% |
| ai4privacy it (300, solo evaluacion) | 80,3% | 82,0% | 95,6% |
| ai4privacy en (300, solo evaluacion) | 79,9% | 81,4% | 95,2% |

Segun la model card, el ensemble con openai/privacy-filter (desactivando fechas y URLs) alcanza un recall de 96,7-99,6% en todos los conjuntos anteriores. No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un NER especializado y no un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,2 GB en precision completa, por lo que en FP16 requeriria alrededor de 2,4 GB y en cuantizacion de 8 bits aproximadamente 1,2 GB (estimacion a partir del tamano del repo, no confirmada por el autor).
- GPU recomendadas: no especificadas; el autor indica que el modelo se ejecuta en CPU en produccion (unos 24 ms por documento), por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, cualquier GPU con al menos 4 GB de VRAM deberia poder cargarlo en FP16, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: libreria gliner (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 24 ms por documento en CPU segun la model card; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Enfoque | Licencia | Recall destacado |
|---|---|---|---|---|---|
| 223Harsh/alfred-pii-gliner | GLiNER + reglas | en, it | PII bancaria con checksums | Apache-2.0 | 100% en docs sinteticos retenidos |
| urchade/gliner_multi_pii-v1 | GLiNER | multilingue | PII general | no disponible en la informacion | 82,0% en docs sinteticos retenidos |
| openai/privacy-filter | Filtro de privacidad | en, it (evaluado) | PII general | no disponible en la informacion | 94,2-95,6% en varios conjuntos |

El modelo supera al GLiNER base en todos los conjuntos evaluados y mejora a OpenAI privacy-filter en el conjunto fuera de distribucion de Gretel finance (93,0% frente a 68,6%), aunque queda por debajo en Nemotron-PII finance (73,9% frente a 94,7%) y en ai4privacy. El autor recomienda el ensemble de ambos para maximizar recall.

## Limitaciones y advertencias

- La pseudonimizacion no equivale a anonimizacion: el mapeo debe guardarse en una boveda protegida y las salidas siguen siendo datos personales bajo el RGPD.
- El rendimiento cae en conjuntos fuera de dominio: 73,9% en Nemotron-PII finance y 82,0% en ai4privacy italiano, por debajo de alternativas como OpenAI privacy-filter en esos casos.
- Entrenado principalmente con datos sinteticos (Faker) y un dataset publico; puede no generalizar bien a formatos reales no vistos.
- Soporte limitado a ingles e italiano; no se declaran otros idiomas.
- No se dispone de informacion sobre sesgos, longitud de contexto maxima ni cuantizaciones soportadas.
- La licencia Apache-2.0 permite uso comercial, pero el cumplimiento normativo (RGPD, secreto bancario) es responsabilidad del desplegador.
- Riesgo de alucinacion de entidades: como cualquier NER, puede generar falsos positivos, especialmente con umbrales de confianza bajos (el ejemplo usa threshold=0.3).
- El modelo forma parte de un proyecto de hackathon; la demo ya no esta alojada y debe ejecutarse localmente desde el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/223Harsh/alfred-pii-gliner
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Repositorio del proyecto ALFRED (codigo, scripts de evaluacion y arena de red-team): https://github.com/Harsh223/alfred
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo OpenAI privacy-filter (mencionado para ensemble): https://huggingface.co/openai/privacy-filter
