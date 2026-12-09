# alexberardi/jarvis-qwen3-8b-GGUF

## Resumen

Jarvis Qwen3 8B es un ajuste fino de Qwen/Qwen3-8B orientado especificamente a la automatizacion de un asistente de voz autoalojado denominado Jarvis. Lo desarrolla el usuario alexberardi y su proposito no es mejorar el rendimiento general del modelo base, sino ensenarle a seleccionar y rellenar correctamente las herramientas de un conjunto concreto: luces, temporizadores, recordatorios, listas, control de escritorio y navegador. El resultado se distribuye unicamente como GGUF cuantizado a Q4_K_M, con la LoRA ya fusionada en los pesos.

El modelo conserva la arquitectura, el tamano, el contexto y la plantilla de chat de Qwen3-8B, de modo que funciona como sustituto directo del GGUF oficial en llama.cpp y en `llama-server`. Con 8.190.735.360 parametros y licencia Apache 2.0, resulta relevante para quien despliegue asistentes de voz con function calling en hardware modesto: el ajuste mejora la precision en llamadas a herramientas sobre un conjunto ciego de 286 peticiones habladas, pasando de 188 a 206 casos correctos en las tres ejecuciones.

La contrapartida es que las mejoras estan medidas exclusivamente con los prompts y las herramientas de Jarvis. Fuera de ese entorno, el comportamiento esperado es el del modelo base, y no se han vuelto a ejecutar benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de aproximadamente 8.200 millones de parametros, y anade una LoRA con rango 16, alpha 32 y dropout 0.05 aplicada a todas las proyecciones de atencion y MLP. El entrenamiento empleo 477 conversaciones con una media de unos 3.800 tokens cada una, construidas con el system prompt completo y la lista de herramientas de Jarvis, generadas por un modelo profesor de mayor tamano y validadas contra la llamada a herramienta esperada antes de aceptarlas. Posteriormente la LoRA se fusiono en los pesos base, se convirtio con llama.cpp y se cuantizo a Q4_K_M.

No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica es acotada y practica: el ajuste ensena al modelo a enrutar entre respuesta rapida, accion de escritorio y tarea en segundo plano, y a rellenar argumentos a partir de lenguaje hablado, manteniendo intacto el formato de tool calling y el modo de razonamiento de Qwen3.

## Capacidades

- Generacion de texto conversacional y razonamiento heredados de Qwen3-8B, incluido el modo de pensamiento con etiquetas think.
- Tool calling y function calling con el formato nativo de Qwen3, reforzado para el conjunto de herramientas de Jarvis.
- Enrutamiento de peticiones habladas entre respuesta directa, accion sobre el escritorio y encargo en segundo plano.
- Control de escritorio y navegador mediante herramientas, con rendimiento equiparable al modelo base en las pruebas realizadas.
- Gestion de herramientas de domotica y productividad: luces, temporizadores, recordatorios y listas.
- Capacidades multilingues: no documentadas de forma especifica; las del modelo base no se detallan en la informacion disponible.
- Compatible con endpoints y con la plantilla de chat estandar de Qwen3, sin cambios en la integracion.

## Casos de uso

- Asistente de voz domestico autoalojado: el modelo recibe transcripciones y decide que herramienta invocar para encender luces, poner temporizadores o crear recordatorios, con argumentos extraidos del enunciado hablado. Es su escenario de diseno y donde se midieron las mejoras.
- Control de escritorio por voz: abre aplicaciones, gestiona ventanas o ejecuta acciones en el navegador a partir de ordenes habladas, usando las fixtures de control evaluadas por el autor.
- Enrutamiento de intenciones en pipelines de agentes: clasifica si una peticion requiere respuesta inmediata, actuacion sobre el sistema o una tarea asincrona en segundo plano, lo que simplifica la orquestacion.
- Automatizacion personal con function calling: integracion en flujos que expongan herramientas mediante API y necesiten rellenar parametros de forma fiable a partir de lenguaje natural.
- Despliegue en hardware de consumo: al estar cuantizado a Q4_K_M y ocupar unos 5 GB, puede ejecutarse en equipos sin GPU dedicada con llama.cpp, adecuado para un servidor domestico de asistente.
- Prototipado de asistentes de voz privados: sirve como referencia de como ajustar un modelo de 8B para un conjunto cerrado de herramientas manteniendo la licencia Apache 2.0 y evitando dependencias de servicios en la nube.
- Sustitucion directa en instalaciones existentes de Qwen3-8B-GGUF: al compartir arquitectura, plantilla y velocidad, puede intercambiarse en `llama-server` sin cambios en el codigo de integracion.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones internas del autor con los prompts y herramientas de Jarvis, ejecutadas en llama.cpp sobre CPU con cuantizacion Q4_K_M y 3 ejecuciones por caso.

| Evaluacion | Qwen3 8B Q4_K_M original | Esta version |
|---|---|---|
| Llamadas de voz/herramienta, conjunto ciego D: casos correctos en las 3 ejecuciones | 188 / 286 | 206 / 286 |
| Llamadas de voz/herramienta, conjunto ciego D: ejecuciones correctas | 576 / 858 | 630 / 858 |
| Enrutamiento: casos correctos en las 3 ejecuciones | 87 / 113 | 87 / 113 |
| Enrutamiento: ejecuciones correctas | 261 / 306 | 265 / 306 |
| Control de equipo, fixtures faciles (5 tareas x 3) | 7 / 15 | 6 / 15 |
| Control de equipo, fixtures dificiles (5 tareas x 3) | 1 / 15 | 2 / 15 |

El conjunto ciego D consta de 286 peticiones habladas escritas de forma independiente a los datos de entrenamiento. En control de equipo las diferencias entre ambas versiones quedan dentro del ruido entre ejecuciones. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5 GB para el archivo Q4_K_M; en inferencia conviene reservar entre 5 y 6 GB si se carga completamente en GPU.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para carga completa, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores; A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU pura, que es la configuracion usada en las evaluaciones del autor.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con la plantilla de chat estandar de Qwen3; compatible con endpoints. No se documenta soporte especifico para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que la velocidad es la misma que la del Qwen3-8B-GGUF original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarvis Qwen3 8B GGUF | 8,19 B | no disponible | Ajuste para herramientas de Jarvis | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Modelo generalista con tool calling | Apache 2.0 | Pesos originales y GGUF oficial |
| Qwen/Qwen3-8B-GGUF | 8,19 B | no disponible | Modelo generalista cuantizado | Apache 2.0 | Multiples cuantizaciones GGUF |

La comparacion directa con el modelo base es la mas relevante: misma arquitectura, mismo tamano y misma licencia, con una mejora medida en llamadas de voz y un rendimiento equivalente en control de equipo. Frente a otras alternativas de 8B no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras solo estan verificadas con los prompts y el conjunto de herramientas de Jarvis; fuera de ese contexto el comportamiento es el del modelo base.
- No se han vuelto a ejecutar benchmarks generales, por lo que no hay garantia de que las capacidades generales se mantengan intactas.
- El conjunto de evaluacion es pequeno (286 casos ciegos, 113 de enrutamiento y 5 tareas de control) y las diferencias en control de equipo son compatibles con el ruido estadistico.
- Riesgo de alucinacion de herramientas o argumentos inherente a los modelos de 8B, especialmente con peticiones ambiguas o fuera del dominio entrenado.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-8B.
- Idiomas soportados no especificados; el ajuste se realizo sobre conversaciones en el idioma del asistente Jarvis, presumiblemente ingles, sin confirmacion.
- Solo se publica la cuantizacion Q4_K_M; no hay versiones en otros formatos ni pesos sin cuantizar en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexberardi/jarvis-qwen3-8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF oficial del modelo base: https://huggingface.co/Qwen/Qwen3-8B-GGUF
