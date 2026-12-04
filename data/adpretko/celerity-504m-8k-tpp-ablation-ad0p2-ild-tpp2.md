# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp2

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado en hardware Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de tipo transformer de 504 millones de parametros con una longitud maxima de secuencia de 8192 tokens y embeddings posicionales de tipo ALiBi. El modelo forma parte de un experimento de ablacion centrado en el programado de dropout de atencion (identificado como `ad0.2_ild_tpp2`) dentro de un estudio mas amplio sobre tokens por parametro (TPP).

El checkpoint corresponde a una ejecucion concreta de 4386 pasos de entrenamiento sobre aproximadamente 1006 millones de tokens, con un ratio nominal de 2 tokens por parametro. El dataset empleado es CommonPile, aumentado con un pool TPP de 103 mil millones de tokens con mezcla global. Es relevante para investigadores que estudian el efecto del dropout de atencion dependiente de capa y la relacion entre tokens vistos y tamano del modelo, mas que como modelo de produccion.

El modelo se distribuye con codigo personalizado (`trust_remote_code=True`), no declara licencia ni idiomas soportados, y no cuenta con descargas ni likes en el momento de la consulta. Su tamano de repositorio es de aproximadamente 1.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi |
| Parametros totales | 504 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 504 millones de parametros que utiliza ALiBi como mecanismo de codificacion posicional, lo que permite extender la ventana de contexto hasta 8192 tokens sin embeddings posicionales aprendidos. El entrenamiento se realizo en hardware Cerebras (2 sistemas CSX) con el runtime cbcore 2.6.0. Los hiperparametros documentados incluyen una tasa de aprendizaje pico de 0.15, un tamano de batch global de 28, weight decay de 0.00275, tau_ema de 0.5518 y 4386 pasos de entrenamiento, lo que suma 1 006 043 136 tokens vistos.

La innovacion tecnica del experimento radica en el programado de dropout de atencion: el valor 0.2 es el extremo final de un programado de dropout dependiente de la capa con escalado lineal, no una probabilidad uniforme. El dropout se desactiva en evaluacion con `model.eval()`. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el dataset es CommonPile aumentado con un pool TPP de 103B tokens con mezcla global, con posible repeticion limitada en Pressbooks. El checkpoint se convirtio desde `checkpoint_4386.mdl` con el commit de convertidor `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del entrenamiento sobre CommonPile.
- Modelado de lenguaje con contexto de hasta 8192 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Al ser un checkpoint de ablacion, no se ha sometido a ajuste por instrucciones ni a evaluacion de capacidades publicada.

## Casos de uso

- Investigacion sobre programados de dropout de atencion: el modelo sirve como punto de comparacion en estudios que analizan el efecto del dropout dependiente de capa sobre la calidad del modelado de lenguaje, ya que documenta el extremo del programado (0.2) y su escalado lineal.
- Estudios de escalado tokens-por-parametro: con 2 TPP nominales y 1006M tokens vistos, es util para analizar la curva de rendimiento en regimenes de pocos tokens por parametro frente a checkpoints con mas repeticion de datos.
- Experimentos de contexto largo con ALiBi: permite evaluar el comportamiento de ALiBi en ventanas de 8192 tokens en un modelo de 504M, como base para comparar con variantes de RoPE o embeddings aprendidos.
- Reproduccion de entrenamiento en Cerebras: los hiperparametros completos (LR, batch, weight decay, tau_ema, pasos) permiten replicar la ejecucion en hardware CSX o simularla en otras plataformas.
- Fine-tuning controlado en dominios especificos: al ser un checkpoint base pequeno (504M) y con contexto de 8K, puede ajustarse para tareas de clasificacion o generacion en nichos donde se quiera aislar el efecto del preentrenamiento de ablacion.
- Benchmarking de infraestructura de inferencia: su tamano (1.0 GB de repo) y contexto de 8K lo hacen adecuado para pruebas de latencia y throughput en pipelines de evaluacion con `trust_remote_code=True`.
- Analisis de sesgos y contaminacion de CommonPile: al entrenarse sobre este corpus aumentado, sirve para estudiar sesgos y cobertura linguistica del dataset en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2 GB solo para pesos, mas activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos, con overhead adicional por cache KV y activaciones.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090 son suficientes. Para contexto completo de 8192 tokens se recomienda 8 GB o mas.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch con codigo personalizado, la integracion con vLLM, llama.cpp u Ollama no esta garantizada; se recomienda transformers con `trust_remote_code=True`. No se documentan conversiones a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| GPT-2 medium | 355M | 1024 | MIT | Amplia, multiples formatos |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Amplia, con checkpoints intermedios |
| OPT-350M | 350M | 2048 | OPT-175B license | Amplia |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para este checkpoint. Frente a GPT-2 medium, Pythia 410M y OPT-350M, destaca por su contexto de 8192 tokens y ALiBi, pero carece de licencia declarada y de formatos de cuantizacion estandar, lo que limita su uso en produccion frente a las alternativas.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin marco legal claro; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Es un checkpoint de ablacion con solo 2 TPP nominales y 1006M tokens vistos; su calidad de generacion sera inferior a la de modelos entrenados con muchos mas tokens.
- No ha pasado por RLHF, DPO ni ajuste por instrucciones, por lo que no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, dado el limitado volumen de entrenamiento.
- Sesgos desconocidos: no se documenta analisis de sesgos sobre CommonPile ni sobre el pool TPP aumentado.
- Idiomas no declarados; la cobertura linguistica es incierta y probablemente centrada en ingles por la composicion de CommonPile.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar el codigo antes de cargarlo.
- No se ofrecen conversiones a GGUF ni integracion con runtimes de inferencia estandar, lo que complica el despliegue eficiente.
- El dropout de atencion debe desactivarse con `model.eval()`; usarlo en modo entrenamiento por error alteraria las salidas.
- Sin descargas ni likes ni pipeline declarado: no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
