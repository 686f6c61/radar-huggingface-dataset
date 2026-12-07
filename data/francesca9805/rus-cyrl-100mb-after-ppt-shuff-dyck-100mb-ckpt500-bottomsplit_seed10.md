# francesca9805/rus-cyrl-100mb-after-ppt-shuff-dyck-100mb-ckpt500-bottomsplit_seed10

## Resumen

El modelo `rus-cyrl-100mb-after-ppt-shuff-dyck-100mb-ckpt500-bottomsplit_seed10` es un ajuste fino (SFT) de un modelo base del mismo autor, `francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10`, entrenado con la librería TRL. Por la nomenclatura del identificador (rus-cyrl, dyck, ppt, shuff, bottomsplit, seed10) y por el contexto del proyecto (el enlace de Weights & Biases apunta a un proyecto llamado "new_tokenizers" de la Universidad de Groningen), se trata con toda probabilidad de un modelo de investigación en el ámbito del procesamiento de lenguajes formales y tokenización, no de un asistente conversacional de propósito general. El nombre sugiere un corpus ruso en cirílico de 100 MB, tareas de tipo Dyck (lenguajes de paréntesis balanceados) y alguna variante de partición "bottom split".

Arquitectura y tamaño son los de un GPT-2 pequeño: 124.770.816 parámetros totales según los pesos en safetensors, lo que corresponde a la configuración estándar de GPT-2 base (12 capas, 768 de dimensión oculta, 12 cabezas de atención). El repositorio ocupa 1,2 GB. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, publicado el 7 de diciembre de 2026.

Su relevancia es, por tanto, exclusivamente académica y experimental: sirve para estudiar cómo el ajuste fino supervisado afecta a un modelo pequeño entrenado sobre datos sintéticos o de lenguajes formales, y no está pensado para uso en producción ni para aplicaciones de usuario final. No hay información publicada sobre datos de entrenamiento, hiperparámetros ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), según el tag `gpt2` |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, pero no verificada) |
| Idiomas soportados | no disponible (el identificador sugiere ruso/cirílico, sin confirmación) |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Framework de entrenamiento | TRL 0.23.0, Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4, Tokenizers 0.22.1 |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |
| Modelo base | francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10 |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2, un transformer decoder-only con atención causal completa. Con 124,77 millones de parámetros, coincide con GPT-2 base; el tag `gpt2` de Hugging Face lo confirma. No hay innovaciones arquitectónicas declaradas: ni atención lineal, ni mezcla de expertos, ni decodificación especulativa.

El entrenamiento consistió en un ajuste fino supervisado (SFT) mediante TRL sobre el checkpoint base del mismo autor. La model card no documenta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni los hiperparámetros utilizados. El identificador del modelo sugiere que el preentrenamiento del modelo base se hizo sobre un corpus ruso en cirílico de unos 100 MB con tareas de tipo Dyck y alguna variante de partición ("bottom split"), y que este checkpoint corresponde al paso 500 ("ckpt500") de un proceso con barajado ("shuff") y semilla 10. Todo ello es inferencia a partir del nombre, no información confirmada por el autor. El enlace de Weights & Biases apunta a una ejecución del proyecto "new_tokenizers", lo que refuerza la hipótesis de que el modelo forma parte de un experimento sobre tokenización.

## Capacidades

- Generación de texto autoregresiva, tal como declara el pipeline `text-generation`.
- Formato de conversación: la model card muestra un ejemplo con mensajes con rol de usuario, lo que indica que el tokenizer o la plantilla de chat admiten el formato de roles.
- Compatibilidad con Text Generation Inference (tag `text-generation-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. No disponible.
- Capacidades multilingües: no confirmadas; el identificador sugiere ruso, pero no hay documentación.
- Al ser un modelo de 124 M de parámetros entrenado con SFT sobre un corpus pequeño, sus capacidades de conocimiento general son muy limitadas.

## Casos de uso

- Investigación sobre tokenización: el modelo permite reproducir y comparar experimentos de tokenizadores alternativos sobre el mismo corpus, dado el contexto del proyecto "new_tokenizers" en Weights & Biases.
- Estudio de lenguajes formales: por la referencia a Dyck en el nombre, puede usarse para analizar si un transformer pequeño aprende estructuras de paréntesis balanceados y cómo el SFT modifica ese comportamiento.
- Reproducibilidad de experimentos académicos: al estar publicados los pesos, la semilla y el número de checkpoint, sirve para replicar resultados en entornos docentes o de laboratorio.
- Pruebas de pipelines de entrenamiento con TRL: es un ejemplo mínimo y barato de ajuste fino supervisado para validar configuraciones de SFT antes de escalar a modelos mayores.
- Evaluación de sesgos de tokenización en cirílico: permite medir cómo un vocabulario concreto afecta a la perplejidad en textos rusos, si el corpus es efectivamente ruso.
- Docencia sobre transformers: su tamaño (124 M de parámetros, 1,2 GB) permite ejecutarlo y modificarlo en un portátil con GPU modesta para ilustrar el ciclo completo de preentrenamiento y ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precisión completa (fp32): unos 0,5 GB solo para los pesos, más memoria para activaciones y caché KV.
- VRAM estimada en fp16/bf16: unos 0,25 GB para los pesos.
- VRAM estimada en cuantización de 8 bits: unos 0,13 GB; en 4 bits, unos 0,07 GB, sin contar overhead.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; también se puede ejecutar en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060 o superior es más que suficiente para lotes grandes.
- Opciones de despliegue: transformers (pipeline), Text Generation Inference (tag declarado), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no está verificado.
- Latencia y throughput: no disponibles. Por el tamaño, se espera un throughput alto en cualquier GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (SFT sobre GPT-2 base) | 124,77 M | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste fino experimental, sin evaluación |
| GPT-2 base (OpenAI) | 124 M | 1024 tokens | MIT | Ampliamente disponible | Modelo de referencia de la misma arquitectura y tamaño |
| GPT-2 small ajustado con SFT (cualquier derivado de la comunidad) | ~124 M | 1024 tokens | variable | Hugging Face | Alternativa directa para comparar efectos del SFT |
| Modelos pequeños tipo TinyLlama o Qwen2.5-0.5B | 0,5-1,1 B | 2k-32k tokens | Apache 2.0 / otras | Hugging Face | Mayores y con capacidades generales, pero no comparables en coste de entrenamiento |

La comparación con GPT-2 base es la más pertinente: misma arquitectura y mismo número de parámetros, licencia conocida (MIT) y contexto documentado (1024 tokens), frente a la opacidad de este modelo en licencia, contexto y datos.

## Limitaciones y advertencias

- La licencia no está especificada de forma útil: la model card incluye `licence: license`, sin texto. No se puede asumir uso comercial permitido.
- No hay información sobre el dataset de entrenamiento, por lo que se desconocen sesgos y posibles problemas de privacidad o copyright en los datos.
- Riesgo alto de alucinación y de generar texto incoherente fuera del dominio de entrenamiento, dado el tamaño y la naturaleza experimental del modelo.
- Longitud de contexto no documentada; no se debe asumir la ventana de 1024 tokens de GPT-2 sin verificación.
- El identificador sugiere un dominio muy restringido (ruso/cirílico, lenguajes formales); no es un modelo de propósito general.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por parte de la comunidad.
- El campo `base_model` de la model card apunta a un modelo del mismo autor, no a un modelo conocido; la cadena de entrenamiento no es auditable externamente.
- No apto para producción sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-after-ppt-shuff-dyck-100mb-ckpt500-bottomsplit_seed10
- Modelo base: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/9q29lkdi
- Repositorio TRL: https://github.com/huggingface/trl
