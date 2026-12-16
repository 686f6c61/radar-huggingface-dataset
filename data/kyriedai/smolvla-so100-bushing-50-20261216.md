# KyrieDai/smolvla-so100-bushing-50-20261216

## Resumen

SmolVLA fine-tuned para la tarea de agarre de un casquillo de goma (bushing) con el brazo robotico SO-100. Lo desarrolla el usuario KyrieDai y se publica bajo el identificador `KyrieDai/smolvla-so100-bushing-50-20261216`. Se trata de una politica de imitacion (imitation learning) derivada de `lerobot/smolvla_base`, entrenada sobre 50 demostraciones del dataset `KyrieDai/so100_bushing_50`.

El modelo resuelve una tarea concreta de manipulacion robotica: agarrar una pieza cilindrica de goma con dos rebordes circulares elevados, siguiendo la instruccion en lenguaje natural "Grab the cylindrical rubber part with two raised circular rims". No es un modelo de lenguaje general, sino una politica visuomotora que consume observaciones de dos camaras (`observation.images.top` y `observation.images.wrist`) y el estado del robot (6 dimensiones) para producir acciones de 6 dimensiones.

Es relevante como ejemplo de fine-tuning de bajo coste de SmolVLA sobre un brazo de bajo presupuesto (SO-100) con muy pocas demostraciones (50), y porque publica cuatro checkpoints independientes (pasos 14.000, 16.000, 18.000 y 20.000) para evaluacion comparativa. El repositorio ocupa 3,6 GB y usa el formato safetensors dentro de la libreria LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica SmolVLA de LeRobot; detalles de la arquitectura base no figuran en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa chunks de accion de 50 pasos con horizonte de ejecucion de 10) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `lerobot/smolvla_base`; se limita a indicar que se trata de una politica SmolVLA gestionada por la libreria LeRobot. La politica consume dos flujos de imagen (`observation.images.top` y `observation.images.wrist`) y un vector de estado del robot de 6 dimensiones, y emite acciones de 6 dimensiones en chunks de 50 pasos, con un horizonte de ejecucion configurado de 10 pasos.

El entrenamiento se realizo por imitacion sobre 50 demostraciones del dataset `KyrieDai/so100_bushing_50`, con batch global de 64, semilla 42 y aumento de imagenes (image augmentation). Se exportan cuatro checkpoints (14.000, 16.000, 18.000 y 20.000 pasos), cada uno como politica independiente solo de demostracion. Los estados de optimizador y scheduler se excluyen del repositorio. Las rutas locales de la maquina de entrenamiento en los ficheros de configuracion exportados se abrevian a `~`.

## Capacidades

- Control visuomotor para una tarea de manipulacion concreta: agarrar un casquillo de goma cilindrico con dos rebordes circulares.
- Consumo de observaciones multimodales: dos camaras (superior y de muneca) mas estado articular de 6 dimensiones.
- Generacion de acciones en chunks de 50 pasos con horizonte de ejecucion de 10 pasos.
- Condicionamiento por instruccion en lenguaje natural ("Grab the cylindrical rubber part with two raised circular rims").
- Aprendizaje por imitacion a partir de 50 demostraciones.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling ni capacidades de agente multi-paso.

## Casos de uso

- Evaluacion de politicas de imitacion en robotica de bajo coste: usar los cuatro checkpoints (14.000 a 20.000 pasos) para comparar estabilidad y tasa de exito del agarre sobre el brazo SO-100 antes de desplegar una politica en produccion.
- Automatizacion de una celda de ensamblaje con SO-100: la politica ejecuta el agarre del casquillo de goma a partir de la instruccion textual y las dos camaras, integrándose en un bucle de control de 10 pasos de horizonte.
- Generacion de datos sinteticos o aumentados: ejecutar la politica en simulacion o en hardware para recoger trayectorias adicionales que alimenten un siguiente ciclo de fine-tuning.
- Benchmark interno de metodos de imitacion: comparar SmolVLA fine-tuned con 50 demostraciones frente a otras politicas (ACT, Diffusion Policy) sobre la misma tarea y el mismo brazo.
- Prototipado rapido de tareas de manipulacion: sustituir la instruccion y el dataset para adaptar la politica a nuevas piezas con un coste de entrenamiento bajo.
- Investigacion en generalizacion con pocas demostraciones: analizar hasta que punto 50 demostraciones bastan para una tarea de agarre con geometria especifica (cilindro con rebordes).
- Validacion de calibracion y mapeo de camaras: usar los checkpoints como referencia para verificar la correspondencia entre `observation.images.top`, `observation.images.wrist` y la cinematica del SO-100 antes de evaluar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que ningun checkpoint esta designado como el de mejor rendimiento y que la evaluacion en hardware debe hacerse tras verificar el mapeo de camaras y la calibracion articular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 3,6 GB, pero incluye cuatro checkpoints; el tamano de un unico checkpoint no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (la politica SmolVLA esta pensada para ejecutarse en hardware de robotica de bajo coste, pero la model card no especifica requisitos).
- Opciones de despliegue: libreria LeRobot (carga del directorio `pretrained_model` con su modelo, configuracion, preprocesador, postprocesador y estadisticas de normalizacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KyrieDai/smolvla-so100-bushing-50-20261216 | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras politicas de imitacion para SO-100 (ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La unica comparativa directa posible es con el modelo base `lerobot/smolvla_base`, del que este repositorio es un fine-tuning. No se dispone de datos de parametros, contexto, rendimiento ni licencia de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero la politica puede producir acciones erroneas fuera de la distribucion de las 50 demostraciones de entrenamiento.
- Limitaciones de contexto o idioma: la politica esta condicionada a una unica instruccion textual concreta; no se documenta soporte multilingue ni generalizacion a otras instrucciones.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para produccion: cada checkpoint es una politica independiente solo de demostracion; no hay checkpoint designado como mejor. Es obligatorio verificar el mapeo de camaras (`observation.images.top`, `observation.images.wrist`) y la calibracion articular frente al montaje de entrenamiento antes de evaluar en hardware. Deben mantenerse juntos modelo, configuracion, preprocesador, postprocesador y estadisticas de normalizacion. Los estados de optimizador y scheduler no se incluyen. Las rutas de la maquina de entrenamiento aparecen abreviadas a `~` en las configuraciones exportadas. El repositorio contiene multiples checkpoints en la raiz, por lo que hay que descargar solo el directorio `pretrained_model` deseado.

## Enlaces

- Hugging Face: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216
- Dataset de entrenamiento: https://huggingface.co/datasets/KyrieDai/so100_bushing_50/tree/5a7b26fa3eabd54ca6404e0e96c538d9160d5f75
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Checkpoint 14.000: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/c3e880094411facf0eec8690654fd8632d9f37e9/checkpoints/014000/pretrained_model
- Checkpoint 16.000: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/c3e880094411facf0eec8690654fd8632d9f37e9/checkpoints/016000/pretrained_model
- Checkpoint 18.000: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/c3e880094411facf0eec8690654fd8632d9f37e9/checkpoints/018000/pretrained_model
- Checkpoint 20.000: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/c3e880094411facf0eec8690654fd8632d9f37e9/checkpoints/020000/pretrained_model
