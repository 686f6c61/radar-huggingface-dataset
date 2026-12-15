# alphaedge-ai/gemma-3-1b-it-jav-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-jav-16384` es una variante podada (*trimmed*) de `google/gemma-3-1b-it`, adaptada al javanés mediante la reducción del vocabulario del tokenizador de 262.144 a 16.384 tokens. El autor, `alphaedge-ai`, aplica la técnica de *trimming* descrita en el blog de Hugging Face: se eliminan del vocabulario los tokens poco frecuentes en el idioma objetivo y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida, con lo que el modelo pasa de 999.885.952 a 716.770.432 parámetros (un 28,31 % menos).

El resultado es un modelo de generación de texto conversacional de 1B de parámetros con una huella de memoria notablemente menor, pensado para despliegues en javanés donde el vocabulario completo de Gemma 3 resulta innecesario. Es relevante porque demuestra una vía práctica de especialización lingüística de sub-1B sin reentrenamiento completo: solo se recorta el vocabulario y se mantienen los pesos del modelo base.

La información disponible corresponde a los metadatos del Hub y a la model card del autor; no se han publicado detalles adicionales sobre el proceso de *trimming* más allá de los 172.668 textos usados para el minado del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (`gemma3_text`), transformer decoder-only |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF) |
| Idiomas soportados | javanés (`jv`); el autor advierte que puede no rendir bien en otros idiomas |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B instruct, un transformer decoder-only con atención por ventanas deslizantes y atención global intercalada, según el informe técnico de Gemma 3 (arXiv:2503.19786). No se ha realizado un reentrenamiento del modelo: la adaptación consiste en reducir el vocabulario del tokenizador a 16.384 tokens (una reducción del 93,75 %) y recortar en consecuencia las matrices de embeddings y de proyección de salida, lo que explica la reducción de parámetros del 28,31 %.

El vocabulario se seleccionó mediante minado sobre 172.668 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, orientado al javanés. El autor no documenta ajuste fino posterior, RLHF ni DPO adicionales; el modelo conserva el comportamiento instruct del modelo base dentro del vocabulario reducido. El proceso de *trimming* está documentado en el blog de Hugging Face citado en la model card.

## Capacidades

- Generación de texto conversacional en javanés, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 instruct.
- Razonamiento y respuesta a instrucciones dentro del dominio del vocabulario recortado.
- Capacidades multilingües limitadas: el autor advierte explícitamente de que el rendimiento en otros idiomas puede degradarse porque se han eliminado tokens poco frecuentes en javanés.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, según los tags del Hub.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think); el modelo base Gemma 3 1B es multimodal en su versión completa, pero esta variante se publica como `gemma3_text` y solo para texto.

## Casos de uso

- Generación de texto en javanés en entornos con memoria limitada: el modelo ocupa 1,4 GB en safetensors y 716M de parámetros, por lo que puede cargarse en GPUs de gama media o incluso en CPU con cuantización, sirviendo como alternativa ligera a Gemma 3 1B completo para prompts en javanés.
- Chatbots conversacionales en javanés: la plantilla de chat y el ajuste instruct permiten gestionar diálogos multi-turno; la ventana de contexto debe verificarse en la configuración del modelo base, ya que la model card no la especifica.
- Clasificación y etiquetado de texto javanés: el modelo puede usarse para tareas de generación condicionada (resumen, reescritura, extracción) en corpus javanés, aprovechando que el vocabulario está optimizado para ese idioma.
- Prototipado rápido en investigación: al reducir el vocabulario a 16.384 tokens, las matrices de embeddings y de salida son mucho más pequeñas, lo que acelera la carga y reduce el consumo de memoria en experimentos de NLP para lenguas de Indonesia.
- Despliegue en dispositivos con recursos restringidos: la reducción del 28,31 % en parámetros facilita la inferencia en GPUs consumer o en entornos edge, siempre que el caso de uso sea exclusivamente javanés.
- Evaluación comparativa de técnicas de *trimming*: el modelo sirve como referencia reproducible para estudiar el impacto de la poda de vocabulario en el rendimiento de un modelo instruct de 1B, dado que el autor documenta el dataset de minado y el método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 716M de parámetros en fp16 se estiman aproximadamente 1,4-1,5 GB solo de pesos, más memoria para el contexto y el tokenizador. En cuantización de 8 bits o 4 bits el requisito bajaría a menos de 1 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: no documentadas por el autor; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, así como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de 1,4 GB del repo.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), `text-generation-inference` y endpoints compatibles según los tags del Hub; no se documentan conversiones a GGUF, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-jav-16384` | 716.770.432 | no disponible | javanés | Gemma Terms of Use | Hugging Face (64 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | no disponible en la informacion proporcionada | multilingüe (Gemma 3) | Gemma Terms of Use | Hugging Face (modelo base) |
| `lbourdois/fineweb-2-trimming` | no es un modelo, es el dataset de minado | no aplica | javanés (dataset) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el modelo podado y el original en la información proporcionada; el autor afirma que el modelo podado «debería rendir de forma similar al original» con 16.384 tokens, pero no aporta métricas.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del javanés puede degradarse notablemente, porque los tokens poco frecuentes en javanés se eliminaron del vocabulario.
- Riesgo de alucinación propio de un modelo de 1B de parámetros; no se han publicado evaluaciones de fiabilidad.
- La model card no especifica la longitud de contexto efectiva tras el *trimming*; debe verificarse en la configuración del modelo antes de usarlo en producción con contextos largos.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google; el modelo no está afiliado ni respaldado por Google.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) en el repo; el despliegue en entornos sin GPU requeriría conversión propia.
- El modelo tiene muy poca tracción en el Hub (64 descargas, 0 likes) y no se han publicado benchmarks ni evaluaciones independientes.
- Al derivar de un modelo instruct, hereda los sesgos y comportamientos del modelo base, que no se documentan en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-jav-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
