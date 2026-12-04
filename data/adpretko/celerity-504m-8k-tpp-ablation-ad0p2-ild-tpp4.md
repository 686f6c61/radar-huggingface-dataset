# adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp4

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 504 millones de parámetros entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata concretamente de una ablación del experimento `ad0.2_ild_tpp4`, cuyo objetivo es estudiar el efecto de un schedule de dropout de atención con escalado lineal por capa (endpoint de 0.2) sobre el entrenamiento. El checkpoint corresponde al paso 6823 de entrenamiento y se publica como material de investigación, no como modelo de producción.

El modelo fue entrenado sobre CommonPile, un corpus abierto, combinado con un pool TPP (tokens per parameter) de 103B tokens con shuffle global. Con 2.012.184.576 tokens vistos y una relación nominal de 4 tokens por parámetro, la longitud máxima de secuencia es de 8192 tokens y el posicionamiento se resuelve mediante ALiBi. La arquitectura es de tipo transformer decoder-only, aunque la model card no detalla el número de capas ni la dimensión del modelo.

Su relevancia es fundamentalmente metodológica: forma parte de una serie de ablaciones que documentan decisiones de entrenamiento (dropout de atención, learning rate, weight decay, tau_ema) en el ecosistema Cerebras. No hay pipeline declarado, licencia ni idiomas especificados, y el repositorio no registra descargas ni likes, lo que confirma su carácter de artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity), posicionamiento ALiBi |
| Parametros totales | 504M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1.0 GB), requiere `trust_remote_code=True` |
| Tokens de entrenamiento | 2.012.184.576 |
| Pasos de entrenamiento | 6823 |
| Batch global | 36 |
| Learning rate pico | 0.15 |
| Weight decay | 0.002504107311062507 |
| tau_ema | 0.3901938620737132 |
| Dropout de atencion | endpoint 0.2, escalado lineal por capa |
| Dropout residual / stochastic depth / LayerDrop | 0.0 / 0.0 / 0.0 |
| Dataset | CommonPile + pool TPP de 103B tokens con shuffle global |
| Runtime de origen | cbcore 2.6.0 (Cerebras) |
| Commit del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Celerity, un transformer decoder-only con embeddings posicionales ALiBi en lugar de posiciones absolutas aprendidas, lo que permite extrapolación relativa a la longitud de contexto y un sesgo inductivo favorable para secuencias largas. La longitud máxima de secuencia durante el entrenamiento fue de 8192 tokens. No se especifican en la model card el número de capas, la dimensión oculta ni el número de cabezas de atención.

El entrenamiento se realizó en 2 sistemas CSX de Cerebras con el runtime cbcore 2.6.0, sobre un total de 2.012.184.576 tokens (6823 pasos con batch global de 36). El dataset combina CommonPile con un pool TPP de 103B tokens globalmente mezclado, con posible repetición limitada en la fuente Pressbooks. La innovación metodológica central de esta ablación es el schedule de dropout de atención con escalado lineal por capa y endpoint 0.2: los valores no nulos son extremos de una programación dependiente de la capa, no probabilidades uniformes, y el dropout se desactiva con `model.eval()`. No se documenta RLHF, DPO ni fases de ajuste fino adicionales.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ajuste por instrucciones ni chat.
- Razonamiento y código: capacidad esperable por tamaño (504M) y datos, pero no verificada con benchmarks en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el corpus CommonPile es mayoritariamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre schedules de dropout: el checkpoint permite reproducir y comparar el efecto del endpoint 0.2 con escalado lineal frente a otras ablaciones de la serie Celerity, midiendo perplejidad en validación.
- Experimentos de longitud de contexto: con 8192 tokens y ALiBi, sirve para estudiar degradación de perplejidad por posición y extrapolación relativa en tareas de modelado de lenguaje largo.
- Baseline de scaling laws: al conocerse tokens por parámetro (4), pasos, batch y learning rate, es un punto de referencia reproducible para curvas de pérdida en modelos de ~500M.
- Prototipado de pipelines de inferencia: su tamaño (1 GB en fp32) permite validar integraciones de carga con `trust_remote_code=True` y comparar con implementaciones estándar de transformers.
- Estudio de estabilidad de entrenamiento: los hiperparámetros documentados (weight decay, tau_ema, learning rate 0.15) permiten analizar su relación con la pérdida final y el sobreajuste.
- Docencia y divulgación: modelo pequeño y con procedencia trazable para explicar conceptos de ablación, dropout por capa y posicionamiento ALiBi en cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB para pesos (504M parámetros) más overhead de activaciones y caché KV para 8192 tokens.
- En fp16/bf16: aproximadamente 1 GB de pesos; en cuantización de 8 bits, alrededor de 0,5 GB (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente en precisión reducida; A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el código custom puede requerir adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (esta ablacion) | 504M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers estándar |
| Cerebras-GPT-590M | 590M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |

La comparativa se limita a parámetros, contexto y licencia: no hay datos de rendimiento publicados para este checkpoint que permitan contrastar calidad frente a Pythia o Cerebras-GPT. La ventaja diferencial es el contexto de 8192 tokens y la trazabilidad de hiperparámetros; la desventaja es la ausencia de licencia declarada y la dependencia de código custom.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo base sin ajuste por instrucciones: no es adecuado para chat directo ni para seguir instrucciones sin fine-tuning.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, especialmente por el tamaño reducido y la falta de RLHF.
- Idiomas no documentados; el corpus CommonPile es predominantemente inglés, por lo que el rendimiento en castellano es incierto.
- Posible repetición de datos de Pressbooks en el pool TPP, lo que puede introducir sesgos de memorización en ese subconjunto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de usar en entornos sensibles.
- El dropout de atención solo se desactiva con `model.eval()`; usarlo en modo entrenamiento por error altera las salidas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas de tamaño similar.
- Artefacto de ablación: no está pensado como checkpoint final de la familia Celerity.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p2-ild-tpp4
- Cerebras (organización): https://huggingface.co/cerebras
- CommonPile (dataset): https://huggingface.co/datasets/common-pile
