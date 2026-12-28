# kalyan-ks/Robust-PII-Guard-Nano

## Resumen

Robust-PII-Guard-Nano es un modelo de clasificacion de tokens (token classification) para deteccion y redaccion de informacion personal identificable (PII), desarrollado por el usuario de Hugging Face kalyan-ks. Se trata de un fine-tuning de jhu-clsp/ettin-encoder-17m, un encoder de arquitectura ModernBERT con ventana de contexto de 8k tokens y 16,9 millones de parametros, lo que lo situa en la categoria de modelos ultraligeros aptos para inferencia en CPU y dispositivos edge.

El modelo resuelve un problema concreto de los guardrails de privacidad: detectar entidades PII sin sobremascarar texto benigno que se parece a PII (numeros de telefono de atencion al cliente, direcciones de oficina, correos noreply, precios o identificadores de pedido). Para ello se entreno sobre kalyan-ks/Robust-PII-Dataset, un corpus en ingles de 48.000 instancias con un 50% de formatos estadounidenses y un 50% internacionales, que cubre 65 dominios especializados y 33 tipos de documento.

Es relevante ahora porque declara una puntuacion PII-Detect de 86,71 en el conjunto de test de Robust PII Detect Bench, con solo 17M de parametros y licencia MIT, superando en esa metrica a detectores de mayor tamano como openai/privacy-filter (65,91) o cisco-ai/pii-scanner (57,59). Su reducido tamano lo hace desplegable en pipelines de redaccion masiva sin coste de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (Ettin) para token classification, 79 etiquetas BIO sobre 39 categorias PII |
| Parametros totales | 16.883.535 (aproximadamente 17M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens segun la model card; el valor del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones especificas; al ser safetensors de 0,1 GB es convertible a INT8/GGUF con herramientas estandar) |
| Idiomas soportados | Ingles (`en`); corpus con 50% formatos de EE. UU. y 50% internacionales |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con la libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-17m, un encoder de la familia ModernBERT con atencion bidireccional y ventana de contexto de 8k tokens. Sobre esa base se realiza un fine-tuning de token classification con 79 etiquetas en formato BIO que cubren 39 categorias PII unificadas: identificadores personales, de contacto, financieros, gubernamentales, clinicos y de credenciales.

El entrenamiento se hizo sobre kalyan-ks/Robust-PII-Dataset, con 48.000 instancias de entrenamiento en ingles, repartidas en 65 dominios especializados y 33 tipos de documento. Una innovacion destacable es el entrenamiento "decoy-aware": los spans PII se acompanan de senuelos contextuales (numeros 1-800 de atencion al cliente, direcciones de oficina, correos noreply, precios) y estructurales (numeros de identificacion o tarjeta invalidos, codigos medicos, identificadores de pedido, versiones de software) para ensenar al modelo a no sobremascarar texto que se parece a PII sin serlo. No se documenta en la informacion disponible si hubo RLHF, DPO ni datos de composicion adicionales.

## Capacidades

- Deteccion y redaccion de 39 categorias PII con 79 etiquetas BIO, incluyendo direccion, edad, importes, cuenta bancaria, routing/IBAN/SWIFT, grupo sanguineo, identificadores de cliente, fechas, fecha de nacimiento, identificador de dispositivo, cartera digital y criptomonedas, estado de discapacidad, permiso de conducir, cualificacion educativa, correo electronico, etnia y religion, genero, coordenadas geograficas, identificador de plan de salud, identificador institucional, direccion IP, matricula de vehiculo, direccion MAC, estado civil, informacion medica, nacionalidad, identificacion nacional (SSN de EE. UU., NINO del Reino Unido, SIN de Canada, etc.), ocupacion y pasaporte, entre otras.
- Clasificacion de tokens a nivel de caracter y token, con salida BIO utilizable directamente para enmascarado o redaccion por spans.
- Resistencia al sobremascarado: falsos positivos declarados del 1,60% sobre senuelos de entidad (Decoy FPR) y del 2,40% sobre documentos limpios sin PII (Clean Doc FPR).
- Robustez multi-formato: texto plano, chats multi-turno, notas clinicas, formularios, tablas y logs tecnicos (JSON, SQL, logs de servidor).
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling ni de vision o audio; es exclusivamente un clasificador de tokens.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM y RAG: se ejecuta sobre el prompt del usuario, los fragmentos recuperados del indice vectorial y la salida del modelo para enmascarar datos personales, financieros, medicos y secretos antes de enviarlos a APIs externas o registrarlos en logs. Su tamano de 17M permite anadir esta comprobacion como paso previo poco costoso.
- Redaccion de documentos y logs empresariales: elimina datos personales de notas clinicas, chats de soporte, formularios, tablas y logs tecnicos (JSON, SQL, logs de servidor) preservando informacion de negocio segura como identificadores de ticket y codigos de sistema, gracias al entrenamiento decoy-aware.
- Cumplimiento RGPD y HIPAA en anonimizacion de datasets: depuracion local de datos personales en conjuntos de entrenamiento y pipelines analiticos, sin coste de API y con impacto minimo sobre texto limpio (2,40% de FPR en documentos sin PII).
- Enmascarado en tiempo real en atencion al cliente: procesamiento de conversaciones multi-turno antes de su almacenamiento o analisis, con deteccion de correos, telefonos, direcciones, identificadores de cliente y datos de pago.
- Saneado de exportaciones de bases de datos y ficheros tabulares: aplicacion sobre columnas de texto libre para detectar identificadores nacionales, cuentas bancarias, direcciones IP y MAC antes de compartir conjuntos de datos con terceros.
- Filtro previo en ingestion de datos para entrenamiento de modelos: ejecucion en CPU sobre grandes volumenes de texto para retirar PII antes de incorporar documentos a un corpus de preentrenamiento o fine-tuning.
- Deteccion de credenciales y secretos en logs de aplicaciones: localizacion de direcciones IP, direcciones MAC, identificadores de dispositivo y datos de cuenta en registros tecnicos para alertar o redactar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de Robust PII Detect Bench (5.000 instancias, no verificados):

| Metrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 86,71 |
| Char-F2 | 91,19 |
| Strict F1 | 73,03 |
| Macro F1 | 65,50 |
| Decoy FPR (Entity) | 1,60% |
| Clean Doc FPR | 2,40% |

Comparativa declarada por el autor frente a otros detectores de PII de pesos abiertos, en la metrica PII-Detect Score:

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Nano | 86,71 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| NVIDIA/GLiNER-PII | 43,60 |

El autor indica que el modelo ocupa el puesto numero 5 del ranking de Robust PII Detect Bench. No se han publicado en la informacion disponible resultados de benchmarks genericos como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificacion de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 68 MB de pesos (16,9M de parametros), mas activaciones y buffers de atencion; en la practica, menos de 1 GB de memoria total para secuencias de hasta 8k tokens.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, portatiles con GPU integrada) y tambien en CPU y dispositivos edge, que es el escenario para el que se diseno el backbone Ettin de 17M.
- Opciones de despliegue: transformers con pipeline `token-classification`, servidores de inferencia compatibles con transformers (TGI, vLLM para clasificacion), y exportacion a ONNX o cuantizacion a INT8/GGUF para llama.cpp/Ollama si se requiere despliegue local sin Python.
- Latencia y throughput estimados: no disponibles. Por el tamano (17M de parametros) se espera una latencia muy baja en CPU y GPU, pero no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PII-Detect Score declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Nano | 16,9M | 8k tokens (model card) | 86,71 | MIT | Hugging Face, transformers |
| openai/privacy-filter | No disponible | No disponible | 65,91 | No disponible | No disponible en la informacion |
| cisco-ai/pii-scanner | No disponible | No disponible | 57,59 | No disponible | No disponible en la informacion |
| perplexity-ai/PII-Tracer | No disponible | No disponible | 52,40 | No disponible | No disponible en la informacion |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a la metrica PII-Detect Score declarada por el autor del modelo. Es una comparativa no verificada y procedente del propio autor.

## Limitaciones y advertencias

- Solo soporta ingles; los formatos internacionales cubren 50% del corpus, pero no se documenta soporte para otros idiomas.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); las cifras deben tomarse con cautela y validarse en el dominio de despliegue concreto.
- La puntuacion Macro F1 (65,50) y Strict F1 (73,03) indican que el rendimiento desciende considerablemente en categorias menos frecuentes, por lo que la deteccion de entidades raras puede ser debil.
- El modelo es un clasificador de tokens: no genera texto, no enmascara ni redacta por si mismo, y no gestiona razonamiento multi-paso ni tool calling; el enmascarado debe implementarse a partir de los spans BIO devueltos.
- Riesgo de falsos positivos en datos ambiguos, aunque declarado bajo (1,60% en senuelos, 2,40% en documentos limpios); en produccion conviene revisar el umbral de confianza por entidad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantia ni soporte y el modelo se distribuye tal cual.
- Solo 23 descargas y 0 likes en el Hub: es un modelo reciente (creado el 24 de diciembre de 2026) con muy poca validacion comunitaria independiente.
- Se recomienda auditar su comportamiento sobre el dominio real antes de usarlo como unico guardrail de privacidad en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Nano
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base (Ettin encoder 17M): https://huggingface.co/jhu-clsp/ettin-encoder-17m
