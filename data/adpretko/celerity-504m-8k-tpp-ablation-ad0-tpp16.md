# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp16

## Resumen

Celerity 504M 8K es un checkpoint de investigación de 504 millones de parámetros entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Forma parte de una ablación sobre "tokens por parámetro" (TPP) y sobre regímenes de dropout de atención, dentro de una familia de experimentos denominada Celerity. El checkpoint concreto corresponde al experimento `ad0_ild_tpp16`, con 16 tokens por parámetro nominales y un endpoint de dropout de atención igual a 0.

El modelo emplea una arquitectura transformer con embeddings posicionales ALiBi y una longitud máxima de secuencia de 8192 tokens. Se entrenó sobre CommonPile, un corpus abierto, complementado con un pool TPP de 103 mil millones de tokens globalmente mezclado. En total consumió 8.048.640.000 tokens a lo largo de 16.375 pasos de entrenamiento, con un batch global de 60 y una tasa de aprendizaje máxima de 0,15.

Su relevancia es fundamentalmente metodológica: no es un modelo orientado a producción, sino un artefacto de ablación que permite estudiar cómo afectan el número de tokens por parámetro y las schedules de dropout de atención al comportamiento de un transformer de escala media. El repo ocupa aproximadamente 1 GB y los pesos están en formato PyTorch con código personalizado, por lo que requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi |
| Parametros totales | 504 millones (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales de tipo ALiBi, lo que le permite extrapolar posiciones más allá de la longitud vista en entrenamiento, aunque la longitud máxima declarada es de 8192 tokens. No se especifica el número de capas, dimensiones ocultas ni cabezas de atención en la model card. El entrenamiento se realizó sobre sistemas CSX de Cerebras (2 sistemas) usando el runtime cbcore 2.6.0, y el checkpoint original `checkpoint_16375.mdl` se convirtió posteriormente a formato Hugging Face mediante un conversor con commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

La innovación principal del experimento es la ablación de dropout de atención: el valor "ad0" indica un endpoint de dropout de atención igual a 0, con una schedule lineal dependiente de la capa. La model card aclara explícitamente que las tasas de dropout no nulas son endpoints de una schedule lineal, no probabilidades uniformes, y que el dropout se desactiva durante la evaluación ordinaria con `model.eval()`. El dataset combina CommonPile con un pool TPP de 103B tokens globalmente mezclado, con posible repetición limitada para Pressbooks. Se usó weight decay de 0,002086781579649403 y tau_ema de 0,1950969310368566. No se menciona RLHF, DPO ni ningún proceso de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva básica, derivada del preentrenamiento sobre CommonPile.
- Modelado de lenguaje con contexto de hasta 8192 tokens gracias a ALiBi.
- Capacidad de continuación de texto y modelado de secuencias largas dentro de la ventana de 8192 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica; los idiomas soportados figuran como no disponibles.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.
- Al ser un checkpoint de ablación sin ajuste fino, no se garantiza un comportamiento de instrucciones ni de chat.

## Casos de uso

- Investigación sobre escalado de tokens por parámetro: el checkpoint permite reproducir y comparar curvas de pérdida frente a otros endpoints de la misma familia Celerity con distintos valores de TPP.
- Estudio de schedules de dropout de atención: sirve para analizar el efecto del endpoint ad0 y de la schedule lineal dependiente de la capa sobre la convergencia y la generalización.
- Experimentos de modelado de lenguaje sobre CommonPile: útil para evaluar la calidad de este corpus abierto en un transformer de 504M con contexto de 8K.
- Baseline para comparativas de arquitecturas posicionales: al usar ALiBi, permite comparar con modelos de tamaño similar que emplean RoPE u otras codificaciones posicionales en tareas de secuencias largas.
- Reproducción de entrenamiento en Cerebras CSX: el checkpoint documenta hiperparámetros completos (LR, batch, weight decay, tau_ema) que facilitan la replicación del experimento.
- Análisis de conversión de formato: el checkpoint convertido con un commit concreto del conversor sirve para validar pipelines de conversión de pesos Cerebras a Hugging Face.
- Fine-tuning académico de bajo coste: con 504M de parámetros y pesos de ~1 GB, es viable ajustarlo en una GPU consumer para tareas de clasificación o generación específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB solo para pesos (504M × 4 bytes), más activaciones y caché KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos, más overhead de activaciones y caché.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o fine-tuning se recomienda al menos una RTX 4090 o A100.
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas con 8 GB o más.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código personalizado, la integración con vLLM, llama.cpp, Ollama o TGI no está garantizada y probablemente requiera adaptación manual. La vía más directa es PyTorch con Transformers y `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8192 | no disponible | Hugging Face, custom_code |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers nativo |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers nativo |
| OPT-350M | 350M | 2048 | OPT-175B license | Hugging Face, transformers nativo |

Frente a alternativas consolidadas como Pythia 410M u OPT-350M, este checkpoint ofrece una ventana de contexto notablemente mayor (8192 frente a 2048) y una codificación posicional ALiBi, pero carece de licencia declarada, de benchmarks publicados y de integración nativa en ecosistemas estándar. Su valor es de investigación, no de producción.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso productivo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Es un checkpoint de ablación sin ajuste fino de instrucciones; no es adecuado como asistente conversacional sin entrenamiento adicional.
- Riesgo de alucinación y de generar contenido sesgado o tóxico heredado de CommonPile, sin filtrado posterior documentado.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; revisar el código antes de cargarlo en entornos sensibles.
- El dropout se desactiva solo con `model.eval()`; olvidar este paso en inferencia degrada la calidad de las salidas.
- Posible repetición limitada de datos de Pressbooks en el entrenamiento, lo que puede introducir sesgos hacia ese subcorpus.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp16
- Cerebras: https://www.cerebras.ai
- CommonPile: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
