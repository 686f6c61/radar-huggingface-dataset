# alphaedge-ai/gemma-3-1b-it-jpn-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-jpn-16384` es una version recortada (trimmed) del modelo `google/gemma-3-1b-it`, publicada por el usuario alphaedge-ai. El recorte consiste en reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens, eliminando aquellos que no son frecuentes en japones, lo que reduce el numero total de parametros un 28,31% (de 999.885.952 a 716.770.432) y el peso en memoria del modelo de forma proporcional.

El modelo mantiene la arquitectura original de Gemma 3 1B (transformer decoder-only con atencion por ventanas deslizantes) y esta orientado exclusivamente al idioma japones, ya que los tokens eliminados afectan a otros idiomas. Es relevante para escenarios de despliegue en entornos con recursos limitados donde se necesite un modelo conversacional en japones con menor huella de memoria que el original.

La reduccion de vocabulario se realizo mediante la tecnica de trimming documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens a conservar. El modelo se distribuye en formato safetensors y bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | japones (ja) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. No se ha realizado un reentrenamiento completo: la modificacion consiste en el recorte del vocabulario del tokenizador y de las matrices de embedding y de proyeccion de salida asociadas, pasando de 262.144 a 16.384 tokens (una reduccion del 93,75% en el tamano del vocabulario). Esta operacion elimina las filas y columnas correspondientes a los tokens descartados en las capas de embedding y en la cabeza de lenguaje.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada a conservar los tokens mas frecuentes en japones. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas especificas mas alla del propio proceso de trimming. El modelo base Gemma 3 1B fue entrenado por Google y su informe tecnico esta disponible en arXiv (2503.19786).

## Capacidades

- Generacion de texto conversacional en japones, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 1B, aunque degradados para idiomas distintos del japones por la reduccion de vocabulario.
- Soporte de conversaciones multi-turno mediante el formato de chat del tokenizador.
- Capacidad multilingue limitada: el modelo esta optimizado solo para japones; otros idiomas pueden verse afectados al haberse eliminado tokens poco frecuentes en japones.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno en japones con una huella de memoria reducida, adecuado para despliegues en servidores modestos o en el borde.
- Generacion de texto en japones en entornos con recursos limitados: al tener un 28,31% menos de parametros que el original, cabe en GPUs de consumo y permite inferencia local para tareas de redaccion y resumen en japones.
- Prototipado rapido de asistentes conversacionales en japones: su tamano reducido y su formato safetensors compatible con transformers facilitan la carga y las pruebas en notebooks o entornos de desarrollo.
- Clasificacion y etiquetado de texto en japones: puede usarse como base para tareas de generacion condicionada (resumen, extraccion, reescritura) en japones con menor coste de inferencia.
- Despliegue en produccion con TGI o endpoints compatibles: el modelo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, lo que facilita su integracion en infraestructuras de serving estandar.
- Educacion e investigacion sobre trimming de vocabularios: sirve como ejemplo practico de reduccion de vocabulario para un idioma concreto y de su impacto en el tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 716.770.432 parametros; en fp16/bf16 ocupa aproximadamente 1,4 GB de pesos, y en cuantizacion de 8 bits o 4 bits se reduce a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; GPUs de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (etiqueta `text-generation-inference`), y endpoints compatibles; no se documentan instrucciones especificas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-jpn-16384 | 716.770.432 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face (segun trimming) |

La comparativa principal es con el modelo base `google/gemma-3-1b-it`: el modelo trimmed reduce un 28,31% los parametros y un 93,75% el vocabulario, a cambio de perder cobertura en idiomas distintos del japones. No se dispone de datos de benchmarks comparativos para cuantificar la perdida de rendimiento.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para japones; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens poco frecuentes en japones.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 1B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No se han publicado benchmarks que verifiquen el rendimiento tras el trimming; la model card indica que "deberia comportarse de forma similar" al original, pero no lo cuantifica.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- La longitud de contexto no esta documentada en la informacion proporcionada; debe verificarse en el modelo base antes de usarlo en tareas que requieran ventanas largas.
- El modelo tiene pocas descargas (68) y 0 likes en el momento de la consulta, lo que sugiere una validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-jpn-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
