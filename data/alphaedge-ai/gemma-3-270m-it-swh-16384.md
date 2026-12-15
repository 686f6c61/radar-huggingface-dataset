# alphaedge-ai/gemma-3-270m-it-swh-16384

## Resumen

`gemma-3-270m-it-swh-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`. La poda reduce el vocabulario original de 262.144 tokens a 16.384 tokens, seleccionados especificamente para el idioma suajili (swh) mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 58,67% mas pequeno en numero de parametros (110.811.776 frente a 268.098.176) y con un espacio de vocabulario un 93,75% menor.

El modelo conserva la arquitectura y los pesos del Gemma 3 270M instruct original, pero con una matriz de embeddings y una cabeza de salida recortadas a los tokens mas relevantes para suajili. Esto reduce el peso en disco a unos 0,2 GB y el coste de inferencia, a cambio de perder capacidad para idiomas distintos del suajili. Es relevante para despliegues en entornos con recursos muy limitados (edge, movil, CPU) que solo necesitan generacion de texto conversacional en suajili.

El modelo se distribuye en formato safetensors para `transformers`, con pipeline `text-generation`, y esta sujeto a los Gemma Terms of Use. No esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | suajili (swh) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Tamano de vocabulario | 16.384 tokens (original: 262.144) |
| Modelo base | google/gemma-3-270m-it |
| Dataset de mineria | lbourdois/fineweb-2-trimming (200.000 textos) |
| Reduccion de parametros | 58,67% respecto al original |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 (variante de solo texto, `gemma3_text`). No se ha reentrenado: la modificacion consiste en una poda de vocabulario (trimming) que elimina los tokens poco frecuentes en suajili y reindexa los embeddings de entrada y la cabeza de salida. El vocabulario final tiene 16.384 tokens, lo que reduce drasticamente el numero de parametros asociados a la capa de embeddings y a la proyeccion final.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas usados en suajili. El proceso de trimming esta documentado en el blog de Hugging Face "Introduction to Trimming". No se dispone de informacion sobre el numero de tokens de entrenamiento original del Gemma 3 270M, la composicion del dataset de preentrenamiento ni si hubo RLHF o DPO en la fase instruct; esos datos corresponden al modelo base de Google y no se detallan en la model card proporcionada. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en suajili, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instruct original, limitadas al vocabulario de 16.384 tokens.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Gemma.
- Capacidad multilingue muy restringida: solo suajili; los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Generacion de texto en suajili en dispositivos edge: el modelo ocupa unos 0,2 GB en disco y 110,8 M de parametros, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto conversacional en suajili.
- Asistentes conversacionales locales en suajili: con la plantilla de chat de Gemma y una ventana de contexto (no documentada), puede gestionar conversaciones multi-turno en entornos sin conexion o con privacidad estricta.
- Prototipado rapido de aplicaciones NLP en suajili: al ser un modelo pequeno y compatible con `transformers` y TGI, sirve para validar pipelines de generacion antes de escalar a modelos mayores.
- Educacion y divulgacion en suajili: generacion de respuestas y material textual en suajili con un coste computacional minimo, adecuado para aulas o entornos con hardware limitado.
- Filtrado y etiquetado de texto en suajili: clasificacion o generacion de resumenes breves en suajili en pipelines de procesamiento por lotes, gracias a su bajo coste de inferencia.
- Despliegue en endpoints compatibles con TGI: el tag `endpoints_compatible` y `text-generation-inference` permite servirlo como API de generacion de texto en infraestructura gestionada.
- Investigacion sobre trimming de vocabulario: el modelo sirve como caso de estudio reproducible del metodo de trimming aplicado a un idioma de bajos recursos como el suajili.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia rendir de forma similar al original" para suajili, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (110,8 M de parametros en fp32 equivalen a unos 0,44 GB de pesos, mas overhead de activaciones); en fp16/bf16, alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se documentan otros formatos (GGUF, Ollama, vLLM) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-swh-16384 | 110.811.776 | 16.384 | no disponible | suajili | gemma |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | multilingue | gemma |
| Otros modelos podados de la familia trimming | no disponible | variable | no disponible | segun idioma | segun modelo base |

La comparativa principal es con el modelo base `google/gemma-3-270m-it`: el podado reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento. No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria y tamano.

## Limitaciones y advertencias

- Cobertura linguistica restringida: solo suajili; los tokens de otros idiomas fueron eliminados, por lo que el rendimiento en otros idiomas sera deficiente.
- Riesgo de alucinacion: al ser un modelo de 110,8 M de parametros, la generacion puede contener errores factuales; no hay datos de evaluacion que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, pero al derivar de Gemma 3 hereda los del modelo base.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y redistribucion.
- No esta afiliado ni respaldado por Google.
- Longitud de contexto no documentada en la informacion proporcionada; conviene verificarla antes de usarlo en produccion con contextos largos.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- El modelo tiene 15 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-swh-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
