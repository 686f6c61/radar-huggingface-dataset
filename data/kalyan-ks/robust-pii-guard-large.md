# kalyan-ks/Robust-PII-Guard-Large

## Resumen

Robust-PII-Guard-Large es un modelo de clasificacion de tokens (token classification, tarea NER) especializado en deteccion y redaccion de informacion personal identificable (PII) en texto en ingles. Lo desarrolla el autor de Hugging Face kalyan-ks y se presenta como un guardrail de privacidad de alto rendimiento, afinado sobre el corpus propio `kalyan-ks/Robust-PII-Dataset` (48.000 instancias de entrenamiento, 65 dominios y 33 tipos de documento, con reparto 50% formato estadounidense y 50% internacional).

El modelo parte del backbone `dmis-lab/UltraBERT-380M`, un encoder de 380 millones de parametros con ventana de contexto de 32.000 tokens, y se distribuye en formato safetensors con licencia MIT. Su propuesta diferencial es reducir el sobremasking: no solo detecta PII, sino que distingue señuelos (decoy) como numeros de atencion al cliente, direcciones de empresa, correos `noreply@` o identificadores invalidos, de modo que el redactado no destruye informacion de negocio legitima.

Es relevante ahora porque cubre 39 categorias unificadas de PII (79 etiquetas BIO) en ambitos personales, de contacto, financieros, gubernamentales, clinicos y de credenciales, y porque el autor declara el primer puesto en su propio benchmark Robust PII Detect Bench con una puntuacion global de 97,40, por delante de detectores open-weights de OpenAI, Cisco, Perplexity, Protegrity y NVIDIA. Es un modelo pensado para ejecucion local como filtro previo y posterior en pipelines de LLM y RAG, y para anonimizacion de documentos y logs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT, backbone `dmis-lab/UltraBERT-380M`) para token classification / NER |
| Parametros totales | 377.618.511 (segun metadatos del Hub; ~380M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens (segun la model card) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`); corpus 50% EE. UU. / 50% internacional |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |
| Pipeline | token-classification |
| Etiquetas de salida | 39 categorias de PII unificadas, 79 etiquetas BIO |
| Tamano del repositorio | 3,0 GB |
| Modelo base | `dmis-lab/UltraBERT-380M` (fine-tune) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo UltraBERT con 380 millones de parametros, adaptado a token classification (NER) mediante un cabezal de clasificacion de secuencias de etiquetas en formato BIO. Al ser un encoder bidireccional, no genera texto: produce etiquetas por token sobre la entrada, lo que lo hace adecuado para tareas de extraccion y redaccion determinista y barata en computo. El checkpoint requiere `custom_code` en transformers, lo que implica confiar en codigo remoto del repositorio al cargarlo.

El entrenamiento parte de `dmis-lab/UltraBERT-380M` y se realiza sobre `kalyan-ks/Robust-PII-Dataset`, un corpus curado en ingles de 48.000 instancias de entrenamiento que abarca 65 dominios especializados y 33 tipos de documento, con mezcla equilibrada de formatos estadounidenses e internacionales. La innovacion tecnica destacada es el entrenamiento "decoy-aware": los spans de PII se acompanan de senuelos contextuales (numeros `1-800` de atencion, direcciones de oficina, correos `noreply@`, precios) y estructurales (numeros de identificacion o tarjeta invalidos, codigos medicos, IDs de pedido, versiones de software) para que el modelo aprenda a no sobremascarar texto no sensible. No se documenta en la informacion disponible el uso de RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Deteccion de PII a nivel de token en 39 categorias unificadas (79 etiquetas BIO), incluyendo datos personales (`PERSON`, `AGE`, `GENDER`, `DATE_OF_BIRTH`, `NATIONALITY`, `MARITAL_STATUS`, `ETHNICITY_RELIGION`, `DISABILITY_STATUS`), contacto (`EMAIL`, `ADDRESS`, `IP_ADDRESS`, `MAC_ADDRESS`, `DEVICE_ID`, `GEO_COORDINATES`), financieros (`PAYMENT_CARD`, `BANK_ACCOUNT`, `BANK_ROUTING`, `AMOUNT`, `DIGITAL_WALLET`), gubernamentales (`NATIONAL_ID`, `PASSPORT`, `DRIVERS_LICENSE`, `LICENSE_PLATE`), clinicos (`PATIENT_ID`, `HEALTH_PLAN_ID`, `BLOOD_TYPE`, `MEDICAL_INFORMATION`) y credenciales o identificadores institucionales (`CUSTOMER_ID`, `INSTITUTIONAL_ID`, `OCCUPATION`).
- Redaccion y enmascarado (masking/redaction) de las entidades detectadas, orientado a guardrails de privacidad.
- Resistencia al sobremasking: entrenado con senuelos para no marcar numeros de atencion, precios, correos `noreply@` ni identificadores con formato invalido.
- Robustez multiformato: texto plano, conversaciones multi-turno, notas clinicas, formularios, tablas y logs tecnicos (JSON, SQL, logs de servidor).
- Cobertura de formatos estadounidenses e internacionales (SSN de EE. UU., NINO del Reino Unido, SIN de Canada, IBAN, SWIFT/BIC, sort code, BSB, Medicare/NHS, etc.).
- Capacidad multilingue: limitada al ingles; no se declaran otros idiomas.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un clasificador de tokens.
- Etiquetas think: no aplica (el modelo no emplea etiquetas de razonamiento).

## Casos de uso

- Guardrail de privacidad antes de llamadas a APIs externas: el modelo se coloca como filtro previo sobre los prompts del usuario y enmascara entidades sensibles antes de que salgan hacia un proveedor de LLM; su ventana de 32.000 tokens permite procesar documentos completos sin trocear y su entrenamiento con senuelos evita destruir IDs de ticket o codigos de sistema.
- Redaccion en el postprocesado de salidas de LLM: se ejecuta sobre la respuesta del modelo para eliminar PII que se haya filtrado por recuperacion o generacion antes de registrar o mostrar la salida, con 0,00% de falsos positivos declarados sobre los 500 documentos limpios del conjunto de test.
- Anonimizacion de notas clinicas: detecta `PATIENT_ID`, `HEALTH_PLAN_ID`, `BLOOD_TYPE`, `MEDICAL_INFORMATION` y datos de contacto en historiales, lo que permite compartir casos para investigacion o auditoria manteniendo el contenido clinico y los codigos de procedimiento intactos.
- Saneado de logs y payloads tecnicos: al operar sobre JSON, SQL y logs de servidor, detecta `IP_ADDRESS`, `MAC_ADDRESS`, `DEVICE_ID` y correos embebidos en trazas antes de enviarlas a un SIEM o a un almacen de observabilidad.
- Cumplimiento GDPR/HIPAA en pipelines de datos: ejecucion local sin coste de API para anonimizar grandes conjuntos de entrenamiento y tablas analiticas, clasificando cada entidad con una de las 39 etiquetas para aplicar politicas de tratamiento diferenciadas.
- Proteccion de conversaciones de soporte al cliente: los chats multi-turno se procesan para redactar tarjetas (`PAYMENT_CARD`), cuentas bancarias, direcciones y correos, conservando referencias de pedido y codigos de cliente no sensibles.
- Filtrado de formularios y tablas escaneados o extraidos: aplica sobre texto tabular (reclamaciones, altas, encuestas) deteccion de `ADDRESS`, `DRIVERS_LICENSE`, `NATIONAL_ID` y `PASSPORT` para su posterior redaccion o archivado seguro.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente), sobre el conjunto de test de `kalyan-ks/Robust-PII-Dataset` con 5.000 instancias:

| Metrica | Valor |
|---|---|
| PII-Detect Score (overall) | 97,40 |
| Char-F2 | 98,84 |
| Strict F1 | 93,57 |
| Macro F1 | 91,73 |
| Decoy FPR (entidad) | 0,20% |
| Clean Doc FPR | 0,00% |

Comparativa de PII-Detect Score declarada por el autor frente a otros detectores open-weights (misma fuente, no verificada):

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Large (kalyan-ks) | 97,40 |
| `openai/privacy-filter` | 65,91 |
| `cisco-ai/pii-scanner` | 57,59 |
| `antoniogr7/pii-identifier-v0.1` | 55,32 |
| `perplexity-ai/PII-Tracer` | 52,40 |
| `Protegrity/protegrity-pii` | 51,79 |
| `NVIDIA/GLiNER-PII` | 43,60 |

No se han publicado resultados de benchmarks externos independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; al ser un modelo de clasificacion de tokens, esos benchmarks no aplican.

## Requisitos de hardware

- VRAM estimada en precision completa (fp32): unos 1,5 GB solo de pesos, mas activaciones y memoria del tokenizador para secuencias largas; el repositorio ocupa 3,0 GB.
- VRAM estimada en fp16/bf16: del orden de 0,8 GB de pesos, con holgura para lotes medianos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para inferencia en fp16; para lotes grandes o secuencias cercanas a 32.000 tokens conviene una A100, H100 o L40S. Una RTX 4090 procesa lotes amplios con comodidad.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code=True`), servidores de inferencia compatibles con pipelines de token-classification y endpoints compatibles. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica inferencia local rapida atribuida al backbone UltraBERT de 380M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | PII-Detect Score declarado | Notas |
|---|---|---|---|---|---|
| Robust-PII-Guard-Large | ~380M (377,6M) | 32.000 tokens | MIT | 97,40 | 39 categorias, 79 etiquetas BIO, entrenamiento con senuelos |
| `openai/privacy-filter` | No disponible | No disponible | No disponible | 65,91 | Referencia de OpenAI citada por el autor |
| `cisco-ai/pii-scanner` | No disponible | No disponible | No disponible | 57,59 | Detector de Cisco AI |
| `perplexity-ai/PII-Tracer` | No disponible | No disponible | No disponible | 52,40 | Detector de Perplexity AI |
| `Protegrity/protegrity-pii` | No disponible | No disponible | No disponible | 51,79 | Detector de Protegrity |
| `NVIDIA/GLiNER-PII` | No disponible | No disponible | No disponible | 43,60 | Enfoque GLiNER de NVIDIA |

Los datos de los modelos comparados proceden unicamente de la model card del autor; no se dispone de detalles de parametros, contexto, licencia ni disponibilidad de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo cubre ingles. Aunque el corpus incluye formatos internacionales (NINO, SIN, IBAN, BSB), el texto en otros idiomas no esta soportado.
- Metricas autodeclaradas: los resultados del benchmark y la comparativa de primer puesto los publica el propio autor sobre su conjunto de test y su propia metrica (PII-Detect Score, definida por el autor), sin verificacion independiente. No hay evaluacion en datos de terceros.
- Dominio y distribucion: el entrenamiento se apoya en un dataset propio de 48.000 instancias y 65 dominios; el comportamiento fuera de esa distribucion (idiomas distintos, estructuras documentales atipicas, PII ofuscada) no esta medido.
- Riesgo de alucinacion de entidades: al ser un NER, el error tipico no es inventar texto sino marcar como PII tokens que no lo son (falsos positivos) o dejar pasar entidades no detectadas (falsos negativos). El autor declara un Decoy FPR del 0,20% y un Clean Doc FPR del 0,00%, pero no publica tasas de falsos negativos por categoria.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el checkpoint exige `custom_code` (confiar en codigo remoto del repositorio), lo que debe auditarse antes de desplegarlo en entornos regulados.
- Dependencia del backbone: hereda los sesgos y limitaciones de `dmis-lab/UltraBERT-380M`.
- Caveat de produccion: la redaccion automatica nunca debe ser el unico control en escenarios de cumplimiento normativo; conviene combinarla con auditoria humana y validacion de falsos negativos sobre datos propios.
- Adopcion temprana: el modelo tiene 50 descargas y 0 likes en el Hub y se creo el 25 de diciembre de 2026, por lo que su ecosistema, soporte y validacion comunitaria son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Large
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios, demos ni paginas de los modelos comparados.
