# goodmai/alderson-v3-MACaQ-4bit-MLX

## Resumen

Alderson v3 MACaQ 4-bit MLX es una cuantización de 4 bits del clasificador de telemetría de seguridad Alderson v3 (desarrollado por divergentlabs), convertida y verificada con la herramienta Basalt de goodmai para su ejecución sobre Apple Silicon mediante MLX. El modelo resuelve un problema concreto: puntuar eventos de telemetría de seguridad (peticiones HTTP, hallazgos OCSF, cadenas de texto con posibles ataques) con un clasificador neural de baja latencia y bajo consumo de memoria, apto para actuar como guardrail en línea.

La arquitectura combina un prefiltró determinista de Stage-1 (ALPF, hash de 65.536 dimensiones en FP16), un codificador de tipo ModernBERT con span pooling y tres capas superiores con RoPE, y un núcleo de estado persistente por entidad basado en DeltaNet más registros monótonos. La cuantización MACaQ 4-bit con calibración hessiana reduce el artefacto de 32,36 MB a 11,17 MB (compresión 2,90×) manteniendo un 94,17 % de acuerdo de signo frente a la referencia FP32 en ONNX Runtime.

Es relevante ahora porque demuestra que un clasificador de seguridad de arquitectura híbrida (encoder + estado recurrente por entidad) puede ejecutarse en portátiles con chip de Apple con una degradación acotada, lo que habilita guardrails locales sin depender de GPU de centro de datos ni de servicios en la nube. El modelo es pequeño (el embedding de tokens concentra el 81,7 % de los parámetros originales), tiene licencia Apache-2.0 y se publica con checksums SHA-256 verificables.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: prefiltró ALPF (hash) + encoder estilo ModernBERT (span pooling, 3 capas superiores RoPE) + núcleo de estado por entidad (DeltaNet + registros monótonos) |
| Parametros totales | No disponible (recuento sin verificar; el embedding `encoder.emb` de `[50368, 256]` es el 81,7 % de los parámetros originales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MACaQ 4-bit affine (`group_size=64`, `hadamard_block=64`, calibración hessiana `ridge=0.05` con refinamiento por flip) en lineales del encoder; embedding cuantizado 4-bit affine (`group_size=32`); pooling, cabezas y normas en FP16; núcleo de estado persistente en FP32; prefiltró Stage-1 en FP16 |
| Idiomas soportados | No disponible (el modelo clasifica cargas de telemetría y texto; no se declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors` + `model.safetensors.index.json`), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura es una combinación en tres etapas. Primero, un prefiltró determinista ALPF (Stage-1) de 65.536 dimensiones en FP16 que permite descartar eventos benignos sin cargar pesos neuronales. Segundo, un encoder estilo ModernBERT de 17 capas de lineales (`l0_*`, `upper.{0..2}.*`, `pool_proj`) con pooling por spans y tres capas superiores con RoPE. Tercero, un núcleo de estado persistente por entidad (`core.*`) con FiLM, una matriz DeltaNet `M[4,16,13]`, dos registros monótonos `R1,R2[4,24]` y cabezas de 8 etapas por evento y entidad, que mantiene el contexto de una entidad a lo largo de múltiples eventos.

En la cuantización, las 17 capas lineales del encoder se almacenan en MACaQ 4-bit affine con grupo 64 y transformada Hadamard de bloque 64 (`pre_scale`, `weight`, `scales`, `biases`). El embedding de tokens (`[50368, 256]`) usa `QuantizedEmbedding` de MLX a 4 bits con grupo 32. Para proteger los márgenes de calibración, el pooling por saliencia, el pooling de atención, las cabezas de clasificación y las normas se mantienen en FP16, mientras que el núcleo de estado persistente se mantiene en FP32 para preservar la recurrencia multi-turno con paridad por paso inferior a 1e-4.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible. El autor sí documenta paridad nativa antes de cuantizar: error máximo del prefiltró ALPF inferior a 1e-4, error máximo de logit del encoder inferior a 2e-3, error máximo de embedding inferior a 3e-3 y error máximo del `state_step` persistente a 4 pasos inferior a 1e-4.

## Capacidades

- Clasificación de telemetría de seguridad: puntuación de eventos HTTP, hallazgos OCSF v1.x Class 2004 y flujos de texto con posibles ataques (el caso de prueba es SQL en texto).
- Prefiltrado rápido determinista: el Stage-1 ALPF opera sin cargar los pesos neuronales, útil para descartar tráfico benigno antes de la inferencia completa.
- Estado persistente por entidad: el núcleo DeltaNet y los registros monótonos mantienen contexto entre eventos de un mismo actor (`--entity-id`), lo que permite detectar patrones multi-turno.
- Interfaz de guardrail: integración como `basalt guardrail score` (CLI), endpoints REST (`/score`, `/batch`) y sidecar Envoy `ext_authz` que devuelve HTTP 200/403 con cabeceras `x-alderson-*`.
- Salida de clasificación con dos clases evaluables: ataque (recall) y benigno (especificidad).
- No se declaran capacidades de generación de texto, razonamiento libre, código, matemáticas, visión, audio, tool calling ni agentes: el pipeline es `text-classification`.
- No se declaran capacidades multilingües; la evaluación se realiza sobre cargas adversariales en inglés/SQL.

## Casos de uso

- Protección de WAF en línea: el modelo puntúa peticiones HTTP (`--surface http_waf`) y puede actuar como sidecar Envoy `ext_authz` que devuelve 403 ante cargas maliciosas; su tamaño de 11,17 MB permite integrarlo en proxies de borde con poca memoria.
- Detección de SQL injection en búsquedas y APIs: el caso de prueba `sql_in_text` cubre cadenas con SQL embebido en texto benigno; el modelo mantiene 39/50 de recall en ataque y 58/70 de especificidad en benigno tras cuantizar, suficiente para una capa de señal auxiliar.
- Prefiltrado de alto rendimiento en CDN: el Stage-1 ALPF descarta tráfico benigno sin cargar los pesos neuronales, reduciendo el coste de la inspección completa a los eventos sospechosos.
- Monitorización de seguridad por entidad en SOC: el núcleo de estado persistente con `entity-id` permite mantener el historial recurrente de un actor entre eventos y marcar anomalías multi-turno en pipelines de detección.
- Guardrail local en estaciones de desarrollador con Apple Silicon: al estar en MLX y pesar 11,17 MB, puede ejecutarse en un portátil Mac para validar conjuntos de cargas adversariales sin enviar datos a la nube.
- Evaluación y regresión de detecciones en CI: los checksums SHA-256 y la comparativa Gate C frente a ONNX FP32 permiten fijar el artefacto y medir degradación de recall/especificidad en cada cambio de filtro.
- Análisis de flujos OCSF: la ingesta `--format ocsf` con Class 2004 Detection Finding permite clasificar hallazgos de detección ya normalizados en pipelines SIEM/XDR.
- Prototipado de clasificadores de seguridad en investigación: la arquitectura híbrida encoder + estado recurrente y la cuantización calibrada por Hessian sirven de base para estudiar el impacto de la cuantización 4-bit en tareas de seguridad.

## Benchmarks y rendimiento

| Variante | Peso | Compresión | Acuerdo de signo vs FP32 ONNX | Media \|Δ logit\| | Recall de ataque (`sql_in_text`) | Especificidad benigna (`sql_in_text`) |
|---|---:|---:|---:|---:|---:|---:|
| Upstream FP16/FP32 (`alderson-v3.safetensors`) | 32,36 MB | 1,00× | 100,00 % (máx. \|Δ\| < 2e-3) | < 0,002 | 42/50 | 60/70 |
| MACaQ 4-bit (este modelo) | 11,17 MB | 2,90× | 94,17 % (113/120) | 0,645 | 39/50 | 58/70 |
| MACaQ 3-bit (`goodmai/alderson-v3-MACaQ-3bit-MLX`) | 9,40 MB | 3,44× | 92,50 % (111/120) | 1,080 | 40/50 | 59/70 |

Medición realizada en Apple Silicon (MLX Metal) frente a referencia dorada `onnxruntime` FP32, con 120 cargas adversariales y benignas de `sql_in_text_cases.json` de upstream y recarga verificada con `Module.update(..., verify: .all)`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el artefacto de pesos ocupa 11,17 MB (2,90× de compresión frente a los 32,36 MB de FP16/FP32). El prefiltró Stage-1 añade 131.088 bytes (`stage1_prefilter.bin`) y el tokenizador 3,58 MB.
- GPU recomendadas: Apple Silicon con Metal (entorno de ejecución MLX). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en chips de Apple Silicon; no hay datos para tarjetas de consumo NVIDIA.
- Opciones de despliegue: Basalt (CLI `basalt guardrail score` y `prefilter`), servidor REST (`/v1/guardrails/alderson/score`, `/batch`) y sidecar Envoy `ext_authz`. La librería declarada es `mlx`.
- Latencia y throughput: no disponibles. La model card indica que el prefiltró Stage-1 es «ultra rápido» por no cargar pesos neuronales, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/alderson-v3-MACaQ-4bit-MLX (este) | No disponible (embedding 50368×256 = 81,7 % del upstream) | No disponible | Acuerdo 94,17 % vs FP32; recall 39/50; especificidad 58/70; 11,17 MB | Apache-2.0 | Hugging Face, librería MLX |
| divergentlabs/alderson (upstream FP16/FP32) | No disponible | No disponible | 100 % acuerdo con referencia; recall 42/50; especificidad 60/70; 32,36 MB | Apache-2.0 | Hugging Face (revisión `131183b4703f5b39b4af7fc8013c91186cda61fd`) |
| goodmai/alderson-v3-MACaQ-3bit-MLX | No disponible | No disponible | Acuerdo 92,50 %; recall 40/50; especificidad 59/70; 9,40 MB | Apache-2.0 (derivada del upstream) | Hugging Face, librería MLX |
| Basalt (runtime de cuantización y despliegue) | No aplica (herramienta) | No aplica | Gate-C verificado que la conversión mantiene paridad FP16/FP32 antes de cuantizar (error < 1e-4 en prefiltró, < 2e-3 en logits) | Apache-2.0 | GitHub |

La comparativa se limita a las variantes del mismo modelo: no hay datos en la información disponible sobre clasificadores de seguridad comparables de arquitectura o tamaño similar.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos ni análisis de sesgo en la model card.
- Riesgo de alucinación: es un clasificador, no un generador; el riesgo relevante es el de falsos negativos (39/50 de recall en `sql_in_text` tras cuantizar frente a 42/50 del upstream) y falsos positivos (58/70 de especificidad frente a 60/70), con degradación de 3 ataques detectados por la cuantización 4-bit.
- Contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; la evaluación se limita a cargas adversariales de `sql_in_text_cases.json`, por lo que no hay evidencia de generalización a otros ataques (XSS, traversal, inyecciones en distintos idiomas).
- Licencia: Apache-2.0 en este artefacto y en el upstream y en Basalt; se permite uso comercial con atribución, pero debe conservarse el aviso de licencia y la atribución a ambos proyectos.
- Caveats de producción: el reclamo de paridad FP16/FP32 (`< 1e-4` y `< 2e-3`) es previo a la cuantización; en el modelo cuantizado el error medio de logit sube a 0,645 y el acuerdo de signo baja al 94,17 %, cambios de signo que pueden afectar a umbrales de decisión ajustados. El modelo está verificado en MLX Metal sobre Apple Silicon; no hay garantías de paridad numérica en otros backends. El núcleo de estado persistente requiere mantener estado por entidad; en entornos con muchos actores concurrentes, el coste de memoria y la gestión de expiración de entidades no están documentados. Además, el recuento de parámetros no está verificado y el tamaño del repo en Hugging Face figura como 0,0 GB pese a los ficheros listados con checksums. El pipeline `text-classification` no soporta generación ni tool calling, pese a que parte de la terminología de la model card pueda sugerir otro uso.

## Enlaces

- https://huggingface.co/goodmai/alderson-v3-MACaQ-4bit-MLX
- https://huggingface.co/divergentlabs/alderson
- https://huggingface.co/goodmai/alderson-v3-MACaQ-3bit-MLX
- https://github.com/goodmai/basalt
- https://github.com/goodmai/basalt/issues/1859
