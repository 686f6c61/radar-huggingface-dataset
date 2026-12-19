# faceabdu11aahh/privymed-openmed-v2-onnx

## Resumen

PrivyMed detection model v2.0 (ONNX fp32) es un clasificador de tokens para deteccion de informacion personal identificable (PII) en textos de estilo clinico sinteticos, con una cabeza de clasificacion de 19 tipos. Lo desarrolla el autor faceabdu11aahh (proyecto PrivyMed) como fine-tuning de OpenMed-PII-SuperClinical-Small-44M-v1 de OpenMed Science, que a su vez deriva de microsoft/deberta-v3-small. El modelo se distribuye en formato ONNX fp32 y se ejecuta con ONNX Runtime sin necesidad de PyTorch.

El modelo aborda la desidentificacion de notas clinicas mediante etiquetado de entidades (NER) sobre 19 categorias: PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS, HOSPITAL, AGE, GOV_ID, FINANCIAL, VEHICLE, WEB, DEVICE_ID, LOCATION, OCCUPATION, EMPLOYER y GROUP. Se entrena exclusivamente con un corpus sintetico de notas clinicas de estilo pakistani e internacional, y se presenta como artefacto de investigacion y componente de deteccion del prototipo PrivyMed, que lo combina con reglas en un sistema hibrido denominado "v2 hybrid".

Su relevancia radica en que demuestra un flujo completo de desidentificacion clinica ligero (44M parametros, exportado a ONNX) con paridad de logits respecto a PyTorch, aunque con una advertencia explicita: no ha sido validado con datos de pacientes reales y no constituye una herramienta certificada de desidentificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder) con cabeza de clasificacion de tokens de 19 tipos |
| Parametros totales | 44M (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX); se probo int8 dinamico pero no se publico por calidad insuficiente |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.fp32.onnx`), mas `tokenizer.json`, `tokenizer_config.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de OpenMed-PII-SuperClinical-Small-44M-v1, cuyo backbone es microsoft/deberta-v3-small. La cabeza de clasificacion original se sustituyo por una nueva cabeza de 19 tipos de PII y se reentreno sobre un corpus completamente sintetico de notas clinicas de estilo pakistani e internacional generado por PrivyMed. El repositorio incluye `privymed_train_record.json` con la configuracion de entrenamiento y los hashes del dataset, y `privymed_onnx_record.json` con los SHA-256 de cada fichero y la verificacion de paridad de logits con PyTorch. No se incluye ningun dato de entrenamiento en el repositorio.

La exportacion a ONNX fp32 mantiene paridad span a span con PyTorch en las 900 notas de desarrollo (experimentos E-022 y E-023). Se evaluo tambien una version int8 dinamica, pero se descarto porque dejaba sin detectar el 1,08 % de los caracteres en dev, y no se publica. El sistema completo de PrivyMed combina este detector neuronal con reglas deterministas ("v2 hybrid") para reducir los identificadores no detectados.

## Capacidades

- Clasificacion de tokens (NER) para 19 tipos de PII en textos clinicos en ingles: PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS, HOSPITAL, AGE, GOV_ID, FINANCIAL, VEHICLE, WEB, DEVICE_ID, LOCATION, OCCUPATION, EMPLOYER y GROUP.
- Deteccion de identificadores especificos del contexto pakistani, como CNIC (documento nacional de identidad) y GOV_ID.
- Ejecucion con ONNX Runtime sin dependencia de PyTorch, lo que facilita el despliegue en entornos ligeros.
- Integracion con reglas deterministas en el sistema hibrido v2 para mejorar la cobertura de redaccion.
- Capacidad de redaccion (redaction) por defecto de los tipos configurados, con metricas de caracteres identificadores no detectados.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un clasificador de tokens.
- Soporte multilingue limitado al ingles; los nombres en escritura urdu y en roman urdu son una carencia conocida.

## Casos de uso

- Desidentificacion de notas clinicas sinteticas en investigacion: el modelo etiqueta las 19 categorias de PII y permite redactar identificadores antes de compartir datasets sinteticos entre equipos, con F1 estricto de 0,976 en eval-v2 cuando se combina con las reglas v2.
- Construccion de pipelines de anonimizacion previos a la publicacion de corpus: al ejecutarse en ONNX Runtime, puede integrarse en servicios de preprocesado en Python sin cargar PyTorch, reduciendo el tamano de la imagen de contenedor.
- Evaluacion de sistemas de deteccion de PII: sirve como linea base reproducible (con hashes de datos y configuracion de entrenamiento incluidos) para comparar detectores neuronales frente a enfoques basados en reglas.
- Prototipado de asistentes clinicos con redaccion previa: antes de enviar una nota a un LLM, el modelo marca y redacta PII para reducir la exposicion de datos sensibles, siempre que la nota sea sintetica o se haya validado en el dominio real.
- Deteccion de identificadores locales pakistanies (CNIC, GOV_ID) en textos de estilo clinico, un caso poco cubierto por los modelos genericos de PII en ingles.
- Investigacion sobre sesgos y cobertura de categorias dificiles: la categoria GROUP (religion, secta, casta, etnia) es la mas debil (F1 0,406 en eval-v2 con reglas v2), lo que la convierte en un caso de estudio para mejorar el etiquetado de atributos protegidos.
- Filtrado previo en conjuntos de datos de salud para cumplimiento interno: permite marcar posibles identificadores antes de una revision humana, aunque no sustituye a un proceso certificado.

## Benchmarks y rendimiento

| Conjunto | Sistema | F1 estricto | Caracteres identificadores no detectados | Fuente |
|---|---|---:|---:|---|
| eval-v2, held out, una sola ejecucion (1.500 notas) | este modelo + reglas v2 | 0,976 | 74 de 260.883 (tipos redactados por defecto) | E-020 |
| eval-v2, misma ejecucion | este modelo solo | 0,955 | 226 de 260.883 (tipos redactados por defecto) | E-020 |
| dev (900 notas) | este modelo + reglas v2, incluyendo una regla posterior (H) | 0,974 | 439 de 163.495 (todos los tipos) | E-023 |

Notas del autor: eval-v2 contiene familias de plantillas y listas de palabras nunca usadas en entrenamiento ni en la escritura de reglas, pero procede del mismo generador sintetico y del mismo autor; se ejecuto una sola vez, antes de anadir la regla H. Las cifras de dev se usaron durante el desarrollo y son optimistas. La categoria mas debil es GROUP, con F1 0,406 en eval-v2 con reglas v2 y 0,928 en dev tras la regla H (solo dev). El modelo no se ha probado con notas clinicas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB y el fichero principal es `model.fp32.onnx` en fp32; con 44M parametros, la inferencia en fp32 requiere aproximadamente 0,2 GB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100). Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (libreria declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de tokens.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrivyMed detection model v2.0 (ONNX fp32) | 44M | no disponible | F1 estricto 0,976 en eval-v2 sintetico (con reglas v2) | Apache-2.0 | Hugging Face, ONNX |
| OpenMed-PII-SuperClinical-Small-44M-v1 | 44M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| microsoft/deberta-v3-small | 44M | 512 tokens (estandar DeBERTa-v3) | no disponible para PII | MIT (modelo base) | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que la informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos. El modelo se distingue de su base por la cabeza de 19 tipos de PII y el entrenamiento con datos sinteticos de PrivyMed; frente a deberta-v3-small, anade la especializacion en desidentificacion clinica.

## Limitaciones y advertencias

- No se ha probado con notas clinicas reales; el autor indica explicitamente que no debe usarse con datos reales de pacientes sin validacion en esos datos.
- No es una herramienta certificada de desidentificacion y no se reclama cumplimiento regulatorio alguno. La desidentificacion no equivale a anonimizacion.
- El entrenamiento y la evaluacion se basan en un corpus completamente sintetico generado por el propio autor; eval-v2 comparte generador con el entrenamiento, aunque use plantillas y listas no vistas.
- Las cifras de dev son optimistas porque se usaron durante el desarrollo.
- La categoria GROUP (religion, secta, casta, etnia) es debil: F1 0,406 en eval-v2 con reglas v2.
- Carencia conocida en nombres en escritura urdu y roman urdu.
- Solo soporta ingles.
- La version int8 dinamica no se publica por calidad insuficiente (1,08 % de caracteres no detectados en dev).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos en la deteccion de entidades.
- Licencia Apache-2.0 con atribucion a OpenMed Science por ser version modificada de OpenMed-PII-SuperClinical-Small-44M-v1; consultar `NOTICE`.
- No se incluye ningun dato de entrenamiento en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faceabdu11aahh/privymed-openmed-v2-onnx
- Modelo base: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1
- Repositorio de codigo, generador de datos y experimentos: https://github.com/abdu11ah11-code/privymedAI
