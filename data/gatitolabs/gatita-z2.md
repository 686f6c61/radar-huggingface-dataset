# gatitolabs/gatita-z2

## Resumen

Gatita-z2 es un ajuste fino (finetune) del modelo Gemma 4 de 31 mil millones de parametros en su variante instruct, publicado por el usuario gatitolabs bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imagenes como entrada y genera texto como salida. El modelo base es la version cuantizada en 4 bits de Unsloth (unsloth/gemma-4-31B-it-unsloth-bnb-4bit), sobre la que se ha aplicado un entrenamiento adicional utilizando las herramientas de Unsloth y la libreria TRL de Hugging Face, lo que segun el autor permite un entrenamiento el doble de rapido.

El modelo se distribuye en formato safetensors y es compatible con transformers y text-generation-inference. Esta orientado a conversacion (conversational) y declara soporte unicamente para el idioma ingles. El repositorio no contiene pesos visibles (tamano de 0.0 GB), lo que sugiere que el artefacto podria no estar subido o estar pendiente de publicacion, un detalle relevante para cualquiera que pretenda utilizarlo.

Por su naturaleza de finetune sobre Gemma 4 31B, hereda la arquitectura y capacidades del modelo base de Google DeepMind, pero la informacion publicada por el autor es extremadamente escasa: no se detallan datos de entrenamiento, hiperparametros, composicion del dataset ni resultados de evaluacion. La ficha que sigue refleja esa limitacion y marca como "no disponible" todo aquello que la model card no especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Gemma 4 31B |
| Parametros totales | 31 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base se distribuye en 4 bits (bnb-4bit); el finetune se publica en safetensors, cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 31B en su variante instruct, un transformer multimodal capaz de procesar entradas de imagen y texto. El finetune parte de la version cuantizada en 4 bits de Unsloth (unsloth/gemma-4-31B-it-unsloth-bnb-4bit), lo que implica que el entrenamiento se realizo sobre pesos ya cuantizados, una practica habitual para reducir los requisitos de memoria en el ajuste fino. El autor indica que el entrenamiento se llevo a cabo con Unsloth y la libreria TRL de Hugging Face, lo que suele implicar el uso de tecnicas como LoRA o QLoRA, aunque la model card no lo confirma explicitamente.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni ninguna innovacion tecnica propia del finetune. Tampoco se documentan hiperparametros, epocas ni la naturaleza de los datos utilizados para el ajuste. Toda esta informacion se marca como no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4 31B instruct.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite tareas de descripcion de imagenes, respuesta a preguntas visuales y razonamiento multimodal.
- Razonamiento y generacion de codigo y matematicas, presumiblemente heredados del modelo base, aunque no se documentan evaluaciones especificas del finetune.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio especiales: la vision esta implicita en el pipeline, pero no se documentan modos de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Descripcion automatica de imagenes: el modelo puede recibir una imagen y generar una descripcion textual en ingles, util para catalogacion de contenidos o accesibilidad.
- Respuesta a preguntas sobre documentos visuales: al combinar entrada de imagen y texto, puede emplearse para extraer informacion de capturas, diagramas o formularios.
- Asistente conversacional multimodal: adecuado para interfaces de chat que alternan texto e imagenes, aprovechando la naturaleza conversacional del modelo base.
- Prototipado de aplicaciones de vision-lenguaje: dado que parte de un modelo de 31B, sirve para experimentar con tareas de razonamiento visual en entornos de investigacion.
- Generacion de codigo asistida: si el finetune conserva las capacidades del modelo base, podria integrarse en editores o pipelines de desarrollo, aunque no hay evaluacion que lo respalde.
- Experimentacion con tecnicas de ajuste eficiente: al estar entrenado con Unsloth y TRL, es un ejemplo util para estudiar flujos de finetune sobre modelos cuantizados en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31B, en precision completa (bf16) requeriria aproximadamente 62 GB solo para los pesos, mas memoria para el contexto y las activaciones. En cuantizacion de 4 bits, el modelo base ocupa alrededor de 16-18 GB, aunque el finetune se publica en safetensors sin cuantizar.
- GPU recomendadas: para bf16, GPUs de 80 GB como A100 o H100; para cuantizacion 4 bits, una RTX 4090 (24 GB) o A6000 (48 GB) podrian ser suficientes para los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: si se cuantiza a 4 bits, podria ejecutarse en una RTX 4090 o RTX 3090, aunque con contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se ofrecen en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| gatitolabs/gatita-z2 | 31B | no disponible | Apache 2.0 | Si (image-text-to-text) | Repositorio sin pesos visibles (0.0 GB) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (base) | 31B | no disponible | Apache 2.0 | Si | Disponible en Hugging Face |
| Gemma 4 31B it (original de Google) | 31B | no disponible | Apache 2.0 | Si | Disponible en Hugging Face |

La comparativa se limita al modelo base y su version original, ya que no se dispone de datos de rendimiento del finetune ni de alternativas evaluadas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio indica un tamano de 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente subidos; conviene verificar antes de intentar su descarga.
- La model card no documenta el dataset de entrenamiento ni los hiperparametros, lo que impide evaluar sesgos introducidos por el finetune.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano, agravado por la ausencia de evaluaciones.
- Soporte limitado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No se especifican limitaciones de contexto, por lo que se desconoce la ventana efectiva del finetune.
- Aunque la licencia es Apache 2.0, el uso comercial deberia revisarse contra las condiciones del modelo base Gemma 4 de Google, que pueden imponer restricciones adicionales.
- Ausencia total de benchmarks y de informacion sobre tool calling o capacidades de agente, lo que desaconseja su uso en produccion sin una evaluacion previa propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatitolabs/gatita-z2
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
