# BellXP/HadaSmooth

## Resumen

HadaSmooth es un conjunto de tres checkpoints emparejados de un modelo Mixture-of-Experts de 9B (8,02B de parametros totales, 1,24B activos) desarrollado por Peng Xu y Jiacheng Sun (repositorio BellXP). Su proposito no es tanto ser un modelo de produccion como servir de experimento controlado y reproducible sobre un problema concreto: las "activaciones masivas" en el flujo residual de los transformers entrenados con optimizadores ortogonalizados (Muon). El modelo demuestra que insertar una rotacion Hadamard fija antes de la LM head y congelar la ganancia de la LayerNorm final elimina los picos de canal unico en la capa 24 sin degradar la perdida de validacion.

Los tres brazos parten de la misma inicializacion (`seed = 1234`), el mismo flujo de datos y el mismo calendario de learning rate durante 16.000 pasos (aproximadamente 134,2B tokens) sobre un corpus derivado de Dolma3 y OLMo. Cada subcarpeta aislа una intervencion causal distinta: baseline estandar, HadaSmooth con rotacion Hadamard y HadaSmooth con ganancia congelada. El modelo usa una arquitectura transformer de 24 capas con atencion Multi-Latent (MLA), 4 flujos residuales mediante Manifold-Constrained Hyper-Connections (mHC) y MoE de grano fino con 128 expertos enrutados y top-8.

Su relevancia actual es metodologica: el repositorio publica pesos, configuracion, codigo de plegado offline de la rotacion y metricas de cuantizacion post-entrenamiento (PTQ) para que otros equipos puedan reproducir el diagnostico de activaciones masivas y aplicar la misma correccion en sus propios entrenamientos con Muon. La licencia MIT y el formato safetensors facilitan la inspeccion y la reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas con sandwich-norm, RMSNorm (eps 1e-6), atencion Multi-Latent (MLA), 4 flujos residuales mHC y MoE de grano fino |
| Parametros totales | 8.022.518.373 (8,02B) de inferencia; 7,69B sin embeddings |
| Parametros activos | 1.239.542.373 (1,24B) con embeddings y LM head; 908.585.573 (0,91B) sin embeddings; 452,2M activos en los expertos top-8/128 |
| Longitud de contexto | 4.096 tokens (`max_position_embeddings = 4,096`) |
| Tipos de cuantizacion | PTQ (cuantizacion post-entrenamiento); el repositorio publica metricas de despliegue PTQ y latencia INT8 con kernels CUTLASS L20X; no se detallan esquemas adicionales |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (603 tensores por brazo en 4 shards de hasta 4,5 GB: 580 en bfloat16 y 23 en float32) |

## Arquitectura y entrenamiento

El backbone es un transformer de 24 capas con normalizacion sandwich (RMSNorm pre y post subcapa, `eps = 1e-6`) y `hidden_size = 1.280`. La topologia residual emplea Manifold-Constrained Hyper-Connections con 4 flujos e identidad H_res, con matematicas de enrutamiento en fp32 y un `mhc_collapse` final a un solo flujo. La atencion es Multi-Latent (MLA) con 32 cabezas, `q_lora_rank = 384`, `kv_lora_rank = 512`, `qk_nope = 128`, `qk_rope = 64`, `v = 128`, QK-RMSNorm, RoPE con base 10.000 no intercalado y `softmax_scale = 192^-0.5`. La capa 0 es un bloque denso SwiGLU (`ffn_hidden_size = 6.400`); las capas 1 a 23 son MoE de grano fino con 128 expertos enrutados (`moe_ffn_hidden_size = 640`), enrutamiento sigmoide sin sesgo top-8 con `expert_bias` aux-loss-free en fp32 y `scaling_factor = 2.5`, mas expertos compartidos sin compuerta (`intermediate_size = 1.280`). El tokenizador es el de DeepSeek-V3 con `vocab_size = 129.280` y embeddings de entrada y salida sin atar (165,5M de parametros cada uno).

El entrenamiento cubre 16.000 pasos con `global_batch_size = 2.048` y `seq_length = 4.096`, lo que suma unos 134,2B tokens sobre `Datasets_remix_olmo3_books_1T` (entrenamiento) y `Dolma3-mix-6T` (validacion). El calendario es WSD: 2.000 pasos de calentamiento lineal (0 a 5,9e-4), 8.000 pasos de meseta constante y 6.000 pasos de decaimiento coseno hasta 7,0e-6. El tronco se optimiza con Muon (momento 0,95, Nesterov, 5 pasos de Newton-Schulz quintico, `scale_mode = spectral`, RMS de AdamW equivalente a 0,2), mientras que la LM head, los embeddings, las normas, los routers y los parametros mHC usan AdamW (beta1 0,9, beta2 0,95, weight decay 0,1). Se usa precision mixta bfloat16 con reduccion de gradiente de la LM head en float32 y recorte de norma de gradiente a 1,0. La innovacion tecnica central es la rotacion Hadamard fija Paley-I x Sylvester H_1280 = H_20 x H_64 insertada antes de la LM head, que reduce el pico residual de la capa 24 en un factor de 54; la variante con ganancia congelada anade `final_layernorm.weight ≡ 1` y disuelve la concentracion en la base rotada de la cabeza en un factor de 34 (de 31,4% a 0,9%). La rotacion se puede plegar offline con `model.fold_hadamard()`, eliminando cualquier coste de latencia en inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 4.096 tokens.
- Razonamiento y modelado de lenguaje de proposito general, orientado a investigacion mas que a tareas especificas.
- Capacidad de inspeccion y diagnostico de activaciones internas: los tres brazos exponen el flujo residual (`l24_residual`, `final_ln_in`) y la base rotada de entrada a la cabeza (`head_in`).
- Soporte de plegado offline de la rotacion Hadamard mediante `model.fold_hadamard()` o `fold_hadamard=True` en `from_pretrained()`, con cero operaciones Hadamard en tiempo de ejecucion.
- Compatibilidad con cuantizacion post-entrenamiento (PTQ) y despliegue con kernels INT8 CUTLASS L20X, segun las metricas publicadas.
- No se documenta soporte de tool calling, function calling, modo pensamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Investigacion sobre activaciones masivas en transformers: el repositorio permite reproducir el diagnostico del pico de canal unico en la capa 24 y verificar el efecto de la rotacion Hadamard sobre el flujo residual, gracias a los tres brazos emparejados con la misma semilla y el mismo flujo de datos.
- Estudio de optimizadores ortogonalizados: sirve para analizar el comportamiento de Muon en el tronco frente a AdamW en cabeza, embeddings, normas y routers, con un protocolo de entrenamiento documentado paso a paso.
- Desarrollo de tecnicas de cuantizacion: las metricas PTQ y la latencia INT8 con kernels CUTLASS L20X lo convierten en una referencia para evaluar esquemas de cuantizacion post-entrenamiento sobre modelos MoE.
- Validacion de tecnicas de plegado de rotaciones: el plegado offline W_deploy = W H permite medir el impacto de eliminar operaciones en tiempo de ejecucion sobre la latencia y la precision en bfloat16.
- Experimentos de arquitectura MoE: con 128 expertos enrutados top-8 y expertos compartidos, es util para estudiar enrutamiento sigmoide sin sesgo y el efecto de `expert_bias` aux-loss-free.
- Base para fine-tuning academico en ingles: al ser un checkpoint de preentrenamiento de 8,02B con licencia MIT y contexto de 4.096 tokens, puede adaptarse a tareas de generacion de texto en entornos de investigacion con recursos moderados.
- Analisis de estabilidad numerica: la combinacion de precision mixta bfloat16, reduccion de gradiente en fp32 y recorte de norma a 1,0 ofrece un caso de estudio para entrenamientos estables a escala de 134B tokens.

## Benchmarks y rendimiento

Los datos publicados en la informacion disponible se limitan a la perdida de validacion final y a metricas de plegado y cuantizacion; no hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | 9B-baseline | 9B-hadasmooth (plegado) | 9B-hadasmooth-frozen-gamma (plegado) |
|---|---:|---:|---:|
| Perdida de validacion final (nat) | 2,0682 | 2,0700 (IC incluye 0) | 2,0703 (IC incluye 0) |
| Pico residual en capa 24 | Canal 903 | Reduccion de 54x | Reduccion de 54x |
| Concentracion en base rotada de cabeza | No aplica | No disponible | Reduccion de 34x (31,4% a 0,9%) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 48,1 GB en safetensors (603 tensores por brazo, 4 shards de hasta 4,5 GB). En bfloat16, los 8,02B de parametros requieren aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion INT8 se reduce a unos 8 GB de pesos.
- GPU recomendadas: para bfloat16 completo, A100 40GB, H100 80GB o L40S 48GB; para INT8 con kernels CUTLASS L20X, GPUs con soporte de tensor cores INT8 de clase Ada o Hopper.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (INT8 o inferiores) cabe en RTX 4090 de 24 GB; en bfloat16 completo es ajustado en 24 GB y no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors con carga `strict=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El plegado offline `model.fold_hadamard()` elimina las operaciones Hadamard en tiempo de ejecucion y permite despliegue PTQ con latencia INT8 medida sobre kernels CUTLASS L20X.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, salvo la referencia a metricas de latencia INT8 CUTLASS L20X sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. A continuacion se compara con alternativas de tamano y categoria cercanos usando datos publicos conocidos, marcando como "no disponible" lo que no consta en el material facilitado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HadaSmooth 9B (este modelo) | 8,02B totales / 1,24B activos (MoE) | 4.096 | MIT | Hugging Face, safetensors | Checkpoints de investigacion emparejados; sin benchmarks estandar publicados |
| OLMo 2 7B | 7B denso | 4.096 | Apache 2.0 | Hugging Face | Denso, sin MoE; benchmarks publicados por AI2 |
| Qwen2.5 7B | 7,6B denso | 32.768 | Apache 2.0 | Hugging Face | Contexto mucho mayor; benchmarks publicados |
| DeepSeek-V3 (tokenizador compartido) | 671B totales / 37B activos (MoE) | 128.000 | MIT | Hugging Face | Escala muy superior; no comparable en recursos |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- El contexto maximo es de 4.096 tokens, insuficiente para tareas que requieran ventanas largas.
- Es un checkpoint de preentrenamiento sin ajuste por instrucciones ni RLHF/DPO documentado; no debe usarse directamente como asistente conversacional.
- No se han publicado resultados de benchmarks estandar, por lo que su rendimiento en tareas concretas es desconocido.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de seguridad, sesgo o toxicidad en la informacion disponible.
- El brazo HadaSmooth exporta la matriz `W` sin plegar; si no se llama a `fold_hadamard()` o se pasa `fold_hadamard=True`, la inferencia aplica la rotacion en tiempo de ejecucion y el rendimiento puede diferir del esperado.
- La rotacion H_20 de Paley-I (q = 19) es antisimetrica (H != H^T, H H^T = I), por lo que el plegado debe hacerse por la derecha (W H) y la inferencia calcula h H^T; un plegado incorrecto invalida los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de seguridad y de benchmarks hace recomendable validar el modelo en el dominio concreto antes de desplegarlo.
- El tamano del repo (48,1 GB) y los tres brazos incluidos pueden complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/HadaSmooth
- Paper: https://arxiv.org/abs/2612.31016
- Codigo: https://github.com/BellXP/HadaSmooth
- Tokenizador: https://huggingface.co/deepseek-ai/DeepSeek-V3
- Dataset de entrenamiento: allenai/dolma3_mix-6T y allenai/olmo-mix (referenciados en la model card)
