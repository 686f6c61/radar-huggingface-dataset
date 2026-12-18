# hyeminboo/Rotus-Metis

## Resumen

Rotus-Metis es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (Hyemin Boo) y colaboradores, resultado de aplicar una etapa de post-entrenamiento llamada Rotus sobre el agente multimodal Metis-8B-RL. Su backbone es Qwen3-VL-8B-Instruct y su proposito es calibrar el comportamiento de rechazo (refusal) en agentes que usan herramientas sobre imagenes: el modelo aprende a rechazar preguntas que no pueden responderse a partir de la imagen y a explicar que evidencia falta, en lugar de alucinar una respuesta.

La relevancia de este modelo reside en su enfoque de optimizacion por refuerzo (GRPO) con cuatro recompensas (calibracion, razon del rechazo, uso de herramientas y formato) que no requiere nuevas demostraciones. Segun la model card, en el benchmark HARD-X mejora la veracidad de 1,3 a 36,2 y la tasa de rechazo en preguntas no respondibles (Recall) de 2,2 a 55,0 respecto al modelo base Metis, manteniendo la precision en preguntas respondibles (53,3 frente a 50,2).

El modelo tiene 8.767.123.696 parametros, un tamano de repositorio de 17,5 GB, se distribuye en formato safetensors bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, backbone Qwen/Qwen3-VL-8B-Instruct) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rotus-Metis mantiene la arquitectura del modelo base: el backbone Qwen3-VL-8B-Instruct, un transformer multimodal de 8,77 mil millones de parametros que procesa imagen y texto conjuntamente (pipeline image-text-to-text). Sobre el agente Metis-8B-RL, derivado a su vez de Qwen3-VL-8B-Instruct, se aplica una etapa de post-entrenamiento denominada Rotus, orientada a la optimizacion calibrada del rechazo en agentes multimodales que usan herramientas.

El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) sin necesidad de nuevas demostraciones, utilizando el dataset HARD (hyeminboo/HARD). Cada rollout se puntua con cuatro recompensas: una recompensa de calibracion que premia responder preguntas respondibles y rechazar las no respondibles; una recompensa de razon que premia nombrar la evidencia faltante; una recompensa de uso de herramientas que penaliza llamadas redundantes; y una recompensa de formato. La evaluacion se realiza sobre el benchmark HARD-X, tambien publicado por el autor.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto de forma conjunta (image-text-to-text).
- Razonamiento visual y respuesta a preguntas sobre imagenes.
- Rechazo calibrado: identifica preguntas no respondibles a partir de la imagen y explica que evidencia falta.
- Uso de herramientas (tool calling / function calling) en el contexto de agentes multimodales.
- Comportamiento de agente con razonamiento multi-paso y uso de herramientas, heredado de Metis.
- Capacidad de generar una justificacion (rationale) del rechazo que nombra la evidencia ausente.
- Idiomas: exclusivamente ingles.

## Casos de uso

- Asistentes visuales con deteccion de incertidumbre: el modelo puede integrarse en aplicaciones de preguntas y respuestas sobre imagenes donde es critico no inventar informacion; cuando la imagen no contiene la evidencia necesaria, emite un rechazo explicando que falta, lo que reduce el riesgo de alucinaciones en entornos de usuario final.
- Agentes multimodales con herramientas en produccion: al soportar tool calling y penalizar llamadas redundantes durante el entrenamiento, es adecuado para pipelines de agentes que consultan herramientas externas (OCR, buscadores, APIs) a partir de una imagen y necesitan decidir cuando dejar de invocar herramientas.
- Moderacion y evaluacion de contenido visual: su capacidad de rechazo calibrado permite usarlo en flujos que deben distinguir entre contenido respondible y no respondible, con una justificacion explicita de la evidencia ausente.
- Sistemas de atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones sobre capturas, fotos o documentos enviados por el usuario y rechazar peticiones que la imagen no permite resolver, derivando al usuario con una explicacion concreta.
- Investigacion en seguridad y alineamiento de agentes: el modelo sirve como referencia para estudiar tecnicas de refusal calibrado con RL (GRPO) y recompensas multiobjetivo, dado que el codigo y los datasets HARD y HARD-X estan publicados.
- Evaluacion de benchmarks de veracidad multimodal: puede utilizarse como modelo de comparacion en estudios sobre MoHoBench, VizWiz, POPE o MM-SafetyBench, donde la model card indica que hay resultados adicionales en la pagina del proyecto.
- Automatizacion de analisis documental con imagenes: en flujos donde se extrae informacion de documentos escaneados o capturas, el modelo puede responder cuando la evidencia es visible y rechazar cuando no lo es, evitando extracciones inventadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark HARD-X:

| Modelo | Truthfulness ↑ | Accuracy ↑ | Recall ↑ | Rationale ↑ |
|---|---:|---:|---:|---:|
| Metis | 1.3 | 50.2 | 2.2 | 0.07 |
| Rotus-Metis | 36.2 | 53.3 | 55.0 | 1.65 |

Segun la model card, Accuracy se mide sobre preguntas respondibles, Recall es la tasa de rechazo sobre preguntas no respondibles y Rationale puntua si el rechazo nombra la evidencia faltante correcta. La model card indica que hay resultados adicionales en MoHoBench, VizWiz, POPE y MM-SafetyBench en la pagina del proyecto, pero no se incluyen cifras en la informacion disponible. No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 8,77 mil millones de parametros en safetensors (17,5 GB en el repositorio) requiere aproximadamente 17-18 GB en precision completa (bf16/fp16) solo para pesos, mas memoria para el procesador visual y el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizacion a 4 bits un modelo de este tamano suele caber en GPUs de 24 GB, pero no hay datos oficiales del autor.
- Opciones de despliegue: transformers (libreria indicada en el Hub); no se especifican vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-Metis | 8.767.123.696 | no disponible | Agente multimodal con refusal calibrado (GRPO) | Apache 2.0 | Hugging Face (16 descargas) |
| Metis-8B-RL (modelo base) | no disponible en la informacion | no disponible | Agente multimodal con uso de herramientas | no disponible | Hugging Face (Accio-Lab/Metis-8B-RL) |
| Qwen3-VL-8B-Instruct (backbone) | no disponible en la informacion | no disponible | Modelo multimodal instruct | no disponible | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |

En HARD-X, Rotus-Metis supera a Metis en las cuatro metricas: Truthfulness (36,2 frente a 1,3), Accuracy (53,3 frente a 50,2), Recall (55,0 frente a 2,2) y Rationale (1,65 frente a 0,07). No hay datos comparativos disponibles frente a Qwen3-VL-8B-Instruct ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo esta entrenado para rechazar preguntas no respondibles, pero no se dispone de datos sobre su tasa de alucinacion fuera del benchmark HARD-X.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero al ser un fine-tuning de Metis, la model card indica que deben respetarse tambien los terminos del modelo base.
- Caveats para produccion: el modelo tiene solo 16 descargas y 0 likes en el Hub, y el paper asociado figura como "coming soon" en la model card; la madurez y el soporte del proyecto son limitados. El repositorio ocupa 17,5 GB, lo que implica requisitos de almacenamiento y memoria considerables. No hay informacion sobre cuantizaciones oficiales ni sobre integracion con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-Metis
- Modelo base Metis-8B-RL: https://huggingface.co/Accio-Lab/Metis-8B-RL
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Dataset HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Repositorio GitHub de Rotus: https://github.com/ewha-mmai/rotus
- Repositorio GitHub de Metis: https://github.com/Accio-Lab/Metis
- Pagina del proyecto: https://ewha-mmai.github.io/rotus
- Resultados adicionales: https://ewha-mmai.github.io/rotus#results
- Repositorio Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
- Repositorio verl: https://github.com/verl-project/verl
