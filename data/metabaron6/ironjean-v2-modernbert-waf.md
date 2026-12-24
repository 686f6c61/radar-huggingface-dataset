# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen
IronJean v2 es un modelo de clasificacion de texto para seguridad, disenado como Web Application Firewall (WAF) basado en ModernBERT-base (149 millones de parametros). Lo desarrolla el usuario Metabaron6 como investigacion independiente y se publica bajo licencia Apache 2.0. Su proposito es inspeccionar peticiones HTTP completas (metodo, URI, cabeceras y cuerpos de gran tamano) para detectar ataques, anomalias y trafico fuera de distribucion (OOD) en pasarelas de API, hubs financieros y microservicios modernos.

El modelo aprovecha la ventana de contexto de 8.192 tokens de ModernBERT (RoPE, Flash Attention y unpadding) junto con chunking por ventana deslizante sensible a sintaxis, lo que permite analizar cargas de hasta mas de 100 KB sin truncar. Incorpora un pipeline anti-evasion con decodificacion recursiva (URL, Base64, Unicode) y una arquitectura de pooling sobre tokens de separacion combinada con una compuerta Helmholtz de energia libre en modo fail-closed para separar trafico conocido de anomalias zero-day.

Es relevante ahora porque cubre mas de 60 protocolos empresariales (GraphQL, MCP, A2A, HL7/FHIR, ISO 20022, SWIFT, X.509, DICOM) y 133 idiomas con mas de 50 sistemas de escritura, y se distribuye en formatos PyTorch y ONNX (FP32, FP16, QUInt8) para despliegue determinista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con pooling de landmarks vectorizado |
| Parametros totales | 149.015.810 (~149 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens con ventana deslizante |
| Tipos de cuantizacion | ONNX FP32, FP16, QUInt8; CUDA bfloat16 |
| Idiomas soportados | 11 idiomas entrenados (EN, FR, DE, ES, ZH, JA, KO, HI, TH, AR, RU); cobertura zero-shot citada sobre 133 idiomas y mas de 50 scripts |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
Se trata de un encoder transformer derivado de answerdotai/ModernBERT-base, un modelo de 149 millones de parametros con atencion RoPE, Flash Attention y unpadding que extiende la ventana de contexto a 8.192 tokens. Sobre esa base, el autor anade una cabeza de clasificacion con pooling de landmarks vectorizado sobre tokens de separacion, junto a una compuerta Helmholtz de energia libre y entropia de Shannon calibrada por exportacion ONNX (FP32, FP16 y QUInt8) para detectar anomalias fuera de distribucion.

El entrenamiento se realizo exclusivamente sobre conjuntos de datos open source y sinteticos totalmente depurados, segun declara el autor, como parte de investigacion independiente. El pipeline de preprocesado aplica decodificacion recursiva en varios pases (URL, Base64, ofuscaciones Unicode, canonicalizacion multipart) y anonimizacion de IP y dominios, con paridad entre implementaciones Python y Java. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Clasificacion de texto orientada a deteccion de ataques en peticiones HTTP completas.
- Analisis de cuerpos de gran tamano mediante chunking por ventana deslizante sensible a sintaxis, sin truncado.
- Pipeline anti-evasion: decodificacion recursiva de URL, Base64, Unicode y canonicalizacion multipart.
- Deteccion de anomalias fuera de distribucion (OOD) y sondas zero-day mediante compuerta Helmholtz en modo fail-closed.
- Cobertura de mas de 60 protocolos empresariales: REST/JSON, GraphQL, SOAP/SAML, MCP, Google A2A, HL7 v2, FHIR R4, DICOMweb, X.509 PEM, JWKS, ISO 20022, EBICS H005, SWIFT FIN, CFONB, Factur-X, gRPC y OpenAPI.
- Deteccion de 22 familias de ataques documentadas, CVEs modernas (2024-2026) y tecnicas de evasion.
- Soporte multilingue: 11 idiomas entrenados y transferencia zero-shot citada sobre 133 idiomas y 50+ sistemas de escritura.
- Ejecucion determinista en PyTorch y ONNX Runtime (FP32, FP16 en GPU, QUInt8 en CPU).

## Casos de uso
- Pasarela de API REST en produccion: el modelo inspecciona metodo, URI, query string, cabeceras y cuerpo completo en una sola pasada de inferencia, actuando como capa WAF previa al enrutado.
- Proteccion de endpoints de agentes IA (MCP y A2A): clasifica mensajes JSON-RPC, herramientas expuestas y trafico entre agentes para detectar invocaciones maliciosas o inyecciones de prompt en protocolos agenticos.
- Seguridad en hubs de banca y fintech: analiza trafico ISO 20022, SWIFT FIN, EBICS H005 y Factur-X con deteccion de anomalias OOD para operaciones de pago, aprovechando la cobertura de protocolos financieros.
- Sanidad: filtrado de trafico HL7 v2, FHIR R4 y DICOMweb en pasarelas hospitalarias para bloquear peticiones fuera de patron o intentos de exfiltracion de datos de pacientes.
- Deteccion de zero-day en microservicios: la compuerta Helmholtz fail-closed permite rechazar trafico fuera de distribucion con telemetria de energia libre y entropia, util en entornos donde no existen firmas previas.
- Despliegue en CPU para prevencion en borde: la exportacion ONNX QUInt8 permite ejecutar el clasificador en nodos sin GPU, con latencia de milisegundos segun declara el autor, para proxies inversos o funciones serverless.
- Analisis de cargas ofuscadas: la decodificacion recursiva multi-pase aborda ataques que combinan URL, Base64 y Unicode para evadir reglas basadas en firmas.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K ni metricas de clasificacion concretas) en la informacion disponible. La model card menciona las metricas declaradas en los metadatos (accuracy, f1, precision, recall) y una matriz de compatibilidad en discusiones, pero no incluye cifras.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en FP32 para el modelo base de 149 M parametros, menos de 1 GB en FP16 y del orden de 200-400 MB en QUInt8; no se aportan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; entornos de produccion como A100, H100 o L4 son mas que suficientes para el tamano del modelo.
- Compatibilidad con GPU consumer: si, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares, y en CPU mediante ONNX QUInt8.
- Opciones de despliegue: PyTorch (transformers) y ONNX Runtime (FP32, FP16, QUInt8), con soporte de text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: el autor declara inspeccion de peticiones completas en milisegundos, pero no se publican cifras de latencia ni throughput por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| IronJean v2 ModernBERT WAF | ~149 M | 8.192 tokens | Clasificador WAF/seguridad sobre ModernBERT | Apache 2.0 |
| answerdotai/ModernBERT-base | ~149 M | 8.192 tokens | Encoder general (base del anterior) | Apache 2.0 |
| Modelos WAF basados en reglas (ModSecurity/CRS) | no disponible | no disponible | Firmas y reglas regex | Apache 2.0 |
| Clasificadores de seguridad genericos basados en BERT | no disponible | 512 tokens tipicamente | Clasificacion de texto | variable |

No se dispone de datos publicados de benchmarks que permitan una comparativa cuantitativa frente a alternativas; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias
- No hay benchmarks publicados con cifras verificables; la eficacia declarada (22 familias de ataques, 133 idiomas, 60+ protocolos) procede solo de la model card y no esta respaldada por evaluaciones independientes.
- El entrenamiento combina datos open source y sinteticos; el rendimiento en trafico real de produccion puede diferir y requiere validacion propia antes de sustituir un WAF basado en firmas.
- La cobertura multilingue de 133 idiomas es zero-shot sobre 11 idiomas entrenados; la calidad por idioma no esta cuantificada.
- Riesgo de falsos positivos y negativos en trafico legitimo poco representado; la compuerta Helmholtz en modo fail-closed puede rechazar peticiones validas fuera de la distribucion de entrenamiento.
- El pipeline anti-evasion solo cubre tecnicas documentadas (URL, Base64, Unicode, multipart); tecnicas no previstas pueden evadir la clasificacion.
- Los metadatos del Hub indican que el modelo base esta cuantizado (base_model:quantized:answerdotai/ModernBERT-base); conviene verificar la composicion de pesos descargados.
- Licencia Apache 2.0: uso comercial permitido sin restricciones especificas, pero el autor no ofrece garantias de robustez en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground (Space): https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Matriz de compatibilidad: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/6
- Calibracion Helmholtz y OOD: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- Vectores de ataque soportados: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Runtime ONNX: https://onnxruntime.ai/
