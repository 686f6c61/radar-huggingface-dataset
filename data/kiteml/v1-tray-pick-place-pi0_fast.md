# kiteml/v1-tray-pick-place-pi0_fast

## Resumen

kiteml/v1-tray-pick-place-pi0_fast es un checkpoint de politica robotica basado en π0-FAST (paper arXiv:2501.09747), publicado por el usuario kiteml y afinado a partir del modelo base lerobot/pi0fast-base. No es un modelo de lenguaje generalista, sino un modelo de vision-lenguaje-accion (VLA) que traduce observaciones visuales y de estado del robot en acciones de control de bajo nivel para una tarea concreta: recoger y colocar una bandeja con un brazo SO-101.

El modelo se entrenó sobre el dataset kiteml2/so101-pickup-tray durante 5.000 pasos con batch size 2, con el framework LeRobot de Hugging Face. Su relevancia es practica: muestra el flujo completo de afinado de una politica π0-FAST para una tarea de manipulacion especifica, con dos camaras (vista superior y vista de pinza), estado articular de 6 dimensiones y salida de accion de 6 dimensiones.

El repositorio pesa 7,7 GB y los metadatos del Hub indican 3.449.982.704 parametros de pesos completos. No se publica tasa de exito ni licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0-FAST (vision-lenguaje-accion, politica robotica; detalles internos no disponibles) |
| Parametros totales | 3.449.982.704 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/pi0fast-base |
| Dataset de entrenamiento | kiteml2/so101-pickup-tray |
| Entradas | observation.state (6), observation.images.top (3x480x640), observation.images.gripper (3x480x640) |
| Salida | action (6) |
| Pasos de entrenamiento | 5.000 |
| Batch size | 2 |
| Tamano del repositorio | 7,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0-FAST descrita en el paper arXiv:2501.09747, una politica de vision-lenguaje-accion disenada para controlar robots a partir de observaciones visuales y de estado. La model card no detalla la composicion interna del transformer ni el esquema de tokenizacion de acciones, por lo que esos datos figuran como no disponibles. El checkpoint parte de lerobot/pi0fast-base y se afina de forma supervisada sobre el dataset kiteml2/so101-pickup-tray.

El entrenamiento se realizo con LeRobot durante 5.000 pasos con batch size 2, lo que corresponde a 10.000 muestras procesadas en total. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; el procedimiento descrito es el afinado estandar de una politica sobre un dataset de demostraciones. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de acciones de control de 6 dimensiones para un brazo robotico SO-101.
- Percepcion visual multimodal: procesa dos flujos de imagen de 3x480x640 (vista superior y vista de pinza).
- Fusion de estado articular (6 dimensiones) con observaciones visuales para producir la accion.
- Ejecucion de una tarea concreta de pick-and-place sobre una bandeja.
- Integracion nativa con el ecosistema LeRobot mediante get_policy_class("pi0_fast") y pre/postprocesadores.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible (no es un modelo de proposito general).

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo controla un brazo SO-101 para recoger y depositar una bandeja usando la vista superior y la vista de pinza como entrada, lo que permite montar una celda de manipulacion reproducible con hardware de bajo coste.
- Prototipado rapido de politicas VLA: sirve como punto de partida para equipos que quieren evaluar el flujo de LeRobot con π0-FAST antes de entrenar su propia tarea, ya que el codigo de carga y los pre/postprocesadores estan documentados.
- Generacion de datos sinteticos y evaluacion de pipelines: el checkpoint puede ejecutarse en bucle para comprobar la latencia y el comportamiento del pipeline de inferencia en un entorno controlado.
- Investigacion en aprendizaje por imitacion: permite reproducir el afinado de 5.000 pasos sobre un dataset pequeno y comparar curvas de aprendizaje con otras politicas.
- Integracion en cadenas de manipulacion industrial ligeras: para tareas de recogida y colocacion de piezas en bandejas con un unico brazo y camaras fijas.
- Base para afinado posterior: al estar construido sobre lerobot/pi0fast-base, puede reutilizarse como inicializacion para tareas relacionadas con el mismo robot y configuracion de camaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica tasa de exito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.449.982.704 parametros y pesos safetensors, el repositorio ocupa 7,7 GB, por lo que en precision completa se necesita aproximadamente esa cifra de memoria mas el overhead de las dos imagenes de entrada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del checkpoint (7,7 GB) sugiere que puede requerir GPUs con al menos 16 GB de VRAM en precision completa, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (libreria oficial del modelo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de robotica y no un LLM de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/v1-tray-pick-place-pi0_fast | 3.449.982.704 | no disponible | tasa de exito no publicada | no disponible | Hugging Face (9 descargas) |
| lerobot/pi0fast-base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se publica tasa de exito, por lo que no hay evidencia cuantitativa de fiabilidad en la tarea.
- El entrenamiento es muy corto (5.000 pasos, batch size 2), lo que limita la generalizacion fuera de la distribucion del dataset kiteml2/so101-pickup-tray.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El modelo esta especializado en un robot (SO-101) y una tarea (pick-and-place de bandeja); no es transferible sin reentrenamiento a otras morfologias o configuraciones de camaras.
- Depende de dos camaras con resolucion 3x480x640 y de un estado articular de 6 dimensiones; cambios en la configuracion de sensores invalidan la politica.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion cuando la escena difiere de la vista en entrenamiento; no hay mecanismo de seguridad documentado.
- No hay informacion sobre sesgos, idiomas ni comportamiento en entornos no estructurados.
- El numero de descargas (9) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-pi0_fast
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Dataset: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Paper π0-FAST: https://huggingface.co/papers/2501.09747
- LeRobot: https://github.com/huggingface/lerobot
- Documentacion de Kite: https://docs.kiteml.com/platform-api/training-runs
- Kite: https://kiteml.com
