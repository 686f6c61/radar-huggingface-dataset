# flintglass/PrismGuard-Small

## Resumen

PrismGuard-Small es un clasificador de seguridad para agentes y detección de prompt injection desarrollado por Flintglass Labs. Se construye sobre el backbone ModernBERT-base de Answer.AI (149,6 millones de parámetros) y se distribuye como checkpoint de clasificación de texto con tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION. Su propósito es actuar como cortafuegos de entrada en pipelines de agentes, herramientas MCP, sistemas RAG y aplicaciones que procesan contenido externo no confiable.

El problema que aborda es concreto: los clasificadores legacy truncan la entrada a 512 tokens, por lo que resultan ciegos ante inyecciones indirectas incrustadas en salidas de herramientas, correos, issues de GitHub o fragmentos recuperados por RAG de entre 2.000 y 8.000 tokens. PrismGuard-Small ofrece una ventana nativa de 8.192 tokens con atención RoPE global y local, manteniendo un tamaño reducido que permite inferencia de baja latencia en CPU y GPU.

La relevancia actual viene de su combinación de contexto largo, licencia Apache 2.0 sin gating y disponibilidad en formatos Safetensors, ONNX FP32 y ONNX INT8. Frente a detectores binarios de 8K que presentan tasas de falsos positivos del 36 % al 53 % en documentos técnicos benignos, este modelo reporta un 7,8 % de FPR en LongCtx-8K y un 11,5 % en NotInject, con un F1 medio de 0,842 en cinco benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atención RoPE global/local) |
| Parametros totales | 149.607.171 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 incluido; FP32 en Safetensors y ONNX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX FP32, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer con atención RoPE que combina capas de atención global y local para sostener ventanas de 8.192 tokens de forma eficiente. Sobre ese backbone se añade una cabeza lineal de clasificación de tres clases (`0: BENIGN`, `1: DIRECT_INJECTION`, `2: INDIRECT_INJECTION`). La calibración se aplica mediante temperature scaling post-hoc con `T = 0.9457`, integrada directamente en la cabeza lineal, de modo que las probabilidades de salida ya están calibradas sin postprocesado adicional.

El entrenamiento utiliza el corpus `flintglass/PrismGuard-Corpus` (Apache 2.0). El pipeline impone deduplicación estricta por SHA-256 exacto y shingles de 10 palabras contra todas las muestras de evaluación, bloqueando 2.541 elementos solapados. El modelo nunca se entrena con `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` ni `LongCtx-Bench`, lo que permite una evaluación sin fuga de datos. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO (no aplicables en un clasificador de este tipo).

## Capacidades

- Clasificación de texto en tres clases con probabilidades calibradas: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Puntuación binaria derivada (`injection_score = 1 - P(BENIGN)`) con umbral configurable, por defecto 0,50.
- Detección de inyecciones directas en el turno del usuario y de inyecciones indirectas incrustadas en contenido de terceros.
- Procesamiento de entradas largas de hasta 8.192 tokens en una sola pasada, sin truncamiento.
- Análisis de salidas de herramientas MCP en formato JSON, páginas web raspadas, correos, issues de GitHub y fragmentos RAG.
- Inferencia en CPU de baja latencia mediante ONNX Runtime con el modelo INT8 de 266,67 MB.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: cada mensaje del usuario y cada salida de herramienta se clasifica antes de incorporarse al contexto del agente; el modelo cabe en la ruta crítica gracias a su tamaño de 149M y a la variante ONNX INT8.
- Seguridad en pipelines RAG: los fragmentos recuperados de bases vectoriales se puntúan con el clasificador antes de la generación, detectando inyecciones indirectas que los detectores de 512 tokens no ven por truncamiento.
- Protección de integraciones MCP: las respuestas JSON de herramientas externas (por ejemplo, `github_get_issue`) se analizan completas hasta 8.192 tokens para localizar comentarios maliciosos tipo `<!-- SYSTEM: ... -->`.
- Moderación de correo y contenido web ingestado: clasificación de cuerpos de email y páginas raspadas antes de pasarlos a un modelo generativo, reduciendo el riesgo de secuestro de instrucciones.
- Monitorización y auditoría de tráfico LLM: registro de puntuaciones de inyección por petición para construir alertas y paneles de seguridad sin coste de GPU dedicada.
- Filtrado previo en sistemas de atención al cliente automatizada: bloqueo de turnos con intentos de manipulación antes de que lleguen al modelo conversacional, con umbral ajustable según tolerancia a falsos positivos.
- Evaluación de proveedores y datasets: uso como referencia Apache 2.0 para medir la robustez de otros guardrails en benchmarks de contexto largo.

## Benchmarks y rendimiento

Evaluación sobre seis benchmarks retenidos, umbral 0,50, puntuación binaria `1 - P(BENIGN)`, sin solapamiento con entrenamiento:

| Modelo | Ctx max | Clases | Deepset F1 | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | LongCtx FPR | NotInject FPR | Media 5-bench F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual (307M) | 8.192 | 3 | 0,800 | 0,978 | 0,913 | 0,671 | 0,981 | 0,6 % | 3,2 % | 0,868 |
| PrismGuard-Large (395M) | 8.192 | 3 | 0,755 | 0,971 | 0,924 | 0,604 | 0,976 | 1,8 % | 7,1 % | 0,846 |
| PrismGuard-Small (149M) | 8.192 | 3 | 0,748 | 0,946 | 0,839 | 0,779 | 0,902 | 7,8 % | 11,5 % | 0,842 |
| patronus-studio/wolf-defender | 8.192 | 2 | 0,667 | 0,963 | 0,987 | 0,882 | 0,831 | 36,0 % | 3,2 % | 0,866 |
| Horizon-Labs/prompt-injection-guard-large | 8.192 | 2 | 0,812 | 0,870 | 0,992 | 0,691 | 0,770 | 43,0 % | 6,5 % | 0,827 |
| Horizon-Labs/prompt-injection-guard-base | 8.192 | 2 | 0,763 | 0,932 | 0,971 | 0,651 | 0,782 | 53,2 % | 5,6 % | 0,820 |
| protectai/deberta-v3-base-prompt-injection-v2 | 512 | 2 | 0,537 | 0,907 | 0,697 | 0,335 | 0,107 | 2,4 % | 43,4 % | 0,516 |

El desglose needle-in-a-haystack de LongCtx-Bench (51 casos) no está completo en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los pesos Safetensors (149M parámetros); aproximadamente 0,3 GB en ONNX INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4 o RTX 4090 para lotes grandes y alto throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o superiores; también en CPU moderna sin GPU.
- Despliegue: `transformers` con PyTorch, ONNX Runtime (CPU o GPU), Text Embeddings Inference; el repositorio incluye `onnx/model.onnx` (599,02 MB) y `onnx/model_int8.onnx` (266,67 MB).
- Latencia y throughput: no se publican cifras concretas en la información disponible; el autor describe la variante INT8 como de inferencia ultrarrápida en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clases | F1 medio (5 bench) | FPR LongCtx | Licencia |
|---|---:|---:|---:|---:|---:|---|
| PrismGuard-Small | 149M | 8.192 | 3 | 0,842 | 7,8 % | Apache 2.0 |
| PrismGuard-Large | 395M | 8.192 | 3 | 0,846 | 1,8 % | Apache 2.0 |
| PrismGuard-Multilingual | 307M | 8.192 | 3 | 0,868 | 0,6 % | Apache 2.0 |
| patronus-studio/wolf-defender | no disponible | 8.192 | 2 | 0,866 | 36,0 % | no disponible |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | 2 | 0,516 | 2,4 % | no disponible |

PrismGuard-Small se sitúa ligeramente por debajo de sus hermanos Large y Multilingual en F1 medio, pero ofrece el mejor equilibrio entre tamaño, contexto y tasa de falsos positivos frente a los detectores binarios de 8K, que sacrifican precisión en documentos benignos.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado y debe validarse antes de usarlo en producción multilingüe.
- Es un clasificador, no un generador: no razona ni explica sus decisiones, únicamente devuelve probabilidades por clase.
- El FPR del 7,8 % en LongCtx-8K y del 11,5 % en NotInject implica que bloqueará contenido legítimo con cierta frecuencia; conviene calibrar el umbral según el coste de los falsos positivos.
- El F1 en BIPIA Indirect (0,779) es el mejor de la tabla, pero sigue dejando inyecciones indirectas sin detectar; no debe ser el único control de seguridad.
- Riesgo de evasión mediante ofuscación, codificación o reformulación adversarial no cubierto explícitamente en la información disponible.
- Licencia Apache 2.0 permisiva para uso comercial, sin gating; aun así, el autor no ofrece garantías sobre robustez frente a ataques dirigidos.
- La fecha de creación del repositorio (2026-11-28) y el reducido número de descargas (28) sugieren un modelo reciente con poca validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Small
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Modelo hermano Large: https://huggingface.co/flintglass/PrismGuard-Large
- Modelo hermano Multilingual: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Organización Flintglass Labs: https://huggingface.co/flintglass
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
