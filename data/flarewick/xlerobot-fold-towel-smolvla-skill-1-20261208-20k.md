# flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-20k

## Resumen

El modelo `flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-20k` es un checkpoint de politica robotica obtenido mediante ajuste fino de SmolVLA sobre el robot bimanual XLeRobot. Lo desarrolla el usuario flarewick y resuelve una tarea muy concreta: doblar una toalla plana por la mitad una sola vez, siguiendo la instruccion en chino `将平铺的毛巾对折一次`. El entrenamiento parte de `lerobot/smolvla_base` y utiliza 50 demostraciones bimanuales del dataset `sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208`.

Tecnicamente es una politica vision-language-action (VLA) compacta: 450.046.176 parametros en formato safetensors, empaquetada con la libreria LeRobot. El modelo recibe instruccion de tarea, tres flujos RGB (camara superior y dos camaras de muneca) y un estado articular de 12 dimensiones, y predice acciones de 12 dimensiones. El checkpoint corresponde a 20.000 pasos de ajuste fino.

Su relevancia es la de un ejemplo reproducible de especializacion de un VLA generico en una habilidad bimanual concreta con pocos datos, dentro del ecosistema LeRobot. No es un modelo de proposito general: es una skill empaquetada para inferencia en un montaje XLeRobot concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de SmolVLA, con backbone SmolVLM2-500M-Video-Instruct |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instruccion de entrenamiento esta en chino) |
| Licencia | no disponible en el repo; los pesos upstream de SmolVLA y SmolVLM2 son Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.9 GB, con tokenizer y processor para LeRobot) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA, una politica VLA que combina un backbone vision-language SmolVLM2-500M-Video-Instruct con un cabezal de acciones. La entrada se compone de la instruccion de tarea en lenguaje natural, tres imagenes RGB (camara superior, muneca izquierda y muneca derecha) y un vector de estado articular de 12 dimensiones; la salida es un vector de accion de 12 dimensiones, coherente con un montaje bimanual de 12 grados de libertad.

El ajuste fino se realizo durante 20.000 pasos sobre 50 demostraciones bimanuales especificas de la habilidad de doblar toalla. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitacion en robotica, lo esperable es entrenamiento supervisado sobre demostraciones, pero no se confirma en la model card. No se documentan innovaciones tecnicas adicionales mas alla del propio pipeline SmolVLA.

## Capacidades

- Generacion de acciones motoras bimanuales de 12 dimensiones a partir de observaciones visuales y estado articular.
- Seguimiento de instrucciones de tarea en lenguaje natural (entrenado con una instruccion concreta en chino).
- Percepcion multimodal con tres camaras RGB simultaneas (vista superior y dos vistas de muneca).
- Ejecucion de una habilidad especifica: doblar una toalla plana por la mitad una vez.
- Integracion nativa con LeRobot para carga de checkpoint, tokenizer y processor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto general.

## Casos de uso

- Investigacion en manipulacion bimanual: servir como punto de partida reproducible para estudiar el ajuste fino de SmolVLA en tareas de doblado con pocas demostraciones (50 episodios).
- Benchmark de habilidades: evaluar la transferencia de un VLA generico a una skill concreta y medir la tasa de exito en el montaje XLeRobot.
- Base para ajuste fino adicional: el checkpoint puede reutilizarse como inicializacion para variantes de la tarea (otros tejidos, otras trayectorias de doblado) dentro de LeRobot.
- Docencia y prototipado en robotica: ejemplo completo de pipeline VLA con instruccion, vision multi-camara y estado articular, util para cursos y laboratorios.
- Validacion de infraestructura: probar el despliegue de politicas LeRobot en hardware real o simulado antes de escalar a tareas mas complejas.
- Comparacion de estrategias de entrenamiento: medir el efecto del numero de pasos (20.000) y del numero de demostraciones (50) sobre el rendimiento de la habilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en safetensors (0,9 GB de repo), la inferencia en precision nativa requiere del orden de 1-2 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer modernas, pero no se documenta compatibilidad.
- Cabe en GPU consumer: previsiblemente si por tamano de parametros, sin confirmacion oficial.
- Opciones de despliegue: LeRobot (libreria indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-20k | 450.046.176 | no disponible | Doblado de toalla bimanual (skill unica) | no disponible (upstream Apache 2.0) | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base de proposito general para robotica | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | no disponible en la informacion | no disponible | Modelo vision-language base | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para una habilidad y una instruccion concretas; no generaliza a otras tareas sin nuevo ajuste fino.
- Dependencia del montaje: asume una configuracion XLeRobot concreta con tres camaras y 12 dimensiones de estado/accion; otro hardware requerira adaptacion.
- Idioma: la instruccion de entrenamiento esta en chino; no se documenta soporte multilingue.
- Datos limitados: 50 demostraciones y 20.000 pasos; riesgo de sobreajuste y de baja robustez ante variaciones de iluminacion, posicion o tipo de toalla.
- Licencia: la licencia del checkpoint no esta indicada en el repo; los pesos upstream son Apache 2.0, pero conviene verificar `LICENSE.upstream.txt` antes de uso comercial.
- Sin benchmarks publicados ni descargas: no hay evidencia cuantitativa de tasa de exito ni validacion externa.
- Riesgo de alucinacion en el sentido de acciones no validas o fuera de distribucion cuando la escena difiere de la de entrenamiento; no se documentan salvaguardas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-20k
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Backbone SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208 (referenciado en la model card)
