# 1ason/Gemma3-12B-v1

## Resumen

1ason/Gemma3-12B-v1 es un ajuste fino (fine-tuning) del modelo google/gemma-3-12b-it, publicado por el usuario 1ason en Hugging Face. Se trata de un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) con un objetivo declarado de debiasing, orientado a tareas de image-text-to-text y conversacion. El modelo hereda la arquitectura y el tamano del Gemma 3 12B instruct de Google, pero incorpora una capa de especializacion adicional aplicada por el autor.

El modelo es relevante por su enfoque: aplicar DPO sobre un modelo multimodal de 12B para reducir sesgos, un caso de uso poco frecuente en la comunidad. Sin embargo, la informacion publica disponible es muy limitada: el repositorio tiene 10 descargas y 1 like, el idioma declarado es unicamente chino (zh), el acceso esta restringido (gated) y no se publican detalles sobre el dataset de entrenamiento, hiperparametros ni evaluaciones.

Al estar construido sobre Gemma 3 12B IT, hereda las capacidades multimodales (vision + texto), la ventana de contexto larga y el soporte de tool calling del modelo base, aunque el ajuste DPO podria alterar ligeramente el comportamiento en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Gemma 3 12B IT); adaptador LoRA sobre modelo base |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 3 12B IT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh (chino), segun metadatos del Hub |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-12b-it |
| Pipeline | image-text-to-text |
| Metodo de ajuste | DPO + LoRA, con objetivo de debiasing |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repo | 24.4 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-12b-it, un transformer multimodal de la familia Gemma 3 de Google que procesa texto e imagenes y genera texto. Sobre ese modelo base, el autor ha aplicado un adaptador LoRA entrenado con DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza el modelo frente a pares de respuestas preferidas y rechazadas sin necesidad de un modelo de recompensa separado. El objetivo declarado en las etiquetas es debiasing, es decir, reducir sesgos en las respuestas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, los hiperparametros del LoRA (rango, alpha, modulos objetivo) ni si se realizo alguna etapa adicional de SFT o RLHF. Tampoco se documenta si el adaptador se fusiono con los pesos base o se distribuye por separado; el tamano del repositorio (24.4 GB) sugiere que contiene pesos en formato safetensors, pero no se puede confirmar si incluye el modelo completo o solo el adaptador.

## Capacidades

- Generacion de texto conversacional en chino (idioma declarado en el Hub).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de Gemma 3 12B IT.
- Razonamiento y respuesta a instrucciones, heredados del modelo base instruct.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (el modelo base Gemma 3 IT lo soporta, pero el ajuste DPO podria afectarlo).
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste concreto.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al chino segun los metadatos; el modelo base soporta mas idiomas, pero el ajuste declara solo zh.

## Casos de uso

- Moderacion y generacion de contenido con sesgo reducido en chino: el ajuste DPO con objetivo de debiasing puede emplearse en pipelines de generacion de texto donde se quiera minimizar estereotipos, aunque sin evaluaciones publicadas no hay garantia cuantificada de mejora.
- Asistentes conversacionales en chino con entrada de imagen: al heredar el pipeline image-text-to-text de Gemma 3 12B IT, puede describir imagenes y mantener conversaciones multi-turno en chino.
- Prototipado de investigacion sobre debiasing con DPO: el modelo sirve como punto de partida reproducible para estudiar el efecto de DPO sobre sesgos en modelos multimodales de 12B.
- Analisis de imagenes con preguntas en chino: extraccion de informacion de capturas, documentos o fotos mediante prompts en chino, aprovechando la vision del modelo base.
- Evaluacion comparativa de adaptadores LoRA: util para comparar el comportamiento del modelo base frente al ajuste DPO en tareas de generacion y vision.
- Generacion de descripciones de imagen para catalogos o accesibilidad en chino: el modelo puede producir texto descriptivo a partir de imagenes, aunque la calidad no esta verificada con benchmarks.
- Integracion via text-generation-inference: el Hub indica compatibilidad con TGI y endpoints, lo que facilita el despliegue en infraestructura estandar de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de la clase 12B en safetensors, la inferencia en precision completa requeriria del orden de 24 GB o mas, y en cuantizacion de 4 bits del orden de 7-8 GB, pero estos valores son estimaciones genericas y no estan confirmados para este repositorio.
- GPU recomendadas: no disponible. Para un modelo de 12B se suelen emplear A100, H100, L40S o RTX 4090, pero no hay datos especificos del autor.
- Cabe en GPU consumer: no confirmado; dependeria de la cuantizacion disponible, que no se documenta.
- Opciones de despliegue: text-generation-inference (TGI) y endpoints compatibles, segun los tags del Hub; transformers como libreria principal. No se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1ason/Gemma3-12B-v1 | No disponible (base 12B) | No disponible | gemma | Gated en HF | Ajuste DPO/LoRA con debiasing, solo zh |
| google/gemma-3-12b-it | 12B (clase) | No disponible | gemma | Gated en HF | Modelo base oficial, multimodal, multilingue |
| Gemma 3 4B IT | 4B (clase) | No disponible | gemma | Gated en HF | Version menor de la misma familia |
| Gemma 3 27B IT | 27B (clase) | No disponible | gemma | Gated en HF | Version mayor de la misma familia |

La comparativa se limita a la familia Gemma 3 porque no se dispone de datos de rendimiento del ajuste que permitan compararlo con modelos de otras familias. Los datos de parametros y contexto de los modelos base no estan detallados en la informacion proporcionada y se indican como clase de tamano.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen obligaciones de uso aceptable y condiciones especificas; es necesario revisarlas antes de desplegar en produccion.
- Idioma declarado unicamente zh: el ajuste puede degradar el rendimiento en otros idiomas respecto al modelo base, aunque no hay evaluaciones que lo confirmen.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en debiasing ni de posibles regresiones en tareas generales tras el DPO.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta clase; el ajuste DPO no elimina este riesgo y no se documenta mitigacion.
- Sesgos: el objetivo declarado es reducirlos, pero no se publica metodologia ni metricas de evaluacion de sesgo, por lo que la eficacia del debiasing no esta verificada.
- Repositorio con muy poca traccion (10 descargas, 1 like): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documenta si el adaptador esta fusionado con los pesos base ni que cuantizaciones estan disponibles, lo que complica la planificacion de despliegue.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1ason/Gemma3-12B-v1
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
