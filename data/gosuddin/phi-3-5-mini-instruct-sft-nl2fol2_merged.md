# gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged

## Resumen

Phi-3.5-mini-instruct-sft-nl2fol2_merged es un ajuste fino supervisado (SFT) del modelo Phi-3.5-mini-instruct de Microsoft, publicado por el desarrollador independiente gosuddin. Su proposito es especializar al modelo base en una tarea muy concreta: la traduccion de enunciados en lenguaje natural a expresiones de logica de primer orden (FOL, del ingles First-Order Logic), que despues se emplean para evaluacion semantica determinista basada en grafos dentro del conjunto de evaluacion FOLBench.

El modelo parte de la arquitectura transformer decoder-only de Phi-3.5-mini, con 3.821 millones de parametros, y se ha entrenado mediante SFT sobre el dataset yale-nlp/FOLIO. El resultado es un modelo de 3.8B especializado, no un modelo generalista: conserva la conversacionalidad del base pero esta orientado a producir formulas FOL estructuradas y parseables.

Es relevante ahora porque acompana a un paper (arXiv:2611.38479) y a un paquete PyPI (folbench) que proponen una metodologia de evaluacion de respuestas abiertas mediante metricas semanticas sobre FOL. El modelo actua como componente de traduccion NL-to-FOL dentro de ese pipeline, y se distribuye con licencia Apache 2.0 y una variante cuantizada AWQ INT4 para despliegue de baja VRAM en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Phi-3.5-mini-instruct) |
| Parametros totales | 3.821.079.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16/FP16 (pesos completos); variante AWQ INT4 publicada aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 7,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Phi-3.5-mini-instruct, un modelo denso de 3.8B parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con la libreria Unsloth, segun las etiquetas del repositorio. El dataset de entrenamiento es yale-nlp/FOLIO, orientado a razonamiento logico en lenguaje natural. El resultado se publica como modelo fusionado ("merged") en precision completa BF16/FP16, es decir, con los pesos del adaptador ya integrados en el modelo base.

La innovacion tecnica no esta en la arquitectura sino en la finalidad: el modelo se entrena para emitir expresiones de logica de primer orden que puedan parsearse y evaluarse de forma determinista mediante metricas semanticas basadas en grafos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona la existencia de una variante cuantizada AWQ INT4 para despliegue en vLLM con baja VRAM.

## Capacidades

- Traduccion de lenguaje natural a logica de primer orden (NL-to-FOL) para enunciados en ingles.
- Generacion de formulas FOL estructuradas y parseables para evaluacion determinista.
- Generacion de texto conversacional heredada del modelo base Phi-3.5-mini-instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el uso previsto es traduccion NL-to-FOL.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de respuestas abiertas: el modelo traduce respuestas en lenguaje natural a FOL para que FOLBench las evalue con metricas semanticas basadas en grafos; es su caso de uso principal y el descrito en el paper.
- Construccion de pipelines de evaluacion logica: integrado como etapa de traduccion dentro de un sistema que convierte texto a formulas y las compara de forma determinista, reduciendo la subjetividad de las metricas basadas en similitud textual.
- Verificacion de consistencia logica en textos: convertir afirmaciones a FOL permite comprobar implicaciones y contradicciones con un motor logico.
- Investigacion en razonamiento simbolico: servir como generador de pares NL-FOL para estudiar la fidelidad de la traduccion entre lenguaje natural y logica.
- Prototipado de asistentes de logica formal: ayuda a estudiantes o investigadores a obtener una primera formalizacion de un enunciado que luego revisan manualmente.
- Generacion de datos sinteticos para entrenamiento: producir expresiones FOL etiquetadas a partir de enunciados en ingles para ampliar datasets de razonamiento logico.
- Despliegue de bajo coste: gracias a sus 3.8B parametros y a la variante AWQ INT4, puede ejecutarse en GPUs de consumo para tareas de traduccion NL-to-FOL en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 10-12 GB o mas.
- VRAM estimada con la variante AWQ INT4: aproximadamente 2-3 GB para pesos, con margen adicional para contexto y activaciones.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con FP16; RTX 4090 o RTX 3090 para FP16 en una sola GPU.
- GPU de consumo: cabe en GPUs con 8 GB o mas en cuantizacion INT4; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers, vLLM (incluida la variante AWQ INT4), text-generation-inference (etiqueta endpoints_compatible), llama.cpp u Ollama si se generan pesos GGUF (no publicados en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3.5-mini-instruct-sft-nl2fol2_merged | 3,8B | no disponible | NL-to-FOL (SFT) | Apache 2.0 | Hugging Face (89 descargas) |
| Phi-3.5-mini-instruct (base) | 3,8B | no disponible | Proposito general | MIT | Hugging Face |
| Modelos NL-to-FOL alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos NL-to-FOL en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste SFT puede degradar capacidades generales del modelo base fuera de la tarea NL-to-FOL.
- Solo ingles: la etiqueta de idioma del repositorio es `en`; no hay evidencia de soporte para castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir formulas FOL sintacticamente validas pero semanticamente incorrectas; conviene validar el parseo y la semantica antes de usarlas en produccion.
- Sesgos: no se documentan analisis de sesgo; al derivar de Phi-3.5-mini hereda los sesgos del modelo base y de los datos de entrenamiento.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del modelo base sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; el modelo base Phi-3.5-mini-instruct tiene su propia licencia (MIT) que conviene revisar.
- Madurez: 89 descargas y 0 likes en el momento de la consulta; es un modelo de investigacion con poca validacion externa.
- Dependencia del ecosistema FOLBench: su valor practico esta ligado al pipeline y al paquete `folbench`; fuera de ese contexto su utilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged
- Variante cuantizada AWQ INT4: https://huggingface.co/gosuddin/Phi-3.5-mini-instruct-sft-nl2fol2_merged_AWQ_INT4
- Paper FOLBench (arXiv): https://arxiv.org/abs/2611.38479
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.38479
- Paquete PyPI folbench: https://pypi.org/project/folbench/
- Codigo en GitHub: https://github.com/gosuddin/folbench
- DOI: https://doi.org/10.57967/hf/9106
- Modelo base: https://huggingface.co/unsloth/phi-3.5-mini-instruct
- Dataset FOLIO: https://huggingface.co/datasets/yale-nlp/FOLIO
