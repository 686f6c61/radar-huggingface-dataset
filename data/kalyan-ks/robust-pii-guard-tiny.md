# kalyan-ks/Robust-PII-Guard-Tiny

## Resumen
Robust-PII-Guard-Tiny es un modelo de clasificación de tokens (token-classification) para detección y redacción de información personal identificable (PII), desarrollado por kalyan-ks. Se trata de un ajuste fino del backbone knowledgator/EdgeCoder-31M, un transformer de arquitectura DeBERTa-v2 con atención relativa desentangled, que totaliza 31,07 millones de parámetros.

El problema que resuelve es doble: detectar entidades PII en texto en inglés y, al mismo tiempo, evitar el sobredimensionado de texto benigno que se parece a PII (llamadas 1-800, direcciones de oficina, correos noreply@, precios o identificadores inválidos). Está entrenado sobre kalyan-ks/Robust-PII-Dataset, un corpus de 48.000 instancias de entrenamiento con un 50% de formato estadounidense y un 50% internacional, repartido en 65 dominios y 33 tipos de documento.

Es relevante ahora porque ofrece un guardrail de privacidad ejecutable en local y en dispositivos de borde con 39 categorías unificadas de PII (79 etiquetas BIO) y una puntuación global de detección de 94,36 en el conjunto de prueba de 5.000 instancias. El autor lo sitúa en el puesto 4 de la Robust PII Detect Bench y como el mejor modelo por debajo de 50 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (atención relativa desentangled) sobre backbone EdgeCoder-31M |
| Parámetros totales | 31.066.831 (31,07 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (EN); formatos de 50% EE. UU. y 50% internacional |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Etiquetas | 39 categorías PII unificadas (79 etiquetas BIO) |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | knowledgator/EdgeCoder-31M |
| Dataset de entrenamiento | kalyan-ks/Robust-PII-Dataset (48.000 instancias) |

## Arquitectura y entrenamiento
El modelo parte de knowledgator/EdgeCoder-31M, un backbone DeBERTa-v2 de 31 millones de parámetros con atención relativa desentangled, orientado a inferencia rápida y con bajo consumo de memoria en entornos locales y de borde. Sobre esa base se añade una cabeza de clasificación de tokens para etiquetado BIO con 79 etiquetas que cubren 39 categorías de PII unificadas (personales, de contacto, financieras, gubernamentales, clínicas y credenciales).

El entrenamiento se realizó mediante ajuste fino supervisado sobre kalyan-ks/Robust-PII-Dataset: 48.000 instancias en inglés, con una composición equilibrada entre formatos estadounidenses e internacionales, 65 dominios especializados y 33 tipos de documento. Una innovación destacable es el entrenamiento "decoy-aware": además de los spans de PII, el dataset incluye señuelos contextuales (líneas de ayuda 1-800, direcciones de oficina, correos noreply@, precios) y estructurales (números de tarjeta o documento inválidos, códigos médicos, números de pedido, versiones de software), lo que reduce el sobreenmascarado de texto que no es PII. La model card no menciona el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Detección y etiquetado de 39 categorías de PII: ADDRESS, AGE, AMOUNT, BANK_ACCOUNT, BANK_ROUTING, BLOOD_TYPE, CUSTOMER_ID, DATE, DATE_OF_BIRTH, DEVICE_ID, DIGITAL_WALLET, DISABILITY_STATUS, DRIVERS_LICENSE, EDUCATIONAL_QUALIFICATION, EMAIL, ETHNICITY_RELIGION, GENDER, GEO_COORDINATES, HEALTH_PLAN_ID, INSTITUTIONAL_ID, IP_ADDRESS, LICENSE_PLATE, MAC_ADDRESS, MARITAL_STATUS y MEDICAL_INFORMATION, entre otras.
- Redacción y enmascarado de PII (pii-masking, pii-redaction) como tarea derivada del etiquetado de tokens.
- Resistencia a la sobrerredacción: FPR de 1,37% sobre entidades señuelo y 1,80% sobre los 500 documentos de prueba sin PII (Clean Doc FPR).
- Robustez multiformato: texto plano, chats multiturno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Clasificación de tokens a nivel de secuencia (NER) para pipelines de guardrails y detección de secretos.
- No dispone de generación de texto, tool calling, razonamiento multi-step ni capacidades multimodales (es un encoder de clasificación).
- Soporte de function calling y agentes: no disponible (no es un modelo generativo).
- Capacidades multilingües: solo inglés; cobertura de formatos internacionales de PII dentro del inglés.

## Casos de uso
- Guardrail de privacidad en pipelines de LLM y RAG: el modelo etiqueta y enmascara datos personales, financieros, médicos y secretos en los prompts del usuario, en los fragmentos recuperados y en las respuestas antes de enviarlos a APIs externas o registrarlos en logs. Su tamaño de 31 M permite ejecutarlo en la misma máquina que el pipeline sin coste de API adicional.
- Redacción de notas clínicas y documentos empresariales: procesa notas clínicas, formularios y tablas, eliminando datos identificativos (nombres, fechas de nacimiento, planes de salud, números de historial) sin perder códigos de ticket ni identificadores de sistema, gracias a su entrenamiento decoy-aware.
- Anonimización de datasets y cumplimiento GDPR/HIPAA: depura de datos personales grandes conjuntos de entrenamiento y pipelines analíticos de forma local, con un FPR de 1,80% sobre documentos limpios, lo que limita la pérdida de información útil durante el scrubbing.
- Limpieza de logs técnicos: detecta IP, MAC, coordenadas, identificadores de dispositivo y correos dentro de JSON, SQL y logs de servidor, manteniendo intactas versiones de software o números de pedido que no son PII.
- Protección de conversaciones de atención al cliente: las conversaciones multiturno pasan por el modelo antes de almacenarse, de modo que se enmascaran tarjetas bancarias, IBAN y correos mientras se conservan los identificadores de ticket.
- Punto de control previo a la salida de datos en herramientas de borde: al ser un modelo de 31 M con una ventana razonable para documentos, puede ejecutarse en dispositivos locales como filtro previo a la nube en aplicaciones de escritorio, móviles o gateways.

## Benchmarks y rendimiento
Los resultados que siguen son los declarados por el autor del modelo en la model card (no verificados) sobre el conjunto de prueba Robust PII Detect Bench (5.000 instancias):

| Métrica | Valor |
|---|---|
| PII-Detect Score (global) | 94,36 |
| Char-F2 | 96,39 |
| Strict F1 | 89,11 |
| Macro F1 | 85,70 |
| Decoy FPR (entidad) | 1,37% |
| Clean Doc FPR (500 documentos sin PII) | 1,80% |

El autor sitúa a Robust-PII-Guard-Tiny en el puesto 4 de la Robust PII Detect Bench, como número 1 entre modelos de menos de 50 M y número 2 entre modelos de menos de 100 M, superando en 2,2 veces en parámetros al modelo Robust-PII-Guard-Small (68 M). No se ofrecen números detallados por modelo comparable en la información disponible, salvo las puntuaciones globales que se recogen en la comparativa.

## Requisitos de hardware
- VRAM estimada para inferencia: con 31,07 M de parámetros en fp32, el modelo ocupa unos 125 MB de pesos; en fp16, uns 62 MB; en cuantizaciones de 8 y 4 bits (si disponibles mediante herramientas de cuantización dinámica) bajaría en torno a 31 MB y 16 MB respectivamente, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU moderna sirve; incluso CPU con AVX2 ofrece inferencia práctica. En términos de despliegue en servidor, A100, H100 o L4 no son necesarias: el modelo está pensado para entornos de borde y CPU.
- GPU de consumo: cabe en cualquier GPU de consumo (RTX 4060, RTX 4090, GTX 1650) e incluso en dispositivos integrados o CPUs con una huella de memoria de unos 200-300 MB en fp32.
- Opciones de despliegue: transformers con pipeline de token-classification; exportación a ONNX o TensorFlow si se necesita; despliegue con TensorRT/TorchServe. No es adecuado para vLLM, llama.cpp, Ollama o TGI, porque esos motores están orientados a modelos generativos y no a encoders de clasificación de tokens.
- Latencia y throughput: no disponibles de forma oficial. Dada la arquitectura de 31 M y el tamaño del repo (0,1 GB), la latencia en CPU y en GPU de borde será muy baja para secuencias cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PII-Detect Score (según el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Tiny | 31,07 M | No disponible | 94,36 | MIT | Hugging Face |
| Robust-PII-Guard-Small | 68 M | No disponible | Inferior (el Tiny retiene 97,9% de su puntuación con la mitad de parámetros) | No disponible | Hugging Face (según referencia del autor) |
| Robust-PII-Guard-Small-V2 | 61 M | No disponible | Superior al Tiny, el Tiny retiene el 97,9% | No disponible | No disponible |
| openai/privacy-filter | No disponible | No disponible | 65,91 | No disponible | No disponible |
| cisco-ai/pii-scanner | No disponible | No disponible | 57,59 | No disponible | No disponible |
| antoniogr7/pii-identifier-v0.1 | No disponible | No disponible | 55,32 | No disponible | Hugging Face |
| Horizon-Labs/pii-redactor-small | No disponible | No disponible | 53,61 | No disponible | Hugging Face |
| perplexity-ai/PII-Tracer | No disponible | No disponible | 52,40 | No disponible | No disponible |
| Protegrity/protegrity-pii | No disponible | No disponible | 51,79 | No disponible | No disponible |
| NVIDIA GLiNER-PII | No disponible | No disponible | 43,60 | No disponible | No disponible |

Las puntuaciones comparadas provienen del autor del modelo dentro de la model card de Robust-PII-Guard-Tiny; no se han verificado de forma independiente. No se dispone de datos de parámetros ni de contexto de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Idioma: exclusivamente inglés (EN); la precisión caerá si se utiliza con texto en castellano u otros idiomas.
- Sesgos conocidos: no disponibles explícitamente; al entrenarse sobre corpus de EE. UU. e internacionales, puede haber diferencias de detección por formato de país.
- Riesgo de alucinación: el modelo es un clasificador de tokens, por lo que no genera texto, pero sí puede producir falsos positivos o falsos negativos en entidades PII; su FPR es bajo (1,37-1,80%) según datos del autor, aunque conviene disponer de revisión humana en procesos críticos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con atribución; revisar los términos de la licencia del modelo base knowledgator/EdgeCoder-31M, que no se detalla en la información proporcionada.
- Dependencia de umbrales: el rendimiento en producción depende del umbral de confianza por etiqueta; la model card no proporciona umbrales recomendados ni una matriz de confusión detallada.
- Documentación incompleta: no se publican longitud máxima de contexto, guía de cuantización, ni guía de integración con pipelines concretos.
- La comparación con modelos de terceros procede del autor; antes de escogerlo para un sistema de cumplimiento regulatorio conviene validar con un conjunto propio y revisar la versión actualizada del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-31M
- Paper/arquitectura DeBERTa-v2: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
