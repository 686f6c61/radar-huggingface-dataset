# hermitdave/Qwen4-35B-A3B-RCO-6.5bpw

## Resumen

Qwen4-35B-A3B-RCO-6.5bpw es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. No es un modelo entrenado desde cero, sino una compresion con perdida (lossy) del checkpoint original de Alibaba, empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token (256 expertos enrutados con top-8), 40 capas mas una capa MTP (multi-token prediction), hidden size 2048, y capacidades de vision-lenguaje (pipeline image-text-to-text).

La relevancia de esta ficha es doble. Por un lado, documenta el estado del arte en cuantizacion para el runtime MLX: el autor aplica una pipeline RCO (mixed-precision affine, group_size 64, con refit LSQ ponderado por imatrix) que mantiene un minimo de 6 bits en todas las asignaciones cuantizadas, con lm_head y atencion a 8 bits y normas en BF16. Por otro, sirve como referencia practica de fidelidad: el autor publica PPL, KL contra el profesor BF16, top-1 agreement y evaluaciones zero-shot, ademas de throughput medido con y sin MTP.

El resultado es un checkpoint de 48,7 GB en disco con un promedio de 6,5 bits por peso, pensado para cargarse en oMLX 0.8.5+ como VLM (con MTP) o en mlx-lm como modelo de texto. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con VLM (`qwen4_exp`, `Qwen4MoeForConditionalGeneration`), 40 capas + 1 capa MTP |
| Parametros totales | 57.331.821.203 (safetensors); 35B nominales segun model card |
| Parametros activos | ~3B (256 expertos enrutados, top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), minimo 6 bits; lm_head y atencion 8 bits; normas BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine (safetensors), layout runtime oMLX; compatible con mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, hidden size 2048, 256 expertos enrutados y activacion top-8, lo que resulta en aproximadamente 3B parametros activos por token sobre 35B totales. Incorpora una capa adicional de multi-token prediction (MTP) de profundidad fija 1, que el autor mide y expone como opcion de decodificacion. La variante `qwen4_exp` incluye ademas una torre de vision, por lo que el pipeline es image-text-to-text.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card de esta cuantizacion (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si se documenta es el proceso de cuantizacion: pipeline RCO (`rco-mlx`) con calibracion imatrix (dataset `hermitdave/Qwen4-35B-A3B-imatrix`), refit LSQ ponderado, atencion recuantizada a 8 bits/g64 sobre 205 tensores, escalas y sesgos en BF16 nativo, y conversion de layout desde mlx-lm texto a runtime oMLX (renombrado de `model.layers.*` a `language_model.model.layers.*`, `lm_head.*` a `language_model.lm_head.*`, `model.visual.*` a `vision_tower.*`, y reorganizacion de los shards PLE en 384 tensores). Los pesos no cambian respecto al checkpoint RCO de texto; solo se ajusta el layout y la configuracion.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante `Qwen4VLProcessor` incluido en el repo; el autor valida con sondas de color solido 224x224 respondidas correctamente.
- Decodificacion con MTP (multi-token prediction) de profundidad fija 1, con ganancia medida de throughput.
- Carga como modelo de texto en mlx-lm (build con soporte Qwen4 MoE, linaje PR #2140, con carga de shards por indice).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX y disenado para cargarse en oMLX 0.8.5+ o mlx-lm, lo que permite ejecutar un MoE de 35B en un Mac con memoria unificada suficiente, sin GPU dedicada.
- Prototipado de asistentes multimodales: al cargarse como VLM en oMLX con peticiones `/v1/chat/completions` y partes `image_url` compatibles con OpenAI, sirve para validar flujos de vision-lenguaje en local antes de pasar a produccion.
- Evaluacion de tecnicas de cuantizacion: el repo incluye `validation/` con PPL, KL, top-1 y zero-shot, util para investigadores que comparan pipelines de cuantizacion (RCO frente a oQ4e-mtp) sobre el mismo modelo base.
- Generacion de texto con decodificacion especulativa via MTP: con MTP activado el autor mide 110,2 tok/s medianos frente a 84,2 tok/s sin MTP en una misma configuracion, lo que lo hace adecuado para tareas de generacion larga donde el throughput importa.
- Despliegue de bajo coste en estaciones de trabajo Mac: el repo ocupa 48,7 GB, un tamano manejable en discos de portatiles y estaciones con memoria unificada de 64 GB o superior.
- Base para fine-tuning o destilacion sobre Apple Silicon: al estar en formato MLX y mantener normas en BF16, sirve como punto de partida para experimentos de adaptacion local, siempre asumiendo la perdida de fidelidad de la cuantizacion.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no del modelo base):

| Metrica | Este quant (RCO 6.5bpw) | oQ4e-mtp |
|---|---|---|
| PPL WikiText-2 (corpus completo) | 7,3416 | 7,3605 |
| KL vs profesor BF16 | 0,0435 | 0,0827 |
| Top-1 agreement | 91,37% | 88,53% |
| ARC-Challenge (zero-shot, limite 400) | 0,5825 | 0,5800 |
| ARC-Easy | 0,8300 | 0,8275 |
| HellaSwag | 0,5200 | 0,5150 |
| WinoGrande | 0,5400 | 0,5625 |
| MMLU | 0,5800 | 0,5825 |

El autor indica que las diferencias zero-shot a n=400 no son significativas (McNemar pareado, alfa Bonferroni 0,01, p minimo 0,272 en WinoGrande), mientras que la ventaja en PPL y KL es sistematica. La PPL del profesor BF16 se reporta como 9,3727 frente a 9,4493 del quant en las filas de validacion KL.

Rendimiento medido en servidor oMLX 0.8.5 (prompt fijo de 213 tokens con prefix caching, greedy, 256 tokens de decodificacion, 3 ejecuciones, motor VLM, MTP profundidad 1):

| MTP | Tok/s medianos | Generacion tok/s (ejecuciones) |
|---|---|---|
| On | 110,154 (posible inflado por copia) | 92,8 / 111,6 / 112,3 |
| Off | 84,246 | 85,1 / 85,1 / 85,2 |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 48,7 GB en disco; se necesita memoria unificada suficiente para cargar pesos mas cache KV y overhead del runtime (orientativamente 64 GB o mas en Apple Silicon).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M-series). Para GPU NVIDIA no es el formato nativo; habria que reconvertir a GGUF u otro formato.
- Cabe en consumer GPU: si, en Macs con memoria unificada de 64 GB o superior. En GPUs consumer NVIDIA no se puede cargar directamente este formato.
- Opciones de despliegue: oMLX 0.8.5+ (con `model_type_override: vlm`, `trust_remote_code: true`, `mtp_enabled: true`), mlx-lm (build con soporte Qwen4 MoE, linaje PR #2140), mlx-vlm para validacion in-process. vLLM, llama.cpp, Ollama y TGI no soportan este formato directamente.
- Latencia y throughput: 84,2 tok/s medianos sin MTP y 110,2 tok/s con MTP en la configuracion medida (oMLX 0.8.5, prompt de 213 tokens, 256 tokens de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hermitdave/Qwen4-35B-A3B-RCO-6.5bpw | 35B totales / ~3B activos | no disponible | MLX (safetensors) | apache-2.0 | Cuantizacion RCO 6,5 bpw; PPL 7,3416; KL 0,0435 |
| mlx-community oQ4e-mtp (Qwen4-35B-A3B) | 35B totales / ~3B activos | no disponible | MLX | apache-2.0 | Cuantizacion 4 bits; PPL 7,3605; KL 0,0827; menor fidelidad KL, tamano probablemente menor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors BF16 | apache-2.0 | Referencia de fidelidad; requiere mucho mas espacio y memoria |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una compresion con perdida, no un fine-tune: la fidelidad respecto al BF16 es buena pero no perfecta (KL 0,0435, top-1 91,37%).
- Requiere un build de mlx-lm con soporte Qwen4 MoE (linaje PR #2140) y carga de shards por indice para la ruta de texto.
- Requiere `trust_remote_code=True` para modelo y tokenizer porque el repo incluye codigo personalizado (`encoding_qwen4.py`, `tokenization_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`). Conviene auditar ese codigo antes de usarlo en produccion.
- El formato es MLX/oMLX: no es portable directamente a vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- No se midieron baselines zero-shot en BF16, por lo que no se puede afirmar recuperacion de rendimiento respecto al modelo original.
- El autor advierte que las ejecuciones con MTP activado pueden estar infladas por emisiones de copia en el prompt repetitivo usado; las primeras ejecuciones son las analogas limpias.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.
- Uso comercial permitido por la licencia Apache-2.0, pero sujeto a las condiciones del modelo base y a la ausencia de garantias propias de una cuantizacion de terceros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-6.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion imatrix: https://huggingface.co/datasets/hermitdave/Qwen4-35B-A3B-imatrix
- PR de mlx-lm con soporte Qwen4 MoE (linaje #2140): no disponible como URL directa en la informacion proporcionada
- Pipeline RCO (`rco-mlx`): no disponible como URL directa en la informacion proporcionada
- Repositorio oMLX: no disponible como URL directa en la informacion proporcionada
