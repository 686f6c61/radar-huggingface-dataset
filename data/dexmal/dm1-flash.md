# Dexmal/DM1-Flash

## Resumen

DM1-Flash es un modelo fundacional para robots de 5,4B parametros desarrollado por Dexmal, publicado bajo licencia Apache 2.0 y construido como ajuste fino sobre Qwen/Qwen3.5-4B. Su propuesta es unificar el razonamiento y la manipulacion diestra en una unica politica: el modelo aprende tanto "que hacer" como "como moverse" a partir de demostraciones acompanadas de la justificacion de cada accion. El pipeline declarado en el Hub es `robotics` y las etiquetas del modelo lo clasifican como vision-language-action (VLA).

La relevancia inmediata es que incluye una representacion de accion compartida que permite transferencia zero-shot entre configuraciones de robot distintas, y soporta dos modos de inferencia: uno con razonamiento explicito (modo Thinking) y otro directo de baja latencia (Non-Thinking). El modelo puede leer texto presente en la escena, planificar y ejecutar tareas de varios pasos y corregir errores a partir de retroalimentacion visual.

Tecnicamente se distribuye en formato safetensors con 5.399.509.568 parametros y 21,6 GB de tamano de repositorio, y viene acompanado de un runtime propietario de despliegue (Dexinf, imagen Docker `dexmal/dexinf:runtime-0.1.1`) que expone un servidor HTTP con endpoints de inferencia por robot. No se declaran idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre Qwen/Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.399.509.568 (5,4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; el runtime Dexinf no documenta cuantizaciones en la informacion) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline del Hub | robotics |
| Tamano del repositorio | 21,6 GB |

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible una descripcion detallada de la arquitectura interna (numero de capas, mecanismo de atencion, dimensiones del encoder visual o del head de acciones). Lo que si se indica es que DM1-Flash parte de Qwen/Qwen3.5-4B como modelo base, que es un modelo vision-language-action con un modelo fundacional de 5B parametros pensado para control de robots, y que unifica razonamiento y manipulacion diestra en una sola politica.

La innovacion tecnica destacada en la model card es doble: por un lado, el entrenamiento con demostraciones emparejadas con la justificacion razonada de cada accion (lo que el autor describe como aprender "que hacer" y "como moverse" conjuntamente); por otro, una representacion de accion compartida que habilita transferencia zero-shot entre configuraciones de robot. No se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documenta en la informacion disponible ningun mecanismo de decodificacion especulativa o atencion lineal.

El modelo expone dos modos de funcionamiento: modo Thinking, que devuelve campos `thinking` y `answer` adicionales a la accion, y modo Non-Thinking, que genera la accion directamente con menor latencia. La model card menciona etiquetas think asociadas al modo de razonamiento, sin detallar el formato exacto de esas etiquetas.

## Capacidades

- Control de robot y manipulacion diestra a traves de una politica VLA, con salida de acciones en formato de multiples pasos (en el ejemplo PiperX, 50 pasos con 14 valores cada uno).
- Razonamiento explicito activable mediante el modo Thinking (`--mode cot`), que devuelve los campos `thinking` y `answer`.
- Planificacion y ejecucion de tareas de varios pasos (multistep tasks).
- Correccion de errores a partir de retroalimentacion visual.
- Lectura de texto presente en la escena (OCR de escena aplicado al control).
- Transferencia zero-shot entre configuraciones de robot gracias a una representacion de accion compartida.
- Soporte multisensor visual: el ejemplo de inferencia envia tres imagenes (`head.png`, `left.png`, `right.png`).
- Perfiles de robot predefinidos: `dosw1`, `aloha`, `yam`, `nexarm`, `franka`, `so101_nexarm`, `so101`, `arx5` y `piperx`.
- Modos de control configurables: espacio de accion TCP absoluto o comandos articulares (con cinematica inversa resuelta por el servidor).
- Unidades articulares seleccionables: grados LeRobot, radianes URDF o normalizado LeRobot (con fichero de calibracion opcional).
- No se informa en la documentacion disponible sobre tool calling, function calling ni soporte de agentes de texto generico.

## Casos de uso

- Manipulacion diestra sobre brazo PiperX en laboratorio: el cliente `infer.py` envia estados articulares y tres vistas de camara, y el servidor devuelve 50 pasos de accion de 14 valores. Es el flujo de referencia y sirve como punto de partida para integraciones propias.
- Control de brazo Franka en entorno industrial: seleccionando el perfil `franka` con `--robot`, el servidor adapta el espacio de acciones y devuelve comandos en el formato del robot. Util para celdas de pick-and-place que requieren cinematica inversa resuelta en servidor.
- Automatizacion de tareas con lectura de etiquetas o texto en escena: el modelo incorpora lectura de texto en la imagen, lo que permite controlar tareas que dependen de identificar etiquetas, codigos o instrucciones visibles en el entorno.
- Sistemas de manipulacion multi-robot: la representacion de accion compartida y el catalogo de perfiles (`aloha`, `yam`, `arx5`, `so101`, etc.) permiten reutilizar el mismo checkpoint en robots distintos sin reentrenar, reduciendo el coste de despliegue por estacion.
- Ejecucion de tareas de varios pasos con recuperacion de errores: en modo Thinking, el modelo devuelve razonamiento y respuesta ademas de la accion, lo que resulta adecuado para tareas donde conviene auditar la decision y corregir trayectorias a partir de retroalimentacion visual.
- Despliegue de baja latencia en produccion: desactivando el modo de razonamiento (`no_cot`, valor por defecto), el modelo genera acciones directamente, adecuado para bucles de control que no pueden absorber la latencia adicional del razonamiento.
- Teleoperacion asistida y prototipado rapido de politicas: con el runtime Dexinf en un contenedor Docker sobre una RTX 4090 de 24 GB, un equipo puede levantar un servidor de inferencia local en minutos, sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: probado en una sola RTX 4090 de 24 GB tanto en modo Thinking como en modo Non-Thinking, segun la model card. No se indica el pico exacto de VRAM consumido.
- GPU verificadas: RTX 4090 (24 GB), H100 80GB HBM3 y RTX PRO 6000 Blackwell. La deteccion de GPU es automatica en el runtime, con perfiles seleccionables (`nvidia/rtx4090`, `nvidia/h100`, `nvidia/pro6000`).
- GPUs no soportadas explicitamente: RTX 4090 D, H100 PCIe y H200.
- Memoria de host: aproximadamente 21 GiB de RAM libre al arrancar y 20,2 GiB de espacio en disco para el modelo, mas espacio adicional para Docker, ficheros de runtime y caches.
- Requisitos de sistema: Linux x86-64, Docker, NVIDIA Container Toolkit y driver compatible con CUDA 12.8.
- Opciones de despliegue documentadas: solo Dexinf (`dexmal/dexinf:runtime-0.1.1`) mediante `serve-checkpoint` sobre un servidor HTTP en `127.0.0.1:8000`, con endpoints `/ready`, `/v1/infer` y `GET /{robot}/metadata`. La model card menciona vLLM-Omni como enlace de seccion ("Deploy with vLLM-Omni"), pero no se incluyen detalles en la informacion disponible. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras; el cliente permite leer `metadata.latency_ms` en la respuesta del servidor para medir la latencia real.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de especificaciones verificables de modelos comparables de la categoria VLA (parametros, contexto, benchmarks) para construir una tabla comparativa fiable. Se indica por tanto "no disponible".

Lo unico contrastable con datos de la propia informacion es el modelo base del que deriva: Qwen/Qwen3.5-4B (4B parametros, licencia y contexto no disponibles en esta ficha). DM1-Flash anade el componente de vision-language-action y la representacion de accion compartida sobre esa base, dentro de una licencia Apache 2.0.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de Qwen/Qwen3.5-4B hereda el comportamiento del modelo base en lo relativo a texto y vision; los datos de sesgo de ambas piezas no estan disponibles en la informacion.
- Riesgo de alucinacion: no hay datos de evaluacion factual ni de tasas de error en control. En tareas roboticas el fallo de accion puede tener consecuencias fisicas, por lo que exige validacion en entorno controlado antes de produccion.
- Idiomas soportados no declarados. Las instrucciones de ejemplo estan en ingles ("pick up the blue block"), y no se confirma cobertura multilingue ni soporte de castellano.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero es imprescindible revisar tambien las condiciones del modelo base Qwen/Qwen3.5-4B y del runtime propietario Dexinf, que se distribuye como imagen Docker separada y no esta bajo la licencia del modelo.
- El runtime Dexinf impone restricciones operativas relevantes: el flag `--candidate` es obligatorio en esta version, la GPU debe coincidir con el perfil seleccionado y modelos como RTX 4090 D, H100 PCIe y H200 no estan soportados.
- La longitud de contexto y los tipos de cuantizacion no estan disponibles, lo que limita la planificacion de despliegue en entornos con restricciones de memoria o de ventana de observacion.
- No se documenta la validacion de seguridad ni los limites fisicos de los comandos de accion generados; cualquier despliegue debe anadir limitadores de par, velocidad y espacio de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/Dexmal/DM1-Flash
- Informe tecnico (PDF): https://dexmal.github.io/opendm/paper/DM1-Flash-Towards-Dexterous-Intelligence.pdf
- Blog tecnico: https://www.dexmal.com/blog/dm1-flash
- Repositorio GitHub OpenDM: https://github.com/dexmal/opendm
- ModelScope: https://www.modelscope.cn/models/Dexmal/DM1-Flash
- Plataforma MaaS de Dexmal: https://maas.dexmal.com/
- Imagen Docker de Dexinf: https://hub.docker.com/r/dexmal/dexinf
