# GleefulWash/pi05_so101_black_box_v1

## Resumen

pi05_so101_black_box_v1 es un modelo de vision-lenguaje-accion (VLA) publicado por el usuario GleefulWash en Hugging Face. Se trata de un ajuste fino del modelo pi0.5 de Physical Intelligence, partiendo concretamente de la variante SiddharthMaramreddy/pi05_so101_box_tray, que a su vez deriva de lerobot/pi05_base. El modelo esta especializado en controlar un brazo robotico SO-101 para una unica tarea: recoger una caja negra.

El entrenamiento se realizo con LeRobot 0.7.0 durante 20.000 pasos sobre 70 demostraciones de una sola tarea, utilizando unicamente la camara de muneca. El modelo recibe imagenes de 640x480, seis posiciones articulares en grados (con pinza en rango 0-100) y una instruccion en lenguaje natural, y produce 50 posiciones articulares futuras a 30 fps.

Su relevancia es acotada: es un artefacto de investigacion reproducible dentro del ecosistema LeRobot, no un modelo de proposito general. El repositorio contiene el modelo fusionado completo en la raiz y los adaptadores LoRA de cada checkpoint en `adapters/step_*`. No se han publicado resultados de evaluacion offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5), implementada en LeRobot como PI05Policy |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de entrenamiento en ingles) |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (modelo fusionado en la raiz; LoRA por checkpoint en `adapters/step_*`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un modelo de vision-lenguaje-accion que combina un backbone de vision-lenguaje con una cabeza de prediccion de acciones. En este caso se emplea la implementacion PI05Policy de LeRobot 0.7.0. La entrada son imagenes de la camara de muneca a 640x480, el estado articular (6 posiciones en grados, pinza 0-100) y una frase de instruccion; la salida es una secuencia de 50 posiciones articulares futuras a 30 fps.

El ajuste fino se realizo durante 20.000 pasos sobre 70 demostraciones de una unica tarea, correspondientes al dataset GleefulWash/so101_black_box. La unica instruccion de entrenamiento fue `pick up the black box`. El repositorio incluye tanto el modelo fusionado como los adaptadores LoRA de cada checkpoint guardado, que requieren los pesos del modelo base junto con la lista de camaras y la normalizacion del `config.json` de este repositorio. No se documento el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones motoras: predice 50 posiciones articulares futuras a 30 fps para un brazo SO-101.
- Percepcion visual: procesa imagenes de una camara de muneca a 640x480.
- Seguimiento de instrucciones en lenguaje natural: responde a la frase `pick up the black box`.
- Tarea unica: recoger una caja negra en el entorno de entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo se entreno con una instruccion en ingles.
- Capacidades especiales (modo thinking, vision adicional, audio): no disponibles.

## Casos de uso

- Recogida de objetos en laboratorio: el modelo puede ejecutar la tarea de recoger una caja negra con un brazo SO-101 en el montaje exacto de entrenamiento, util como punto de partida reproducible en experimentos de robotica.
- Base para ajuste fino con nuevas demostraciones: al ser un checkpoint especializado, sirve como inicializacion para entrenar tareas propias con LeRobot sobre el mismo brazo.
- Docencia y prototipado en VLA: permite a estudiantes e investigadores inspeccionar un pipeline completo de pi0.5 con LeRobot, desde el dataset hasta la politica entrenada.
- Evaluacion de infraestructura de entrenamiento: util para validar flujos de trabajo con LoRA y checkpoints intermedios en LeRobot 0.7.0.
- Pruebas de similitud de dominio: sirve para medir cuanto degrada el rendimiento al cambiar calibracion, camaras u objetos, dado que el autor advierte que hace falta reajuste fuera del entorno original.
- Referencia de comparacion: como artefacto de una sola tarea, permite contrastar variantes de pi0.5 sobre el mismo brazo y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna prueba offline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 9,7 GB, pero no se debe inferir de ahi el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.7.0 mediante `PI05Policy.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica robotica.
- Latencia y throughput: no disponibles; la salida se define a 30 fps, pero no se publican mediciones reales.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GleefulWash/pi05_so101_black_box_v1 | VLA pi0.5 para SO-101 | 20.000 pasos, 70 demos, 1 tarea | no disponible | gemma | Hugging Face, 0 descargas |
| SiddharthMaramreddy/pi05_so101_box_tray | VLA pi0.5 para SO-101 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/pi05_base | VLA pi0.5 base | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado para una unica tarea y una unica instruccion (`pick up the black box`); no generaliza a otras ordenes.
- Dependiente de la calibracion del brazo, la posicion de las camaras, la mesa y los objetos concretos del entrenamiento.
- El autor recomienda reajustar con demostraciones propias antes de usarlo en otro montaje.
- No se ejecuto ninguna prueba offline, por lo que no hay evidencia cuantitativa de exito.
- Riesgo de alucinacion y sesgos: no documentados; al ser un modelo de acciones, el fallo se manifiesta como movimientos incorrectos.
- Advertencia de seguridad: limitar la velocidad y mantener la mano cerca del boton de parada al operar un brazo real.
- Licencia gemma: se aplican los terminos de uso de Gemma, que imponen restricciones adicionales para uso comercial.
- Solo se uso la camara de muneca; no hay percepcion de terceros puntos de vista.
- Idiomas: no se declaran idiomas soportados; las instrucciones de entrenamiento estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_black_box_v1
- Modelo base: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo original pi0.5 en LeRobot: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: GleefulWash/so101_black_box (referenciado en la model card)
