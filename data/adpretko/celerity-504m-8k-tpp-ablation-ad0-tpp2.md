# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp2

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, un conjunto de modelos de lenguaje de pequeño tamaño entrenados por Cerebras y publicados por el usuario adpretko en Hugging Face. Este checkpoint concreto forma parte de una ablación (variante `ad0_ild_tpp2`) centrada en el estudio del *tokens per parameter* (TPP) y de un esquema de *attention dropout* dependiente de la capa con escalado lineal. El modelo tiene 504 millones de parámetros y una longitud máxima de secuencia de 8192 tokens.

El modelo resuelve un problema fundamentalmente de investigación: proporcionar un punto de control reproducible para estudiar cómo afectan decisiones de entrenamiento concretas (TPP nominal de 2, dropout de atención, weight decay, EMA) al rendimiento de un transformer pequeño. No está pensado como modelo de producción, sino como material de ablación dentro de un estudio comparativo más amplio.

La relevancia es metodológica: documenta de forma explícita la procedencia del entrenamiento (checkpoint de origen, pasos, tokens, hiperparámetros, versión de runtime `cbcore 2.6.0`), lo que facilita la reproducibilidad. El checkpoint fue entrenado en 2 sistemas CSX de Cerebras sobre una mezcla derivada de CommonPile y convertido posteriormente a formato Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con position embeddings ALiBi (según model card) |
| Parametros totales | 504 millones (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 8192 tokens (maximum sequence length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con `custom_code`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 504 millones de parámetros con position embeddings de tipo ALiBi en lugar de posiciones aprendidas o RoPE, según indica la model card. La longitud máxima de secuencia es de 8192 tokens. El checkpoint incorpora código personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

El entrenamiento se realizó sobre 4386 pasos con un batch global de 28, acumulando 1 006 043 136 tokens (aproximadamente 1.000 millones), lo que corresponde a un TPP nominal de 2 respecto a los 504M de parámetros. La tasa de aprendizaje pico fue de 0.15, con weight decay de 0.00275 y `tau_ema` de 0.5518. El dataset es CommonPile aumentado con un pool TPP de 103 000 millones de tokens globalmente barajado, con posible repetición limitada para Pressbooks. La innovación metodológica destacable es el uso de un *attention dropout* dependiente de la capa con escalado lineal, donde el valor 0 del endpoint `ad0` indica que el dropout de atención se anula en el extremo de la programación (no es una probabilidad uniforme). El dropout se desactiva con `model.eval()`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only.
- Razonamiento y modelado de lenguaje a pequeña escala (504M de parámetros), limitado por su tamaño.
- Manejo de contextos de hasta 8192 tokens gracias a ALiBi.
- Capacidades multilingües: no documentadas; el dataset de origen (CommonPile) es predominantemente en inglés.
- Tool calling / function calling: no disponible ni documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre TPP y eficiencia de entrenamiento: el checkpoint sirve como punto de comparación reproducible para estudiar cómo el número de tokens por parámetro afecta a la calidad, dado que documenta explícitamente 1.000M de tokens sobre 504M de parámetros.
- Ablaciones de regularización: permite analizar el efecto del *attention dropout* dependiente de la capa con escalado lineal frente a otras variantes del mismo estudio.
- Reproducibilidad de experimentos en Cerebras: útil para validar pipelines de conversión desde `cbcore` a formato Hugging Face y comprobar la consistencia de checkpoints.
- Experimentos de modelado de lenguaje a pequeña escala en entornos con recursos limitados: al ser un modelo de 504M, cabe en GPUs de consumo para tareas de evaluación y fine-tuning ligero.
- Estudio de position embeddings ALiBi: sirve para comparar el comportamiento de ALiBi frente a RoPE en contextos de 8K tokens.
- Docencia y prototipado de pipelines de inferencia con `trust_remote_code`: útil para ejemplificar la carga de modelos con código personalizado en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (504M × 2 bytes), más overhead de activaciones y KV cache para contextos de 8K.
- VRAM estimada en fp32: aproximadamente 2 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos PyTorch personalizados, la integración con vLLM, llama.cpp u Ollama no está garantizada; la vía más directa es `transformers` con el código remoto del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~500M tipo GPT-2 medium / Pythia-410M | ~350-500M | 1024-2048 | varía (MIT/Apache en algunos) | amplia, sin código personalizado |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigación y ablación: no está validado para uso en producción.
- Licencia no especificada: no se puede asumir uso comercial sin confirmación del autor.
- Idiomas no documentados; el dataset de origen (CommonPile) está sesgado hacia inglés.
- Riesgo elevado de alucinación y baja calidad factual esperable por su tamaño (504M) y por el bajo TPP (2 tokens por parámetro).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de cargarlo.
- El *attention dropout* dependiente de la capa solo se desactiva correctamente con `model.eval()`; un uso inadecuado en modo entrenamiento alteraría los resultados.
- Posible repetición limitada de datos (Pressbooks) en el dataset, lo que puede introducir sesgos de memorización.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
