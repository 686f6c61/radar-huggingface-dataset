# asaoxm/router-prompt-4b-v1-GGUF

## Resumen

Router Prompt 4B v1 es un modelo derivado de Qwen/Qwen3.5-4B, ajustado mediante QLoRA por el desarrollador independiente asaoxm para la herramienta ModelRouter. Su proposito no es responder peticiones ni mantener conversaciones generales, sino actuar como editor de borradores de prompts: detecta un dato que falta y formula una unica pregunta de aclaracion breve, o bien reescribe un borrador desordenado conservando los hechos sin inventar informacion nueva.

El modelo se distribuye en formato GGUF cuantizado en 4 bits (Q4_K_M, 2,7 GB) con soporte directo para Ollama mediante un Modelfile que define el formato de chat y los ajustes. El repositorio incluye las instrucciones fijas (`prompts.json`) y un ejemplo ejecutable (`example.py`) que muestran el formato JSON de entrada y salida esperado. Segun la model card, el ajuste mejora de forma clara la fidelidad de las reescrituras (de un 20 % de palabras perdidas en el modelo base a un 1 %) aunque la mejora en la deteccion de huecos es marginal.

Es relevante para quienes construyan pipelines locales de generacion aumentada por recuperacion o agentes y necesiten un componente ligero que sane y clarifique las peticiones antes de enviarlas a un modelo mayor. Su huella de memoria (entorno a 3 GB de disco y 4 GB de VRAM recomendados) lo hace apto para portatiles y equipos de consumo, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajustada con QLoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4,2 mil millones de parametros, y se ha ajustado con QLoRA en rango 16 durante una sola pasada de 1.271 pasos. El conjunto de entrenamiento consta de 20.325 ejemplos, desglosados en 4.168 casos en los que el modelo debe preguntar por un dato ausente, 8.027 borradores completos (donde no debe preguntar) y 8.130 tareas de reescritura.

Los datos se derivaron de la mitad de entrenamiento de GSM8K (licencia MIT), MBPP (CC BY 4.0) y OpenAssistant oasst2 (Apache 2.0). Las reglas del proceso introdujeron conversacion trivial y erratas, y eliminaron una frase necesaria para generar los huecos. Las preguntas de aclaracion asociadas se generaron con el propio Qwen3.5 4B sin entrenar. Tal como aclara el autor, no se ha utilizado texto de usuarios de ModelRouter y se eliminaron de las lecciones practicamente duplicados de las tareas de evaluacion.

Los pesos finales se almacenan cuantizados en 4 bits, de modo que la distribucion publicada solo refleja la precision Q4_K_M. La model card no detalla otras cuantizaciones disponibles.

## Capacidades

- Deteccion de un unico dato faltante en un borrador de prompt y generacion de una pregunta corta y concreta sobre el.
- Reescritura de borradores desordenados conservando numeros, nombres y limites explicitos.
- Cumplimiento de instrucciones fijas y produccion de respuestas en JSON, las mismas que usa ModelRouter.
- Integracion con Ollama a traves de un Modelfile predefinido que fija formato de chat y ajustes.
- Ejecucion en Python sin dependencias externas mediante `example.py`.
- No responde a las peticiones ni mantiene conversacion general; no es un modelo de chat.

## Casos de uso

- Saneamiento previo de prompts en aplicaciones RAG o de agentes: el modelo recibe el borrador del usuario, lo reescribe conservando los datos clave y lo envia a un modelo mayor solo en su version limpia, reduciendo ruido de entrada.
- Clarificacion interactiva en asistentes internos: antes de gastar tokens de un modelo grande, el sistema pregunta al usuario por el unico dato ausente detectado, como una hora o un limite, evitando reenvios costosos.
- Soporte de bajo coste en local: por su tamano (~3 GB de disco y 4 GB de VRAM recomendados), encaja en portatiles y CPUs modestas para tareas de edicion de texto, sin enviar datos a la nube.
- Integracion en pipelines de CI/CD para revisar y normalizar ficheros de prompts de un proyecto antes de desplegarlos, por ejemplo eliminando instrucciones contradictorias.
- Generacion de plantillas JSON estandarizadas para un router de peticiones: el modelo emite respuestas JSON segun instrucciones fijas que otro componente puede validar programaticamente, tal como hace ModelRouter.
- Formacion y pruebas de modelos de routing: el modelo sirve como base para experimentar tecnicas de edicion de prompts y estudiar los limites practicos de un modelo de 4B ajustado en QLoRA.
- Redaccion asistida para documentacion interna: convierte anotaciones desordenadas del equipo en borradores coherentes sin añadir hechos nuevos.

## Benchmarks y rendimiento

La model card publica resultados propios sobre borradores del conjunto de evaluacion, comparando el modelo frente a Qwen3.5 4B sin ajuste, ambos en 4 bits sobre un portatil:

| Prueba | Base (Qwen3.5 4B) | Este modelo |
|---|---:|---:|
| Reescrituras rechazadas por perder contenido (142 borradores, test final) | 34 | 7 |
| Palabras de la peticion ausentes de una reescritura aceptada | 20 % | 1 % |
| Huecos matematicos preguntados (120 borradores, desarrollo) | 79 | 88 |
| Preguntas innecesarias sobre versiones completas (120) | 7 | 2 |
| Respuestas finales correctas tras la ayuda (test final, borradores con hueco) | 42 % | 40 % |

Dentro de ModelRouter, con su comprobacion adicional, el modelo pregunto por 31 de 32 huecos en peticiones cotidianas y no pregunto innecesariamente en 2 de 64 (test final, peticiones escritas por un asistente). Con erratas y conversacion trivial detecto 30 de 32 huecos y pregunto sin necesidad en 3 de 32. El autor indica que con el modelo base esa comprobacion no funciona. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3-4 GB para el fichero Q4_K_M de 2,7 GB, segun el autor una grafica de 4 GB o mas es lo recomendable.
- GPU recomendadas: tarjetas de consumo tipo RTX 3060, RTX 4060 o superiores con 8 GB; tambien funciona en CPU.
- Tambien cabe en equipos de consumo como Apple Silicon o portatiles con GPU integrada, gracias a la cuantizacion de 4 bits.
- Opciones de despliegue: Ollama (mediante el Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF. El autor advierte de no usar `ollama run hf.co/...` porque se omite el formato de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Fortaleza distinta |
|---|---|---|---|---|---|
| Router Prompt 4B v1 (este) | 4,2 B | no disponible | ingles | Apache 2.0 | Edicion de prompts y deteccion de huecos con JSON |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | ingles | Apache 2.0 | Modelo generalista sin ajuste para edicion de prompts |

No se dispone de informacion sobre otros modelos ajustados especificamente para edicion de prompts que permitan una comparacion adicional; la unica referencia cuantificada es la del propio modelo base recogida en la model card.

## Limitaciones y advertencias

- Solo trabaja con ingles y detecta un unico hueco cada vez.
- Aprendio la nocion de hueco a partir de problemas matematicos, por lo que puede omitir datos faltantes o preguntar por el aspecto equivocado: alrededor de 18 de 25 preguntas revisadas a mano resultaron correctas.
- Las reescrituras tienden a copiar: no añade ideas ni estructura nueva.
- Los tests son pequenos y elaborados principalmente con datos publicos; no se ha probado con usuarios externos.
- El modelo puedes cometer errores como cualquier LLM; el autor advierte de no usarlo donde un fallo pueda perjudicar a personas.
- En reescrituras desordenadas tiende a preguntar en exceso; el autor recomienda primero ordenar el borrador. Fuera de las instrucciones fijas incluidas en `prompts.json`, el rendimiento decae.
- No es un modelo de chat: no responde a las peticiones ni mantiene conversacion general, y el autor no recogio pruebas de comportamiento fuera de este uso.
- Licencia Apache 2.0: permite uso comercial, pero el archivo NOTICE debe mantenerse y el modelo se redistribuye con pesos cuantizados; las licencias de los datos de entrenamiento (MIT, CC BY 4.0, Apache 2.0) se documentan en NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/asaoxm/router-prompt-4b-v1-GGUF
- Repositorio del proyecto: https://github.com/asaoxm/model-router
- Resultados detallados y versiones posteriores: https://github.com/asaoxm/model-router/blob/main/docs/prompt-model.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
