# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp32

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje entrenado por Cerebras en sus sistemas CSX y posteriormente convertido al formato de Hugging Face. Esta variante concreta forma parte de un experimento de ablación sobre la tecnica TPP (tokens per parameter), identificado como `ad0.4_ild_tpp32`, que entrena el modelo con un presupuesto nominal de 32 tokens por parametro y una tasa de dropout de atencion de 0,4 como extremo de una programacion lineal por capas. El modelo tiene 504 millones de parametros y una longitud de contexto maxima de 8192 tokens, con embeddings posicionales de tipo ALiBi.

El checkpoint fue entrenado durante 24 563 pasos sobre aproximadamente 16 100 millones de tokens del dataset CommonPile, augmentado con un pool TPP de 103 000 millones de tokens globalmente mezclado. El objetivo del experimento es estudiar el efecto de distintas tasas de dropout de atencion y presupuestos de tokens por parametro en el rendimiento final del modelo, por lo que se trata de una pieza de investigacion mas que de un modelo listo para produccion.

Su relevancia radica en que documenta de forma transparente la procedencia del entrenamiento (runtime cbcore 2.6.0, commit del conversor, hiperparametros completos) y en que permite reproducir y comparar variantes de la ablacion. No obstante, el repositorio no incluye pipeline declarado, licencia, idiomas soportados ni datos de benchmarks, y el modelo requiere cargarse con `trust_remote_code=True` debido a su codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (familia Celerity) |
| Parametros totales | 504 millones (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Celerity de Cerebras, un transformer decoder-only que emplea embeddings posicionales ALiBi en lugar de posiciones absolutas o rotatorias, lo que facilita la extrapolacion a secuencias largas. La variante aqui descrita incorpora una programacion de dropout de atencion dependiente de la capa con escalado lineal, cuyo valor final es 0,4; el autor aclara explicitamente que esta tasa no es una probabilidad uniforme de dropout, sino el extremo de dicha programacion. El dropout residual, el stochastic depth y el LayerDrop estan desactivados (0,0), y el dropout se desactiva en evaluacion ordinaria con `model.eval()`.

El entrenamiento se realizo en 2 sistemas CSX con un batch global de 80, una tasa de aprendizaje maxima de 0,15, weight decay de 0,001967 y tau_ema de 0,137954. Se completaron 24 563 pasos sobre 16 097 607 680 tokens del dataset CommonPile, augmentado con un pool TPP de 103 000 millones de tokens globalmente mezclado; el autor advierte de una posible repeticion limitada para Pressbooks. El checkpoint original (`checkpoint_24563.mdl`) se convirtio al formato de Hugging Face mediante el commit `0e3d5d375695293479df9d2a3717f05f71a345b4` del conversor, sobre el runtime cbcore 2.6.0. No se documenta en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma inferido del dataset CommonPile; no confirmado en la model card).
- Razonamiento y modelado de lenguaje general adquirido en preentrenamiento; no se documentan capacidades especificas de codigo o matematicas.
- Contexto de 8192 tokens, adecuado para documentos de longitud media y conversaciones multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento (CommonPile) esta centrado en ingles.

## Casos de uso

- Investigacion sobre escalado y tokens por parametro: el checkpoint sirve como punto de comparacion dentro de la ablacion TPP, permitiendo medir el efecto de la tasa de dropout de atencion (0,4) frente a otras variantes del mismo experimento.
- Reproduccion de experimentos de Cerebras: al documentarse el runtime (cbcore 2.6.0) y el commit del conversor, el modelo permite validar pipelines de conversion de checkpoints `.mdl` a Hugging Face.
- Prototipado de pipelines de evaluacion: por su tamano (504M) y contexto de 8K, puede ejecutarse en una unica GPU consumer para pruebas de perplexity y evaluaciones de contexto largo con ALiBi.
- Fine-tuning ligero en tareas de dominio: al ser un modelo pequeno, es viable ajustarlo con LoRA sobre corpus especificos de 8K tokens o menos, aunque la falta de licencia debe resolverse antes de un uso comercial.
- Estudio de extrapolacion posicional: ALiBi permite analizar el comportamiento del modelo mas alla de los 8192 tokens de entrenamiento en tareas controladas.
- Docencia y divulgacion: ejemplo reproducible de entrenamiento a gran escala en hardware CSX con hiperparametros y procedencia completamente documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB de pesos (504M parametros), mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB para secuencias de 8K.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos compatibles), la huella puede reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100 y H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer sin problemas.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch con codigo personalizado, el despliegue con vLLM, llama.cpp u Ollama no esta garantizado; la via mas segura es `transformers` con el codigo del autor. TGI requeriria adaptar el codigo personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (esta ficha) | 504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Cerebras Celerity (variantes oficiales) | no disponible | no disponible | no disponible | Hugging Face (familia Cerebras) |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, ampliamente soportado |
| GPT-Neo 125M / 1.3B | 125M / 1.3B | 2048 | MIT | Hugging Face, soporte nativo en transformers |

La comparativa con Pythia y GPT-Neo es orientativa por tamano y categoria (modelos pequenos de investigacion); no se dispone de datos de rendimiento del modelo Celerity para establecer una comparacion cuantitativa. La ventaja principal de esta variante frente a alternativas es su contexto de 8192 tokens con ALiBi y la documentacion exhaustiva de procedencia; su desventaja es la ausencia de licencia declarada y la necesidad de codigo personalizado.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial hasta que el autor la especifique.
- Modelo de investigacion: es un checkpoint de ablacion, no un modelo afinado para instrucciones ni para produccion.
- Riesgo de alucinacion inherente a un modelo de 504M preentrenado sin alineacion posterior documentada.
- Idiomas: no se declaran; el entrenamiento con CommonPile sugiere un sesgo fuerte hacia el ingles.
- Posible repeticion limitada de datos para Pressbooks durante el entrenamiento, segun advierte el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo antes de cargarlo.
- El dropout de atencion con valor 0,4 es un extremo de una programacion por capas, no una tasa uniforme; no debe interpretarse como tal al reproducir el entrenamiento.
- No hay benchmarks publicados, por lo que su calidad real frente a alternativas no esta cuantificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp32
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint concreto.
