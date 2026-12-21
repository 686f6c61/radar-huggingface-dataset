# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen

IronJean-v2-ModernBERT-WAF es un modelo de clasificación de texto desarrollado por Metabaron6, construido sobre `answerdotai/ModernBERT-base` y orientado a la detección de amenazas en pasarelas de API REST, microservicios y entornos de banca y fintech. Funciona como un Web Application Firewall (WAF) basado en transformer: clasifica peticiones HTTP completas (método, URI, cabeceras y cuerpo) para identificar tráfico malicioso o anómalo.

El modelo incorpora una arquitectura propia denominada Vectorized Landmark Pooling, normalización anti-evasión en múltiples pasadas (`HTTPNormalizer v2.9`) que cubre caracteres de ancho completo, alfanuméricos matemáticos, etiquetas Unicode de contrabando y canonicalización multipart RFC 2046, además de una puerta OOD basada en energía libre de Helmholtz con criterio fail-closed. Aprovecha la ventana de contexto de 8.192 tokens de ModernBERT (RoPE + Flash Attention) para inspeccionar cuerpos de petición de más de 8.000 caracteres sin truncamientos.

Su relevancia actual radica en la combinación de detección determinista a nivel de milisegundo con soporte declarado para más de 60 protocolos empresariales (GraphQL, HL7/FHIR, X.509, ISO 20022, MCP, A2A, STIX 2.1, entre otros) y entrenamiento en 11 idiomas con transferencia zero-shot declarada a 133 idiomas. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con Vectorized Landmark Pooling |
| Parametros totales | 149.015.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (con ventana deslizante y chunking adaptativo CPU/GPU) |
| Tipos de cuantizacion | ONNX FP32, FP16, QUInt8; CUDA bfloat16 |
| Idiomas soportados | 11 entrenados (EN, FR, DE, ES, ZH, JA, KO, HI, TH, AR, RU); 133 evaluados en zero-shot |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` y añade una capa de pooling propia (Vectorized Landmark Pooling) junto con un pipeline de normalización de peticiones HTTP en varias pasadas. ModernBERT aporta atención con RoPE, Flash Attention y unpadding, lo que permite procesar secuencias de hasta 8.192 tokens de forma eficiente. El pipeline de preprocesado incluye la eliminación de caracteres de ancho cero, normalización de alfanuméricos matemáticos (U+1D400–U+1D7FF), caracteres encerrados, etiquetas Unicode de contrabando (U+E0001–U+E007F) y canonicalización de multipart RFC 2046.

El entrenamiento se realizó, según el autor, exclusivamente con conjuntos de datos de código abierto y sintéticos completamente depurados, como parte de una investigación independiente. El modelo incluye una puerta de detección fuera de distribución (OOD) basada en energía libre de Helmholtz y entropía de Shannon binaria, con comportamiento fail-closed, calibrada para rechazar entradas no vistas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, lo que resulta esperable en un modelo de clasificación.

## Capacidades

- Clasificación de peticiones HTTP completas (método, URI, query string, cabeceras y cuerpo) para detección de ataques web.
- Detección de patrones OWASP y tráfico malicioso en API gateways.
- Normalización anti-evasión en múltiples pasadas frente a ofuscación Unicode.
- Detección de anomalías y de entradas fuera de distribución mediante puerta de energía de Helmholtz.
- Soporte declarado de más de 60 formatos y protocolos empresariales: REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, HL7 v2, FHIR R4, DICOMweb, X.509, JWKS, ISO 20022, EBICS H005, SWIFT FIN, CFONB, UBL 2.1 Factur-X, MCP JSON-RPC, Google A2A, STIX 2.1, GeoJSON, OpenAPI 3.1, OData v4, JSON:API, ConnectRPC, JSON Patch RFC 6902, CloudEvents, iCalendar, gRPC.
- Procesamiento de cuerpos de petición grandes (hasta 100 KB o más) mediante chunking con ventana deslizante y salida temprana cabeza-cola.
- Multilingüe: 11 idiomas entrenados y transferencia zero-shot declarada a 133 idiomas y 50+ sistemas de escritura.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Protección de API gateways REST: el modelo clasifica cada petición entrante antes de enrutarla al backend, aprovechando la ventana de 8.192 tokens para inspeccionar cabeceras y cuerpo completos sin truncar. Es adecuado por su latencia declarada de milisegundos y su soporte de protocolos como OpenAPI 3.1 y GraphQL.
- Seguridad en banca y fintech: detección de intentos de inyección o manipulación en mensajes ISO 20022, SWIFT FIN, EBICS, CFONB y Factur-X, formatos que el modelo declara validar. Encaja en pasarelas de pago donde se requiere inspección semántica del contenido financiero.
- Protección de endpoints de IA y agentes: los protocolos MCP JSON-RPC y Google A2A están entre los formatos soportados, lo que permite filtrar tráfico malicioso dirigido a servidores de herramientas y agentes antes de que alcancen la lógica de negocio.
- Detección de ataques de evasión Unicode: la normalización en varias pasadas (ancho completo, alfanuméricos matemáticos, etiquetas de contrabando, caracteres de ancho cero) resulta útil frente a atacantes que ofuscan payloads para evadir WAFs basados en reglas léxicas.
- Inspección de tráfico sanitario: el soporte de HL7 v2, FHIR R4 y DICOMweb permite desplegar el modelo delante de APIs clínicas para detectar peticiones anómalas sin exponer datos de pacientes a servicios externos.
- Filtrado de contenido en pasarelas multi-tenant: la puerta OOD con criterio fail-closed permite rechazar peticiones con formatos o codificaciones no vistas durante el entrenamiento, reduciendo el riesgo de falsos negativos ante entradas desconocidas.
- Análisis de inteligencia de amenazas: los formatos STIX 2.1 y GeoJSON están soportados, lo que habilita su uso en pipelines de ingestión de indicadores de compromiso para validar la estructura y detectar contenido malicioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas declaradas (accuracy, f1, precision, recall) y una evaluación de transferencia zero-shot con resultado de 366/366 (100,0 %) en ONNX FP16 GPU y QUInt8 CPU sobre 133 idiomas y 50+ sistemas de escritura, pero no se proporcionan tablas numéricas detalladas ni comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149 millones de parámetros, aproximadamente 0,6 GB en FP32, 0,3 GB en FP16/bfloat16 y alrededor de 0,15 GB en cuantización de 8 bits, sin contar el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El autor declara soporte de CUDA bfloat16.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU mediante ONNX QUInt8.
- Opciones de despliegue: ONNX Runtime (FP32, FP16, QUInt8), Transformers con PyTorch, Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama, que no son adecuados para un encoder de clasificación.
- Latencia y throughput estimados: el autor declara detección determinista a nivel de milisegundo, sin cifras concretas de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronJean-v2-ModernBERT-WAF | 149 M | 8.192 tokens | Clasificación WAF multilingüe | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8.192 tokens | Encoder base multilingüe | Apache 2.0 | Hugging Face |
| Modelos WAF basados en reglas (p. ej. ModSecurity CRS) | No aplica | No aplica | Detección por firmas | Apache 2.0 / GPL | Ampliamente disponible |

La comparación directa con otros clasificadores WAF basados en transformer no está disponible en la información proporcionada. Frente a ModernBERT-base, IronJean añade la cabeza de clasificación, el pipeline de normalización HTTP y la puerta OOD. Frente a WAFs de reglas como ModSecurity CRS, la diferencia principal es el enfoque semántico frente al léxico, aunque no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al entrenarse con datos sintéticos y de código abierto, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de clasificación y no generativo, no produce texto libre; el riesgo se traslada a falsos positivos y falsos negativos en la detección.
- Limitaciones de contexto o idioma: aunque se declara transferencia zero-shot a 133 idiomas, solo 11 están entrenados explícitamente; el rendimiento en el resto no está respaldado por métricas públicas detalladas. Los cuerpos superiores a 8.192 tokens requieren chunking, lo que puede introducir dependencias entre fragmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No se declaran restricciones adicionales.
- Caveats para producción: el modelo es una investigación independiente con 409 descargas y 2 likes en el momento de la consulta; no hay evidencia de despliegues en producción ni auditorías externas. La puerta OOD fail-closed puede rechazar tráfico legítimo con formatos poco comunes. El tamaño del repositorio (20,7 GB) es desproporcionado para un modelo de 149 millones de parámetros, probablemente por artefactos de entrenamiento o múltiples exportaciones ONNX, lo que conviene revisar antes de desplegar. No se han publicado benchmarks independientes que validen las cifras declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Matriz de compatibilidad (idiomas, scripts, formatos y runtimes): https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/6
- Calibración de energía y OOD: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- ONNX Runtime: https://onnxruntime.ai/
