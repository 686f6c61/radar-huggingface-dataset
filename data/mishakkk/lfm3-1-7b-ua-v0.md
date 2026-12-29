# mishakkk/lfm3-1.7b-ua-v0

## Resumen
`mishakkk/lfm3-1.7b-ua-v0` es un ajuste fino en ucraniano de `LiquidAI/LFM3-1.7B`, un modelo de 1.728.801.536 parámetros con arquitectura tri-híbrida (13 capas ShortConv con compuerta `k=7`, 5 capas de atención de ventana deslizante y 6 capas GQA completas). Lo publica el usuario `mishakkk` como release `v0`, orientado a generación de texto general y flujos agénticos en ucraniano e inglés, con soporte declarado de tool calling y fill-in-the-middle.

El modelo se entrenó con aproximadamente 65 millones de tokens totales (unos 43,2 millones en continuación de preentrenamiento y unos 22 millones en post-entrenamiento), sobre hardware Google Colab T4/L4, y mantiene el tokenizador original de 128.000 tokens del modelo base. Su relevancia radica en ofrecer capacidades en ucraniano con una huella de despliegue muy reducida (alrededor de 1 GB en GGUF de 4 bits) y una licencia LFM 1.0 con restricciones.

La model card reporta mejoras notables sobre el modelo base en benchmarks ucranianos, eliminación de la fuga de caracteres rusos en la generación y resultados competitivos frente a modelos de 12B en tareas seleccionadas, aunque los datos de evaluación son los publicados por el propio autor y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: 13 capas ShortConv con compuerta (k=7), 5 capas de Sliding-Window Attention y 6 capas Full GQA |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 4 bits mencionado en la model card (~1 GB); no se detalla la matriz completa de cuantizaciones |
| Idiomas soportados | ucraniano (uk) e inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (transformers, custom_code) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tokenizador | 128.000 tokens, sin modificar respecto al base |
| Tamaño del repositorio | 6,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura hereda la del LFM3-1.7B de Liquid AI: un diseño tri-híbrido que combina convoluciones cortas con compuerta (`ShortConv`, kernel `k=7`) en 13 capas, atención de ventana deslizante en 5 capas y atención completa con Grouped Query Attention en 6 capas. Este esquema reduce el coste computacional y de memoria frente a un transformer denso convencional manteniendo capacidad de modelado secuencial, lo que explica su idoneidad para despliegue en el borde (edge-ai).

El entrenamiento reportado comprende una fase de continuación de preentrenamiento (CPT) con 43,2 millones de tokens (aproximadamente 35 millones en ucraniano o bilingües) y una fase de post-entrenamiento con unos 22 millones de tokens adicionales, para un total de unos 65 millones. La model card menciona técnicas de RLVR (refuerzo con recompensa verificable) y OPSD, además de capacidades de tool calling y fill-in-the-middle. El tokenizador se mantiene intacto (128.000 tokens) para garantizar compatibilidad directa con vLLM, transformers y llama.cpp. No se detalla la composición exacta del dataset ni si hubo DPO o RLHF clásico más allá de lo citado.

## Capacidades
- Generación de texto general en ucraniano e inglés con conversación multi-turno.
- Tool calling y function calling en ucraniano (el autor reporta 83,33% en BFCL-UK con 0,0% de llamadas malformadas).
- Flujos agénticos multi-paso, con 96/132 tareas superadas en la evaluación interna del autor (72,22%).
- Razonamiento y matemáticas en ucraniano: se reporta 33% en ZNO Math y resultados en GSM8K según la model card.
- Comprensión de instrucciones verificables (IFEval UK: 67,00%).
- Fill-in-the-middle (FIM) nativo para código, con 33,3% de pass en FIM frente a 0,0% del modelo base según el autor.
- Generación de código en Python orientada a tareas ucranianas (55,56% reportado).
- Workflows de herramientas para fiscalidad ucraniana de 2025-2026 (ФОП/ТОВ): 87,50% reportado.
- RAG legal con citas y abstención del 100% en consultas sin respuesta (62,50% de precisión reportada).
- Contexto largo evaluado en traducción mediante Long FLORES.
- No dispone de capacidades de visión ni audio según los metadatos disponibles.

## Casos de uso
- Asistentes conversacionales en ucraniano: el modelo puede gestionar diálogos multi-turno con buen seguimiento de instrucciones (IFEval UK 67,00%) y generación limpia sin caracteres rusos, lo que lo hace adecuado para atención al cliente local en dispositivos con recursos limitados.
- Agentes con tool calling en producción: con 83,33% en BFCL-UK y 0% de llamadas malformadas, puede integrarse como enrutador de funciones en asistentes empresariales que invocan APIs internas.
- Automatización fiscal para pymes ucranianas: los workflows de herramientas para ФОП/ТОВ con 87,50% de éxito permiten construir asistentes de cumplimiento normativo con datos actualizados 2025-2026.
- RAG legal con abstención: con 100% de abstención en preguntas sin respuesta y 62,50% de precisión citada, sirve para asistentes jurídicos que deben rechazar consultas fuera de dominio en lugar de alucinar.
- Autocompletado de código en IDE: la capacidad FIM nativa (33,3% pass) permite ofrecer completado inline en editores y pipelines de desarrollo para equipos ucranianos.
- Despliegue en el borde (edge-ai): con ~1 GB en GGUF de 4 bits, es desplegable en portátiles, mini-PC y dispositivos con poca VRAM para generación local sin dependencia de la nube.
- Traducción y resumen en ucraniano: aunque por debajo de modelos de 12B en BLEU (29,43 FLORES UK), puede usarse en tareas internas de resumen y traducción de bajo exigencia computacional.
- Evaluación y educación: las tareas tipo ZNO (Geografía 90%, ARC-C 90%) sugieren utilidad en entornos educativos para preguntas y respuestas verificables.

## Benchmarks y rendimiento

Resultados reportados por el autor en `MINTSYFRAGOVUA/llm_leaderboard_uk` (6 columnas, N=100/tarea, seed=42 para el modelo propio; los competidores son puntuaciones oficiales):

| Modelo | Params | Avg Rank ↓ | FLORES UK (BLEU) | Long FLORES (BLEU) | WMT24pp EN→UK (BLEU) | SQuAD UK (F1) | ARC-C UK (%) | IFEval UK (%) |
|---|---|---|---|---|---|---|---|---|
| google/gemma-4-26B-A4B-it | 26B (4B act.) | 2,50 | 36,68 | 36,98 | 30,03 | 71,69 | 92,0 | 81,89 |
| MamayLM-Gemma-3-12B-IT-v2.0 | 12B | 5,33 | 35,24 | 36,88 | 26,18 | 42,85 | 88,0 | 61,92 |
| **mishakkk/lfm3-1.7b-ua-v0** | **1,73B** | **6,50** | **29,43** | **32,13** | **23,08** | **62,70** | **90,0** | **67,00** |
| lapa-v0.1.2-instruct | 12B | 6,83 | 37,31 | 38,15 | 32,98 | 23,53 | 71,0 | 31,79 |
| gpt-oss-20b | 20B | 8,67 | 29,60 | 27,59 | 20,69 | 21,15 | 93,0 | 75,79 |
| Llama-3.1-8B-Instruct | 8B | 11,50 | 22,58 | 22,60 | 16,24 | 42,03 | 66,0 | 35,49 |
| LiquidAI/LFM3-1.7B (stock) | 1,73B | 13,33 | 1,63 | 4,02 | 1,12 | 7,90 | 85,0 | 53,00 |

Resultados adicionales reportados por el autor (benchmark `lang-uk/ukrainian-llm-leaderboard`):

| Tarea | mishakkk/lfm3-1.7b-ua-v0 |
|---|---|
| Avg Rank 17 columnas | 8,94 (#10/16) |
| Avg Rank 13 columnas generativas/razonamiento | 7,38 (#7/16) |
| ZNO Geografía | 90% |
| ARC-C UK | 90% |
| ARC-E UK | no disponible en el extracto |
| Tareas agénticas internas (OOF) | 96/132 = 72,22% |
| BFCL-UK tool calling | 83,33% (0% malformadas) |
| Workflows ФОП/ТОВ | 87,50% |
| RAG legal con citas | 62,50% (100% abstención) |
| FIM pass | 33,3% (stock: 0,0%) |

No se han publicado resultados de benchmarks adicionales fuera de las tablas anteriores en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~1 GB en GGUF de 4 bits para el modelo cuantizado; el repositorio completo en safetensors ocupa 6,9 GB (pesos en fp16/bf16 requieren aproximadamente 3,5-4 GB de VRAM además de overhead de contexto).
- GPU recomendadas: el autor entrenó en Colab T4/L4; para inferencia en fp16 se recomienda al menos RTX 4090 (24 GB) o L4, aunque el modelo con cuantización 4 bits cabe en GPUs consumer de gama media-baja.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB y superiores con cuantización; en 4 bits puede ejecutarse en GPUs con 4-6 GB.
- Opciones de despliegue: vLLM, transformers (custom_code), llama.cpp y GGUF; la model card declara compatibilidad directa con vLLM, transformers y llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento ucraniano (Avg Rank MINTSY) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mishakkk/lfm3-1.7b-ua-v0 | 1,73B | no disponible | 6,50 (#4/17) | lfm1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | 13,33 (#16/17) | lfm1.0 | Hugging Face |
| lapa-v0.1.2-instruct | 12B | no disponible | 6,83 (#5/17) | no disponible | Hugging Face |
| MamayLM-Gemma-3-12B-IT-v2.0 | 12B | no disponible | 5,33 (#2/17) | no disponible | Hugging Face |

El modelo se sitúa entre los mejores en tamaño reducido, superando a modelos de 8B y 12B en varias métricas ucranianas, aunque con peor BLEU en traducción que Lapa y MamayLM.

## Limitaciones y advertencias
- El modelo es un release `v0` sin validación independiente: todas las cifras proceden de la model card del autor.
- Licencia LFM 1.0 con restricciones comerciales: revisar los términos completos del archivo LICENSE antes de uso en producción; la etiqueta del Hub es "other", lo que implica condiciones adicionales.
- Cobertura lingüística limitada a ucraniano e inglés; no se soportan otros idiomas.
- Longitud de contexto no especificada: no es posible garantizar contexto largo sin pruebas propias.
- Riesgo de alucinación en tareas abiertas: aunque reporta 100% de abstención en RAG legal, es un dato del autor y no una garantía general.
- Rendimiento por debajo de modelos grandes (12B-27B) en tareas de traducción BLEU y algunos exámenes ZNO (Matemáticas 33%).
- Sesgos heredados del modelo base y de los datos de adjuste no evaluados.
- Advertencia sobre uso de benchmarks: metodología N=100/seed=42 y puntuaciones de competidores tomadas de tablas oficiales, no reproducidas en igualdad de condiciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mishakkk/lfm3-1.7b-ua-v0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Leaderboard ucraniano: https://huggingface.co/spaces/MINTSYFRAGOVUA/llm_leaderboard_uk (referencia en la model card)
- Leaderboard lang-uk: https://huggingface.co/spaces/lang-uk/ukrainian-llm-leaderboard (referencia en la model card)
- Papers citados en los tags: arXiv:2512.13607 y arXiv:2601.18734 (no verificados en la información proporcionada)
