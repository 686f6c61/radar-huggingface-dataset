# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen

IronJean v2.9 ModernBERT WAF es un modelo de clasificacion de texto para seguridad, desarrollado por el usuario independiente Metabaron6, disenado como Web Application Firewall (WAF) basado en transformer. Se construye sobre `answerdotai/ModernBERT-base` y esta orientado a la deteccion de ataques en gateways de API REST, endpoints de IA/MCP y microservicios backend modernos, inspeccionando los cuatro puntos de anclaje HTTP (`METHOD`, `URI`, `HEADERS`, `BODY`).

El modelo incorpora innovaciones como Vectorized Landmark Pooling, normalizacion anti-evasion recursiva multipaso, chunking con ventana deslizante consciente de sintaxis y una puerta OOD basada en energia libre de Helmholtz calibrada por exportacion ONNX. Aprovecha la ventana de contexto de 8.192 tokens de ModernBERT (RoPE + Flash Attention) para inspeccionar cabeceras y cuerpos de peticion de hasta 100 KB sin truncamiento.

Es relevante ahora porque propone un checkpoint base abierto (Apache 2.0) para evaluacion en modo sombra y adaptacion ligera a trafico de produccion, en lugar de un motor de reglas cerrado. El autor declara entrenamiento en 11 idiomas y transferencia zero-shot verificada a 103 idiomas/dialectos y formatos empresariales no vistos (GraphQL, HL7/FHIR, X.509, JSON-RPC, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con Vectorized Landmark Pooling y sliding-window chunking |
| Parametros totales | 149.015.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE + Flash Attention); cuerpos de hasta 100 KB mediante chunking |
| Tipos de cuantizacion | ONNX FP32, FP16, QUInt8; CUDA bfloat16 |
| Idiomas soportados | Entrenado en 11 idiomas (EN, FR, DE, ES, ZH, JA, KO, HI, TH, AR, RU); transferencia zero-shot declarada a 103 idiomas/dialectos y 25+ scripts Unicode. Metadatos Hub: en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | answerdotai/ModernBERT-base |
| Pipeline | text-classification |
| Tamano del repositorio | 18,6 GB |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de `ModernBERT-base`, un encoder transformer con atencion por ventana deslizante y RoPE que soporta contexto de 8.192 tokens. Sobre esa base, el autor anade una capa de agregacion denominada Vectorized Landmark Pooling, que agrupa las representaciones de los cuatro puntos de anclaje HTTP (`METHOD`, `URI`, `HEADERS`, `BODY`), y un mecanismo de normalizacion anti-evasion recursiva multipaso aplicado antes de la tokenizacion. El preprocesado incluye anonimizacion de landmarks de red sensibles a exploits y chunking con ventana deslizante consciente de sintaxis, con salida temprana cabeza-cola, adaptativo a CPU y GPU.

El entrenamiento se realizo, segun el autor, exclusivamente con datasets open source y sinteticos limpiados, en el marco de una investigacion independiente. La model card menciona tecnicas de adaptacion de dominio sin olvido (WiSE-FT) y un sintetizador que ingiere contratos Swagger 2.0 / OpenAPI 3.x para generar datos especificos del dominio. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (en un clasificador, lo habitual seria fine-tuning supervisado, pero no se especifica). Si se documenta una puerta de deteccion OOD fail-closed basada en energia libre de Helmholtz y entropia de Shannon binaria, calibrada por cada exportacion ONNX (FP32, FP16, QUInt8), para senalar negativos duros y anomalias zero-day.

## Capacidades

- Clasificacion binaria/multiclase de peticiones HTTP para deteccion de ataques web (WAF).
- Cobertura declarada de 22 familias de ataque y CVEs modernos 2024-2026, con tecnicas de evasion, en los cuatro landmarks HTTP.
- Normalizacion recursiva anti-evasion (codificaciones multiples, ofuscacion) antes de la clasificacion.
- Transferencia zero-shot declarada a 103 idiomas/dialectos y 25+ scripts Unicode, con entrenamiento en 11 idiomas.
- Deteccion sobre protocolos y formatos empresariales no vistos en entrenamiento: REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, HL7 v2 / FHIR R4, PEM X.509, JSON-RPC (LLM/MCP), Kubernetes YAML, Terraform HCL, DSLs de Elasticsearch/Splunk/Grafana, Form/Multipart y gRPC.
- Telemetria OOD: energia libre de Helmholtz y entropia binaria para deteccion de anomalias y aprendizaje activo.
- Procesamiento de contexto largo (hasta 100 KB) mediante chunking con ventana deslizante y salida temprana.
- Exportacion a ONNX (FP32, FP16, QUInt8) y ejecucion en CUDA bfloat16.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso conversacional.

## Casos de uso

- WAF en gateway de API REST: el modelo clasifica cada peticion entrante en los cuatro landmarks HTTP y devuelve una puntuacion de amenaza; su contexto de 8.192 tokens y el chunking hasta 100 KB permiten inspeccionar cuerpos JSON grandes sin truncamiento.
- Proteccion de endpoints de IA/MCP y JSON-RPC: detecta payloads maliciosos en llamadas a herramientas y servidores MCP, un vector emergente en despliegues de agentes LLM.
- Evaluacion en modo sombra: al ser un checkpoint base abierto, se puede desplegar en paralelo al WAF de produccion para medir falsos positivos y calibrar umbrales antes de activarlo en bloqueo.
- Adaptacion a dominio con Swagger/OpenAPI: el sintetizador de contratos permite generar datos especificos de la API propia y ajustar el modelo con WiSE-FT sin perder las capacidades generales.
- Deteccion de anomalias zero-day: la puerta OOD de energia de Helmholtz permite derivar peticiones sospechosas no vistas a un flujo de aprendizaje activo o revision humana.
- Inspeccion de trafico sanitario y empresarial: clasificacion de payloads HL7 v2 / FHIR R4, X.509, SAML y OAuth2 en pasarelas de integracion, donde las reglas estaticas suelen quedarse cortas.
- Filtrado multilingue en produccion: gracias a la transferencia zero-shot declarada a 103 idiomas, puede aplicarse a trafico internacional sin reentrenamiento por idioma.
- Analisis de logs y telemetria de seguridad: clasificacion por lotes de peticiones historicas para triaje y enriquecimiento de alertas en SIEM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (accuracy, F1, precision, recall) en la informacion disponible. La model card declara metricas de accuracy, F1, precision y recall en los metadatos, y afirma un 100,0 % de F1 en FP16 e INT8 para la transferencia zero-shot, pero no se proporcionan tablas con valores concretos por conjunto de evaluacion ni comparaciones con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (149 M parametros), ~0,3 GB en FP16 y ~0,15 GB en QUInt8, sin contar activaciones; el chunking de contextos largos incrementa el pico de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4 y RTX 4090/3090 son validas y sobredimensionadas para el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: transformers con custom_code, ONNX Runtime (FP32, FP16, QUInt8), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; no se menciona soporte de llama.cpp ni Ollama (no aplica a un encoder de clasificacion).
- Latencia y throughput: el autor declara deteccion "en milisegundos", pero no se publican cifras concretas de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronJean v2.9 ModernBERT WAF | 149 M | 8.192 tokens (chunking hasta 100 KB) | Clasificacion WAF | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | 8.192 tokens | Encoder general (base) | Apache 2.0 | Hugging Face |
| Modelos de clasificacion WAF basados en BERT/RoBERTa | No disponible | 512 tokens tipicamente | Clasificacion WAF | Variable | No disponible |

La comparacion con alternativas especificas de WAF no esta disponible en la informacion proporcionada. Frente a su modelo base, IronJean anade el pooling por landmarks HTTP, la normalizacion anti-evasion y la puerta OOD, manteniendo el mismo tamano de parametros.

## Limitaciones y advertencias

- Modelo de investigacion independiente con 441 descargas y 2 likes en el momento de la consulta: no hay evidencia publica de validacion en produccion a gran escala.
- Las afirmaciones de transferencia zero-shot a 103 idiomas y de cobertura de 22 familias de ataque y CVEs 2024-2026 provienen de la model card del autor y no estan respaldadas por tablas de benchmarks en la informacion disponible.
- Riesgo de falsos positivos y negativos en trafico legitimo atipico; el autor recomienda explicitamente evaluacion en modo sombra y calibracion de umbrales antes de bloquear.
- La puerta OOD es fail-closed: peticiones con energia anomala deben tratarse como sospechosas, lo que puede incrementar la carga de revision humana si no se calibra.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones ni gestionar conversaciones; la interpretabilidad depende de la telemetria OOD.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base ModernBERT.
- El repositorio ocupa 18,6 GB por las multiples exportaciones ONNX; el despliegue debe seleccionar solo el artefacto necesario.
- No se detallan sesgos conocidos ni la composicion exacta del dataset de entrenamiento, lo que dificulta auditar posibles sesgos por idioma o dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Discusion sobre la puerta de energia de Helmholtz: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- Discusion sobre vectores de ataque soportados: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Discusion sobre adaptacion de dominio WAF: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/2
- ONNX Runtime: https://onnxruntime.ai/
