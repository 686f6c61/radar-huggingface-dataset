# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen

IronJean v2.7 ModernBERT WAF es un modelo de clasificación de texto especializado en la detección de ataques contra aplicaciones web (WAF, Web Application Firewall). Lo desarrolla un autor independiente bajo el alias Metabaron6 y se construye mediante ajuste fino sobre `answerdotai/ModernBERT-base`, un transformer encoder de 149 millones de parámetros con ventana de contexto de 8.192 tokens. El modelo clasifica peticiones HTTP completas (método, URI, cabeceras y cuerpo) para determinar si constituyen un intento de explotación, cubriendo familias de ataque como inyección SQL, XSS, inyección de comandos, path traversal, deserialización insegura y bypass de autenticación JWT, entre otras.

El problema que aborda es la sustitución de las reglas regex tradicionales y de los clasificadores BERT limitados a 512 tokens, que sufren truncamiento en cuerpos de petición grandes y sobreajuste léxico. IronJean incorpora mecanismos propios de normalización anti-evasión multi-pasada, anonimización de indicadores de red (IPs, dominios) y troceado por ventanas deslizantes con salida temprana cabeza-cola, lo que le permite inspeccionar payloads de más de 8.000 caracteres sin puntos ciegos. Se distribuye con licencia Apache 2.0 y pesos en safetensors, ONNX (FP32, FP16, QUInt8) y formato PyTorch, además de código personalizado (`modeling_ironjean.py`) para su pipeline de inferencia.

El modelo se presenta como un checkpoint base de transferencia para evaluación en modo sombra y calibración de umbrales sobre telemetría propia, más que como un motor de reglas cerrado. Su relevancia radica en la combinación de contexto largo nativo de ModernBERT con un pipeline de preprocesado específico para protocolos de API empresariales (REST/JSON, GraphQL, XML/SOAP, SAML, OAuth2/OIDC, gRPC) y en la publicación de resultados sobre benchmarks externos de WAF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con Vectorized Landmark Pooling y chunking deslizante |
| Parametros totales | 149.015.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE + Flash Attention / Unpadding) |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16, ONNX QUInt8; CUDA bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (transformers) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer con atención bidireccional, RoPE (rotary position embeddings), Flash Attention y unpadding, que ofrece una ventana de 8.192 tokens frente a los 512 de BERT clásico. Sobre esa base, el autor añade una capa de clasificación con "Vectorized Landmark Pooling", que agrega información de los cuatro puntos de anclaje HTTP (método, URI, cabeceras y cuerpo) en lugar de depender únicamente del token `[CLS]`. El pipeline incluye un `HTTPNormalizer` v2.7 con normalización recursiva anti-evasión multi-pasada y anonimización de indicadores de red (IPs, dominios, tokens JWT) para evitar que el modelo memorice artefactos léxicos.

El troceado es adaptativo según el hardware: en GPU usa ventanas de 7.600 caracteres y en CPU ventanas de 1.800 caracteres con solapamiento de 300 y hasta 64 fragmentos, optimizando el uso de caché L3. La evaluación de fragmentos sigue un orden "cabeza-cola" (`head_tail_first=True`) con salida temprana, de modo que los ataques colocados al final del cuerpo se detectan en el segundo fragmento en lugar de recorrer todo el payload. El autor menciona el uso de WiSE-FT (weight-space ensembling) para adaptación de dominio sin olvido catastrófico y un "Swagger Synthesizer" que ingiere contratos OpenAPI 2.0/3.x para generar esquemas de validación. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que proviene de fuentes open source y sintéticas "completamente limpias".

## Capacidades

- Clasificación binaria de peticiones HTTP como benignas o maliciosas, con salida de probabilidad y etiqueta.
- Detección de 22 familias de ataque, incluidas inyección SQL, XSS, inyección de comandos, path traversal, deserialización insegura, SSRF, XXE, inyección de plantillas y bypass de autenticación JWT.
- Cobertura de CVEs modernas (2024-2026) y técnicas de evasión, según la discusión del autor.
- Inspección de payloads superiores a 8.000 caracteres o 8.192 tokens sin truncamiento, mediante chunking deslizante.
- Soporte nativo de múltiples protocolos de API: REST/JSON, GraphQL, XML/SOAP, SAML 2.0, OAuth2/OIDC, Form/Multipart y gRPC.
- Normalización de JWT de cinco segmentos (JWE) para detección de bypass tipo CVE-2026-29000.
- Capacidad de adaptación de dominio mediante ingesta de contratos Swagger/OpenAPI.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- **Gateway de API en producción**: el modelo se integra como clasificador previo al enrutamiento para inspeccionar cada petición REST/JSON completa (cabeceras y cuerpo) y bloquear payloads maliciosos antes de que lleguen a los microservicios, aprovechando la ventana de 8.192 tokens para no truncar cuerpos grandes.
- **Modo sombra sobre telemetría existente**: al ser un checkpoint base de transferencia, permite ejecutar en paralelo al WAF actual, comparar veredictos y calibrar umbrales antes de activar el bloqueo, sin riesgo de falsos positivos en producción.
- **Protección de endpoints GraphQL y SOAP**: el pipeline reconoce la gramática de estos protocolos, por lo que puede detectar inyecciones en consultas GraphQL anidadas o en sobres SOAP que los WAF basados en regex suelen dejar pasar.
- **Validación de autenticación JWT/OAuth2**: la normalización específica de tokens JWT (incluido el caso JWE de cinco segmentos) permite detectar intentos de bypass de autenticación en flujos OIDC y OAuth2.
- **Análisis forense de tráfico histórico**: el modelo puede reclasificar logs HTTP almacenados para identificar incidentes no detectados previamente, con la ventaja de que el chunking cabeza-cola reduce la latencia en cuerpos grandes.
- **Integración en pipelines DevSecOps**: el playground en Hugging Face Spaces y los formatos ONNX permiten probar peticiones concretas durante el desarrollo y desplegar el mismo modelo en Java (DJL) o Python sin reentrenamiento.
- **Filtrado en el borde (edge) con CPU**: la variante ONNX QUInt8 con ventanas de 1.800 caracteres está pensada para ejecutarse en CPU con latencias del orden de segundos, lo que permite desplegarla en gateways sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados que se presentan a continuación proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| Global (160.500 payloads) | Accuracy | 99,9994 % |
| Global | Precision / FPR | 100,0000 % / 0,0000 % |
| Global | Recall / FNR | 99,9988 % / 0,0012 % |
| Enterprise Hard-Negative Holdout | Accuracy | 100,00 % (24/24) |
| Zero-Day CVE Holdout | Accuracy | 100,00 % (67/67) |
| waf-bench | Accuracy | 100,00 % |
| gotestwaf | Accuracy | 100,00 % |
| shengqin-waf | Accuracy / F1 | 99,98 % / 99,99 % |
| Postman-Echo (integracion) | PASS | 227/227 (14,94 s, 160 ms medio E2E en Java DJL ONNX) |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador de seguridad y no un modelo generativo.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un encoder de 149 millones de parámetros, la inferencia en FP16 requiere aproximadamente 300 MB de pesos más memoria de activaciones; en FP32, unos 600 MB. Las cifras reales dependen del tamaño de la ventana de contexto y del lote.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor menciona ejecución en CUDA con bfloat16. GPUs como RTX 4090, A100 o H100 no son necesarias pero ofrecen mayor throughput.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con cuantización QUInt8.
- **Opciones de despliegue**: ONNX Runtime (CPU y GPU, con `CPUExecutionProvider`), PyTorch con transformers, Java DJL, y el pipeline personalizado `IronJeanWAFPipeline`. El modelo es compatible con Text Embeddings Inference y endpoints de Hugging Face.
- **Latencia y throughput**: el autor reporta 156,50 ms para un payload SQLi de 21,5 KB colocado al final del cuerpo en ONNX FP16 GPU (con 2 de 4 fragmentos evaluados) y menos de 1 s en ONNX QUInt8 CPU. La latencia media E2E en las pruebas de integración Java DJL es de 160 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronJean v2.7 ModernBERT WAF | 149 M | 8.192 tokens | Clasificacion WAF | Apache 2.0 | Hugging Face |
| ModernBERT-base (base) | 149 M | 8.192 tokens | Clasificacion generica | Apache 2.0 | Hugging Face |
| BERT-base WAF clasico | 110 M | 512 tokens | Clasificacion WAF | Apache 2.0 | Hugging Face |
| Modelos WAF basados en regex | no aplica | no aplica | Reglas | variable | Variable |

La comparación con alternativas específicas de WAF basadas en transformers es limitada porque no se dispone de datos públicos de otros modelos equivalentes en la información proporcionada. Frente a ModernBERT-base, IronJean añade el pipeline de normalización HTTP, el pooling por landmarks y el chunking adaptativo; frente a BERT-base, la ventaja principal es la ventana de contexto 16 veces mayor y la ausencia de truncamiento.

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara soporte para inglés; las peticiones con contenido en otros idiomas pueden degradar la precisión.
- **Sesgos y sobreajuste**: los resultados del 100 % en varios conjuntos de evaluación proceden de datos del propio autor y no han sido verificados de forma independiente; existe riesgo de sobreajuste a los datasets de prueba.
- **Alucinación**: al ser un clasificador, no genera texto, pero puede producir falsos negativos en ataques novedosos no representados en el entrenamiento.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- **Dependencia de código personalizado**: requiere cargar `modeling_ironjean.py` con `trust_remote_code=True`, lo que implica ejecutar código del autor y auditar su contenido antes de desplegarlo.
- **Tamaño del repositorio**: 14,5 GB, lo que incluye múltiples formatos de pesos (safetensors, ONNX FP32/FP16/QUInt8) y puede complicar el despliegue en entornos con almacenamiento limitado.
- **Producción**: el autor lo describe como checkpoint base para evaluación en modo sombra, no como motor listo para bloquear tráfico sin calibración previa; se recomienda validar con telemetría propia antes de activar el bloqueo.
- **Cobertura de ataques**: aunque declara 22 familias y CVEs recientes, no se detalla la lista completa ni la fecha de corte de las CVEs cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground interactivo: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Discusión sobre vectores de ataque soportados: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Discusión sobre adaptación de dominio (Landmark Pooling + WiSE-FT + Swagger Synthesizer): https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/2
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- ONNX Runtime: https://onnxruntime.ai/
