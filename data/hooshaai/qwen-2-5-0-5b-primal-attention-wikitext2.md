# Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` publicado por Hooshaai dentro del proyecto NeuralOps Attention Zoo. No es un modelo base nuevo: se trata de un ejercicio de cirugía de atención en el que 18 de las 24 capas del decoder de Qwen2.5-0.5B se sustituyen por un operador de atención subcuadrática denominado `primal_attention` (Primal Attention, basado en SVD de kernel asimétrico en representación primal), manteniendo 6 capas de atención cuadrática completa como anclas.

El checkpoint se ha ajustado mediante destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), reduciendo la perplejidad de validación de 139,84 (línea base tras la cirugía, sin ajuste) a 26,12 tras 414 pasos de optimización. El resultado es un artefacto de investigación sobre atención eficiente, no un modelo listo para producción: el repositorio contiene únicamente pesos de atención (`attention_weights.safetensors`, 123,89 MB) que deben cargarse sobre el modelo base Qwen2.5-0.5B aplicando previamente la cirugía de atención con la librería `neuralops`.

Su relevancia es metodológica: demuestra que es posible sustituir bloques de atención cuadrática por operadores subcuadráticos en un transformer preentrenado y recuperar calidad de lenguaje mediante destilación por capas, con un coste de entrenamiento de apenas 180 segundos en una GPU. Es un punto de partida para quien investiga alternativas a la atención cuadrática y quiere una receta reproducible sobre un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cirugía de atención híbrida `hybrid_3_1`: 18/24 capas con `primal_attention` y 6/24 capas de atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible en la información proporcionada (modelo base Qwen2.5-0.5B, en el entorno de los 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ajuste se realizó con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 123,89 MB) más `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB); requiere el modelo base Qwen2.5-0.5B para funcionar |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, 14 cabezas de consulta, 2 cabezas KV (GQA), `head_dim=64` y `hidden_size=896`. Sobre esa base se aplica un patrón de cirugía `hybrid_3_1`: se reemplazan 18 de las 24 capas por el operador `primal_attention` mediante `QwenAttentionAdapter`, que expande las cabezas KV (14:2) de forma automática y respeta el contrato de `o_proj` único. Las 6 capas restantes conservan atención cuadrática completa como anclas. El módulo `PrimalAttention` soporta atención causal, bidireccional y cross-attention, pero no soporta GQA nativo ni RoPE nativo (marcado como `N/A` en la model card).

El ajuste se realizó con destilación de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineación con backbone congelado) ejecutó 126 pasos en 54,5 segundos, con `lm_head` desactivado y pérdida de MSE y coseno por capa (peso 0,25). La etapa 2 (destilación de representaciones multicapa) ejecutó 288 pasos en 125,4 segundos con peso 0,50. En total, 414 pasos y 180,1 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15.638 MB en FP16 autocast y parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 139,84 antes de la destilación a 26,12 tras ella (delta de -113,71).

## Capacidades
- Generación de texto autoregresiva en inglés, con soporte causal declarado para el operador `primal_attention`.
- Soporte de conversación y formato chat heredado del tokenizador y del modelo base Qwen2.5-0.5B.
- Atención bidireccional y cross-attention disponibles a nivel de módulo, aunque el checkpoint está orientado a generación causal.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información proporcionada.
- No se documenta modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso
- Investigación en atención subcuadrática: reproducir la cirugía `hybrid_3_1` sobre Qwen2.5-0.5B y medir el impacto de `primal_attention` frente a atención cuadrática en perplejidad y velocidad, usando WikiText-2 como banco de pruebas controlado.
- Experimentos de destilación de conocimiento: emplear el checkpoint como referencia de una receta de dos etapas (alineación con backbone congelado y destilación multicapa) aplicable a otros modelos pequeños.
- Prototipado de operadores de atención: el módulo `PrimalAttention` sirve como banco de pruebas para validar implementaciones de atención eficiente antes de escalar a modelos mayores.
- Evaluación de la librería `neuralops`: probar la API `load_surgeried_model` y el flujo de carga de pesos de atención sobre un modelo base, verificando compatibilidad con `transformers`.
- Docencia y formación técnica: ilustrar cómo se sustituye un bloque de atención en un transformer preentrenado sin reentrenar desde cero, con métricas de recuperación de perplejidad documentadas.
- Benchmarking de eficiencia: comparar latencia y consumo de memoria del patrón híbrido 3:1 frente a atención completa en una GPU de gama media, dado que el ajuste cupo en 15,6 GB de VRAM.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | Causal Language Modeling | wikitext-2-raw-v1 (validation) | Perplexity | 26,12 |
| qwen-2.5-0.5b-primal-attention-wikitext2 (pre-KD, stage 0) | Causal Language Modeling | wikitext-2-raw-v1 | Perplexity | 139,84 |

Los valores proceden del `model-index` y de la model card del autor; la métrica de 26,12 está marcada como no verificada (`verified: false`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el ajuste consumió 15.638 MB en FP16 autocast con parámetros maestros en FP32, lo que sitúa la inferencia en un rango muy inferior (modelo de ~0,5 mil millones de parámetros).
- GPU recomendadas: no se especifican; por tamaño del modelo, una RTX 4090, A100 o H100 son suficientes con holgura, y también GPU de consumo con 8 GB o más en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4-8 GB de VRAM en FP16, aunque no se documenta una medición concreta.
- Opciones de despliegue: la carga documentada es mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` con `apply_qwen_attention_surgery` y carga manual de `attention_weights.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (414 pasos en 180,1 segundos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | ~0,5B (base Qwen2.5-0.5B) | No disponible | PPL 26,12 en WikiText-2 (validation) | MIT | Hugging Face, requiere `neuralops` |
| Qwen/Qwen2.5-0.5B | ~0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (según la model card) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias
- El repositorio contiene solo pesos de atención; no es un modelo autocontenido y requiere descargar Qwen2.5-0.5B y aplicar la cirugía con `neuralops` antes de cargar el checkpoint.
- El ajuste se ha realizado únicamente sobre WikiText-2 en inglés; el modelo puede degradarse fuera de ese dominio y no hay evaluación multilingüe.
- La perplejidad declarada (26,12) está marcada como no verificada; no hay benchmarks de razonamiento, código o matemáticas.
- El operador `primal_attention` no soporta GQA nativo ni RoPE nativo, lo que puede afectar a la fidelidad posicional en secuencias largas; la longitud de contexto efectiva no está documentada.
- Riesgo de alucinación propio de un modelo de 0,5 mil millones de parámetros ajustado con destilación sobre un corpus pequeño; no apto para producción sin evaluación adicional.
- Licencia MIT en el repositorio, pero conviene verificar las condiciones de la licencia del modelo base Qwen2.5-0.5B antes de uso comercial.
- La model card incluye una política de divulgación de uso de IA (TM-AIP v1.1) que puede afectar a la trazabilidad y defensa del artefacto en contextos académicos.
- El proyecto se presenta como investigación sobre atención eficiente; no hay garantías de estabilidad de la API `neuralops` ni de mantenimiento a largo plazo.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
