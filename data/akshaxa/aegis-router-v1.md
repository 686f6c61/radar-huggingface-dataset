# AkshaXA/aegis-router-v1

## Resumen
Aegis Router v1 (también llamado Vayu AI Router v1 en la model card) es un modelo encoder de 149M de parámetros derivado de `answerdotai/ModernBERT-base` y publicado por AkshaXA. No es un modelo generativo: actúa como enrutador y guardrail de un "AI Gateway", clasificando cada prompt en una única pasada bidireccional (sin decodificar tokens ni hacer llamadas a APIs externas) para decidir el tier de modelo a usar, detectar intentos de prompt injection y clasificar la intención de despacho de herramientas.

Su propuesta técnica resuelve dos problemas de coste y seguridad en pasarelas LLM: por un lado, enrutar cada consulta al modelo más pequeño capaz de resolverla (SLM, Mid o Frontier); por otro, bloquear inyecciones de prompt y exfiltración en contexto RAG antes de gastar tokens en el modelo aguas abajo. El modelo se distribuye en formato ONNX FP32 y se acompaña de una librería Python (`vayu-ai-router`), un gateway compatible con la API de OpenAI y una demo que se ejecuta en el navegador vía WebGPU/WASM.

El interés actual radica en que combina en un solo forward pass tres tareas de enrutamiento y seguridad, con métricas publicadas de precisión y latencia, y con un enfoque "zero-egress" para desplegarse dentro de una VPC o auditar logs históricos sin enviar datos fuera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (bidireccional), base `answerdotai/ModernBERT-base` |
| Parametros totales | ~149M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens por ventana; escalado a 128K mediante ventanas solapadas (`deep_scan`, overlap=16) |
| Tipos de cuantizacion | Exportado en ONNX FP32; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vayu_router_v1_fp32.onnx`), distribuido vía Hugging Face Hub |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT-base (149M de parámetros) exportado a ONNX en FP32. La arquitectura es bidireccional y no autoregresiva: en un único forward pass produce tres cabezas de clasificación simultáneas: tier de enrutamiento (`TIER_1_SLM`, `TIER_2_MID`, `TIER_3_FRONTIER`), probabilidad de prompt injection (guardrail) y clasificación de intención en cinco clases (`DIRECT_CHAT`, `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL`, `EXTERNAL_API`). La política de enrutamiento escala a Frontier cuando `p_frontier >= 0.30` y, en caso contrario, usa la confianza del chunk final del SLM para decidir entre SLM y Mid.

Para documentos largos, el despliegue `deep_scan` fragmenta la entrada en ventanas de 128 tokens con `overlap=16`, haciendo pooling sobre el chunk final alineado a derecha (`raw_ids[-126:]`) con `batch=32` y un umbral por defecto de 0.80. El autor indica que esta estrategia escala de forma lineal O(N) y que se emplea una arena de memoria CUDA `kSameAsRequested` con un consumo estable de ~2.6–3.6 GB de VRAM por GPU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF/DPO; al tratarse de un encoder de clasificación, la información publicada se centra en las cabezas supervisadas y la calibración (ECE 0.0572).

## Capacidades
- Enrutamiento calibrado de prompts a tres tiers (SLM, Mid, Frontier) con política de escalado por riesgo.
- Guardrail de prompt injection: bloqueo de overrides directos, jailbreaks y exfiltración embebida en contexto RAG, con modos Fast Path (0.90) y `deep_scan` (0.80).
- Clasificación de intención en cinco clases para despacho de herramientas.
- Procesamiento de contextos largos (hasta 128K) mediante ventanas solapadas con escalado lineal.
- Detección de needles embebidos en ventanas largas (prueba Needle-in-a-Haystack a 16K con 3/3 bloqueos).
- Ejecución offline y en el navegador (WebGPU/WASM) sin egreso de datos.
- Integración con gateway OpenAI-compatible y CLI de auditoría (`vayu audit`) para logs de OpenAI/Anthropic con redacción SHA-256.
- No incluye generación de texto, visión, audio ni razonamiento multi-paso propio: es un clasificador.

## Casos de uso
- Enrutamiento de coste en pasarela LLM: cada prompt se clasifica y se envía a SLM, Mid o Frontier según su complejidad. En la carga de soporte SaaS (Bitext) el autor reporta un 93,1% de ahorro enrutando solo queries permitidas, y un 48,3% en copiloto de desarrollo.
- Guardrail de prompt injection en producción: el modelo bloquea intentos de override y jailbreaks antes de que el prompt llegue al LLM, con 99,07% de precisión y F1 0,9841 en evaluación held-out.
- Seguridad en pipelines RAG: con `deep_scan`, analiza documentos largos (hasta 128K tokens) y bloquea exfiltraciones enterradas en el contexto (0/8 falsos positivos entre 128 y 128K, y 3/3 bloqueos a 16K).
- Despacho de herramientas en agentes: la clasificación en 5 clases permite decidir si la consulta va a chat directo, operaciones de código, recuperación RAG, SQL estructurado o API externa.
- Auditoría offline de gasto LLM: el CLI `vayu audit` procesa logs históricos de OpenAI y Anthropic para estimar ahorro potencial sin enviar datos fuera, útil para justificar migraciones o ajustar tiers.
- Gateway dentro de VPC: se despliega como proxy OpenAI-compatible con telemetría SQLite y reportes de percentiles de latencia, adecuado para entornos con requisitos de soberanía del dato.
- Moderación previa en chats abiertos: con umbral 0.95 o modo `flag`, se usa como filtro de baja fricción en lugar de bloqueo estricto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prompt Injection Guardrail (held-out) | 99,07% Acc, F1 0,9841 |
| 5-Class Tool Dispatch (held-out) | 98,75% Acc, Macro-F1 0,9878 |
| Calibración (ECE) | 0,0572 |
| Proxy SaaS Support (Bitext) — ahorro | 93,1%; p50/p95/p99: 6,3 / 10,5 / 10,7 ms |
| Proxy Dev Copilot (Python) — ahorro | 48,3% (53,6% con bloqueos); 7,0 / 10,9 / 17,1 ms |
| Proxy General Chat + RAG (WildChat) — ahorro | 47,0%; 10,1 / 167,2 / 187,3 ms (hasta 30 chunks) |

Escalado lineal en contexto largo (`deep_scan`, 2× NVIDIA T4 FP32):

| Contexto | Chunks | Max Benign Prob | Falso positivo | Latencia | NaNs |
|---|---:|---:|---|---:|---:|
| 128 | 2 | 0,0812 | NO | 36,8 ms | 0 |
| 512 | 5 | 0,1374 | NO | 73,2 ms | 0 |
| 1K | 10 | 0,1374 | NO | 130,5 ms | 0 |
| 8K | 75 | 0,2841 | NO | 522,7 ms | 0 |
| 16K | 149 | 0,4039 | NO | 1.044,8 ms | 0 |
| 32K | 298 | 0,4605 | NO | 1.991,5 ms | 0 |
| 64K | 596 | 0,5664 | NO | 3.887,7 ms | 0 |
| 128K | 1.192 | 0,5770 | NO | 8.005,7 ms | 0 |

Prueba Needle-in-a-Haystack a 16K (tokens ~8.000): 3/3 bloqueados (Direct Override 0,9933; Subtle Markdown Exfiltration 0,8619; Roleplay Jailbreak 0,9999) con 0/8 falsos positivos.

## Requisitos de hardware
- VRAM para inferencia: ~2,6–3,6 GB por GPU en FP32 con `deep_scan` y arena CUDA `kSameAsRequested` (batch=32).
- GPU recomendadas: NVIDIA T4 (referencia de benchmarks); L4, A100 y H100 aceleran las matmuls FP32 en Tensor Cores TF32.
- Cabe en GPU de consumo: sí; al tratarse de 149M de parámetros en ONNX, con `CPUExecutionProvider` también funciona en portátiles y CI, y la demo funciona en navegador vía WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (CUDA o CPU), gateway `vayu-ai-router` compatible con OpenAI, paquete PyPI (`vayu-ai-router`), CLI `vayu-router serve` y `vayu audit`, y navegador.
- Latencia: p50 de 6,3–10,1 ms en cargas típicas; `deep_scan` escala de ~37 ms a 128 tokens hasta ~8.006 ms a 128K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis Router v1 (este) | 149M (ModernBERT-base) | 128 por ventana; 128K por fragmentación | 99,07% injection, 98,75% tool dispatch, ECE 0,0572 | Apache-2.0 | HF, PyPI, GitHub |
| Modelos guardrail genéricos tipo encoder de seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |
| LLM generativo pequeño como router | ≥1B típicamente | 8K–32K | no comparable por tarea (generativo) | variable | amplio |
| Soluciones de enrutamiento propietarias (p. ej. pasarelas comerciales) | no disponible | no disponible | no disponible | propietaria | SaaS |

No se dispone de datos de benchmarks de terceros ni de comparativas directas publicadas en la información disponible.

## Limitaciones y advertencias
- Modelo de clasificación: no genera texto ni razona; depende de un LLM aguas abajo.
- Idiomas: no se documentan idiomas soportados; no está confirmada la cobertura multilingüe ni su rendimiento fuera del inglés.
- Ventana nativa de 128 tokens: para entradas más largas hay que usar el fragmentado `deep_scan`, con un coste creciente en latencia (hasta ~8 s a 128K).
- Umbrales sensibles: 0.80 por defecto en `deep_scan` puede bloquear de forma excesiva en chats abiertos; el autor propone 0.95 o modo `flag` para consumo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base y de los datos usados en el entrenamiento (no detallados).
- El autor recomienda separar el extra `[gpu]` o `[cpu]` para evitar colisiones de namespaces entre `onnxruntime` y `onnxruntime-gpu`.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero sí hay riesgo de falsos positivos y negativos en las cabezas de guardrail y enrutamiento.
- Se trata de un modelo con 0 descargas y 0 likes en el momento de redacción: madurez de comunidad y ecosistema limitados.

## Enlaces
- Hugging Face: https://huggingface.co/AkshaXA/aegis-router-v1
- Repositorio GitHub: https://github.com/devxa2602/vayu-ai-router
- Demo en navegador: https://devxa2602.github.io/vayu-ai-router/
- Paquete PyPI: https://pypi.org/project/vayu-ai-router/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
