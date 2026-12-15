# alphaedge-ai/gemma-3-270m-it-sna-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-sna-16384` es una version reducida del modelo `google/gemma-3-270m-it` de Google, obtenida mediante la tecnica de *trimming* de vocabulario y optimizada para el idioma shona (codigo ISO `sn`). El proceso recorta el vocabulario original de 262.144 tokens a 16.384, lo que reduce el numero de parametros del modelo de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a unos 0,2 GB.

El modelo es relevante porque demuestra una via practica para adaptar un LLM pequeno a un idioma de bajos recursos sin reentrenar los pesos del transformer: solo se eliminan los tokens del vocabulario poco frecuentes en el corpus objetivo y se recortan las matrices de embeddings y de proyeccion de salida en consecuencia. El resultado es un modelo conversacional de generacion de texto que conserva la arquitectura Gemma 3 y la licencia Gemma, pero con una huella de memoria muy inferior.

La reduccion de vocabulario implica que el modelo puede degradarse fuera del shona, ya que los tokens eliminados no pueden representarse. El autor lo advierte explicitamente en la model card. La ficha se basa unicamente en los metadatos y la model card publicados en el Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`), derivada de `google/gemma-3-270m-it` |
| Parametros totales | 110.811.776 (original: 268.098.176) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | shona (`sn`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`, `torch_dtype="auto"`) |
| Tamano del vocabulario | 16.384 tokens (original: 262.144; reduccion del 93,75%) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `google/gemma-3-270m-it` (relacion: quantized) |
| Dataset de minado | `lbourdois/fineweb-2-trimming` (80.003 textos) |
| Descargas / likes | 40 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, en su variante de 270 millones de parametros y ajuste instructivo (`-it`). No se ha reentrenado: el autor aplica el metodo de *trimming* descrito en el blog de Hugging Face "Introduction to Trimming", que consiste en minar los tokens mas frecuentes de un corpus del idioma objetivo (aqui 80.003 textos de `lbourdois/fineweb-2-trimming`) y eliminar del vocabulario del tokenizador todos los tokens fuera de ese conjunto, fijando el vocabulario final en 16.384 tokens.

Tras el recorte, las matrices de embedding de entrada y la capa de proyeccion de salida se reducen a las filas y columnas correspondientes a los tokens conservados, lo que explica la caida de parametros de 268.098.176 a 110.811.776. El resto de pesos del transformer se mantiene intacto. No se documentan datos sobre el numero de tokens de entrenamiento original, la composicion del dataset de Gemma 3, ni si hubo RLHF o DPO; esa informacion corresponde al informe tecnico de Gemma 3 (arXiv:2503.19786) y no se reproduce en esta ficha. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la model card.

## Capacidades

- Generacion de texto conversacional en shona, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del ajuste instructivo del modelo base, sujetos a la perdida de calidad por el recorte de vocabulario.
- Generacion de codigo y matematicas: capacidad heredada del base, pero no evaluada ni documentada para este modelo recortado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al shona; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma objetivo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; el tag `gemma3_text` indica que se trata de la parte textual.

## Casos de uso

- Generacion de texto en shona para aplicaciones de bajo coste: el modelo ocupa unos 0,2 GB en safetensors y 110,8 millones de parametros, por lo que puede ejecutarse en CPU o en GPU de gama baja para tareas de redaccion, resumen o respuesta a preguntas en shona.
- Chatbot conversacional en shona: la plantilla de chat y el ajuste instructivo permiten gestionar dialogos multi-turno con `apply_chat_template`; la longitud de contexto no esta documentada, por lo que habria que validarla antes de desplegar conversaciones largas.
- Prototipado rapido de aplicaciones en idiomas de bajos recursos: sirve como punto de partida para evaluar si el trimming de vocabulario es suficiente para un caso de uso concreto antes de invertir en fine-tuning completo.
- Educacion y divulgacion en shona: generacion de explicaciones, ejercicios o material didactico a partir de prompts en shona, con la ventaja de un despliegue ligero en entornos con recursos limitados.
- Investigacion sobre trimming de vocabulario: el modelo es un caso reproducible (dataset `lbourdois/fineweb-2-trimming`, 80.003 textos, vocabulario de 16.384 tokens) para estudiar el compromiso entre tamano del vocabulario y calidad en idiomas de bajos recursos.
- Despliegue en entornos embebidos o edge: con 110,8 millones de parametros y pesos safetensors de 0,2 GB, es candidato para inferencia local en dispositivos con poca memoria, siempre que se valide la calidad en shona.
- Integracion en pipelines de `transformers` y text-generation-inference: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con infraestructura de despliegue estandar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas especificas de shona.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110,8 millones de parametros en safetensors (0,2 GB), la inferencia en precision completa ronda los 0,4-0,5 GB de memoria, y en cuantizacion de 8 o 4 bits seria aun menor. Estos calculos son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (0,2 GB en safetensors).
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` y endpoints compatibles (segun los tags del Hub). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-sna-16384` | 110.811.776 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (40 descargas) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos recortados de la serie trimming | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base `google/gemma-3-270m-it`: el recortado tiene un 58,67% menos de parametros y un 93,75% menos de vocabulario, a cambio de perder cobertura fuera del shona. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- El rendimiento fuera del shona puede degradarse gravemente: los tokens no frecuentes en el idioma objetivo se eliminaron del vocabulario y no pueden representarse.
- No hay benchmarks publicados que respalden la afirmacion del autor de que el modelo "deberia comportarse de forma similar al original" en shona; es una expectativa, no un resultado medido.
- Riesgo de alucinacion: inherente a un modelo de 110,8 millones de parametros ajustado para instrucciones; no se documenta ninguna mitigacion.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Longitud de contexto: no disponible; no se debe asumir la del modelo base sin verificarla.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Hay que revisar los terminos antes de uso comercial.
- El modelo es una derivacion no oficial de Google; la calidad del recorte depende del corpus de minado (80.003 textos) y puede no cubrir dominios especializados en shona.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, etc.), lo que limita el despliegue en herramientas que no usen `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-sna-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
