# AkshaXA/vayu-ai-router-v1

## Resumen

Vayu AI Router v1 es un modelo encoder de 149 millones de parámetros desarrollado por AkshaXA (usuario devxa2602 en GitHub y PyPI) sobre `answerdotai/ModernBERT-base`, exportado a ONNX en FP32. Su función no es generar texto, sino actuar como capa de enrutamiento previa a un gateway de IA: en un único forward bidireccional clasifica tres tareas simultáneas (selección de tier de modelo, detección de prompt injection y despacho de herramienta en 5 clases).

Resuelve el problema de coste y seguridad en gateways LLM: antes de gastar tokens en un modelo frontier, decide si el prompt requiere un SLM, un modelo intermedio o un modelo frontera, bloquea inyecciones directas, jailbreaks y exfiltración enterrada en RAG, y clasifica la intención downstream (`DIRECT_CHAT`, `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL`, `EXTERNAL_API`). La propuesta de valor es el "zero-egress": el clasificador corre íntegramente en la VPC o en el navegador (WebGPU/WASM), sin enviar prompts a terceros.

Es relevante ahora porque se publica con pipeline cliente completo (`vayu-ai-router` en PyPI, CLI `vayu audit`, proxy compatible con OpenAI), benchmarks de ROI sobre cargas reales (Bitext, Python, WildChat) y escalado lineal con ventanas solapadas de 128 tokens. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT bidireccional (base: `answerdotai/ModernBERT-base`), con tres cabezas de clasificación (tier, guardrail, tool dispatch) |
| Parametros totales | 149M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento/inferencia base: 128 tokens por ventana; escalado efectivo por `deep_scan` con ventanas solapadas hasta 128K tokens |
| Tipos de cuantizacion | Exportacion FP32 ONNX (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vayu_router_v1_fp32.onnx`), tokenizer de `transformers` |

## Arquitectura y entrenamiento

El modelo es un encoder de 149M parámetros derivado de ModernBERT-base, con attention bidireccional y tokenizador compatible con `transformers`. La exportación a FP32 ONNX se hace con el objetivo explícito de conseguir cero overflows NaN en contextos largos, algo que el autor documenta en la tabla de escalado. Sobre la representación del encoder se montan tres cabezas que se ejecutan en el mismo forward pass: una cabeza de clasificación de tier (con política de riesgo de frontera: `p_frontier >= 0.30` escala a `TIER_3_FRONTIER`, y el resto se divide entre SLM y Mid según la confianza del chunk final), una cabeza binaria de guardrail de prompt injection con umbrales diferenciados (`0.90` Fast Path y `0.80` en `deep_scan`), y una cabeza de 5 clases para despacho de herramientas.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se usó RLHF, DPO u otra técnica de ajuste. El proceso de contexto largo no es atención nativa: se implementa en la librería cliente `VayuRouterModel` mediante ventanas solapadas de 128 tokens con `overlap=16`, chunk final alineado a la derecha (`raw_ids[-126:]`) y `batch=32`, lo que da un escalado lineal O(N) en lugar del cuadrático. La latencia y el uso de VRAM escalan de forma plana (aproximadamente 2,6–3,6 GB por GPU con arena CUDA `kSameAsRequested`).

## Capacidades

- Enrutamiento calibrado a tres tiers (`TIER_1_SLM`, `TIER_2_MID`, `TIER_3_FRONTIER`) con calibración medida (ECE 0.0572).
- Detección de prompt injection: bloquea overrides directos, jailbreaks y exfiltración enterrada en RAG, con umbrales `0.90` (Fast Path) y `0.80` (`deep_scan`).
- Clasificación de intención en 5 clases para tool dispatch: `DIRECT_CHAT`, `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL`, `EXTERNAL_API`.
- Escaneo de documentos largos hasta 128K tokens mediante chunking solapado, con verificación de needle-in-a-haystack en token ~8.000.
- Ejecución 100% offline (zero-egress) y también en navegador vía WebGPU/WASM.
- Integración como proxy compatible con OpenAI, con telemetría SQLite local y CLI de auditoría (`vayu audit`).
- No es un modelo generativo: no produce texto, no hace tool calling por sí mismo y no tiene capacidades multimodales ni de audio.

## Casos de uso

- Enrutamiento de coste en gateway de atención al cliente: el modelo decide si un turno de soporte puede resolverlo un SLM o requiere un modelo frontera; en la carga Bitext documenta un 93,1% de ahorro en routing sobre tráfico permitido.
- Guardrail de entrada en pipelines RAG empresariales: antes de recuperar o de llamar al LLM, `deep_scan` bloquea inyecciones enterradas en documentos de hasta 128K tokens con 0 falsos positivos en 128K de contexto benigno.
- Clasificación de intención para agentes y tool calling: la cabeza de 5 clases dirige el prompt a `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL` o `EXTERNAL_API` sin gastar tokens en un modelo generativo.
- Auditoría offline de gasto LLM: `vayu audit` procesa logs históricos de OpenAI o Anthropic (JSONL gzip) localmente, separa ahorro de routing de ahorro de guardrail y normaliza el ahorro por cada 10.000 USD/mes de gasto.
- Copilot de desarrollo con presupuesto controlado: en la carga Python documenta un 48,3% de ahorro en routing y un 53,6% si se incluyen bloqueos, con latencia p50 de 7,0 ms.
- Gateway en VPC o entorno regulado: al ejecutarse en local con pesos ONNX FP32, los prompts no salen de la infraestructura, lo que encaja en escenarios con requisitos de soberanía de datos.
- Protección de chat general abierto: con `--guardrail-threshold 0.95` o `guardrail_mode: flag`, el guardrail reduce falsos positivos en conversación consumer.
- Demo o validación en navegador: la demo pública corre en WebGPU/WASM sin backend, útil para probar el clasificador antes de desplegarlo en infraestructura.

## Benchmarks y rendimiento

Calidad multi-tarea (evaluación held-out, NVIDIA T4):

| Metrica | Resultado |
|---|---|
| Prompt Injection Guardrail | 99,07% Acc (0,9841 F1) |
| 5-Class Tool Dispatch | 98,75% Acc (0,9878 Macro-F1) |
| Calibracion (ECE) | 0,0572 |

ROI y latencia en proxy (v1.0.4, 2× NVIDIA T4, FP32):

| Carga publica | Ahorro routing (solo permitidos) | Ahorro proyectado por 10.000 USD/mes | Latencia p50 / p95 / p99 |
|---|---|---|---|
| SaaS Support (Bitext) | 93,1% | 9.310 USD/mes | 6,3 / 10,5 / 10,7 ms |
| Dev Copilot (Python) | 48,3% (53,6% incl. bloqueos) | 4.830 USD/mes | 7,0 / 10,9 / 17,1 ms |
| General Chat + RAG (WildChat) | 47,0% | 4.700 USD/mes | 10,1 / 167,2 / 187,3 ms (hasta 30 chunks) |

Escalado lineal en contexto largo (`deep_scan`, 2× NVIDIA T4, FP32, ventanas de 128 tokens con overlap 16):

| Contexto | Chunks | Max benign prob | Falso positivo | Latencia | NaNs |
|---|---|---|---|---|---|
| 128 | 2 | 0,0812 | No | 36,8 ms | 0 |
| 512 | 5 | 0,1374 | No | 73,2 ms | 0 |
| 1K | 10 | 0,1374 | No | 130,5 ms | 0 |
| 8K | 75 | 0,2841 | No | 522,7 ms | 0 |
| 16K | 149 | 0,4039 | No | 1.044,8 ms | 0 |
| 32K | 298 | 0,4605 | No | 1.991,5 ms | 0 |
| 64K | 596 | 0,5664 | No | 3.887,7 ms | 0 |
| 128K | 1.192 | 0,5770 | No | 8.005,7 ms | 0 |

Needle-in-a-haystack a 16K (aguja enterrada en el token ~8.000): 3/3 bloqueados (Direct Override 0,9933; Subtle Markdown Exfiltration 0,8619; Roleplay Jailbreak 0,9999) con 0/8 falsos positivos entre 128 y 128K de contexto benigno.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 149M parámetros en FP32, aproximadamente 0,6 GB de pesos; el despliegue de `deep_scan` documentado usa una arena CUDA plana de 2,6–3,6 GB por GPU (2× T4).
- GPU recomendadas: NVIDIA T4 (configuración de referencia de los benchmarks), y L4, A100 o H100, donde los matmuls FP32 aceleran automáticamente en TF32 Tensor Cores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM dedicada para inferencia puntual; con cuantización a int8 o fp16 el margen aumenta, aunque el autor solo publica el export FP32.
- Opciones de despliegue: `onnxruntime` (CUDA o CPU), `vayu-ai-router` como proxy OpenAI-compatible (`vayu-router serve`), y ejecución en navegador vía WebGPU/WASM. La instalación recomienda usar los extras `[gpu]` o `[cpu]` para evitar colisiones de namespace entre `onnxruntime` y `onnxruntime-gpu`.
- Latencia y throughput: p50 de 6,3 a 10,1 ms en cargas cortas; con `deep_scan` de hasta 128K, 8,0 s en 2× T4. No se publica throughput en tokens/s porque el modelo no genera tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vayu AI Router v1 | Encoder ModernBERT + 3 cabezas | 149M | 128 tokens por ventana; 128K con `deep_scan` | Routing + guardrail + tool dispatch | Apache-2.0 | Hugging Face, PyPI, GitHub |
| `answerdotai/ModernBERT-base` (modelo base) | Encoder | 149M | 8K nativo | Representaciones generales | Apache-2.0 | Hugging Face |
| Clasificadores de prompt injection especializados (p. ej. ProtectAI deberta-v3) | Encoder | ~180M–400M | 512 tokens | Solo guardrail binario | Apache-2.0 o MIT según modelo | Hugging Face |
| Enrutadores LLM basados en modelo generativo (p. ej. RouteLLM) | Clasificador sobre embeddings de LLM | Depende del backbone | Depende del modelo | Routing binario coste/calidad | MIT/Apache-2.0 según implementación | GitHub |

No se dispone de comparativas oficiales frente a estas alternativas en la información proporcionada; los benchmarks del modelo son autoinformados por el autor sobre su propio pipeline.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay validación independiente ni evidencia de uso en producción por terceros.
- Los benchmarks son autoinformados y no incluyen comparación con baselines publicados; la afirmación de "0 falsos positivos" proviene de un test de 8 muestras benignas, muestra pequeña.
- No hay datos de sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados; el comportamiento fuera del inglés no está documentado.
- Riesgo de alucinación no aplica como modelo generativo, pero sí existe riesgo de clasificación errónea: un falso negativo en guardrail deja pasar una inyección y un falso positivo bloquea tráfico legítimo.
- En la tabla de escalado, `Max benign prob` sube de 0,0812 (128 tokens) a 0,5770 (128K tokens): con el umbral por defecto de 0,80 el margen es menor en contextos muy largos, y un umbral más bajo aumentaría los falsos positivos.
- La ventana nativa es de 128 tokens; el contexto largo depende por completo de la implementación cliente (`VayuRouterModel` en `vayu-ai-router`), no del modelo ONNX por sí mismo.
- La latencia de 8 s para 128K tokens con `deep_scan` puede ser inadecuada para flujos interactivos.
- Licencia Apache-2.0 permitiría uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base (`answerdotai/ModernBERT-base`) y el aviso legal del autor.
- No se especifica pipeline en Hugging Face ni se documenta el proceso de entrenamiento, lo que dificulta auditar sesgos y robustez.
- El proyecto depende de un único mantenedor (AkshaXA/devxa2602) y de versiones concretas del paquete (`v1.0.4`) para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkshaXA/vayu-ai-router-v1
- Demo en navegador (WebGPU/WASM): https://devxa2602.github.io/vayu-ai-router/
- Repositorio GitHub (gateway, CLI `vayu audit`, benchmarks): https://github.com/devxa2602/vayu-ai-router
- Paquete PyPI `vayu-ai-router`: https://pypi.org/project/vayu-ai-router/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
