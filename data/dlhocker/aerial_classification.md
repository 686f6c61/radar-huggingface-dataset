# dlhocker/aerial_classification

## Resumen

`dlhocker/aerial_classification` es un ajuste fino (SFT) del modelo `google/gemma-4-E2B-it`, publicado por el usuario dlhocker en Hugging Face. Segun el nombre del repositorio y las etiquetas, el objetivo declarado es la clasificacion de imagenes aereas, aunque la model card no documenta el conjunto de datos de entrenamiento ni las clases objetivo. El modelo se ha entrenado con la libreria TRL (version 1.14.1) sobre Transformers 5.12.1 y PyTorch 2.11.0.

El repositorio ocupa 55,0 GB, un tamano muy superior al esperado para un modelo de la familia E2B, lo que sugiere la presencia de multiples checkpoints o pesos duplicados en el repositorio. El modelo hereda la arquitectura, la ventana de contexto y las capacidades del modelo base de Google, pero no se ha publicado informacion sobre hiperparametros de entrenamiento, datos utilizados ni evaluacion de resultados.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni likes en el momento de la consulta, y sin metricas publicadas. Se documenta como referencia para quien quiera evaluar el ajuste o reproducir el pipeline SFT con TRL sobre Gemma 4 E2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E2B-it; detalles no disponibles) |
| Parametros totales | no disponible (el modelo base E2B sugiere ~2B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de `google/gemma-4-E2B-it` realizado con TRL 1.14.1. La model card no describe la arquitectura interna, el numero de capas, la dimension de atencion ni si el modelo base emplea mecanismos de atencion lineal o decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO adicional.

Las unicas innovaciones tecnicas verificables son las del pipeline de entrenamiento: uso de TRL para SFT, generacion automatica de la model card mediante `generated_from_trainer` y publicacion en formato safetensors compatible con la libreria `transformers` y con endpoints. La etiqueta `endpoints_compatible` indica que el repo puede desplegarse en Inference Endpoints de Hugging Face.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruct.
- Clasificacion de imagenes aereas: objetivo declarado por el nombre del repositorio, aunque no se documenta el esquema de clases ni el formato de entrada esperado.
- Soporte de chat multi-turno mediante la plantilla de conversacion del modelo base (la model card muestra un ejemplo con `pipeline("text-generation")` y mensajes con rol `user`).
- Capacidades multimodales: no confirmadas en la informacion disponible (el modelo base E2B de Gemma 4 podria ser multimodal, pero no se especifica).
- Tool calling y function calling: no documentado.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Clasificacion de imagenes aereas en pipelines de teledeteccion: el modelo se usaria como clasificador de recortes de imagen satelital o de dron, integrado en un flujo que pase descripciones o caracteristicas de la imagen al modelo y reciba una etiqueta. Es adecuado solo si se valida previamente el esquema de clases, que no esta documentado.
- Prototipado de asistentes conversacionales sobre Gemma 4 E2B: al ser un ajuste SFT ligero, sirve como punto de partida para experimentar con TRL y comparar el efecto del SFT frente al modelo base en tareas de dialogo.
- Evaluacion de pipelines SFT con TRL: el repo documenta versiones exactas de TRL, Transformers, PyTorch, Datasets y Tokenizers, lo que facilita reproducir el entorno de entrenamiento en experimentos academicos.
- Generacion de texto en entornos con recursos limitados: si el modelo base E2B ronda los 2B parametros, puede desplegarse en GPUs consumer con cuantizacion, aunque no se publican pesos cuantizados.
- Investigacion sobre ajuste fino de modelos pequenos para dominios especificos (vision aerea): util como caso de estudio de como un SFT sobre un modelo instruct generalista afecta al rendimiento en una tarea concreta.
- Despliegue en Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` permite subir el modelo a un endpoint gestionado para pruebas de inferencia sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de ~2B parametros en fp16 requiere aproximadamente 4-5 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; en int8 ~2-3 GB; en int4 ~1,5-2 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados.
- GPU recomendadas: no disponibles. Por tamano del modelo base, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A100 y H100.
- Cabe en GPU consumer: probablemente si, en GPUs con 8 GB o mas en cuantizacion int8/int4, siempre que se generen los pesos cuantizados (no publicados).
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`). vLLM, llama.cpp, Ollama y TGI no estan documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlhocker/aerial_classification | no disponible (~2B por modelo base) | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it | ~2B (E2B) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | modelo base oficial de Google |
| Ajustes SFT comunitarios de Gemma | variable | variable | sin benchmarks habituales | heredada del base | Hugging Face |

La comparativa se limita al modelo base y a ajustes comunitarios genericos, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se sabe que imagenes aereas se usaron, cuantas clases hay, ni como se evaluo el ajuste.
- Riesgo de alucinacion: como modelo de lenguaje ajustado con SFT, puede generar respuestas plausibles pero incorrectas, especialmente en clasificacion si no se ha validado el formato de salida.
- La model card incluye un ejemplo de generacion de texto generico ("If you had a time machine...") que no guarda relacion con la tarea de clasificacion aerea declarada, lo que sugiere que la card es auto-generada y no refleja el uso previsto.
- Licencia no especificada: el campo `licence: license` no identifica una licencia concreta, lo que impide confirmar si el uso comercial esta permitido. Habria que verificar la licencia del modelo base `google/gemma-4-E2B-it`.
- Tamano del repositorio de 55,0 GB: probablemente contiene multiples checkpoints o artefactos de entrenamiento; conviene revisar la lista de archivos antes de descargar.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- Capacidades multimodales no confirmadas: si el modelo base es multimodal, el ajuste SFT podria haber degradado alguna de esas capacidades, pero no hay datos para verificarlo.
- Idiomas no documentados: no se puede asumir soporte multilingue mas alla del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dlhocker/aerial_classification
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Libreria TRL: https://github.com/huggingface/trl
