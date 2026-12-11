# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen

IronJean v2.8 ModernBERT WAF es un modelo de clasificación de texto especializado en seguridad, desarrollado por el usuario independiente Metabaron6. Se construye sobre `answerdotai/ModernBERT-base` y está diseñado específicamente para actuar como Web Application Firewall (WAF) en pasarelas de API REST y microservicios backend modernos. Su propósito es detectar tráfico malicioso (inyecciones, exploits, evasiones) a partir de la inspección semántica de las cuatro partes de una petición HTTP: método, URI, cabeceras y cuerpo.

El modelo emplea una arquitectura transformer encoder derivada de ModernBERT, con 149 millones de parámetros y una ventana de contexto de 8.192 tokens que, combinada con chunking de ventana deslizante, permite inspeccionar cuerpos de petición arbitrariamente grandes sin truncamiento. Incorpora innovaciones propias como el "Vectorized Landmark Pooling", normalización recursiva anti-evitación, anonimización de landmarks de red y una compuerta de detección out-of-distribution basada en energía libre de Helmholtz.

Su relevancia actual radica en que sustituye las reglas regex y los clasificadores BERT de 512 tokens por un enfoque semántico multilingüe (11 idiomas) capaz de cubrir protocolos empresariales estructurados como REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, HL7 v2/FHIR R4, X.509 y gRPC. La licencia Apache 2.0 y la disponibilidad de exportaciones ONNX (FP32, FP16, QUInt8) lo hacen desplegable tanto en CPU como en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con Vectorized Landmark Pooling y sliding-window chunking |
| Parametros totales | 149.015.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE + Flash Attention / Unpadding) |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16, ONNX QUInt8; CUDA bfloat16 |
| Idiomas soportados | EN, FR, DE, ES, ZH, JA, KO, HI, TH, AR, RU (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer que incorpora Rotary Positional Embeddings (RoPE), Flash Attention y mecanismos de unpadding, lo que le permite procesar secuencias de hasta 8.192 tokens de forma eficiente. Sobre esta base, el autor añade capas específicas de dominio: Vectorized Landmark Pooling para agregar las representaciones de las cuatro partes de la petición HTTP (METHOD, URI, HEADERS, BODY), normalización recursiva multi-paso anti-evitación, anonimización de landmarks de red orientada a exploits y un chunking sintáctico con ventana deslizante y salida temprana cabeza+cola adaptado a CPU/GPU.

El entrenamiento se realizó exclusivamente con datasets open source limpiados y datos sintéticos, según indica el autor, e incluye adaptación de dominio mediante WiSE-FT y un "Swagger Synthesizer" que ingiere contratos OpenAPI 2.0/3.x para generar ejemplos de endpoints, parámetros y esquemas JSON/XML/Form. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO (poco probables en un modelo de clasificación). La innovación destacable es la compuerta OOD fail-closed basada en energía libre de Helmholtz y entropía de Shannon binaria, calibrada por cada exportación ONNX.

## Capacidades

- Clasificación de tráfico HTTP malicioso frente a benigno en las cuatro partes de la petición (método, URI, cabeceras, cuerpo).
- Detección de 22 familias de ataques y CVEs modernas (2024-2026), incluyendo técnicas de evasión.
- Inspección de payloads estructurados: REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, HL7 v2/FHIR R4, PEM X.509, Form/Multipart y gRPC.
- Soporte multilingüe nativo en 11 idiomas y 7 scripts no latinos (ZH, JA, KO, HI, TH, AR, RU).
- Detección out-of-distribution mediante energía de Helmholtz para señalar anomalías y zero-days.
- Capacidad de adaptación a dominio mediante WiSE-FT y generación de datos desde contratos Swagger/OpenAPI.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- WAF en pasarela de API REST: el modelo clasifica cada petición entrante en las cuatro landmarks HTTP y bloquea o marca tráfico malicioso antes de que llegue a los microservicios, aprovechando su contexto de 8.192 tokens para cuerpos grandes.
- Detección de inyecciones en APIs GraphQL y XML/SOAP: inspecciona payloads estructurados anidados sin depender de keywords léxicas, lo que reduce falsos positivos frente a reglas regex.
- Protección de APIs sanitarias HL7 v2 y FHIR R4: clasifica mensajes clínicos estructurados para detectar intentos de exfiltración o manipulación sin romper el formato del estándar.
- Validación de flujos OAuth2/OIDC y SAML 2.0: analiza aserciones y tokens en busca de manipulaciones o replay attacks en el plano de autenticación.
- Shadow mode y calibración de umbrales: al ser un checkpoint base abierto, se puede desplegar en modo observación sobre telemetría propia para ajustar umbrales antes de pasar a bloqueo.
- Detección de zero-days y anomalías: la compuerta OOD de energía de Helmholtz permite marcar tráfico no visto para revisión humana y active learning.
- Filtrado en CPU de bajo coste: las exportaciones ONNX QUInt8 permiten ejecutar la clasificación en servidores sin GPU con latencias medias de ~271 ms por petición.
- Integración en pipelines CI/CD de seguridad: análisis de colecciones Postman o tráfico de pruebas para validar la exposición de endpoints antes de desplegar.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Global (160.500 payloads) | 99,9994% accuracy; 100,0000% recall; 99,9988% precision; 0 FN; 1 FP |
| Enterprise Hard-Negative Holdout | 24/24 (100,00%) |
| Zero-Day CVE Holdout | 55/55 recall de ataque (66/67 global) |
| waf-bench | 100,00% |
| openappsec-attacks | 99,99% recall (73.919/73.924) |
| shengqin-waf | 99,91% accuracy; 99,94% F1 |
| gotestwaf | 100,00% precision (0 FP) |
| http-attack-requests | 100,00% precision (0 FP) |
| Postman-Echo (integración) | 227/227 PASS |
| Latencia ONNX FP16 GPU | 15,45 s total; 171 ms media |
| Latencia ONNX QUInt8 CPU | 22,88 s total; 271 ms media |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 149 M de parámetros; en FP16 requiere aproximadamente 0,3 GB de pesos, y en FP32 unos 0,6 GB. Con overhead de activaciones y contexto de 8.192 tokens, se recomienda al menos 2-4 GB de VRAM para GPU.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es lo bastante pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más; también puede ejecutarse en CPU con las exportaciones ONNX QUInt8.
- Opciones de despliegue: ONNX Runtime (FP32, FP16, QUInt8), PyTorch/CUDA bfloat16, Text Embeddings Inference (según tags), endpoints compatibles de Hugging Face.
- Latencia y throughput: ~171 ms de media por petición en ONNX FP16 GPU y ~271 ms en ONNX QUInt8 CPU, según las pruebas del autor sobre Postman-Echo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| IronJean v2.8 ModernBERT WAF | 149 M | 8.192 | Clasificación WAF/seguridad | Apache 2.0 |
| ModernBERT-base | 149 M | 8.192 | Clasificación general | Apache 2.0 |
| BERT-base (clásico) | 110 M | 512 | Clasificación general | Apache 2.0 |
| Modelos WAF basados en regex/reglas | No aplica | No aplica | Detección WAF | Variable |

Frente a ModernBERT-base, IronJean añade cabezas y pooling específicos de dominio HTTP y entrenamiento en seguridad, pero comparte tamaño y contexto. Frente a BERT-base clásico, la ventana de contexto es 16 veces mayor, lo que elimina el truncamiento en cuerpos grandes. No se dispone de datos de benchmarks de modelos WAF comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El modelo es un clasificador, no un generador: no razona, no usa herramientas ni mantiene conversaciones.
- Riesgo de falsos negativos ante ataques adversariales diseñados específicamente contra este modelo o ante distribuciones de tráfico muy distintas del entrenamiento.
- Aunque declara 11 idiomas, la model card original lista solo `en` en el campo de idiomas de Hugging Face; conviene validar el rendimiento multilingüe en el dominio propio.
- La compuerta OOD es fail-closed, lo que puede incrementar las alertas en tráfico legítimo poco frecuente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte empresarial.
- El tamaño del repositorio (16,5 GB) incluye múltiples exportaciones y artefactos, lo que puede complicar el despliegue si no se selecciona solo el formato necesario.
- No hay información sobre sesgos específicos más allá de los inherentes a los datasets de seguridad utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground en vivo: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Vectores de ataque soportados: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Adaptación de dominio WAF: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/2
- Calibración de energía y OOD: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- ONNX Runtime: https://onnxruntime.ai/
