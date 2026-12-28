# Metabaron6/IronJean-v2-ModernBERT-WAF

## Resumen
IronJean-v2-ModernBERT-WAF es un clasificador de texto basado en ModernBERT-base (149 M de parámetros) orientado a la detección de ataques en firewalls de aplicaciones web (WAF). Lo desarrolla el usuario Metabaron6 como investigación independiente y se distribuye con licencia Apache 2.0 en Hugging Face. Su función es analizar peticiones HTTP completas —método, URI, cabeceras y cuerpo— para clasificar tráfico malicioso frente a legítimo en pasarelas REST, endpoints de agentes de IA (MCP, A2A) y entornos bancarios o sanitarios.

El modelo aprovecha la ventana de contexto de 8.192 tokens de ModernBERT con atención por ventana deslizante y RoPE, y añade un pipeline de evasión anti-ofuscación (decodificación recursiva de URL, Base64 y Unicode) y una capa de seguridad fuera de distribución (OOD) mediante una puerta de energía libre de Helmholtz. Se entrenó sobre 11 idiomas, aunque el autor declara transferencia zero-shot a 133 idiomas y más de 50 sistemas de escritura. Es relevante porque combina una arquitectura transformer eficiente en contexto largo con clasificación de seguridad de baja latencia, algo poco habitual en modelos WAF abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder, RoPE, Flash Attention, atención por ventana deslizante) |
| Parametros totales | 149.015.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, FP16, QUInt8; CUDA en bfloat16 |
| Idiomas soportados | 11 entrenados (EN, FR, DE, ES, ZH, JA, KO, HI, TH, AR, RU); el autor declara transferencia a 133 idiomas y 50+ escrituras |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
El modelo parte de `answerdotai/ModernBERT-base`, un transformer encoder de 149 M de parámetros con codificación posicional rotatoria (RoPE), Flash Attention y atención por ventana deslizante, que le permite procesar hasta 8.192 tokens. Sobre esa base, IronJean-v2 añade dos componentes propietarios descritos en la model card: un mecanismo de **Vectorized Landmark Pooling** que agrega la representación a partir de los tokens `[SEP]`, y una **puerta de energía libre de Helmholtz** con enfoque fail-closed para separar tráfico conocido de anomalías fuera de distribución y sondas zero-day.

El pipeline previo a la clasificación incluye decodificación recursiva (URL, Base64, Unicode, canonicalización multipart) y anonimización de IP y dominios, con paridad declarada entre implementaciones en Python y Java. El autor indica que el entrenamiento se realizó exclusivamente con conjuntos de datos abiertos y sintéticos debidamente depurados, como parte de una investigación independiente. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Clasificación binaria o multiclase de peticiones HTTP maliciosas frente a legítimas en pasarelas API.
- Detección de vectores de ataque agrupados por el autor en 22 familias, con CVE recientes (2024–2026) y técnicas de evasión.
- Análisis de protocolos empresariales: REST/JSON, GraphQL, SOAP/SAML, gRPC, MCP y Google A2A.
- Inspección de formatos específicos: HL7 v2, FHIR R4, DICOMweb, X.509 PEM, JWKS, ISO 20022, EBICS H005, SWIFT FIN, CFONB, Factur-X, UBL, STIX, OData y OpenAPI.
- Pipeline anti-ofuscación con decodificación recursiva de codificaciones URL, Base64 y Unicode y canonicalización multipart.
- Detección fuera de distribución (OOD) mediante energía libre de Helmholtz y entropía de Shannon binaria como señales de telemetría.
- Capacidades multilingües: entrenamiento en 11 idiomas y transferencia zero-shot a 133 según el autor.
- Compatibilidad con PyTorch y ONNX Runtime; endpoints compatibles con text-embeddings-inference.

## Casos de uso
- **WAF en pasarela API REST**: el modelo recibe la petición HTTP completa (método, URI, cabeceras y cuerpo) hasta 8.192 tokens y emite una puntuación de riesgo para bloquear o permitir; es adecuado porque evita truncar cargas grandes que suelen esconder payloads maliciosos.
- **Protección de endpoints de agentes de IA (MCP/A2A)**: clasifica mensajes JSON-RPC y llamadas a herramientas frente a inyecciones de prompt o invocaciones no autorizadas, dado el soporte específico declarado para estos protocolos.
- **Seguridad en banca y fintech**: inspecciona mensajes ISO 20022, SWIFT FIN, EBICS y CFONB en pasarelas de pagos, lo que encaja con el etiquetado de fintech y banking del modelo.
- **Protección de API sanitarias**: analiza peticiones con payloads HL7 v2, FHIR R4 y DICOMweb en gateways clínicos para bloquear exfiltración de datos o peticiones malformadas.
- **Detección de anomalías y cero días**: la puerta de energía libre de Helmholtz permite rechazar tráfico fuera de distribución no visto en entrenamiento, útil en hubs expuestos a sondas desconocidas.
- **Normalización defensiva de entradas**: el pipeline de decodificación recursiva permite usarlo como filtro previo a otros sistemas para neutralizar cargas ofuscadas con URL o Unicode.
- **Monitorización en tiempo real de tráfico**: al ejecutarse en ONNX con cuantización QUInt8 puede desplegarse en CPU con latencia de milisegundos según el autor, adecuado para inspección inline de alto volumen.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K ni métricas de clasificación como accuracy, F1, precision o recall) en la información disponible. La model card cita métricas `accuracy`, `f1`, `precision` y `recall` en los metadatos, pero no aporta valores concretos.

## Requisitos de hardware
- VRAM en FP32: aproximadamente 0,6 GB para 149 M de parámetros.
- VRAM en FP16: aproximadamente 0,3 GB.
- En CPU con cuantización QUInt8: ejecutable sin GPU, con menor huella de memoria.
- GPU recomendadas: cualquier GPU consumer con más de 2 GB (GTX 1660, RTX 3060, RTX 4090) puede ejecutar el modelo holgadamente por su tamaño reducido; no requiere A100 ni H100.
- Opciones de despliegue: PyTorch (transformers), ONNX Runtime (FP32, FP16 GPU, QUInt8 CPU) y text-embeddings-inference.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la afirmación genérica de "milisegundos" en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronJean-v2-ModernBERT-WAF | 149 M | 8.192 | WAF HTTP, seguridad | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8.192 | Encoder generalista | Apache 2.0 | Hugging Face |
| ModernBERT-large | 395 M | 8.192 | Encoder generalista | Apache 2.0 | Hugging Face |
| Modelos WAF comerciales (p. ej. ModSecurity con CRS) | no disponible | variable | Basado en reglas | variable | independiente |

El autor no proporciona comparaciones cuantitativas con estos modelos en la información disponible.

## Limitaciones y advertencias
- No se publican resultados numéricos de benchmarks de clasificación; la eficacia real en producción no está verificable desde la información disponible.
- El entrenamiento se realizó con datos sintéticos y abiertos según el autor, sin detalle sobre tamaño ni composición, lo que dificulta evaluar sesgos o cobertura efectiva.
- La división entre 11 idiomas entrenados y 133 idiomas "benchmarked" puede inducir a error sobre el rendimiento real en idiomas no vistos.
- La detección OOD mediante energía libre de Helmholtz es un enfoque de investigación; no se detallan tasas de falsos positivos ni calibración en producción.
- El repositorio ocupa 21,2 GB por la inclusión de múltiples exportaciones (ONNX FP32, FP16, QUInt8, safetensors); conviene seleccionar únicamente el artefacto necesario.
- Las etiquetas del modelo mencionan decenas de protocolos y estándares, pero no se aportan métricas por protocolo que respalden su cobertura uniforme.
- La licencia Apache 2.0 permite uso comercial, aunque el autor no ofrece garantías de idoneidad ni soporte.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí de clasificaciones erróneas en tráfico legítimo con estructuras complejas o legítimamente ofuscado.

## Enlaces
- Hugging Face: https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF
- Playground: https://huggingface.co/spaces/Metabaron6/IronJean-v2-Playground
- Matriz de compatibilidad (discusión 6): https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/6
- Puerta de Helmholtz y calibración OOD (discusión 5): https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/5
- Vectores de ataque soportados (discusión 1): https://huggingface.co/Metabaron6/IronJean-v2-ModernBERT-WAF/discussions/1
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- ONNX Runtime: https://onnxruntime.ai/
