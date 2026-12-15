# dheeyantra/dhee-pravega-atom-it-v2

## Resumen

Dhee-Pravega-Atom-IT v2 es un modelo de lenguaje de 708 millones de parámetros, desarrollado por el proyecto Dhee (dheeyantra), entrenado íntegramente desde cero y ajustado para instrucciones y uso de herramientas (function calling) en lenguas indias y multilingües. Es un transformer decoder-only de arquitectura propia (`DheeForCausalLM`) con 28 capas, 1.280 de dimensión oculta, GQA (10 cabezas de consulta y 2 de clave/valor) y un vocabulario SentencePiece de 176.739 piezas.

Su relevancia radica en que cubre 23 idiomas —incluidas 14 lenguas indias, inglés, árabe, español, francés, alemán, ruso, malayo, tailandés, indonesio, vietnamita, chino y urdu— sin usar pesos preentrenados de terceros, y en que añade soporte nativo de llamada a funciones mediante tokens de control dedicados. La versión v2.1, publicada el 14 de diciembre de 2026, refina la selección entre múltiples herramientas y la extracción de argumentos. Es un *research preview* no destinado a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`DheeForCausalLM`) |
| Parámetros totales | 707.995.648 (embeddings: 226,2 M, 32 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 23: as, bn, gu, hi, kn, ml, mr, or, pa, sa, sd, ta, te, en, ar, es, fr, de, ru, ms, th, id, vi, zh, ur |
| Licencia | dhee-research-only-v1.0 (research only) |
| Formato de pesos | safetensors (tamaño del repo: 5,7 GB) |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas | 28 |
| Tamaño oculto | 1.280 |
| Atención | 10 cabezas de consulta / 2 de KV (GQA), head dim 128, QK-norm por cabeza |
| MLP | SwiGLU, dimensión 3.456 |
| Vocabulario | 176.739 (176.733 SentencePiece + 6 tokens de control) |
| Codificación posicional | RoPE, θ = 1.000.000 |
| Embeddings | atados (input/output) |
| Tamaño en bf16 | ~1,4 GB |

## Arquitectura y entrenamiento

`DheeForCausalLM` combina tres técnicas publicadas y con licencia permisiva: normalización de subcapa reordenada al estilo OLMo-2 (la norma se aplica a la salida de cada subcapa dentro del residual), QK-norm por cabeza al estilo Qwen3 (normalización RMS independiente sobre `head_dim` para acotar los logits de atención, que se mantuvieron en ~14 durante el preentrenamiento) y un mecanismo de intercalado de atención local/global al estilo Gemma-3 (5:1) integrado en la plomería de capas, aunque en esta versión todas las capas usan atención completa. El resto es un stack estándar moderno: GQA, SwiGLU, RoPE y RMSNorm.

El preentrenamiento se realizó en dos fases. Las etapas 0 y 1 (compartidas con `dhee-pravega-og-atom`) consumieron 93.231 pasos y 48,9 B de tokens sobre un corpus de 30,0 B de tokens en 18 idiomas, con inicialización aleatoria, optimizadores Muon + AdamW y esquemas Warmup-Stable-Decay. Después se extendió el tokenizador de 128.000 a 176.733 piezas para cubrir cinco idiomas nuevos (malayo, tailandés, indonesio, vietnamita y chino), conservando las filas de embedding existentes, y se continuó el preentrenamiento durante 52.452 pasos de 524.288 tokens (27,5 B de tokens) sobre una mezcla de 23 idiomas con estado de optimizador nuevo; cada idioma nuevo recibió un 3× de peso. En total, 76,4 B de tokens vistos. El ajuste de instrucciones usó 1,37 M de conversaciones y 614 M de tokens. La versión v2.1 continuó el ajuste sobre 170.000 conversaciones sintéticas de function calling (118 M de tokens, 1 época, LR 2e-5), enfocadas en elegir entre varias herramientas y copiar valores de slots.

Los tokens de control son: `<|sys|>` (176733), `<|user|>` (176734), `<|assistant|>` (176735), `<|tool_call|>` (176736), `<|tool_result|>` (176737) y `<|end|>` (176738, que actúa como `eos_token_id`). Los IDs cambiaron respecto a v1 y deben leerse de `specials.json`.

## Capacidades

- Generación de texto multilingüe en 23 idiomas, con énfasis en lenguas indias (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, punyabí, sánscrito, sindhi, tamil, telugu).
- Llamada a funciones y uso de herramientas mediante tokens de control dedicados (`<|tool_call|>`, `<|tool_result|>`), con salida en listas JSON de llamadas.
- Selección entre múltiples herramientas ofrecidas, con mejora notable en v2.1 (tasa de herramienta correcta de 0,83 en el conjunto de evaluación frente a 0,51 en v2.0).
- Extracción de argumentos (slots) copiando valores del texto del usuario: ciudades, personas, organizaciones, fechas y horas, variados en 23 idiomas.
- Ajuste a instrucciones con formato de conversación de varios turnos (system/user/assistant/tool).
- Orientado a despliegue on-device por su tamaño (708 M de parámetros, ~1,4 GB en bf16).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes de atención al cliente en lenguas indias: el modelo gestiona conversaciones multi-turno con formato system/user/assistant y puede invocar herramientas de consulta de pedidos o estado de cuenta mediante `<|tool_call|>`, aprovechando su cobertura de 14 lenguas indias y su ventana de 8.192 tokens.
- Integración de function calling en aplicaciones de calendario o reservas: los tokens de control permiten que el modelo emita listas JSON de llamadas con argumentos extraídos del texto del usuario (fechas, horas, ciudades), y procese la respuesta del sistema vía `<|tool_result|>`.
- Clasificación y enrutado de consultas con selección de herramienta: con el ajuste de v2.1, el modelo elige la herramienta adecuada entre varias candidatas con una tasa de acierto de 0,83 en el conjunto de evaluación multi-herramienta.
- Prototipado de asistentes on-device: con ~1,4 GB en bf16 y 708 M de parámetros, es viable ejecutarlo en portátiles y estaciones de trabajo sin GPU de gama alta para pruebas de concepto.
- Investigación en tokenización multilingüe: el tokenizador extendido a 176.733 piezas y el entrenamiento desde cero permiten estudiar el efecto de la expansión de vocabulario sobre idiomas de bajos recursos.
- Evaluación comparativa de técnicas de estabilización: la combinación de normas reordenadas (OLMo-2), QK-norm por cabeza (Qwen3) e intercalado local/global (Gemma-3) lo convierte en una referencia reproducible para experimentos de arquitectura.
- Generación de texto multilingüe en entornos de bajo presupuesto: cubre 23 idiomas con un único checkpoint de 708 M, útil para demos y evaluación de calidad lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye una tabla de evaluación propia sobre un conjunto de slot-filling multi-herramienta (700 conversaciones en 23 idiomas):

| Versión | Decision | Valid call | Right tool | Exact args | Slot accuracy |
|---|---|---|---|---|---|
| v2.0 | 0,82 | 0,88 | 0,51 | 0,12 | 0,18 |
| v2.1 | 0,94 | 0,95 | 0,83 | 0,34 | 0,49 |

La model card indica que las tablas por idioma de la sección Evaluation se midieron sobre los pesos de v2.0 y no se han recalculado sobre v2.1. Respecto a v1, el modelo mejora en herramientas desconocidas (media de 18 idiomas): herramienta correcta de 0,65 a 0,71 y argumentos exactos de 0,39 a 0,47.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en bf16 (según la model card); en fp32 serían ~2,8 GB. No se documentan cifras para cuantizaciones de 4 o 8 bits.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con al menos 2-3 GB de VRAM libre en bf16 es suficiente para inferencia.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (~1,4 GB en bf16), cualquier tarjeta consumer moderna con 4 GB o más de VRAM es suficiente; no se especifican modelos concretos.
- Opciones de despliegue: la model card indica `transformers` con `custom_code` y un script propio `dhee_chat.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación documentada es con la versión anterior del propio modelo:

| Modelo | Parámetros | Vocabulario | Idiomas de preentrenamiento | Tokens de preentrenamiento | Licencia |
|---|---|---|---|---|---|
| Dhee-Pravega-Atom-IT v1 (`atom-it-rp`) | 645,6 M | 128.006 | 18 | 48,9 B | no disponible |
| Dhee-Pravega-Atom-IT v2 (este modelo) | 708,0 M | 176.739 | 23 | 76,4 B | dhee-research-only-v1.0 |

## Limitaciones y advertencias

- Es un *research preview* explícitamente no destinado a producción, según la propia model card.
- Licencia `dhee-research-only-v1.0`: restringe el uso a investigación; no se permite uso comercial.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Limitación de contexto: la longitud de secuencia de entrenamiento es de 8.192 tokens; no se documenta soporte de contextos más largos.
- En el conjunto de evaluación de slot-filling, la precisión de argumentos exactos en v2.1 es de solo 0,34 y la de slots de 0,49, lo que indica errores frecuentes en la extracción de argumentos.
- El modelo tiende a elegir la primera herramienta ofrecida cuando hay varias; v2.1 lo mitiga parcialmente (0,83 de acierto), pero no lo elimina.
- Los IDs de los tokens de control cambiaron respecto a v1; deben leerse de `specials.json` en lugar de codificarse a mano.
- Las métricas por idioma publicadas corresponden a v2.0 y no se han revalidado sobre v2.1.
- El repo pesa 5,7 GB aunque los pesos en bf16 ocupan ~1,4 GB; conviene revisar qué artefactos adicionales incluye antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Pesos v2.0 (tag git): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2/tree/v2.0
- Modelo base: https://huggingface.co/dheeyantra/pravega-atom-v2
- Licencia: LICENSE dentro del repositorio del modelo (https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2/blob/main/LICENSE)
