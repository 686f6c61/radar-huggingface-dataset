# adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp32

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros, con una longitud máxima de secuencia de 8192 tokens y embeddings posicionales de tipo ALiBi. El checkpoint corresponde a una ablación concreta de un barrido de hiperparámetros, identificada como `ad0.8_ild_tpp32`, centrada en el estudio de esquemas de dropout de atención dependientes de la capa.

El modelo se entrenó sobre 29.005.512.704 tokens (unos 29 000 millones) procedentes de CommonPile, con una mezcla aumentada de 103 000 millones de tokens de un pool TPP (tokens per parameter) con barajado global. El nombre indica una ratio nominal de 32 tokens por parámetro. La relevancia de esta ficha es acotada: no se trata de un modelo listo para producción, sino de un artefacto de ablación que documenta el efecto de una tasa de attention dropout de 0,8 como punto final de una programación lineal por capa, con learning rate pico de 0,15 y batch global de 92.

No hay información publicada sobre licencia, idiomas soportados, pipeline de tarea ni resultados de benchmarks. El repositorio ocupa 1,8 GB y requiere cargarse con `trust_remote_code=True` debido a la presencia de código personalizado (`custom_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, entrenamiento Cerebras); detalles internos no disponibles |
| Parametros totales | ~906 millones (según el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`); requiere `trust_remote_code=True` |
| Embeddings posicionales | ALiBi |
| Tokens de entrenamiento | 29 005 512 704 |
| Tokens por parametro (nominal) | 32 |
| Pasos de entrenamiento | 38 486 |
| Batch global | 92 |
| Learning rate pico | 0,15 |
| Weight decay | 0,0012556555641214345 |
| tau_ema | 0,13795436292484556 |
| Attention dropout (endpoint) | 0,8 con escalado lineal por capa |
| Residual dropout / stochastic depth / LayerDrop | 0,0 / 0,0 / 0,0 |
| Dataset | CommonPile + pool TPP de 103 000 millones de tokens con barajado global |
| Sistemas CSX | 4 |
| Runtime de origen | cbcore 2.6.0 |

## Arquitectura y entrenamiento

La información disponible confirma que es un transformer con embeddings posicionales ALiBi y una longitud máxima de secuencia de 8192 tokens. No se detalla el número de capas, dimensión oculta, número de cabezas ni el tipo exacto de normalización o activación. El entrenamiento se realizó sobre 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, lo que sitúa el experimento en la infraestructura propietaria de Cerebras más que en GPUs convencionales.

El aspecto técnico diferencial es el esquema de dropout de atención: la tasa de 0,8 no es un valor uniforme, sino el punto final de una programación lineal dependiente de la capa. Es decir, las capas iniciales y finales reciben tasas distintas, escalando linealmente hasta 0,8 en un extremo. El dropout se desactiva con `model.eval()`. El dataset combina CommonPile con un pool TPP de 103 000 millones de tokens barajado globalmente, con posible repetición limitada en la porción de Pressbooks. No se menciona RLHF, DPO ni fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje; no se documentan capacidades específicas más allá del preentrenamiento.
- Razonamiento y conocimiento general: presumible, pero sin evaluación publicada que lo respalde.
- Código y matemáticas: no disponible.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Contexto extendido: ventana de 8192 tokens, útil para documentos medios y conversaciones multi-turno.

## Casos de uso

- Investigación sobre regularización en atención: el checkpoint permite reproducir y analizar el efecto de una programación de attention dropout lineal con endpoint 0,8, comparándolo con otras ablaciones del mismo barrido. Es su uso principal y más realista.
- Estudios de escalado de tokens por parámetro: con 32 tokens por parámetro nominales y 29 000 millones de tokens efectivos, sirve para analizar curvas de pérdida frente a otros checkpoints TPP del mismo autor.
- Reproducibilidad de experimentos Cerebras: al conservar los hiperparámetros exactos (learning rate, weight decay, tau_ema, batch), permite replicar el entrenamiento en la misma pila cbcore.
- Evaluación de embeddings ALiBi en contextos de 8K: útil para comparar extrapolación posicional frente a RoPE en modelos de tamaño similar.
- Generación de texto de dominio general en entornos de investigación: con CommonPile como corpus, puede emplearse para estudiar sesgos y distribución del conocimiento en un modelo pequeño entrenado con datos curados.
- Base para fine-tuning académico: 906 millones de parámetros permiten ajuste completo o LoRA en una sola GPU de gama alta, lo que lo hace manejable para experimentos de adaptación a dominios concretos.
- Análisis de la mezcla CommonPile + TPP: permite estudiar cómo afecta el barajado global y la repetición limitada de Pressbooks a la calidad del modelo en textos de ese subconjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8-2 GB solo para pesos, más memoria para activaciones y caché KV; con 8192 tokens de contexto la caché KV añade varios cientos de MB según configuración.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5 GB. No se confirma que existan pesos cuantizados publicados.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería bastar para inferencia en precisión reducida; para entrenamiento o fine-tuning completo se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, con margen amplio en fp16 y más aún cuantizado.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código personalizado, la integración con vLLM, TGI o llama.cpp no está garantizada; la vía más segura es PyTorch con `transformers` y `trust_remote_code=True`. La conversión a GGUF requeriría trabajo adicional no documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code | Checkpoint de ablación, sin benchmarks |
| Cerebras-GPT 1.3B | 1,3B | 2048 | Apache 2.0 (según familia Cerebras-GPT) | Hugging Face | Modelo base de referencia de Cerebras, con benchmarks publicados |
| GPT-Neo 1.3B | 1,3B | 2048 | MIT | Hugging Face | Alternativa open de tamaño comparable, ampliamente evaluada |
| Pythia 1B | 1B | 2048 | Apache 2.0 | Hugging Face | Suite de investigación con checkpoints intermedios y evaluaciones |

La comparación directa es limitada: este checkpoint es un artefacto de ablación sin evaluación pública, mientras que las alternativas cuentan con suites de benchmarks y licencias claras. La ventaja diferencial aquí es la ventana de 8K y la documentación exhaustiva de hiperparámetros de entrenamiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas similares; no debe asumirse un rendimiento equiparable a modelos de tamaño similar con evaluaciones.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: el corpus CommonPile es mayoritariamente inglés, por lo que el rendimiento en castellano es incierto y probablemente deficiente.
- Riesgo de alucinación: al ser un modelo base sin alineación documentada (sin RLHF/DPO), la generación de hechos falsos con tono seguro es esperable.
- Sesgos: CommonPile y los subconjuntos de Pressbooks pueden arrastrar sesgos de dominio y de representación; no se documenta ninguna mitigación.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de usar en entornos sensibles.
- Es un checkpoint de ablación: el dropout de atención con endpoint 0,8 es un valor experimental extremo, no un ajuste optimizado para calidad final; puede degradar el rendimiento frente a configuraciones estándar.
- Soporte de tooling limitado: sin pipeline declarado ni formatos GGUF/safetensors estándar confirmados, la integración con servidores de inferencia habituales puede requerir trabajo manual.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la procedencia y el estado del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p8-ild-tpp32
- Perfil del autor: https://huggingface.co/adpretko
- CommonPile (dataset): no disponible enlace directo en la información proporcionada
- Documentación de Cerebras sobre cbcore: no disponible enlace directo en la información proporcionada
