# Hooshaai/qwen-2.5-0.5b-rpc-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-rpc-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `RPCAttention` (Random Projection Compressed Attention) de la librería NeuralOps, un mecanismo de atención subcuadrática. El modelo lo publica la organización Hooshaai (Mohammad Taha Majlesi) dentro de su "Attention Zoo", una colección de checkpoints que comparan distintos operadores de atención sobre una misma arquitectura base.

El objetivo no es ofrecer un modelo de producción, sino medir la viabilidad de reemplazar atención cuadrática estándar por atención comprimida mediante proyecciones aleatorias y recuperar la calidad perdida con destilación de conocimiento en dos etapas. Tras la cirugía, la perplejidad en WikiText-2 se dispara a 49 413,90 y la destilación la reduce hasta 246,16 en 375 pasos (180,4 s), lo que documenta tanto el coste de la sustitución como la capacidad de recuperación del proceso.

El checkpoint ocupa 0,1 GB en el repositorio y solo contiene los pesos de atención (`attention_weights.safetensors`, 80,52 MB), no el modelo completo: para usarlo hay que cargar `Qwen/Qwen2.5-0.5B`, aplicar la cirugía con `apply_qwen_attention_surgery` y cargar después los pesos destilados. Su relevancia es metodológica: sirve como referencia reproducible para investigar atención subcuadrática y destilación de operadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5) con cirugía de atención híbrida `hybrid_3_1`: 18/24 capas con `RPCAttention` y 6/24 capas de atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 B (heredados de Qwen/Qwen2.5-0.5B; el repo solo publica los pesos de atención, 80,52 MB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la carga de ejemplo usa FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors), más `config.json`, `tokenizer.json` y `training_metrics.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica el patrón `hybrid_3_1`: tres capas con `RPCAttention` por cada capa de atención cuadrática preservada. El adaptador `QwenAttentionAdapter` gestiona las proyecciones de Qwen2, realiza una expansión automática de cabezas KV de 7x cuando es necesario y aplica el contrato de bypass con una única `o_proj`. `RPCAttention` soporta causalidad, bidireccionalidad y cross-attention, pero no GQA nativo ni RoPE (marcado como `N/A`), y es un operador de atención personalizado.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) duró 114 pasos y 54,4 s, con `lm_head` desactivado y pérdida MSE + coseno capa a capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) duró 261 pasos y 125,7 s con peso 0,50. En total, 375 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17 556 MB en autocast FP16 con parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 49 413,90 (baseline cero-shot tras la cirugía) a 246,16 (delta de -49 167,74).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de Qwen2.5-0.5B.
- Conversación multi-turno básica (el pipeline declarado es `text-generation` y la model card incluye los tags `conversational`).
- Atención causal, bidireccional y cross-attention en el operador `RPCAttention`.
- Capacidad de servir como banco de pruebas para comparar operadores de atención subcuadrática dentro de NeuralOps.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Investigación en atención subcuadrática: servir de punto de partida reproducible para medir cómo afecta sustituir atención cuadrática por `RPCAttention` en un transformer pequeño, comparando la perplejidad antes y después de la destilación.
- Destilación de operadores de atención: el protocolo de dos etapas (alineación con backbone congelado y destilación multicapa) puede reutilizarse como receta para transplantar otros operadores del `ATTENTION_REGISTRY` de NeuralOps a modelos Qwen.
- Benchmarking de mecanismos de atención: al conservar 6 capas cuadráticas como anclas, permite aislar el efecto de la atención comprimida frente a la estándar dentro de la misma red.
- Experimentos de eficiencia de memoria y cómputo: útil para prototipar variantes de atención con menor coste cuadrático en un modelo de 0,5 B que cabe en una GPU de consumo.
- Docencia y formación: ejemplo práctico y de bajo coste (entrenamiento de 180 s) para explicar cirugía de módulos, adaptadores de atención y destilación de conocimiento.
- Validación de pipelines de NeuralOps: el snippet `load_surgeried_model` permite verificar la carga de checkpoints quirúrgicos desde el Hub en entornos de integración continua.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| WikiText-2 Validation Perplexity (final) | 246,16 | Resultado declarado por el autor (`verified: false`) |
| Pre-KD Causal PPL (Stage 0) | 49 413,90 | Baseline cero-shot tras la cirugía |
| Delta de perplejidad | -49 167,74 | Recuperación tras la destilación |
| Pasos totales / tiempo | 375 pasos / 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM | 17 556 MB | FP16 autocast con maestro FP32 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 0,5 B en FP16 se sitúa en torno a 1-2 GB, aunque no es un dato confirmado en la documentación.
- VRAM de entrenamiento documentada: 17 556 MB de pico con FP16 autocast y maestro FP32, lo que requiere una GPU de gama alta (A100, H100 o similar).
- GPU recomendadas: para entrenamiento, A100/H100 por el pico de 17,5 GB; para inferencia, cualquier GPU de consumo con más de 2 GB de VRAM debería ser suficiente, aunque no se especifica.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares para inferencia en FP16 (estimación, no dato oficial).
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-rpc-attention-wikitext2 | 0,5 B (solo pesos de atención) | No disponible | 246,16 (declarada) | MIT | Hugging Face, requiere Qwen2.5-0.5B base |
| Qwen/Qwen2.5-0.5B | 0,5 B | 32 768 tokens (según documentación pública de Qwen2.5) | No disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face, modelo completo |
| Otros checkpoints del Attention Zoo de Hooshaai | 0,5 B | No disponible | No disponible | MIT | Hugging Face |

La comparación directa con el modelo base no es posible con los datos proporcionados, ya que no se incluye la perplejidad de `Qwen/Qwen2.5-0.5B` en WikiText-2; el único punto de referencia interno es el baseline cero-shot tras la cirugía (49 413,90), que no es comparable con el modelo original.

## Limitaciones y advertencias

- La perplejidad de 246,16 es muy alta para un modelo de 0,5 B; el checkpoint está pensado como experimento de investigación, no para uso en producción.
- El resultado de benchmark está marcado como `verified: false`: es un dato declarado por el autor, no verificado de forma independiente.
- Solo se publican los pesos de atención (80,52 MB); es imprescindible descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar los pesos, lo que añade fragilidad al despliegue.
- El modelo solo está entrenado y evaluado en inglés; no hay evidencia de calidad multilingüe.
- La destilación se hizo con `seq_len=512` sobre WikiText-2, por lo que el comportamiento con contextos largos no está validado.
- `RPCAttention` no soporta GQA nativo ni RoPE (`N/A`), lo que puede degradar la coherencia posicional en generaciones largas.
- La licencia MIT permite uso comercial, pero la del modelo base (Qwen2.5, Apache 2.0 según su documentación pública) debe respetarse igualmente al combinar ambos.
- Riesgo de alucinación y sesgos: no hay evaluación específica; al ser un modelo pequeño y con atención modificada, la generación puede ser incoherente.
- El autor publica el modelo bajo el nombre `Hooshaai` pero los enlaces de la model card apuntan a `tahamajs`; conviene verificar la correspondencia entre repositorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-rpc-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
