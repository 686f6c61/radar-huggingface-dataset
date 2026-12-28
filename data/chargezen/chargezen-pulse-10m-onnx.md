# Chargezen/Chargezen-Pulse-10M-ONNX

## Resumen

Chargezen-Pulse-10M-ONNX es un clasificador tabular binario y multiclase orientado a ciberseguridad, publicado por Chargezen el 25 de diciembre de 2026 bajo licencia Apache 2.0. No es un modelo de lenguaje generativo: puntúa telemetría estructural de streaming (eventos MCP, WAF HTTP, IAM de nube y RMM de endpoint) para separar automatización legítima de reconocimiento multi-paso y exfiltración. Se distribuye como dos grafos ONNX independientes que ejecutan en CPU pura mediante `onnxruntime`, sin necesidad de PyTorch.

El bloque encoder procesa cada evento con una ventana de 64 tokens y un vocabulario de 2.048 tokens, produciendo un embedding de 384 dimensiones y 9 logits de clasificación por evento. El bloque de estado (`PulseEntityStateStep`) mantiene memoria recurrente fija de 512 flotantes FP32 (2.048 bytes exactos) por cada par `(tenant_id, entity_id)`, lo que permite seguir secuencias de ataque en espacio constante y sin egress. El modelo suma 10.040.151 parámetros activos no-embedding y reporta una latencia p50 de 2,27 ms en un único hilo de CPU.

Su relevancia ahora radica en dos factores: la integración en sidecars de seguridad (por ejemplo, `envoy-ext-authz` y flujos MCP) con umbrales calibrados mediante conformal splitting, y la existencia de un benchmark asociado, `Chargezen/AgentSOCBench-2027`, con splits disjuntos de entrenamiento, validación y evaluación out-of-distribution.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-conv self-attention + bloque de estado recurrente con puertas (dos grafos ONNX) |
| Parametros totales | 10.851.159 (safetensors unificado); 10.040.151 activos no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens por evento; estado recurrente por entidad de 512 FP32 (2.048 bytes) |
| Tipos de cuantizacion | FP32 (ONNX opset 17) y QInt8 dinámico en `MatMul`/`Gemm` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder_int8.onnx`, `state_step.onnx`), SafeTensors FP32, `config.json`, `tokenizer.json` |
| Tarea (`pipeline_tag`) | Tabular classification |
| Hiperparámetros del encoder | `d_model` 384, 6 cabezas, `d_ff` 1.152, 4 capas; 3 ramas Conv1D dilatadas (kernel 3, dilatación 1/2/4) |
| Vocabulario | 2.048 tokens (KV determinista + 256 buckets Blake2b para conectores/herramientas desconocidos) |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

`PulseEventEncoder` (7.473.226 parámetros no-embedding más 811.008 parámetros de embedding) aplica tres ramas Conv1D dilatadas en paralelo con fusión residual por puertas SiLU, seguidas de cuatro capas Pre-Norm de self-attention multi-cabeza y pooling atencional. Su salida es un `event_embedding` de dimensión 384 y 9 logits de evento único. `PulseEntityStateStep` (2.566.925 parámetros) consume ese embedding junto con el estado previo por entidad (512 floats) mediante puertas reset/update y un bloque residual, y produce el estado siguiente, 9 logits de amenaza de secuencia y un `surface_risk_score` de 4 superficies. Antes de la codificación, `canonicalize_event()` redacta literales IPv4/IPv6, claves bearer, direcciones de correo y timestamps, y expresa el evento como tokens `key=value` deterministas.

El entrenamiento se realizó durante 12 épocas con AdamW y cosine annealing sobre el split `train` de `AgentSOCBench-2027` (16.000 eventos, 1.600 líneas temporales). La calibración de umbrales usó el split disjunto `validation` (2.000 eventos) con `hold_review = 0,15` y `auto_block = 0,72`. La puntuación final combina la probabilidad de amenaza de secuencia (peso 0,65) y el riesgo por superficie (peso 0,35). No se indica en la información disponible el uso de RLHF, DPO ni datos de terceros; se describe como clean-room.

## Capacidades

- Clasificación de eventos individuales en 9 clases y de secuencias por entidad en 9 clases, con puntuación de riesgo en 4 superficies.
- Seguimiento de estado por `(tenant_id, entity_id)` con memoria fija, adecuado para detectar reconocimiento multi-paso y bursts de automatización.
- Redacción configurada de PII y secretos antes de la inferencia (IPv4/IPv6, bearer keys, emails, timestamps).
- Manejo de conectores y herramientas no vistos mediante hash a 256 buckets Blake2b.
- Ejecución en CPU únicamente con `onnxruntime` o `onnxruntime-web`, sin dependencia de PyTorch.
- Integración con flujos MCP (scanning), `envoy-ext-authz`, OCSF y sidecars de seguridad.
- Arboretum de salidas: embedding de evento (384), logits de evento (9), logits de secuencia (9) y riesgo por superficie (4).
- No se documentan capacidades de generación de texto, visión, audio ni tool calling genérico.

## Casos de uso

- Sidecar de control en `envoy-ext-authz`: el modelo se carga en CPU junto al proxy y puntúa cada evento antes de permitir la petición, aprovechando las pocas milésimas de latencia (2,27 ms p50) para no añadir un cuello de botella al plano de datos.
- Detección de exfiltración en agentes MCP: al mantener estado por `(tenant_id, entity_id)` en 2.048 bytes, puede seguir cadenas como `sharepoint.export_site` con `fanout_5m` alto y `write_blast` cross-org y elevar la puntuación de secuencia aunque cada evento aislado parezca benigno.
- Protección DLP de pegado en aplicaciones soberanas: el Space público "Sovereign Paste DLP & MCP Scanner" demuestra el uso del modelo para inspeccionar contenido pegado y decidir entre `hold_review` y `auto_block` sin salida de datos.
- Monitorización de IAM de nube: puntuar eventos cloud_iam con `approval_state` y `context_trust` para marcar concesiones anómalas antes de que se consoliden en un ataque persistente.
- Detección en endpoint RMM: clasificar telemetría de agentes RMM con memoria por entidad, útil en entornos gestionados por MSP con múltiples clientes y límites de privacidad estrictos.
- Filtrado de reconocimiento lento (slow-drip) en WAF: la rama WAF HTTP y el estado recurrente permiten seguir reconstrucciones distribuidas en el tiempo sin almacenar ventanas largas de eventos individuales.
- Evaluación de investigación: usar `AgentSOCBench-2027` para reproducir splits in-distribution, ablaciones stateless y evasión OOD con umbrales conformales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible a nivel de métricas de precisión, recall o F1. Los únicos datos cuantitativos declarados son:

| Metrica | Valor |
|---|---|
| Latencia p50 (1 hilo CPU, int8) | 2,27 ms |
| Falsos positivos benignos en `auto_block` (ID y OOD ciego) | 0,00 % |
| Parámetros activos no-embedding | 10.040.151 |
| Tamaño encoder int8 / FP32 | 12,84 MB / 33,18 MB |
| Tamaño state_step FP32 | 10,28 MB |
| Umbral `hold_review` | 0,1500 |
| Umbral `auto_block` | 0,7200 |

## Requisitos de hardware

- Inferencia en CPU viable: el modelo completo en int8+FP32 ocupa aproximadamente 23,1 MB en disco y usa 0 requerimientos de VRAM.
- No necesita GPU; puede ejecutarse en `onnxruntime` y `onnxruntime-web` (navegador).
- GPU recomendadas: no se indican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) podría cargarlo, pero el diseño apunta a CPU.
- Opciones de despliegue: `onnxruntime`, `onnxruntime-web`, `PulseSidecarEngine` (paquete del repositorio `chargezen-pulse-onnx`), despliegue como sidecar en `envoy-ext-authz` y notebooks de Colab.
- Throughput y latencia: p50 de 2,27 ms en un único hilo de CPU; el resto de métricas (p99, RAM pico) no está disponible.

## Comparativa con modelos similares

| Modelo | Ratio | Parámetros | Contexto | Licencia | Comparativa |
|---|---|---|---|---|---|
| Chargezen-Pulse-10M-ONNX | Clasificador tabular de cibertelemetría | 10,04 M activos | 64 tokens + estado 512 | Apache 2.0 | Base de la comparación |
| Modelos tabulares clásicos (XGBoost/LightGBM) | Clasificación tabular | No aplica | Sin contexto secuencial | Apache 2.0 / MIT | No mantienen estado por entidad ni procesan secuencias; no disponibles en la búsqueda como benchmark específico |
| Clasificadores Transformer pequeños para seguridad | Texto/telemetría | Decenas de millones | 512-2.048 tokens | Variables | Requieren GPU o tokenización de texto y no ofrecen sidecar CPU puro |
| Detección basada en reglas (SIEM) | Reglas | No aplica | No aplica | Variable | No disponible como modelo comparable |

No se han encontrado modelos de la misma categoría comparables en la información disponible; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El modelo no es generativo ni soporta prompts; debe cargarse con `onnxruntime` o `PulseSidecarEngine`, no con `transformers.AutoModel`.
- No se han publicado métricas de precisión/recall en texto; solo la ausencia de falsos positivos en `auto_block` según la model card.
- La memoria por entidad es fija (2.048 bytes); secuencias de ataque separadas por periodos largos o cambios de entidad pueden diluirse.
- El rendimiento bajo evasión OOD (eliminación de marcadores de red) se menciona como objeto de estudio, pero no se aportan números específicos.
- Dependencia de canonicalización previa: si los eventos no pasan por `canonicalize_event()`, los buckets de hash y la redacción de PII no se aplican correctamente.
- No se detallan sesgos ni cobertura lingüística más allá del anonimato de idiomas; la tokenización es estructural, no lingüística.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía de idoneidad para producción; los umbrales conformales deben recalibrarse en cada despliegue.
- No se documentan evaluaciones independientes fuera de `AgentSOCBench-2027`, que es el dataset propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Dataset asociado: https://huggingface.co/datasets/Chargezen/AgentSOCBench-2027
- Space demo "Sovereign Paste DLP & MCP Scanner": https://huggingface.co/spaces/Chargezen/Sovereign-Paste-DLP-and-MCP-Scanner
- Repositorio de librería: https://github.com/Chargezen/chargezen-pulse-onnx
- Notebook Colab de inicio rápido: https://colab.research.google.com/github/Chargezen/chargezen-pulse-onnx/blob/main/notebooks/quickstart_colab.ipynb
- Instalación del paquete: `pip install "git+https://github.com/Chargezen/chargezen-pulse-onnx.git"`
