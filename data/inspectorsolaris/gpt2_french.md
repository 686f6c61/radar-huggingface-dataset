# inspectorsolaris/gpt2_french

## Resumen

`inspectorsolaris/gpt2_french` es una adaptación al francés de GPT-2 small, publicada por el usuario inspectorsolaris en marzo de 2022 y entrenada sobre un corpus de subtítulos en francés. Se trata de un checkpoint de la primera etapa de un proyecto de adaptación lingüística, cuyo objetivo era dotar a GPT-2 de capacidad de generación de texto en francés mediante un ajuste sobre datos conversacionales y de subtítulos. El modelo emplea la arquitectura transformer causal estándar de GPT-2 small, con 137.022.720 parámetros totales (124M nominales), 12 capas y 12 cabezas de atención.

El modelo es relevante únicamente como objeto de estudio histórico y como ejemplo de adaptación temprana de GPT-2 a una lengua distinta del inglés, no como herramienta de producción. La propia model card documenta que el checkpoint de subtítulos obtuvo un rendimiento inferior al GPT-2 original de OpenAI en la métrica de bits por byte sobre FLORES-200 francés (2.562 frente a 2.123), y que una etapa posterior entrenada sobre datos de Reddit alcanzó 1.387. La ventana de contexto es de 1.024 tokens y el vocabulario es el estándar de GPT-2.

La información pública sobre el proceso de entrenamiento es muy limitada: no se documentan la revisión de partida, el dataset exacto, el preprocesado, las particiones ni la receta completa. El repositorio incluye pesos en safetensors y el modelo es compatible con la librería transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), GPT-2 small |
| Parametros totales | 137.022.720 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers/llama.cpp no documentada por el autor) |
| Idiomas soportados | francés (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 small: 12 capas de transformer con 12 cabezas de atención, embeddings de tokens y posiciones de tamaño estándar, y un vocabulario token-a-ID idéntico al de GPT-2. La model card indica que los valores muestreados de los pesos difieren del checkpoint público de OpenAI, lo que confirma que hubo un ajuste sobre los pesos originales, aunque no se especifica si el entrenamiento partió de GPT-2 preentrenado o de una inicialización distinta.

El entrenamiento se realizó sobre un corpus de subtítulos en francés, presumiblemente en mayo de 2021 según la cronología de commits. No se documentan el número de tokens, la composición del dataset, las particiones ni si hubo fases de RLHF o DPO (poco probable dado el tamaño y la época). La model card reconoce explícitamente que la receta de entrenamiento completa no está documentada en el repositorio público. No se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en francés mediante completado autoregresivo.
- Continuación de prompts cortos, con resultados breves y en ocasiones repetitivos según la propia model card.
- Generación de diálogo y texto conversacional derivado del corpus de subtítulos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al francés; no se documenta soporte de otras lenguas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Estudio histórico de adaptaciones tempranas de GPT-2 a lenguas no inglesas: el checkpoint permite analizar cómo se comportaba el ajuste sobre subtítulos frente al GPT-2 original en métricas como bits por byte.
- Investigación sobre degradación de modelos pequeños en lenguas distintas del inglés: útil para comparar curvas de perplejidad y calidad de generación en FLORES-200 francés.
- Generación de texto exploratoria en francés con fines educativos: sirve para demostrar el funcionamiento de un modelo causal pequeño en un entorno controlado con `transformers`.
- Reproducción de experimentos de evaluación: la model card incluye la receta de evaluación (continuación tras las dos primeras palabras de 256 frases de FLORES-200) y permite replicar el cálculo de bits por byte.
- Pruebas de integración de pipelines de `text-generation-inference` con modelos pequeños y ligeros.
- Docencia sobre limitaciones de los modelos de lenguaje: el checkpoint ilustra de forma concreta problemas de repetición, continuaciones truncadas y falta de validación de seguridad.

## Benchmarks y rendimiento

| Checkpoint | FLORES-200 francés, bits por byte (menor es mejor) |
|---|---:|
| OpenAI GPT-2 | 2,123 |
| **Subtitles checkpoint (este modelo)** | **2,562** |
| Reddit checkpoint (`gpt2_french_pre_trained`) | 1,387 |

La model card reporta además una perplejidad archivada de 3,4037 obtenida sobre una partición y procedimiento no documentados, por lo que no es comparable de forma fiable. En la evaluación retrospectiva sobre FLORES-200, este checkpoint quedó por debajo del GPT-2 original de OpenAI.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 550 MB para los pesos, más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16: aproximadamente 275 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en sistemas embebidos con suficiente memoria.
- Opciones de despliegue: `transformers` (con `AutoModelForCausalLM`), `text-generation-inference` (el modelo está etiquetado como `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque el autor no documenta esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FLORES-200 fr (bits/byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `inspectorsolaris/gpt2_french` (este) | 137M | 1.024 | 2,562 | no disponible | Hugging Face |
| OpenAI GPT-2 | 124M | 1.024 | 2,123 | MIT (según el repositorio original) | Hugging Face |
| `inspectorsolaris/gpt2_french_pre_trained` | 137M (estimado, misma arquitectura) | 1.024 | 1,387 | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (adaptaciones de GPT-2 a francés) en la documentación proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al GPT-2 original en la evaluación de FLORES-200 francés (2,562 frente a 2,123 bits por byte).
- La model card advierte de que las salidas pueden ser cortas, repetitivas, inexactas o inapropiadas.
- No se ha realizado ninguna evaluación de seguridad ni validación para producción.
- El corpus de subtítulos puede introducir sesgos de registro coloquial, diálogo y contenido potencialmente inapropiado.
- La receta de entrenamiento, el dataset y las particiones no están documentados, lo que impide reproducir el entrenamiento.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial.
- La ventana de contexto es de solo 1.024 tokens, insuficiente para tareas de contexto largo.
- El modelo está limitado al francés y no se documenta soporte de otras lenguas.
- Riesgo elevado de alucinación y de continuaciones sin sentido, especialmente en prompts fuera del dominio de subtítulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspectorsolaris/gpt2_french
- Configuración del modelo: https://huggingface.co/inspectorsolaris/gpt2_french/blob/main/config.json
- Historial de commits: https://huggingface.co/inspectorsolaris/gpt2_french/commits/main
- Resultados de evaluación archivados: https://huggingface.co/inspectorsolaris/gpt2_french/blob/main/eval_results.txt
- Checkpoint de la etapa Reddit: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained
- GPT-2 original de OpenAI: https://huggingface.co/openai-community/gpt2
- Dataset FLORES-200 (texto de test francés): https://huggingface.co/datasets/DGME/FLORES-200/blob/8a8758a392e429432f6e95fcac1445550a4d3ccd/devtest/fra_Latn.devtest
