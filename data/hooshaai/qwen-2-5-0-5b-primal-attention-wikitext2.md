# Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint derivado de Qwen2.5-0.5B publicado por Hoosha AI (autor: Hooshaai) dentro de su Attention Surgery Zoo, un banco de pruebas controlado de arquitecturas de atencion. El modelo no es un entrenamiento desde cero: parte de los pesos de Qwen/Qwen2.5-0.5B (0,5B parametros, transformer decoder-only) y sustituye 18 de sus 24 capas de atencion por el operador `primal_attention` del registro `ATTENTION_REGISTRY` de NeuralOps, una atencion subcuadratica basada en SVD asimetrica de kernel en representacion primal. Las 6 capas restantes mantienen atencion cuadratica completa como anclas.

La relevancia es experimental: permite medir el coste real de reemplazar atencion cuadratica por un operador subcuadratico en un LLM pequeno, usando destilacion de conocimiento en dos etapas para recuperar calidad tras la "cirugia". El perplexity de validacion en WikiText-2 pasa de 139,84 inmediatamente despues de la cirugia a 26,12 tras 414 pasos de destilacion, con un coste de solo 180 segundos y 15,6 GB de VRAM pico.

Se distribuye bajo licencia MIT, en ingles, y con un peso de 123,89 MB en safetensors (solo pesos de atencion), lo que lo hace de interes para investigadores que comparan alternativas de atencion de bajo coste y para practicas docentes sobre modificacion quirurgica de modelos preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con 18/24 capas de atencion sustituidas por `primal_attention` (patron `hybrid_3_1`) y 6 capas de atencion cuadratica completa conservadas |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5-0.5B soporta hasta 32.768 tokens); entrenamiento realizado con `seq_len=512` |
| Tipos de cuantizacion | no disponible (la model card solo describe pesos en FP16 y master student en FP32) |
| Idiomas soportados | Ingles (tag `language: en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 123,89 MB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B: `hidden_size=896`, 14 cabezas de query y 2 cabezas de key/value (GQA), `head_dim=64`. Mediante el `QwenAttentionAdapter` de NeuralOps se transpantaron 18 de las 24 capas (`hybrid_3_1`: tres capas `primal_attention` por cada capa cuadratica) en los indices `[3, 7, 11, 15, 19, 23]`, donde se conservan atenciones cuadraticas completas como anclas. El adaptador expande automaticamente las 2 cabezas KV a 14 donde hace falta y respeta el contrato de `o_proj` unico. `PrimalAttention` implementa atencion multiuso (causal, bidireccional y cross) pero no soporta GQA nativo ni RoPE nativo; es un operador de atencion personalizado.

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`): una etapa de alineacion con backbone congelado (126 pasos, 54,5 s) que combina MSE oculto por capas y coseno con peso 0,25, y una etapa de destilacion de representaciones multicapa (288 pasos, 125,4 s) con MSE + coseno con peso 0,50. Total: 414 pasos y 180,1 s con `seq_len=512`, `grad_accum=4`, `topk=64` y autocast FP16 sobre parametros maestros FP32. La perplexidad causal cambio de 139,84 (Stage 0, cero-shot tras la cirugia) a 26,12.

## Capacidades
- Generacion de texto autoregresiva en ingles (tarea causal LM), entrenada sobre WikiText-2.
- Soporte de atencion causal, bidireccional y cross-attention a nivel de operador, util si se reutiliza `primal_attention` en otros modulos.
- Patron híbrido 3:1: intercalado de atencion subcuadratica y cuadratica que mantiene estabilidad en las capas ancla.
- Capacidad de servir como referencia de investigacion en comparativas de atenciones (Attention Zoo).
- Capacidad de funcionamiento como checkpoint de pesos parciales sobre Qwen2.5-0.5B, sin necesidad de reentrenar los demas modulos.
- No se documenta soporte de tool calling, function calling, agentes, modos de pensamiento o multimodalidad en esta model card.

## Casos de uso
- Investigacion en atenciones subcuadraticas: comparar peroxilidad y curva de recuperacion tras sustituir un operador cuadratico por `primal_attention` usando el leaderboard de Attention Zoo.
- Validacion de pipelines de "attention surgery": replicar el patron `hybrid_3_1` en modelos Qwen2.5 mayores para estudiar la escalabilidad del metodo.
- Docencia de destilacion de conocimiento: el protocolo de dos etapas (126 + 288 pasos, 180 s) es un ejemplo reproducible y economico de recuperacion de perplexidad.
- Prototipado de atencion lineal en entornos de bajos recursos: con menos de 16 GB de VRAM se puede ejecutar la cirugia y la destilacion completa.
- Evaluacion de `QwenAttentionAdapter`: sirve de prueba de contrato (`o_proj` unico, expansion GQA 7x) para integrar nuevos operadores en modelos Qwen.
- Benchmark de perplexidad en corpus controlado (WikiText-2 validacion) para publicar comparativas entre operadores de atencion.
- Base para el desarrollo de atenciones hibridas de produccion con anclas cuadraticas, aunque el modelo en si no esta orientado a servicio.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity (final) | 26,12 | Resultado declarado por el autor (`verified: false`) |
| Perplexidad causal Stage 0 (post-cirugia) | 139,84 | Cero-shot, sin destilacion |
| Delta de perplexidad | -113,71 | Recuperacion tras la destilacion |
| Stage 1 (alineamiento backbone congelado) | 126 pasos, 54,5 s | MSE oculto + coseno (0,25) |
| Stage 2 (representaciones multicapa) | 288 pasos, 125,4 s | MSE oculto + coseno (0,50) |
| Pasos totales / tiempo | 414 pasos / 180,1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 15.638 MB | FP16 autocast con master student FP32 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La unica metrica oficial es la perplejidad en WikiText-2.

## Requisitos de hardware
- VRAM para inferencia: el modelo base Qwen2.5-0.5B ocupa ~1 GB en FP16; con este checkpoint los pesos de atencion pesan 123,89 MB adicionales, por lo que la inferencia deberia caber en 2-3 GB en FP16, aunque el dato no esta medido en la model card.
- Entrenamiento/destilacion: segun el autor, VRAM pico de 15.638 MB, por lo que una RTX 4090 de 24 GB o una RTX 3080 Ti de 12 GB (con posible ajuste de grad_accum) son suficientes; las A100/H100 son sobredimensionadas para este caso.
- GPU recomendadas para reproduccion del protocolo: RTX 4090 24 GB (comodamente), RTX 3090/4080 16 GB (justo), A100 40/80 GB.
- Despliegue: la model card indica carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery`. No se documentan endpoints para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta tiempo de entrenamiento (180,1 s para 414 pasos con `seq_len=512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2 | 0,5B | no disponible (base hasta 32.768) | MIT | HF (text-generation) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | hasta 32.768 | Apache 2.0 | HF (text-generation) |
| Otros checkpoints del Attention Zoo (no disponibles en esta ficha) | no disponible | no disponible | MIT (segun repo NeuralOps) | leaderboard Hooshaai |

Las alternativas exactas dentro del Attention Zoo no estan listadas en la informacion disponible; se conocen solo el base Qwen2.5-0.5B y el propio checkpoint. No se declaran resultados comparativos de perplejidad con otros operadores en este documento.

## Limitaciones y advertencias
- Perfil de calidad limitado: la perplejidad final 26,12 corresponde a un modelo entrenado exclusivamente sobre WikiText-2; el modelo no esta afinado para instrucciones ni chat, pese en el tag `conversational`.
- Solo ingles: la model card declara `language: en`. No hay evidencia de soporte multilingue.
- Contexto de entrenamiento corto (512 tokens); no hay evidencia de que `primal_attention` mantenga calidad en ventanas de 32K.
- Riesgo de alucinacion no evaluado: no se reportan tareas de factualidad ni evaluaciones generativas.
- `PrimalAttention` no soporta GQA nativo ni RoPE nativo, lo que introduce diferencias estructurales frente a la atencion original de Qwen2.5.
- Las metricas no estan verificadas por terceros (`verified: false`); los números provienen de la tabla del autor.
- Licencia MIT en este checkpoint, pero la base Qwen2.5-0.5B es Apache 2.0: al combinar banquetes hay que respetar ambas condiciones.
- No se documentan cuantizaciones GGUF ni prompts de chat; el uso en produccion requeriria adaptar el pipeline de Qwen2.5 con precaucion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en el repo: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
