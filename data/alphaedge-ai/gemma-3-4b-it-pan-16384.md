# alphaedge-ai/gemma-3-4b-it-pan-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-pan-16384` es una version recortada (trimmed) del modelo `google/gemma-3-4b-it`, optimizada especificamente para el idioma punyabi (codigo ISO `pa`). El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 262.144 tokens a 16.384 tokens, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros un 14,63%, de 4.300.079.472 a 3.670.770.032.

El modelo lo publica el usuario `alphaedge-ai` y deriva del Gemma 3 4B instruct de Google, por lo que hereda su arquitectura y su licencia Gemma. La motivacion es clara: un vocabulario mucho mas pequeno implica matrices de embeddings y de proyeccion de salida mas ligeras, con una huella de memoria menor y, en teoria, un rendimiento equivalente para el idioma objetivo. El precio a pagar es que los tokens eliminados degradan la calidad en otros idiomas.

Es relevante ahora porque ejemplifica una tecnica de compresion barata y reproducible (trimming) aplicada a un modelo multimodal pequeno, util para despliegues en el borde o en entornos con VRAM limitada donde solo se necesita un idioma concreto. El repositorio ocupa 7,3 GB y el modelo se distribuye en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (modelo base: `google/gemma-3-4b-it`) |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 7,3 GB |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text en los tags del Hub) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un derivado por recorte de vocabulario (trimming) de `google/gemma-3-4b-it`. La arquitectura subyacente es la de Gemma 3 4B, un transformer decoder-only con capacidades multimodales (el pipeline del Hub incluye la etiqueta `image-text-to-text`, coherente con la naturaleza multimodal de Gemma 3). El proceso de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y ajusta en consecuencia las matrices de embedding y la capa de proyeccion de salida, lo que explica la reduccion de 629.309.440 parametros.

Para seleccionar que tokens conservar se utilizo el conjunto de datos `lbourdois/fineweb-2-trimming`, con 26.653 textos empleados para el minado (mining) de frecuencias. No se indica en la informacion disponible si hubo reentrenamiento posterior de las capas restantes, ni datos sobre el numero de tokens de entrenamiento original, composicion del dataset, RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio metodo de trimming, descrito en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Generacion de texto conversacional en punyabi, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 instruct.
- Capacidades multimodales potenciales (etiqueta `image-text-to-text` en el Hub), aunque la model card solo documenta uso de generacion de texto.
- Razonamiento y generacion de codigo: heredadas del modelo base, pero degradadas fuera del punyabi por la eliminacion de tokens.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al punyabi; el autor advierte explicitamente de que el rendimiento en otros idiomas puede ser deficiente.
- Modo de razonamiento extendido (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Atencion al cliente en punyabi: el modelo puede gestionar conversaciones multi-turno en punyabi con una huella de memoria reducida, lo que abarata el despliegue en infraestructura propia para un unico idioma.
- Despliegue en el borde o en GPU de consumo: al recortar un 14,63% los parametros y reducir drasticamente el vocabulario, el modelo cabe con mas holgura en GPUs de gama media para inferencia local en punyabi.
- Generacion de contenido en punyabi: redaccion de articulos, resumenes y respuestas en un unico idioma donde no se necesita cobertura multilingue.
- Prototipado rapido de asistentes conversacionales: la carga con `AutoModelForCausalLM` y `AutoTokenizer` es directa y el modelo es compatible con `text-generation-inference` y endpoints del Hub.
- Fine-tuning especifico en punyabi: al tener un vocabulario mas pequeno, las matrices de embedding son mas ligeras, lo que reduce el coste de memoria de un ajuste fino posterior sobre datos en punyabi.
- Evaluacion de tecnicas de compresion: util como caso de estudio reproducible para medir el impacto del trimming en calidad frente al modelo original.
- Inferencia en entornos con VRAM limitada: la reduccion de parametros facilita ejecutar el modelo en GPUs con menos memoria que las necesarias para el Gemma 3 4B completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens, sin aportar metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.670.770.032 parametros, en fp16 rondaria los 7,3 GB de pesos, y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad y a un cuarto respectivamente (estimacion a partir del numero de parametros, no de datos publicados).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probable en GPUs con 8 GB o mas en cuantizacion, y en torno a 8-10 GB en fp16 (estimacion, no confirmada por el autor).
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` y endpoints compatibles (tags del Hub). No se documentan soportes de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-pan-16384` | 3.670.770.032 | 16.384 | no disponible | gemma | Hugging Face (41 descargas) |
| `google/gemma-3-4b-it` (original) | 4.300.079.472 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos trimmed de Gemma 3 4B | no disponible | no disponible | no disponible | gemma | no disponible |

La comparativa principal es frente al modelo base del que deriva: el recortado reduce parametros y vocabulario a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar rendimiento real entre ambos.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede rendir mal en idiomas distintos del punyabi, porque se eliminaron los tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: no documentado en la informacion disponible; heredado del modelo base, sin evaluacion especifica tras el recorte.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: al ser un modelo derivado y recortado, conviene validar su calidad en la tarea concreta antes de desplegarlo, ya que no se publican metricas de evaluacion.
- El repositorio tiene muy poca traccion (41 descargas, 0 likes) y no hay evidencia de mantenimiento o soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-pan-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
