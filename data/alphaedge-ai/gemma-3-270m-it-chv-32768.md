# alphaedge-ai/gemma-3-270m-it-chv-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-chv-32768` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, especializada en la lengua chuvasia (codigo ISO `cv`). El autor, `alphaedge-ai`, ha reducido el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, lo que reduce el numero de parametros totales de 268.098.176 a 121.297.536 (una reduccion del 54,76%) y el tamano del repositorio a 0,2 GB.

El objetivo es disponer de un modelo de generacion de texto conversacional muy ligero, con una huella de memoria mucho menor que el original, capaz de funcionar en entornos con recursos muy limitados y orientado a un unico idioma de bajos recursos. Es relevante porque demuestra como el trimming de vocabulario permite adaptar modelos pequenos a lenguas minoritarias sin reentrenar desde cero, a costa de perder cobertura en otros idiomas.

Al tratarse de una version derivada, hereda la arquitectura `gemma3_text` del modelo base y se distribuye en formato `safetensors` bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (heredada de google/gemma-3-270m-it) |
| Parametros totales | 121.297.536 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `base_model:quantized`) |
| Idiomas soportados | chuvasio (`cv`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a instrucciones. Sobre esa base no se ha realizado un reentrenamiento completo: la adaptacion consiste en una reduccion del vocabulario del tokenizador a 32.768 tokens mediante la tecnica de trimming, lo que elimina los tokens poco frecuentes en chuvasio y reduce proporcionalmente las matrices de embedding y de proyeccion de salida, responsables de la mayor parte de la reduccion de parametros.

El proceso de seleccion de tokens se realizo con 77.005 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento original del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta version derivada. La innovacion tecnica destacable es precisamente el trimming de vocabulario como metodo para especializar modelos pequenos en lenguas de bajos recursos con una huella de memoria reducida.

## Capacidades

- Generacion de texto conversacional en chuvasio, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento basico y generacion de texto general en el dominio de la lengua chuvasia.
- Capacidad multilingue muy limitada: el autor advierte que el modelo puede no funcionar bien en otros idiomas, ya que se eliminaron del vocabulario los tokens poco usados en el idioma seleccionado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los metadatos del Hub.

## Casos de uso

- Generacion de texto en chuvasio en entornos con recursos muy limitados: el modelo ocupa 0,2 GB en disco y 121 millones de parametros, por lo que puede ejecutarse en dispositivos de borde o en CPU para tareas de generacion de texto breve.
- Prototipado rapido de asistentes conversacionales en chuvasio: la plantilla de chat permite construir un chatbot basico con `transformers` en unas pocas lineas de codigo.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como caso de estudio reproducible de trimming de vocabulario aplicado a una lengua minoritaria, con el dataset de mineria documentado.
- Traduccion o reformulacion asistida de textos cortos en chuvasio: util como componente en pipelines de normalizacion o generacion de variantes de texto.
- Educacion y divulgacion: generacion de ejercicios o textos de apoyo en chuvasio en aplicaciones locales sin conexion.
- Evaluacion comparativa de tecnicas de compresion de vocabulario: permite medir el impacto del trimming en calidad frente al modelo original de 268 millones de parametros.
- Despliegue en entornos con restricciones de memoria (contenedores pequenos, microservicios): el reducido tamano del repositorio facilita la carga y el servicio mediante `text-generation-inference`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 121 millones de parametros en `safetensors`, la huella en precision completa es de aproximadamente 0,5 GB, y menor con cuantizacion.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU consumer de gama baja y para ejecucion en CPU.
- Cabe en GPU consumer: si, por su reducido numero de parametros (121 millones) y el tamano de repositorio de 0,2 GB.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (indicado en los tags) y endpoints compatibles del Hub. No se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-chv-32768 | 121.297.536 | 32.768 | no disponible | cv | Gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | multilingue | Gemma | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el trimmed reduce parametros un 54,76% y vocabulario un 87,50%, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- El modelo esta especializado en chuvasio y puede degradarse significativamente en otros idiomas por la eliminacion de tokens del vocabulario.
- Riesgo de alucinacion propio de un modelo de 121 millones de parametros; no se han publicado evaluaciones de calidad.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre sesgos conocidos.
- La licencia Gemma impone condiciones de uso (Gemma Terms of Use); es necesario revisarlas antes de un uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- Es una version derivada y podada: el rendimiento puede diferir del modelo original y no se garantiza paridad en tareas fuera del chuvasio.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, lo que limita su uso en pipelines avanzados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-chv-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
