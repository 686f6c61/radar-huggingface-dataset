# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen

IronJean v2.7 ModernBERT WAF es un modelo de clasificación de texto especializado en la detección de ataques contra aplicaciones web, desarrollado por el autor independiente Metabaron6. Se construye sobre `answerdotai/ModernBERT-base` y está diseñado específicamente para actuar como motor de decisión en pasarelas de API REST y microservicios, clasificando peticiones HTTP completas (método, URI, cabeceras y cuerpo) como maliciosas o benignas. Su propuesta diferencial es la inspección de payloads de API estructurados (JSON/REST, GraphQL, XML/SOAP, SAML, OAuth2/OIDC, multipart, gRPC) sin truncamiento, aprovechando la ventana de contexto de 8.192 tokens de ModernBERT.

El modelo incorpora innovaciones propias sobre la arquitectura base: "Vectorized Landmark Pooling" para agregar las representaciones de los cuatro puntos de anclaje HTTP, normalización anti-evasión recursiva multipaso, anonimización de landmarks de red y troceado sintáctico con ventana deslizante adaptativo a CPU/GPU con salida temprana cabeza+cola. Además, expone una compuerta de energía de Helmholtz y entropía de Shannon para telemetría de detección fuera de distribución (OOD), orientada a la calibración de umbrales y al aprendizaje activo sobre tráfico de producción.

Con 149.015.810 parámetros y licencia Apache 2.0, se posiciona como un checkpoint base de WAF para transferencia de aprendizaje y evaluación en modo sombra, no como un motor de reglas cerrado. El autor reporta métricas muy altas sobre sus propios conjuntos de evaluación, si bien estas no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con Vectorized Landmark Pooling y pooling personalizado |
| Parametros totales | 149.015.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE, Flash Attention, unpadding) más ventana deslizante para cuerpos mayores |
| Tipos de cuantizacion | ONNX FP32, FP16, QUInt8; CUDA bfloat16 |
| Idiomas soportados | Inglés y francés (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch; compatible con text-embeddings-inference |
| Tarea | Clasificación de texto (text-classification) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamaño del repositorio | 14,5 GB |
| Descargas | 408 |
| Fecha de creación | 2026-10-11 |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer con atención de ventana deslizante, RoPE y soporte de Flash Attention, y le añade una cabeza de clasificación binaria (malicioso/benigno) con una capa de agregación denominada Vectorized Landmark Pooling. Esta agrega de forma vectorizada las representaciones correspondientes a los cuatro landmarks HTTP (METHOD, URI, HEADERS, BODY) en lugar de depender únicamente del token `[CLS]`. El pipeline de preprocesado incluye una normalización anti-evasión recursiva multipaso (HTTPNormalizer v2.7) y un troceado con ventana deslizante y salida temprana para cuerpos que superan los 8.000 caracteres, de modo que se evalúan porciones cabeza y cola antes de recorrer el cuerpo completo.

El entrenamiento se realizó, según el autor, exclusivamente con datos open source limpiados y datos sintéticos, incluyendo un "Swagger Synthesizer" que genera ejemplos a partir de contratos OpenAPI 2.0/3.x para adaptar el modelo al dominio WAF sin olvido catastrófico (técnica WiSE-FT). La model card menciona 160.500 payloads de evaluación y familias de ataque correspondientes a CVEs de 2024-2026, pero no detalla el volumen exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifica la configuración de hiperparámetros ni el número de épocas.

## Capacidades

- Clasificación binaria de peticiones HTTP completas como maliciosas o benignas, cubriendo método, URI, cabeceras y cuerpo.
- Detección de 22 familias de ataque, incluyendo inyección SQL, XSS, path traversal, command injection, SSRF, deserialización insegura y técnicas de evasión modernas.
- Inspección de payloads estructurados: REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, formularios multipart y gRPC.
- Manejo de cuerpos de más de 8.192 tokens mediante troceado con ventana deslizante y salida temprana.
- Telemetría OOD opcional mediante energía de Helmholtz y entropía de Shannon, con salida estructurada (`free_energy`, `entropy_bits`, `z_safe`, `z_attack`, `requires_ood_audit`).
- API de pipeline compatible con Hugging Face (`IronJeanWAFPipeline`) con métodos `pipe(req)` y `pipe.predict_with_energy(req)`.
- Exportación a ONNX en FP32, FP16 y QUInt8, y ejecución en CUDA con bfloat16.
- Soporte multilingüe limitado a inglés y francés según las etiquetas de la model card.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Pasarela de API en producción (modo sombra):** desplegar el modelo en paralelo al WAF existente para clasificar tráfico real sin bloquear, comparando sus decisiones con las reglas actuales y calibrando umbrales antes de activar el bloqueo.
- **Protección de endpoints REST/JSON:** inspeccionar cuerpos JSON completos de más de 8.000 caracteres sin truncamiento, detectando payloads anidados que los clasificadores de 512 tokens no pueden analizar.
- **Detección de ataques zero-day y anomalías:** usar la compuerta de energía de Helmholtz para marcar peticiones con alta energía o entropía anómala como candidatas a auditoría OOD, alimentando un bucle de aprendizaje activo.
- **Filtrado de GraphQL y SOAP:** clasificar consultas GraphQL y sobres XML/SOAP, protocolos habitualmente mal cubiertos por reglas regex, aprovechando la adaptación al dominio de API del modelo.
- **Evaluación de seguridad en CI/CD:** ejecutar el modelo como paso de validación sobre colecciones de peticiones (Postman, ficheros HAR) para detectar regresiones en la superficie de ataque antes de desplegar cambios de API.
- **Transferencia de aprendizaje a dominio propio:** partir del checkpoint y aplicar WiSE-FT o ajuste ligero con telemetría local para adaptar el modelo al vocabulario y esquema de una organización concreta.
- **Generación de datos de prueba a partir de OpenAPI:** emplear el Swagger Synthesizer descrito para crear ejemplos sintéticos de peticiones maliciosas y benignas a partir de los contratos de la API propia.

## Benchmarks y rendimiento

Los resultados siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Métrica | Resultado reportado |
|---|---|---|
| Conjunto global (160.500 payloads) | Accuracy | 99,9994 % |
| Conjunto global | Precision / FPR | 100,0000 % / 0,0000 % |
| Conjunto global | Recall / FNR | 99,9988 % / 0,0012 % |
| Enterprise Hard-Negative Holdout | Aciertos | 24/24 (100 %) |
| Zero-Day CVE Holdout | Aciertos | 67/67 (100 %) |
| waf-bench | Accuracy | 100,00 % |
| gotestwaf | Accuracy | 100,00 % |
| shengqin-waf | Accuracy / F1 | 99,98 % / 99,99 % |
| Postman-Echo (integración) | PASS | 227/227 (14,94 s, 160 ms E2E medio en Java DJL ONNX) |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- **VRAM estimada:** alrededor de 600 MB en FP32 para los 149 M de parámetros, unos 300 MB en FP16 y unos 150 MB en QUInt8, sin contar el overhead de activaciones y del tokenizador.
- **GPU recomendadas:** cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son suficientes. El modelo cabe holgadamente en GPU de consumo.
- **CPU:** viable para inferencia en tiempo real gracias a las exportaciones ONNX; el autor reporta 160 ms de latencia E2E media en Java DJL ONNX sobre su entorno de pruebas.
- **Opciones de despliegue:** transformers, ONNX Runtime, text-embeddings-inference, endpoints compatibles de Hugging Face, y el pipeline propio `IronJeanWAFPipeline`.
- **Throughput:** no disponible de forma agregada; solo se publica la latencia media por petición del test de integración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronJean v2.7 ModernBERT WAF | 149 M | 8.192 tokens + ventana deslizante | Clasificación WAF | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8.192 tokens | Encoder generalista | Apache 2.0 | Hugging Face |
| Clasificadores BERT de 512 tokens para WAF | ~110 M | 512 tokens | Clasificación WAF | Variable | Variable |
| Motores de reglas (ModSecurity/CRS) | No aplica | No aplica | Filtrado por reglas | Apache 2.0 | Amplia |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada, ya que no se aportan resultados de modelos competidores sobre los mismos conjuntos de evaluación.

## Limitaciones y advertencias

- Las métricas reportadas (99,9994 % de accuracy, 0 falsos positivos) proceden del autor y de conjuntos de evaluación propios; no hay validación independiente ni comparación con benchmarks públicos de WAF.
- El modelo solo declara soporte de inglés y francés; el rendimiento en otros idiomas no está caracterizado.
- Riesgo de alucinación no aplicable por ser un clasificador, pero sí de falsos negativos ante ataques noveles no representados en el entrenamiento; la compuerta OOD mitiga parcialmente este riesgo sin eliminarlo.
- La adaptación a protocolos muy específicos de una organización requerirá ajuste fino o WiSE-FT con telemetría propia.
- El repositorio ocupa 14,5 GB, principalmente por las múltiples exportaciones ONNX; conviene descargar solo los artefactos necesarios.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- El modelo debe desplegarse en modo sombra y calibrarse antes de activar bloqueos automáticos, dado el impacto de un falso positivo en disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground interactivo: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Discusión sobre vectores de ataque: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Discusión sobre adaptación de dominio WAF: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/2
- Discusión sobre la compuerta de energía de Helmholtz: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- ONNX Runtime: https://onnxruntime.ai/
