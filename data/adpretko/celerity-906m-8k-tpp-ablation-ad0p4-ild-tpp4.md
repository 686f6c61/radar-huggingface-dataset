# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp4

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un conjunto de modelos de lenguaje de pequeno tamano entrenados por Cerebras Systems y publicados en Hugging Face por el usuario adpretko. Esta variante concreta es un experimento de ablacion centrado en el schedule de attention dropout, identificado como `ad0.4_ild_tpp4`, y se distribuye como un checkpoint de investigacion mas que como un modelo listo para produccion.

El modelo tiene aproximadamente 906 millones de parametros, una longitud maxima de secuencia de 8192 tokens y utiliza embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. Fue entrenado sobre 3.625 millones de tokens (3625451520) durante 11064 pasos, con un batch global de 40 y una tasa de aprendizaje pico de 0.15, sobre una mezcla derivada de CommonPile con un pool TPP de 103000 millones de tokens barajado globalmente.

Su relevancia es fundamentalmente metodologica: forma parte de una serie de ablaciones que estudian como afecta la atencion dropout dependiente de la capa al entrenamiento de modelos pequenos con muchas repeticiones de datos (el parametro TPP, tokens per parameter, es de 4). No dispone de model card orientada a uso, pipeline declarado ni licencia explicita, por lo que debe tratarse como material de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity), embeddings posicionales ALiBi |
| Parametros totales | 906M (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`), requiere `trust_remote_code=True` y `custom_code` |
| Tamano del repo | 1.8 GB |
| Dropout de atencion | endpoint 0.4 con schedule lineal por capa |
| Dropout residual / stochastic depth / LayerDrop | 0.0 / 0.0 / 0.0 |
| Tokens de entrenamiento | 3.625.451.520 |
| Pasos de entrenamiento | 11.064 |
| Batch global | 40 |
| Learning rate pico | 0.15 |
| Weight decay | 0.0015442447743473867 |
| tau_ema | 0.3901938620737132 |
| Sistema de entrenamiento | 4 sistemas CSX (Cerebras) |
| Dataset | CommonPile + pool TPP de 103B tokens barajado globalmente |
| Runtime de origen | cbcore 2.6.0 |

## Arquitectura y entrenamiento

El checkpoint corresponde a un transformer decoder-only de la familia Celerity, con embeddings posicionales de tipo ALiBi, lo que permite extrapolacion de contexto mas alla de la ventana de entrenamiento sin modificar la arquitectura. La innovacion principal del experimento no esta en la arquitectura sino en el schedule de attention dropout: el valor 0.4 es el extremo final de una programacion lineal dependiente de la capa, no una probabilidad uniforme. Es decir, distintas capas reciben tasas de dropout distintas, escaladas linealmente hasta 0.4 en el extremo superior. El dropout se desactiva con `model.eval()`, por lo que no afecta a la inferencia.

El entrenamiento se realizo en 4 sistemas CSX de Cerebras durante 11064 pasos, con un batch global de 40 y una tasa de aprendizaje pico de 0.15, valores inusualmente altos que reflejan la configuracion especifica de esta ablacion. El dataset combina CommonPile con un pool TPP de 103000 millones de tokens barajado globalmente; la model card advierte de posible repeticion limitada en la porcion de Pressbooks. No se documenta uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento, ni decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por el preentrenamiento sobre CommonPile.
- Razonamiento de un solo paso y continuacion de texto; no se documenta un modo de razonamiento explicito ni etiquetas think.
- Capacidad de codigo y matematicas no verificada ni documentada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el dataset CommonPile esta mayoritariamente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Contexto largo de hasta 8192 tokens gracias a ALiBi.

## Casos de uso

- Investigacion sobre schedules de dropout: el checkpoint sirve como punto de comparacion frente a otras ablaciones de la misma serie para medir el efecto del attention dropout dependiente de la capa en la calidad final del modelo.
- Reproducibilidad de experimentos: al documentarse pasos, tokens, learning rate, weight decay y tau_ema, permite replicar el entrenamiento en infraestructura Cerebras CSX o aproximaciones en GPU.
- Estudio de extrapolacion posicional con ALiBi: util para analizar el comportamiento del modelo en secuencias cercanas o superiores a los 8192 tokens de entrenamiento.
- Fine-tuning academico de bajo coste: con 906M de parametros cabe en una unica GPU de 24 GB en precision reducida, lo que lo hace adecuado para experimentos de ajuste supervisado en entornos con recursos limitados.
- Baseline en evaluaciones de modelos pequenos: sirve como referencia en benchmarks de lenguaje para comparar arquitecturas o tecnicas de entrenamiento.
- Analisis de datasets: permite estudiar el impacto de CommonPile y del pool TPP en el comportamiento del modelo en dominios concretos.
- Docencia y divulgacion: ejemplo realista de checkpoint intermedio con hiperparametros documentados para explicar pipelines de entrenamiento a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1.8-2.0 GB de pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB para secuencias cortas.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0.5 GB, aunque no se distribuyen pesos GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning completo se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con precision reducida.
- Opciones de despliegue: requiere `trust_remote_code=True` por el codigo custom; es compatible con PyTorch nativo y, previsiblemente, con vLLM o TGI si se anade soporte para la arquitectura Celerity. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este checkpoint) | ~906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5 0.5B | 0.5B | 32768 | Apache 2.0 | Hugging Face, vLLM, Ollama |
| SmolLM2 1.7B | 1.7B | 8192 | Apache 2.0 | Hugging Face, amplio ecosistema |

La comparacion con modelos de proposito general es limitada: Celerity 906M es un checkpoint de ablacion sin alineacion ni benchmarks publicados, mientras que las alternativas citadas cuentan con evaluaciones estandar y soporte de herramientas maduro. La ventaja de Celerity reside en su documentacion de entrenamiento y en el contexto de 8192 tokens con ALiBi; la desventaja, en la ausencia de licencia, idiomas declarados y soporte de inferencia.

## Limitaciones y advertencias

- Es un checkpoint de ablacion, no un modelo alineado: no se documenta RLHF, DPO ni filtrado de seguridad, por lo que puede generar contenido inapropiado o factualmente incorrecto.
- Riesgo elevado de alucinacion por el limitado volumen de entrenamiento (3.625 millones de tokens) y el bajo numero de parametros.
- Idiomas no declarados; el entrenamiento sobre CommonPile sugiere un sesgo fuerte hacia el ingles.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del repositorio; conviene auditar el codigo antes de cargarlo.
- El schedule de attention dropout con endpoint 0.4 es especifico de este experimento y no debe interpretarse como una probabilidad uniforme; el dropout esta desactivado en evaluacion.
- Posible repeticion limitada de datos en la porcion de Pressbooks, segun advierte la model card.
- Sin pipeline declarado ni soporte en herramientas de inferencia estandar; la integracion en produccion requeriria trabajo adicional.
- No hay benchmarks publicados, por lo que no es posible estimar su calidad relativa frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp4
- Cerebras Systems (desarrollador de la familia Celerity): https://www.cerebras.ai
- CommonPile (dataset): https://huggingface.co/datasets/common-pile
- Repositorio cbcore (runtime de origen, referencia): no disponible como enlace directo en la informacion proporcionada
- Paper o blog de Celerity: no disponible en la informacion proporcionada
