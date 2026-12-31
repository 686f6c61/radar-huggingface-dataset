# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-A-1ep-470350

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Context-A-1ep-470350 es un ajuste fino (SFT) del modelo fundacional Qwen/Qwen3.5-4B publicado por el usuario jungwook2358 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a tareas de interaccion con entorno visual, donde el modelo genera coordenadas UV en espacio de imagen para puntos previamente reportados, siguiendo el formato de respuesta original de "HexaShell".

El ajuste se realizo durante una unica epoca sobre 1.717 demostraciones exitosas que suman 13.183 turnos y 412 actualizaciones de pesos, manteniendo congelados el codificador visual y el merger. La aumentacion de contexto se aplica externamente en inferencia, tomando como referencia fija la camara inicial. El autor no reclama puntuaciones de rollout.

Su relevancia es limitada pero concreta: es un ejemplo de especializacion de un modelo de 4.539 millones de parametros para tareas de localizacion visual y seguimiento de instrucciones conversacionales, con licencia Apache 2.0 y pesos en formato transformers/safetensors. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se publican datos de benchmarks ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal image-text-to-text de 4.539 millones de parametros. El ajuste fino se realizo con aprendizaje supervisado (SFT) sobre 1.717 demostraciones exitosas, que abarcan 13.183 turnos conversacionales y 412 pasos de actualizacion de pesos, durante una sola epoca. Durante el entrenamiento se congelaron el codificador visual y el merger, de modo que solo se actualizaron los componentes de lenguaje.

La especializacion consiste en emitir coordenadas UV en espacio de imagen para puntos reportados con anterioridad, respetando el formato de respuesta HexaShell. La aumentacion de contexto no forma parte del modelo entrenado: se aplica de forma externa en el momento de la inferencia y utiliza la camara inicial como referencia fija. El autor declara explicitamente que no se reclaman puntuaciones de rollout, y no se documentan datos sobre composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto).
- Localizacion visual: generacion de coordenadas UV en espacio de imagen para puntos previamente reportados.
- Seguimiento de formato de respuesta especifico ("HexaShell response format").
- Razonamiento multi-turno dentro de conversaciones con historial (13.183 turnos en el conjunto de entrenamiento).
- Capacidad de contexto aumentado aplicada externamente en inferencia, con la camara inicial como referencia.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni idiomas especificos.

## Casos de uso

- Anotacion visual asistida: dado un punto reportado previamente en una imagen, el modelo devuelve sus coordenadas UV para pipelines de etiquetado o verificacion geometrica.
- Interaccion con entornos simulados: en tareas de navegacion o manipulacion donde la camara inicial es referencia fija, el modelo puede mapear puntos entre vistas mediante la aumentacion de contexto externa.
- Automatizacion de flujos de vision por computador: integrado como paso intermedio que traduce instrucciones en lenguaje natural a coordenadas en espacio de imagen.
- Prototipado de asistentes conversacionales con entrada de imagen: gracias a su base Qwen3.5-4B y formato transformers, se puede desplegar con la libreria `transformers` para dialogos multi-turno.
- Evaluacion de tecnicas de SFT ligero: al congelar codificador visual y merger, sirve como referencia reproducible para estudiar el efecto de ajustar solo el componente de lenguaje con 412 actualizaciones.
- Investigacion sobre aumentacion de contexto externa: permite comparar el rendimiento de la aumentacion aplicada en inferencia frente a entrenamiento con contexto extendido, usando la camara inicial como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9,1 GB solo de pesos, mas overhead de activaciones y del codificador visual; el tamano del repositorio es de 9,1 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5 GB de pesos; con 4 bits, en torno a 2,5-3 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion; una RTX 4090 (24 GB) es suficiente en bf16 para inferencia de un solo usuario.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada en la model card); no se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, aunque el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Context-A-1ep-470350 | 4.539 M | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente al modelo base.
- El autor declara explicitamente que no se reclaman puntuaciones de rollout; el comportamiento en entornos reales no esta validado.
- La aumentacion de contexto es externa y depende de la camara inicial como referencia fija; cambiar esa referencia o el esquema de aumentacion puede degradar la salida.
- Se desconoce la longitud de contexto soportada y los idiomas cubiertos.
- Riesgo de alucinacion en coordenadas UV: al ser un ajuste sobre 1.717 demostraciones y una sola epoca, la generalizacion a escenas o puntos no vistos es incierta.
- Sesgos conocidos: no documentados por el autor; al heredar la base Qwen3.5-4B, puede arrastrar los sesgos del modelo fundacional.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El tamaño del repositorio (9,1 GB) es superior al de los pesos en bf16 esperados para 4,5B, lo que sugiere pesos duplicados o en mayor precision; conviene revisar los ficheros antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-A-1ep-470350
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
