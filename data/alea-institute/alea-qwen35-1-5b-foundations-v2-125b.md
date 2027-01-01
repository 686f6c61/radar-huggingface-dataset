# alea-institute/alea-qwen35-1.5b-foundations-v2-125b

## Resumen
ALEA Qwen 3.5 1.5B (`d2048_12L_32E`) es un checkpoint de lenguaje experimental publicado por alea-institute, entrenado como parte de la curriculum ALEA Foundations v2 (125B). El modelo sigue una arquitectura híbrida MoE de 12 capas que combina 3 bloques GatedDeltaNet con 1 bloque de atención completa por grupo (repetido 3 veces), con 32 expertos enrutados (top-2, `ff=384`) más un experto compartido (`ff=768`), y un vocabulario de 65.536 tokens con embeddings no atados (SW64K).

El checkpoint corresponde a la actualización 150.000 tras 25.466.359.394 tokens renderizados. Su etiqueta `experimental` y su naturaleza de pretraining lo orientan a investigación en arquitecturas híbridas de estado-espacio y MoE, más que a despliegue directo como asistente de conversación en producción.

Es relevante ahora porque documenta una receta de entrenamiento v2.1 minuciosamente especificada (packing aislado por documento, máscaras FlexAttention, balanceo auxiliar-free de MoE, AdamW fusionado en 3 grupos y Z-loss) sobre un modelo compacto de 1,47B parámetros totales y 616M activos, útil para estudiar dinámicas de entrenamiento de arquitecturas híbridas con estado recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: `[3x GatedDeltaNet, 1x FullAttn] x 3`, MoE (top-2 de 32 expertos enrutados + 1 compartido), `d2048_12L_32E_ff384` |
| Parametros totales | 1.465.487.520 |
| Parametros activos | 616.140.960 (347,7M activos no-embedding) |
| Longitud de contexto | 32.768 (`max_position_embeddings=32768`, `rope_theta=1e7`) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 87,9 GB) |

Otros datos de arquitectura: ancho oculto 2.048, 16 cabezas Q / 4 KV (`head_dim=128`), 16/16 cabezas GDN, vocabulario SW64K de 65.536 tokens con embeddings no atados.

## Arquitectura y entrenamiento
La arquitectura alterna capas GatedDeltaNet (un mecanismo de estado recurrente con conv1d causal y decaimientos) y capas de atención completa con GQA (16 Q / 4 KV). El bloque Mixto de Expertos usa enrutado top-2 sobre 32 expertos con `ff=384` más un experto compartido de `ff=768`, con balanceo "auxiliary-free" de MoE de proporción centrada en cero (`gamma=1.5e-4`, `decay=1e-3`, annealing a 0 en el último 10% del entrenamiento).

El entrenamiento aplica packing aislado por documento: reinicio de estado en GatedDeltaNet/`causal_conv1d` mediante `cu_seqlens`, máscaras causales en bloque diagonal nativas vía `FlexAttention(enable_gqa=True)` y reinicio de `position_ids` por documento. El optimizador es AdamW fusionado en 3 grupos (`wd=0.1` en hidden/expertos, `wd=0.01` en embedding/lm_head, `wd=0.0` en `A_log`, `dt_bias`, `conv1d`, normas y routers), con `peak_lr=3.0e-4`, 2.000 pasos de warmup y cooldown `1 - sqrt(t)` hasta 0,01× sobre el tramo 80–100%, con `beta2=0.98`. Añade Z-loss fusionado de LM-head (`1e-4`) y de router (`1e-4`). El checkpoint corresponde a la actualización 150.000 tras 25.466.359.394 tokens renderizados.

## Capacidades
- Generación de texto autoregresiva: pretraining en 25B+ tokens con pipeline `text-generation`.
- Estructura conversacional: tokens especiales nativos `<|start|>`, `<|end|>`, `<|pad|>`, `<|eot|>`, `<|system|>`, `<|user|>`, `<|assistant|>` y configuración de `eos_token_id=[7, 1]` / `pad_token_id=2`.
- Ventana de contexto de 32.768 tokens con RoPE de `theta=1e7`.
- Capacidades multilingües: no disponibles / no declaradas.
- No se documentan tool calling, agentes, visión, audio ni etiquetas think en la información disponible.
- Tokenizer SW64K con pre-tokenizador de superwords multi-palabra, cuyo producto se puede verificar con `tok.encode(" 2", add_special_tokens=False) == [572]`.

## Casos de uso
- Investigación de arquitecturas híbridas estado-espacio/MoE: el checkpoint permite ablar el efecto de las 12 capas GatedDeltaNet frente a las 3 capas FullAttn en memoria de estado y degradación a contexto largo, cargando los pesos con `trust_remote_code=False`.
- Fine-tuning experimental de bajo coste: al tener solo 616M parámetros activos, sirve para probar recetas de post-entrenamiento (SFT, DPO) sobre el vocabulario SW64K sin necesidad de GPUs de gama alta.
- Evaluación de tokenización: gracias al superword pre-tokenizer y al assert `[572]`, es un caso de prueba útil para validar pipelines que dependen de `transformers 5.x` y de la lista `MODELS_WITH_INCORRECT_HUB_TOKENIZER_CLASS`.
- Estudio de balanceo MoE auxiliary-free: los valores `gamma=1.5e-4` y `decay=1e-3` con annealing a 0 permiten reproducir curvas de carga por experto en ecosistemas de investigación.
- Aplicaciones de texto con contexto medio (hasta 32K) en prototipos internos: generación de documentos completos a partir de prompts estructurados usando los tokens `<|system|>`/`<|user|>`/`<|assistant|>`.
- Evaluación de receptividad del packing por documento: el reinicio de estado en GatedDeltaNet facilita experimentos con secuencias concatenadas de varios documentos, típicos de pipelines de preentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia (estimaciones según arquitectura, no publicadas por el autor): 1.465.487.520 parámetros totales en BF16 ≈ 2,9 GB de pesos; con cuantización de 8 bits ≈ 1,5 GB; en 4 bits ≈ 0,7–0,8 GB, más el overhead de estado recurrente (`cu_seqlens`, `causal_conv1d`) y de caché de contexto. El repo, que incluye datos de entrenamiento, ocupa 87,9 GB.
- GPU recomendadas: una RTX 4090 (24 GB) o incluso GPUs consumer de 8 GB han de ser suficientes en cuantización, no hay datos oficiales al respecto.
- Cabe en GPU consumer: probablemente sí en cuantización 4/8 bits; no hay valores oficiales.
- Despliegue: `transformers` con `PreTrainedTokenizerFast.from_pretrained(...)` o `AutoTokenizer.from_pretrained("alea-institute/alea-sw64k-tokenizer")`; en vLLM, SGLang o lm-eval debe pasarse `--tokenizer alea-institute/alea-sw64k-tokenizer` junto con el repo del modelo y `trust_remote_code=False`. llama.cpp/Ollama no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas en la información disponible. El modelo pertenece a la categoría de MoE compactos con atención híbrida (estado-espacio + atención completa) y 32K de contexto; no se dispone de datos fiables de otros modelos en la información proporcionada.

| Modelo | Params totales | Params activos | Contexto | Licencia |
|---|---|---|---|---|
| ALEA Qwen 3.5 1.5B (`d2048_12L_32E`) Foundations v2 (125B) | 1,47B | 616M | 32.768 | no disponible |
| Modelo alternativo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo experimental de pretraining: no se ha post-entrenado como asistente conversacional por lo que se deduce de la etiqueta `pretraining` y `experimental`; no debe usarse tal cual como chatbot.
- Sesgos y calidad en idiomas no evaluados, al no declararse idiomas soportados.
- Riesgo de alucinación inherente a un modelo de 616M parámetros activos entrenado solo en pretraining; no hay benchmarks para cuantificarlo.
- Licencia no disponible: no se acredita permiso para uso comercial; hay que consultar al autor antes de producción.
- Advertencia crítica de carga en `transformers >= 5.x`: usar `AutoTokenizer.from_pretrained("alea-institute/alea-qwen35-1.5b-foundations-v2-125b")` directamente reemplaza el pre-tokenizador SW64K por un regex de una sola palabra y degrada perplejidad y resultados de QA. Usar `PreTrainedTokenizerFast` o el repo `alea-sw64k-tokenizer`.
- Repo de 87,9 GB (incluye otros artefactos aparte de los pesos): verificar espacio antes de descargar.
- Sin datos de cuantización ni de rendimiento en vLLM/SGLang; la compatibilidad con ecosistemas llama.cpp/Ollama no está confirmada.
- Seed y hashes fijados en la receta de entrenamiento para reproducibilidad, pero los benchmarks y la evaluación final no se publican.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-1.5b-foundations-v2-125b
- Dataset de entrenamiento: https://huggingface.co/datasets/alea-institute/alea-foundations/tree/747b78e711e6dab6367ef55469c99da25ed3c1dd
- Tokenizer independiente: https://huggingface.co/alea-institute/alea-sw64k-tokenizer (referenciado en la model card)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a empresas y juegos con el nombre "Alea" (aleaoffice.com, mathalea.fr, aleaonline.com) y no guardan relación con este modelo.
