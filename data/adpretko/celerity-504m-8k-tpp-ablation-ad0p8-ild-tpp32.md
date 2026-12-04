# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp32

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity entrenado en hardware Cerebras (sistemas CSX) y convertido posteriormente al formato de Hugging Face. Se trata de un experimento de ablación etiquetado como `ad0.8_ild_tpp32`, cuyo objetivo aparente es estudiar el efecto de un schedule de attention dropout dependiente de la capa sobre el entrenamiento de un modelo de aproximadamente 504 millones de parametros con contexto de 8192 tokens.

El modelo fue entrenado durante 24 563 pasos sobre un total de 16 097 607 680 tokens, lo que corresponde a 32 tokens por parametro nominales. El dataset utilizado es CommonPile, aumentado con un pool TPP de 103B tokens con shuffle global. Emplea embeddings posicionales de tipo ALiBi y una longitud maxima de secuencia de 8192 tokens.

Su relevancia es fundamentalmente de investigacion: al ser un checkpoint de ablacion con 0 descargas y 0 likes, no esta pensado como modelo de produccion sino como material reproducible para estudiar tecnicas de regularizacion (attention dropout con escalado lineal por capa) en regimenes de entrenamiento de muchos tokens por parametro. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Celerity), posiciones ALiBi, `custom_code` |
| Parametros totales | 504M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que permite una longitud de contexto de 8192 tokens. El checkpoint incluye codigo personalizado (`custom_code`) necesario para la carga, lo que implica que la definicion exacta de capas, dimensiones ocultas y cabezas de atencion vive en el repositorio y no en la model card.

El entrenamiento se realizo en 2 sistemas Cerebras CSX con un batch global de 80, learning rate pico de 0.15, weight decay de aproximadamente 0.001967 y tau_ema de 0.1379. La innovacion tecnica destacable es el schedule de attention dropout: la tasa 0.8 es el extremo final de un schedule lineal dependiente de la capa (`ad0.8_ild_tpp32`), no una probabilidad uniforme. El dropout se desactiva con `model.eval()`. No se aplicaron residual dropout, stochastic depth ni LayerDrop. El dataset es CommonPile aumentado con un pool TPP de 103B tokens globalmente barajado, con posible repeticion limitada en Pressbooks. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no instruido, sin fine-tuning de alineamiento documentado).
- Modelado de lenguaje con contexto largo de hasta 8192 tokens gracias a ALiBi.
- Razonamiento y codigo: no disponible (no se han publicado evaluaciones).
- Tool calling / function calling: no disponible; al ser un modelo base no se espera soporte nativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dataset CommonPile esta mayoritariamente en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre regularizacion: reproducir el experimento de attention dropout con escalado lineal por capa comparando contra checkpoints sin dropout, usando `model.eval()` para desactivar el dropout en evaluacion.
- Estudio de leyes de escalado en tokens por parametro: el checkpoint a 32 TPP nominales sirve como punto de referencia en curvas que relacionan tokens vistos y calidad del modelo.
- Fine-tuning ligero para tareas de dominio: al ser un modelo base de 504M con contexto de 8K, se puede adaptar con LoRA a clasificacion o generacion de dominio sobre GPU de consumo.
- Evaluacion de ALiBi en contextos largos: permite medir degradacion de perplejidad a 2K, 4K y 8K tokens en tareas de modelado de lenguaje.
- Reproducibilidad de entrenamiento en Cerebras: el checkpoint documenta hiperparametros completos (batch, lr, weight decay, tau_ema) utiles para replicar el pipeline en CSX.
- Baseline en pipelines de investigacion comparativa: sirve como referencia de 504M para contrastar tecnicas de entrenamiento alternativas en el mismo dataset (CommonPile + TPP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB para los pesos (504M x 4 bytes), mas overhead de activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos; el repositorio ocupa 1.0 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para inferencia en precision reducida; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True`; la conversion a GGUF/llama.cpp u Ollama no esta documentada y requeriria trabajo adicional por el codigo personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| GPT-2 medium | 355M | 1024 | MIT | Ampliamente disponible |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Ampliamente disponible |
| OPT-350M | 350M | 2048 | OPT license | Ampliamente disponible |

La comparativa se limita a tamano y contexto, ya que no hay benchmarks publicados para este checkpoint. Frente a alternativas como Pythia o GPT-2, la ventaja es el contexto de 8192 tokens con ALiBi; la desventaja es la ausencia de licencia declarada y la dependencia de codigo personalizado.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no esta instruido ni ajustado con RLHF/DPO, por lo que puede generar contenido sesgado, toxico o factualmente incorrecto.
- Riesgo de alucinacion alto en tareas de conocimiento factual, especialmente sin fine-tuning posterior.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Idiomas no declarados: el dataset CommonPile es predominantemente ingles; el rendimiento en castellano no esta verificado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; revisar el codigo antes de cargar en produccion.
- Checkpoint de ablacion con 0 descargas y 0 likes: sin validacion externa de calidad.
- Posible repeticion de datos en Pressbooks dentro del pool TPP, lo que puede afectar a la generalizacion.
- No hay informacion sobre cuantizaciones disponibles; el despliegue en llama.cpp/Ollama requeriria conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp32
