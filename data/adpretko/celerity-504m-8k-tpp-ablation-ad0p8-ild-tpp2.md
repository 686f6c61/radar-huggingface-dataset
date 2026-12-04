# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp2

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un transformer decoder-only de aproximadamente 504 millones de parámetros con una ventana de contexto de 8192 tokens, pensado como punto de ablación dentro de un estudio sobre tokens por parámetro (TPP) y esquemas de attention dropout. El identificador del checkpoint (`ad0p8-ild-tpp2`) codifica los ejes del experimento: attention dropout con extremo 0.8 y escalado lineal por capa, y un objetivo nominal de 2 tokens por parámetro.

El modelo se entrenó sobre CommonPile, un corpus abierto de datos de dominio público, complementado con un pool globalmente barajado de 103B tokens (TPP) con posible repetición limitada en la fuente Pressbooks. El entrenamiento se realizó en hardware CSX de Cerebras (2 sistemas) con una longitud máxima de secuencia de 8192 tokens y embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE. El checkpoint publicado corresponde al paso 4386, tras haber procesado unos 1.006B de tokens.

Su relevancia es fundamentalmente metodológica: no es un modelo de producción, sino una pieza de un barrido de hiperparámetros que permite estudiar cómo afecta el attention dropout a la dinámica de entrenamiento y a la calidad final en modelos de escala media. La model card documenta con precisión la procedencia del experimento (learning rate, weight decay, tau_ema, batch global), lo que lo hace útil para reproducibilidad e investigación, pero no incluye datos de evaluación, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi |
| Parametros totales | ~504M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atención causal estándar y embeddings posicionales ALiBi, lo que permite extrapolación posicional más allá de la longitud vista en entrenamiento sin necesidad de RoPE. El checkpoint forma parte de una ablación sobre attention dropout: el valor 0.8 es el extremo de una programación de dropout dependiente de la capa con escalado lineal, no una probabilidad uniforme. El dropout se desactiva con `model.eval()`, por lo que en inferencia el modelo opera sin estocasticidad en la atención.

El entrenamiento se realizó sobre CommonPile (corpus de datos de dominio público) más un pool TPP de 103B tokens globalmente barajado, con repetición limitada posible en la fuente Pressbooks. Se procesaron 1.006.043.136 tokens en 4386 pasos con un batch global de 28, learning rate pico de 0.15, weight decay de 0.00275 y tau_ema de 0.5518. No se aplicó residual dropout, stochastic depth ni LayerDrop. El runtime de origen fue cbcore 2.6.0 sobre 2 sistemas CSX de Cerebras, y la conversión a Hugging Face se hizo con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Razonamiento básico y continuación de texto, limitado por el tamaño (504M) y por el bajo número de tokens vistos (2 TPP nominales).
- Capacidades multilingües: no documentadas; el entrenamiento sobre CommonPile sugiere predominancia de inglés, pero no se confirma.
- Tool calling / function calling: no documentado ni esperado a esta escala.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.
- Uso principal: investigación y experimentación sobre dinámica de entrenamiento y ablaciones de dropout.

## Casos de uso

- Estudio de ablaciones de attention dropout: el checkpoint permite comparar el efecto del extremo 0.8 con escalado lineal frente a otros puntos del barrido, midiendo perplejidad y calidad en validación con el mismo corpus.
- Reproducibilidad de experimentos TPP: sirve para replicar el régimen de 2 tokens por parámetro y analizar cómo se relaciona con la calidad final en modelos de ~500M.
- Investigación sobre ALiBi: útil para estudiar extrapolación posicional más allá de 8192 tokens en un modelo pequeño y con datos controlados.
- Baseline en pipelines de evaluación de modelos pequeños: puede actuar como referencia inferior en comparativas de razonamiento y generación frente a modelos de tamaño similar.
- Experimentos de conversión de formato Cerebras a Hugging Face: el checkpoint y su converter documentado sirven como caso de prueba para validar herramientas de conversión.
- Fine-tuning académico de bajo coste: con 504M de parámetros cabe en una GPU de consumo para tareas de clasificación o generación especializada, siempre que la licencia se aclare.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~1 GB de pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp32: ~2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code=True`; la conversión a GGUF para llama.cpp u Ollama no está documentada y requeriría trabajo adicional por el código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, custom_code |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, ampliamente soportado |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face, ecosistema estándar |
| OPT-350M | 350M | 2048 | OPT license | Hugging Face, ecosistema estándar |

La comparativa es estructural: los tres alternativos tienen licencias claras, contexto menor y soporte nativo en frameworks estándar, mientras que este checkpoint ofrece 8192 tokens de contexto pero carece de licencia declarada y requiere código personalizado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Modelo de investigación: entrenado con solo ~1B de tokens y 2 TPP nominales, por lo que su calidad general será inferior a la de modelos pequeños bien entrenados.
- Riesgo elevado de alucinación y de errores factuales por el bajo cómputo de entrenamiento.
- Idiomas no documentados; el soporte multilingüe no está garantizado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de cargarlo.
- El attention dropout de 0.8 es un extremo de la programación, no un valor uniforme; interpretar mal este parámetro puede llevar a conclusiones erróneas en experimentos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativos.
- La repetición limitada de Pressbooks en el pool de datos puede introducir sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp2
- Repositorio de código personalizado: incluido en el repo de Hugging Face (requiere `trust_remote_code=True`)
- CommonPile: no disponible enlace directo en la información proporcionada
- Cerebras / cbcore: no disponible enlace directo en la información proporcionada
