# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp8

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje entrenado por Cerebras y publicado por el usuario adpretko en Hugging Face. Se trata de una ablacion concreta de un experimento de entrenamiento (identificado como `ad0.8_ild_tpp8`) cuyo objetivo es estudiar el efecto de un schedule de attention dropout dependiente de la capa, con un endpoint de 0,8 y escalado lineal. El checkpoint corresponde al paso 17022 de entrenamiento y fue convertido desde el formato original de Cerebras (`.mdl`) al formato de Hugging Face.

El modelo tiene aproximadamente 906 millones de parametros y una longitud maxima de secuencia de 8192 tokens, con embeddings posicionales de tipo ALiBi. Se entreno sobre 7.251.099.648 tokens (unos 8 tokens por parametro nominal) extraidos de CommonPile, aumentado con un pool TPP de 103B tokens barajado globalmente. El entrenamiento se ejecuto sobre 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0.

Su relevancia es fundamentalmente de investigacion: al ser una ablacion de un experimento mas amplio, sirve para estudiar el impacto de tecnicas de regularizacion (attention dropout con schedule lineal por capa) en modelos de tamano medio y contexto largo. No es un modelo orientado a produccion ni dispone de model card con datos de rendimiento, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (detalles de capas no disponibles) |
| Parametros totales | 906M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,8 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un transformer con embeddings posicionales ALiBi y una longitud maxima de secuencia de 8192 tokens. El checkpoint proviene de un experimento de ablacion centrado en el attention dropout: el valor 0,8 es el endpoint de un schedule de dropout dependiente de la capa con escalado lineal, no una probabilidad uniforme. El dropout se desactiva durante la evaluacion ordinaria con `model.eval()`.

El entrenamiento uso 4 sistemas CSX de Cerebras y el runtime cbcore 2.6.0, con un batch global de 52, learning rate pico de 0,15, weight decay de 0,0014194912478198078 y tau_ema de 0,275908725849691. Se completaron 17022 pasos sobre 7.251.099.648 tokens del dataset CommonPile, aumentado con un pool TPP de 103B tokens barajado globalmente (con posible repeticion limitada para Pressbooks). No se aplicaron residual dropout, stochastic depth ni LayerDrop (todos a 0,0). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo de lenguaje causal de 906M parametros.
- Manejo de contexto largo de hasta 8192 tokens gracias a ALiBi.
- Capacidad multilingue: no disponible en la informacion.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Al ser un checkpoint de ablacion, sus capacidades practicas no han sido evaluadas ni documentadas por el autor.

## Casos de uso

- Investigacion sobre regularizacion: el modelo permite reproducir y analizar el efecto de un schedule de attention dropout dependiente de la capa en un transformer de 906M, comparandolo con otras ablaciones de la misma familia.
- Experimentos de contexto largo: con 8192 tokens de ventana y ALiBi, sirve para estudiar el comportamiento de la atencion en secuencias largas en modelos de tamano medio.
- Base para fine-tuning academico: al ser un checkpoint pequeno (1,8 GB), puede ajustarse en entornos con recursos limitados para tareas de NLP especificas.
- Estudio de eficiencia de entrenamiento: los metadatos (tokens por parametro, batch, learning rate) permiten analizar la relacion entre presupuesto de computo y calidad del modelo.
- Reproducibilidad de experimentos Cerebras: util para quienes investigan el ecosistema de entrenamiento en wafer-scale y quieren comparar conversiones de formato `.mdl` a Hugging Face.
- Referencia en estudios de dataset: al entrenarse sobre CommonPile, puede emplearse para analizar el impacto de dicho corpus en modelos de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,8-2 GB para los pesos, mas overhead de activaciones y cache KV (que crece con los 8192 tokens de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB; en 4 bits, en torno a 0,5-0,6 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) deberia poder cargar el modelo en FP16; para contexto completo de 8192 tokens se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, con margen amplio para contexto corto y con precaucion para contexto largo.
- Opciones de despliegue: al requerir `trust_remote_code=True` y codigo personalizado, la integracion con vLLM, llama.cpp u Ollama no esta garantizada; la via mas segura es PyTorch con Transformers y el codigo remoto del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~1B de referencia (p. ej. familia Llama, Qwen) | ~1B | variable (2K-32K) | variable | amplia, con benchmarks publicos |
| Otras ablaciones Celerity | ~906M | 8192 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint, por lo que la comparativa se limita a parametros, contexto y disponibilidad. No se conocen modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de ablacion de investigacion, no un modelo afinado para uso en produccion.
- No hay informacion sobre licencia, lo que impide confirmar si se permite uso comercial.
- No se han documentado idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion y sesgos: no evaluados; al entrenarse sobre CommonPile, puede heredar sesgos del corpus.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisarlo antes de usarlo en entornos sensibles.
- El attention dropout con endpoint 0,8 solo aplica durante entrenamiento; en evaluacion se desactiva, pero el modelo puede comportarse de forma distinta a checkpoints con dropout uniforme.
- Sin benchmarks publicos, no es posible estimar su calidad real frente a alternativas.
- El contexto de 8192 tokens con ALiBi puede degradar la calidad en los extremos de la ventana; no hay datos que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
