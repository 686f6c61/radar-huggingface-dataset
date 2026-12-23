# LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF

## Resumen
NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF es una cuantización GGUF de 139,4 GB del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por LogicBombaklot. Se trata de un modelo híbrido de tipo transformer con bloques SSM de atención lineal (Gated DeltaProduct), atención dispersa multi-consulta con Lightning Indexer y una arquitectura MoE latente de 512 expertos, con 422,2B parámetros en el tronco y 11,5B adicionales en un bloque de borrador especulativo MTP integrado.

La relevancia de esta ficha radica en que reduce un modelo de 433,78B parámetros (867,6 GB en BF16) a un presupuesto exacto de 139,4 GB (2,57 bpw), manteniendo el 100% de los 512 expertos enrutados y el bloque MTP. Según la model card, conserva un 98,64% de precisión no truncada en un benchmark multidominio de 70 tareas.

El modelo está orientado a generación de texto, razonamiento de contexto largo (contexto nativo de 1M tokens), código y despliegue en llama.cpp, con soporte para seis idiomas y licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 52 capas de tronco con bloques SSM de atención lineal Gated DeltaProduct (GDN/GDP) en 40 grupos, Sparse Multi-Query Attention con Lightning Indexer (top_k = 2048), MoE latente de 512 expertos, 3-stream Wide-Residual hyper-connections y bloque MTP integrado |
| Parametros totales | 433.775.134.547 (433,78B): 422,2B de tronco + 11,5B de bloque MTP |
| Parametros activos | 24B (10 expertos activos + 1 experto compartido ReLU²) |
| Longitud de contexto | 1M tokens nativos (según la model card) |
| Tipos de cuantizacion | GGUF mixto PIMP-Q-RCO: F32, Q8_0, Q6_K en tronco activo; IQ3_XXS, IQ2_XS, IQ2_XXS e IQ1_M en banco de expertos; MXFP4 en bloque MTP; media de 2,57 bpw |
| Idiomas soportados | en, fr, de, es, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (5 shards, 139,4 GB / 129,81 GiB) |

## Arquitectura y entrenamiento
La arquitectura combina bloques SSM de atención lineal Gated DeltaProduct (GDN/GDP) en 40 grupos con atención dispersa multi-consulta (Sparse MQA) equipada con un Lightning Indexer de 8 cabezas y top_k = 2048, lo que permite un contexto nativo de 1M tokens. El tronco tiene 52 capas y emplea un MoE latente de 512 expertos con tamaño latente de 1536, del que se activan 10 expertos enrutados más 1 experto compartido ReLU², dando 24B parámetros activos. Incluye además 3-stream Wide-Residual hyper-connections y capas FFN densas en L0, L1, L50 y L51.

El bloque MTP (Multi-Token Prediction) de 11,5B parámetros actúa como borrador especulativo integrado en MXFP4, con una tasa de aceptación declarada de 3 tokens del 61-62%. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización PIMP-Q-RCO aplica asignación de bitwidth mediante optimización riemanniana restringida (RCO) sobre la manifold de presupuesto softmax, preservando en alta precisión las proyecciones SSM, MQA, el router de 512 vías, la proyección latente y la tabla de embeddings Tekken de 262k.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento (etiquetas think) y calibración WSP/GEPA-WSP.
- Contexto largo nativo de 1M tokens mediante atención lineal SSM y atención dispersa con Lightning Indexer.
- Decodificación especulativa integrada mediante bloque MTP de 11,5B parámetros (aceptación ~61-62% en 3 tokens).
- Capacidades multilingües en inglés, francés, alemán, español, chino y japonés.
- Plantilla de chat Tekken embebida en el GGUF, sin necesidad de LoRAs ni modelos borrador externos.
- Compatibilidad con endpoints y llama.cpp para text-generation.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en seis idiomas con un contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncamiento.
- Análisis de documentos extensos: gracias al contexto de 1M tokens y a los bloques SSM de atención lineal, es adecuado para resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Generación de código en pipelines de CI/CD: puede integrarse en llama.cpp para tareas de autocompletado y revisión de código, aprovechando el bloque MTP para reducir latencia en decodificación especulativa.
- Razonamiento matemático y técnico: el modo de razonamiento con etiquetas think y la calibración GEPA-WSP permiten resolver problemas de varios pasos con un coste declarado de -63,6% en tokens de pensamiento en el suite estratificado con effort=low.
- Despliegue en servidores con 192 GB de memoria unificada: el presupuesto de 139,4 GB deja margen para caché KV FP16 de 160k+ tokens, lo que lo hace viable en nodos con memoria unificada grande o GPUs de 192 GB.
- Evaluación comparativa de cuantizaciones: al conservar el 100% de los 512 expertos y el bloque MTP, sirve como referencia para estudiar el impacto de cuantizaciones sub-3-bit en arquitecturas MoE híbridas.
- Asistentes de razonamiento en producción con llama.cpp: la plantilla de chat Tekken embebida y la ausencia de sidecars externos simplifican el despliegue en entornos sin infraestructura adicional.

## Benchmarks y rendimiento
La model card declara los siguientes resultados de retención de precisión para la cuantización PIMP-Q-RCO (140GB):

| Metrica | Valor declarado |
|---|---|
| Precisión no truncada en 9 dominios (70 tareas) | 98,64% |
| Suite estratificado (effort=low) | 100,0% (6/6) con -63,6% tokens de pensamiento (611 tok de media) |
| Aceptación de decodificación especulativa MTP (3 tokens) | ~61-62% |
| Compresión vs. BF16 | 6,23x (2,57 bpw frente a 16,0 bpw) |
| Compresión vs. FP8 | 3,11x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 139,4 GB (129,81 GiB) para los pesos en GGUF; con caché KV FP16 de 160k+ tokens se recomienda un envelope de memoria de 192 GB.
- GPU recomendadas: no disponible de forma explícita; por tamaño, requiere GPUs con 192 GB de memoria unificada o configuraciones multi-GPU que sumen al menos 140 GB de VRAM.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) ni en configuraciones de 48-80 GB sin offloading masivo a RAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, plantilla Tekken embebida) y endpoints compatibles; vLLM, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP declara una tasa de aceptación del 61-62% en 3 tokens, lo que reduce el número de pasos de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-PIMP-Q-RCO (este) | 433,78B / 24B | 1M | mistral-5-ecosystem-open-weight-license | GGUF 139,4 GB | Cuantización PIMP-Q-RCO con MTP integrado |
| NemoChonk-Flash-422B-A24B-Preview (base) | 433,78B / 24B | 1M | mistral-5-ecosystem-open-weight-license | BF16/FP8/MXFP4 | Modelo original de Mistral AI y NVIDIA; 867,6 GB en BF16 |
| Versión oficial MXFP4 | 433,78B / 24B | 1M | mistral-5-ecosystem-open-weight-license | MXFP4 ~242 GB | ~4,46 bpw, 3,58x compresión vs. BF16 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo la retención del 98,64% declarada para la versión PIMP-Q-RCO.

## Limitaciones y advertencias
- La cuantización sub-3-bit (media 2,57 bpw) puede degradar el enrutamiento de los 512 expertos y provocar derivas de sintaxis o bucles de razonamiento, según advierte la propia model card; la retención del 98,64% es una cifra declarada por el autor de la cuantización y no verificada de forma independiente.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse antes de producción; no se detallan los términos completos.
- El contexto nativo de 1M tokens requiere memoria adicional para la caché KV; con 160k+ tokens en FP16 se recomienda un envelope de 192 GB.
- El modelo está etiquetado como conversational y text-generation; no se documentan capacidades de visión, audio ni tool calling.
- Al ser una cuantización de terceros (LogicBombaklot), la reproducibilidad y el soporte dependen del autor y no de Mistral AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces
- Hugging Face: https://huggingface.co/LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Papers referenciados en los tags: arxiv:2605.00649 y arxiv:2611.00001 (no se dispone de URL directa en la información proporcionada)
