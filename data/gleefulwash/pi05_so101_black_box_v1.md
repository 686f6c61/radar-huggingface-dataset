# GleefulWash/pi05_so101_black_box_v1

## Resumen

`GleefulWash/pi05_so101_black_box_v1` es un modelo de vision-lenguaje-accion (VLA) basado en pi0.5 de Physical Intelligence, afinado con LeRobot 0.7.0 para el brazo robotico SO-101. Lo desarrolla el usuario GleefulWash y parte de `SiddharthMaramreddy/pi05_so101_box_tray`, que a su vez deriva de `lerobot/pi05_base`. El modelo resuelve una unica tarea de manipulacion: recoger una caja negra, a partir de una camara de muneca y de una instruccion textual fija.

El entrenamiento se realizo durante 20.000 pasos sobre 70 demostraciones de una sola tarea, usando exclusivamente la camara de muneca a 640x480. La entrada combina imagenes, 6 posiciones articulares en grados (con pinza en rango 0-100) y una frase; la salida son 50 posiciones articulares futuras a 30 fps. El repositorio ocupa 9,7 GB e incluye el modelo fusionado completo en la raiz y adaptadores LoRA por checkpoint en `adapters/step_*`.

Su relevancia es acotada pero practica: sirve como ejemplo reproducible de afinado de un VLA sobre un brazo de bajo coste (SO-101) con LeRobot, y como punto de partida para quien quiera replicar el pipeline en su propio montaje. No es un modelo generalista: esta especializado en un entorno, una calibracion y un objeto concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: camara de muneca 640x480, 6 posiciones articulares y una frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (solo se documento la frase de entrenamiento en ingles) |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (libreria lerobot); modelo fusionado en la raiz y LoRA en `adapters/step_*` |

## Arquitectura y entrenamiento

El modelo es un VLA pi0.5 afinado con LeRobot 0.7.0 sobre el brazo SO-101. La cadena de derivacion es `lerobot/pi05_base` (pi0.5 de Physical Intelligence) -> `SiddharthMaramreddy/pi05_so101_box_tray` -> este checkpoint. La informacion disponible no detalla el numero de parametros ni la arquitectura interna (transformer, mecanismo de atencion, etc.), por lo que esos datos quedan como no disponibles.

El afinado se ejecuto durante 20.000 pasos sobre 70 demostraciones de una unica tarea, con la camara de muneca a 640x480 como unica entrada visual. La entrada incluye 6 posiciones articulares en grados (pinza 0-100) y una frase exacta: "pick up the black box". La salida son 50 posiciones articulares futuras a 30 fps. El repositorio contiene el modelo fusionado completo y, en `adapters/step_*`, el LoRA de cada checkpoint guardado, que requiere los pesos de `SiddharthMaramreddy/pi05_so101_box_tray` junto con la lista de camaras y la normalizacion del `config.json` de este repositorio. No se documento el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de trayectorias de articulaciones: produce 50 posiciones futuras a 30 fps a partir de una observacion.
- Control de brazo robotico SO-101: 6 articulaciones en grados, con pinza en rango 0-100.
- Percepcion visual limitada a la camara de muneca a 640x480.
- Seguimiento de una instruccion textual fija ("pick up the black box").
- Tarea unica: recoger una caja negra en el montaje de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision general, audio ni capacidades multilingues.

## Casos de uso

- Replicacion del pipeline de afinado VLA: el repositorio sirve como referencia para entrenar pi0.5 con LeRobot 0.7.0 sobre un brazo SO-101, reutilizando la configuracion de camaras y normalizacion documentada.
- Punto de partida para fine-tuning propio: al estar disponible el modelo fusionado y los LoRA por checkpoint, se puede continuar el entrenamiento con demostraciones propias antes de desplegar en otro montaje.
- Demostracion de manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger una caja negra sobre el entorno y calibracion de entrenamiento, util como prueba de concepto.
- Investigacion en robotica de bajo coste: permite estudiar el comportamiento de un VLA sobre un brazo economico con una sola camara de muneca.
- Evaluacion de tecnicas de adaptacion (LoRA) en VLA: los adaptadores por paso permiten comparar checkpoints intermedios frente al modelo fusionado.
- Integracion en un panel de control: el enlace al repositorio de codigo incluye un panel y una guia para ejecutar el modelo sobre el brazo real, con la advertencia de limitar la velocidad y mantener la mano cerca del boton de parada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ninguna prueba offline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 9,7 GB, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta la carga mediante `PI05Policy.from_pretrained` de LeRobot (`lerobot.policies.pi05.modeling_pi05`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GleefulWash/pi05_so101_black_box_v1` | Este modelo | no disponible | no disponible | gemma | Hugging Face, 27 descargas |
| `SiddharthMaramreddy/pi05_so101_box_tray` | Modelo base del que deriva | no disponible | no disponible | no disponible | Hugging Face |
| `lerobot/pi05_base` | Base original (pi0.5 de Physical Intelligence) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico brazo, con su calibracion, posiciones de camara, mesa y objetos concretos; se espera tener que afinar con demostraciones propias antes de que funcione en otros entornos.
- Tarea unica y frase fija ("pick up the black box"): no generaliza a otras instrucciones ni objetos.
- Solo camara de muneca a 640x480; sin otras vistas.
- No se ejecuto ninguna prueba offline, por lo que no hay metricas de exito publicadas.
- Al ejecutarlo en un brazo real, la model card recomienda limitar la velocidad y mantener la mano cerca del boton de parada.
- Licencia gemma: aplican los terminos de uso de Gemma; conviene revisar las restricciones para uso comercial.
- Los adaptadores LoRA en `adapters/step_*` requieren los pesos de `SiddharthMaramreddy/pi05_so101_box_tray` y la lista de camaras y normalizacion del `config.json` de este repositorio.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_black_box_v1
- Modelo base: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Base original pi0.5: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/GleefulWash/so101_black_box
- Dataset adicional: https://huggingface.co/datasets/GleefulWash/so101_5_objects
- Codigo, panel y guia: https://github.com/Tushaarkolipakula/LeRobot
- Otros modelos del autor: https://huggingface.co/GleefulWash/pi05_so101_model_6, https://huggingface.co/GleefulWash/pi05_so101_model_5b, https://huggingface.co/GleefulWash/pi05_so101_model_5
