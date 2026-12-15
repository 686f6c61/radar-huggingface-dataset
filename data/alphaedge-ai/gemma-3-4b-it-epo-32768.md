# alphaedge-ai/gemma-3-4b-it-epo-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-epo-32768` es una version podada (*trimmed*) del modelo multimodal `google/gemma-3-4b-it` de Google, especializada en esperanto y publicada por el usuario `alphaedge-ai`. La poda se ha realizado mediante reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero total de parametros del modelo de 4.300.079.472 a 3.712.713.072 (un 13,66% menos), con el objetivo de disminuir la huella de memoria en inferencia.

El modelo conserva la arquitectura y los pesos del Gemma 3 4B instruct original (transformer multimodal con capacidad image-text-to-text) pero con una matriz de embeddings y una capa de salida mas pequenas, ajustadas al subconjunto de tokens relevantes para esperanto. Se distribuye en formato safetensors con licencia Gemma y etiqueta de idioma `eo`. Su relevancia practica es acotada: es un experimento de eficiencia de vocabulario para un idioma de bajos recursos, con solo 91 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 3.712.713.072 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo 32768 del nombre alude al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en safetensors; la cuantizacion depende del runtime del usuario) |
| Idiomas soportados | Esperanto (eo) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,4 GB |
| Vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-3-4b-it |
| Libreria | transformers |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct de Google: un transformer denso con capacidades multimodales (image-text-to-text) y una ventana de contexto amplia en el modelo original (no se detalla en la informacion disponible para esta version podada). La modificacion respecto al original es exclusivamente de vocabulario: se han eliminado 229.376 entradas del tokenizador, conservando 32.768 tokens seleccionados para esperanto, lo que reduce proporcionalmente las matrices de embedding y la cabeza de salida.

La seleccion de tokens se realizo mediante el metodo *trimming* descrito en el blog de Hugging Face, usando como corpus de mineria 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion proporcionada si hubo reentrenamiento adicional, ajuste fino o etapas de RLHF/DPO tras la poda; la model card sugiere que el modelo podado "deberia comportarse de forma similar al original" con el vocabulario reducido, lo que apunta a una poda sin reentrenamiento significativo.

## Capacidades

- Generacion de texto conversacional en esperanto, con plantilla de chat (`apply_chat_template`) compatible con el formato instruct de Gemma.
- Razonamiento y generacion de codigo heredados del modelo base, aunque degradados para idiomas distintos del esperanto por la perdida de tokens.
- Capacidad multimodal image-text-to-text heredada del modelo base (etiquetado en el Hub), si bien la informacion proporcionada no detalla su comportamiento tras la poda.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a esperanto; la model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Modo *thinking*: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de contenido en esperanto: el modelo puede redactar articulos, resenas o respuestas conversacionales en esperanto con una huella de memoria un 13,66% menor que el Gemma 3 4B original, lo que facilita su despliegue en entornos con VRAM limitada.
- Chatbots y asistentes para la comunidad esperantista: integracion via `transformers` con `apply_chat_template` para conversaciones multi-turno en esperanto, aprovechando la licencia Gemma para uso comercial bajo sus terminos.
- Traduccion y adaptacion de contenidos hacia esperanto: el vocabulario podado cubre los tokens mas frecuentes del idioma, por lo que es adecuado para tareas de reescritura y normalizacion de textos en esperanto.
- Investigacion sobre poda de vocabulario: sirve como caso de estudio reproducible del metodo *trimming* (dataset `lbourdois/fineweb-2-trimming`, 200.000 textos) para comparar el impacto de reducir el vocabulario en un modelo multimodal de 4B.
- Prototipado en CPU o GPU de gama media: al reducir el repositorio a 7,4 GB en safetensors, el modelo es mas facil de cargar en memorias de 16 GB con cuantizacion de 8 bits o 4 bits mediante `bitsandbytes` o `llama.cpp` (conversion previa a GGUF).
- Evaluacion comparativa de eficiencia: util para medir la relacion entre tamano de vocabulario y calidad de generacion en un idioma de bajos recursos, comparando contra `google/gemma-3-4b-it` sin podar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros, en FP16 se requieren aproximadamente 7,4 GB solo de pesos, mas overhead de activaciones y cache KV. Con cuantizacion de 8 bits, en torno a 4 GB; con 4 bits, en torno a 2-2,5 GB.
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, encaja en GPUs consumer como RTX 3090, RTX 4090 (24 GB) en FP16 con margen, y en GPUs de 16 GB (RTX 4060 Ti, RTX 4080) con cuantizacion de 8 bits.
- Cabe en GPU consumer: si, con cuantizacion en GPUs de 16 GB o superiores; en FP16 completo requiere al menos 16 GB de VRAM.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card con `AutoModelForCausalLM` y `device_map="auto"`), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub), y `endpoints_compatible` para despliegue gestionado. No se mencionan conversiones a GGUF ni soporte de Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-epo-32768 | 3.712.713.072 | 32.768 | eo | Gemma | Hugging Face (91 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | Multilingue | Gemma | Hugging Face (modelo base oficial) |
| Otros modelos podados para idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo base es el tamano (13,66% menor) y el vocabulario (87,50% menor), a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar calidad entre ambos.

## Limitaciones y advertencias

- El modelo esta especializado en esperanto; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta version podada; al no haber datos de reentrenamiento, la calidad puede degradarse respecto al modelo base en tareas que requieran tokens fuera del vocabulario conservado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Gemma 3, que no se documentan en esta ficha.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos para uso comercial.
- El sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de contexto de 32K tokens sin verificacion adicional.
- El modelo tiene un uso muy bajo (91 descargas, 0 likes) y no cuenta con evaluaciones de terceros; para produccion se recomienda validar su calidad frente al modelo base.
- La informacion proporcionada no detalla el comportamiento multimodal tras la poda, por lo que no debe asumirse que las capacidades de vision se mantengan intactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-epo-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de introduccion al metodo trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
