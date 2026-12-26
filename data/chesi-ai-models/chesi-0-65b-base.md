# Chesi-AI-Models/Chesi-0.65B-Base

## Resumen
Chesi-0.65B-Base es un modelo de lenguaje de tipo decoder-only Transformer preentrenado desde cero por Chesi AI-Models, orientado exclusivamente al idioma chino. Cuenta con 678.218.752 parametros unicos (la denominacion "0.65B" es un nombre en clave, no una cifra exacta), 32 capas, dimension oculta de 1536, atencion con GQA-4 y una ventana de contexto de 4096 tokens. Se entreno durante 190.833 pasos (unas 200 horas) sobre una unica NPU Ascend 910B de 64 GB en las plataformas OpenI y SCNet, usando un subconjunto chino de SkyPile-150B.

Es un modelo puramente base (pretrained): no ha recibido SFT, RLHF, DPO ni ninguna forma de alineacion, por lo que no sigue instrucciones ni mantiene conversaciones. Su relevancia actual es acotada y de caracter experimental: documenta un entrenamiento completo desde cero con recursos modestos (una sola NPU), publica el codigo de arquitectura en un unico archivo (`chesi065b.py`) y distribuye los pesos en bf16 y fp32 bajo licencia Apache-2.0.

El autor advierte explicitamente de que no existe ningun conjunto de evaluacion reservado ni puntuaciones de benchmark, que la publicacion no incluye tokenizer y que las unicas metricas disponibles son valores de perdida registrados durante el entrenamiento sobre un corpus muestreado con reemplazo. Todo ello lo convierte en una pieza de investigacion y aprendizaje, no en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Chesi065B`), pre-LN con LayerNorm, RoPE, FFN GELU |
| Parametros totales | 678.218.752 (tied embedding desduplicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (limite duro, sin RoPE scaling ni extrapolacion) |
| Tipos de cuantizacion | no disponible (solo pesos bf16 y fp32; no se ha publicado ninguna cuantizacion) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 y fp32) |

Detalles adicionales de arquitectura: 12 cabezas de atencion y 4 cabezas KV (GQA-4, `d_head` = 128), FFN de 1536 → 4096 → 1536 con dos matrices y activacion GELU, vocabulario de 48.000 tokens, cabezas de salida atadas (tied) a las embeddings de entrada, `rotary_dim` = 128 con theta = 10000 y rotacion `half_split`, dropout = 0.

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only clasico con normalizacion pre-LN (LayerNorm con bias), atencion por producto escalar escalado causal implementada con `F.scaled_dot_product_attention(is_causal=True)` y cabezas KV expandidas por `repeat_interleave`, y RoPE completo de 128 dimensiones con tablas de fase en fp32. Las capas lineales (`wq`, `wk`, `wv`, `wo`, `fc1`, `fc2`) llevan bias. La cabeza de salida comparte peso con las embeddings de entrada, por lo que el archivo de pesos solo almacena una copia de esa matriz.

El entrenamiento partio de inicializacion aleatoria (from-scratch) sobre un subconjunto chino de SkyPile-150B empaquetado en uint16, con 24 fragmentos y 12.506.448.632 tokens disponibles. Se ejecutaron 190.833 pasos de 16 secuencias × 4096 tokens (65.536 tokens por paso, unos 12,5 mil millones de tokens procesados) con AdamW en fp32, learning rate 6e-4 con warmup de 200 pasos y decaimiento coseno, autocast en bf16, checkpointing de gradientes y entropia cruzada por bloques de 1024. La parada se debio al limite de pasos configurado. El muestreo del corpus fue con reemplazo: los 190.833 pasos cubrieron solo el 63,2 % de las ventanas unicas. El pico de memoria fue de 37,94 GiB en una Ascend 910B de 64 GB.

Valores de perdida registrados durante el entrenamiento: 2,8883 en el ultimo punto (paso 190.830, media de 10 pasos), 2,9185 de media en los 83 puntos con paso > 190.000 (perplejidad aproximada de 18,5) y 2,907 de media en los ultimos 20 registros de `losses_tail`. Se trata, segun el autor, de metricas sobre el corpus de entrenamiento (muestreado con reemplazo), no de evaluacion reservada. Como comprobacion de carga, una pasada fp32 sobre 8 ventanas reales de 4096 tokens dio una perdida media de 3,0687 con desviacion tipica de 0,27.

## Capacidades
- Generacion de texto en chino: continuacion de secuencias a partir de token ids en el rango [0, 48000).
- Calculo de perdida enmascarada sobre secuencias de hasta 4096 tokens (`targets=` en el forward).
- Extraccion de logits por token (`return_logits=True`), util para tareas de puntuacion o clasificacion sobre vocabulario.
- Punto de partida para ajuste fino posterior: al ser un modelo base sin alinear, sirve como inicializacion para SFT, RLHF o DPO.
- Capacidad de adaptacion a otros idiomas: no documentada; el modelo solo se entreno en chino.
- No soporta tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No sigue instrucciones, no mantiene conversaciones y no aplica rechazo de contenido.

## Casos de uso
- Investigacion sobre entrenamiento from-scratch: reproducir o analizar la dinamica de un preentrenamiento completo en una unica NPU Ascend 910B con trazas de perdida disponibles (190.833 pasos, `train_result.json`).
- Base para ajuste fino supervisado: inicializar un modelo de 0,65B y aplicar SFT sobre un corpus chino propio, aprovechando el checkpoint base antes de cualquier alineacion.
- Experimentos de combinacion de pesos (merging) o destilacion: un modelo de 678 millones de parametros en bf16 (1,26 GiB) es manejable para estudiar tecnicas de fusion o distillation sobre modelos pequenos.
- Evaluacion academica de modelos base en chino: usar el modelo como referencia de un entrenamiento minimalista y comparar su perdida con otros modelos del mismo rango de parametros.
- Investigacion de seguridad y sesgos: analizar las salidas de un modelo sin alinear para estudiar sesgos y contenido no filtrado en corpus chinos.
- Ensenanza de arquitecturas Transformer: el codigo `chesi065b.py` es un archivo unico con dependencias minimas (PyTorch y safetensors) que sirve como ejemplo didactico de implementacion de GQA-4, RoPE y embeddings atadas.
- Analisis de logits y perplejidad sobre corpus chinos: usar el forward con `targets` para calcular puntuaciones de perdida por token, adecuado para estudiar distribuciones de tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existen conjuntos de evaluacion reservados ni puntuaciones de MMLU, C-Eval, CMMLU o perplejidad sobre datos fuera de entrenamiento. Las unicas cifras publicadas son la perdida de entrenamiento (2,8883 en el ultimo punto, 2,9185 de media en los ultimos 83 registros, aproximadamente perplejidad 18,5) y la perdida de una comprobacion de carga en CPU (3,0687 ± 0,27 sobre 8 ventanas de 4096 tokens), ninguna de las cuales constituye una medida de generalizacion.

## Requisitos de hardware
- VRAM estimada en inferencia: aproximadamente 1,3 GiB en bf16 para pesos (1.356.484.984 bytes) y aproximadamente 2,5 GiB en fp32 (2.712.922.432 bytes), segun los tamanos oficiales de los archivos; hay que sumar la memoria de activaciones y de la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no hay requisitos publicados. Dado el tamano del modelo cabe en cualquier GPU de consumo con 4 GB o mas, por ejemplo RTX 3060, RTX 4060, RTX 4090, siempre que se use bf16. El entrenamiento se realizo en una unica Ascend 910B de 64 GB, con 37,94 GiB de memoria pico incluyendo estados del optimizador.
- Opciones de despliegue: no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es cargar los pesos safetensors en PyTorch con `chesi065b.py` (dependencias `torch` y `safetensors`).
- Latencia y throughput: no disponibles.
- Nota de ejecucion: la atencion usa SDPA; en CPU y Ascend el kernel especifico puede no estar disponible y el codigo hace un fallback automatico. Se puede desactivar ese enrutado con la variable de entorno `CHESI_ATTN_BACKEND=plain`.
- Nota importante: el commit no incluye tokenizer ni archivo de vocabulario, de modo que para texto real hay que conectar un tokenizador compatible con el empaquetado del corpus de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Benchmark | Licencia | Comentario |
|---|---|---|---|---|---|---|
| Chesi-0.65B-Base | 678,2 M | 4096 | chino | no disponible | Apache-2.0 | Entrenado desde cero en una Ascend 910B, sin tokenizer publicado |
| Qwen2.5-0.5B | 494,0 M | hasta 32.768 (Qwen2.5) | multilingue | publicados | Apache-2.0 | Modelo alineado y con tokenizer, ampliamente evaluado |
| SmolLM2-360M | 362,0 M | hasta 8192 | ingles principalmente | publicados | Apache-2.0 | Modelo pequeno alineado, con benchmarks publicados |
| TinyLlama-1.1B | 1,1 B | 2048 | ingles y chino | publicados | Apache-2.0 | Base y chat, con evaluacion publicada |

La comparativa se ofrece como contexto de categoria; el autor de Chesi-0.65B-Base no ha publicado ninguna comparacion formal con estos modelos, y las cifras de contexto y de benchmarks de los modelos alternativos provienen de sus respectivas documentaciones publicas.

## Limitaciones y advertencias
- Ausencia total de evaluacion: no existe conjunto reservado ni puntuaciones de benchmark, por lo que no se puede atribuir al modelo ninguna capacidad concreta.
- Es un modelo base sin alinear: no sigue instrucciones, no conversa, no rechaza peticiones y puede generar contenido inseguro, ofensivo o con sesgos.
- Contexto rigido: limite duro de 4096 tokens sin RoPE scaling; cualquier secuencia mayor lanza una excepcion en el codigo (no hay truncado silencioso).
- Muestreo con reemplazo: solo el 63,2 % de las ventanas unicas se vieron durante el entrenamiento, lo que reduce la exposicion efectiva al corpus.
- Riesgo de alucinacion: con 0,65B parametros y sin alineacion, es esperable que produzca repeticiones, digresiones y afirmaciones factualmente incorrectas.
- Idioma: solo se entreno en chino; otros idiomas aparecen de forma accidental por la distribucion de tokens.
- Dependencia no resuelta del tokenizer: no se publican ni el tokenizador, ni el vocabulario, ni el codigo de empaquetado, de modo que la reconstruccion del texto generado es incompleta.
- Aspectos operativos no cubiertos: no se han publicado cuantizaciones, adaptadores para inferencia acelerada, tecnicas de contexto largo ni evaluaciones de seguridad.
- Licencia: Apache-2.0 permite uso comercial y modificaciones, pero no exime del riesgo de contenido generado ni de la falta de garantias del autor.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/Chesi-AI-Models/Chesi-0.65B-Base
- Repositorio citado en la model card para la descarga de pesos (adelante): https://huggingface.co/GanLin-AI-Models/Chesi-0.65B-Base
- Perfil de GitHub del autor: https://github.com/Chesi-AI-Models
- Release de GitHub con los pesos bf16: https://github.com/Chesi-AI-Models/Chesi-AI/releases/tag/chesi-0.65b-base-20261225
- Archivos del repositorio mencionados en la model card: `chesi065b.py`, `load_example.py`, `config.json`, `train_result.json`, `SHA256SUMS.txt` (ubicados dentro del propio repositorio de Hugging Face)
- Checksums publicados: `chesi-0.65b-base-bf16.safetensors` (1.356.484.984 bytes, SHA-256 `18d0ab92f5377eca8b357c2cc22711113a72346c3ed04d8901f730ce8eb48786`); `chesi-0.65b-base-fp32.safetensors` (2.712.922.432 bytes, SHA-256 `40f8ff80e875029b8c3df47ed0b4ef99ee9d8bf802777cf7ea3b154ac3ccdb5d`)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
