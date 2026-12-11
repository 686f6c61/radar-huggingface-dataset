# Dexverse-CSI/dexverse-dp-image

## Resumen

`dexverse-dp-image` es una coleccion de politicas de imitacion basadas en Diffusion Policy (LeRobot 0.4.2) desarrolladas por Dexverse-CSI para el control de manos roboticas diestras. No se trata de un modelo unico, sino de un conjunto de checkpoints entrenados de forma independiente por cada combinacion de tarea y tipo de mano (wuji, shadow, inspire, allegro, leap y sharpa), a partir de 50 episodios de teleoperacion del dataset `Dexverse-CSI/dv-demos-v0`.

El modelo resuelve el problema de generar trayectorias de accion continuas de 28 dimensiones (posiciones articulares) a partir de dos flujos de imagen (camara en tercera persona y camara en la mano) mas el estado articular, en tareas bimanuales y funcionales como levantar una caja, golpear con un martillo o agarrar una tetera. Es relevante porque publica tasas de exito medibles por tarea y por morfologia de mano, lo que permite comparar directamente la transferibilidad de una misma politica entre distintos hardware de mano diestra.

La arquitectura es una UNet convolucional condicionada por observaciones visuales procesadas con ResNet18 (una por camara), con un planificador DDPM de 100 pasos. El repositorio ocupa 118,5 GB, refleja el caracter multi-checkpoint y esta publicado con licencia "other" (no estandar), lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (UNet condicional + DDPM), backbone visual ResNet18 por camara |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de robot; horizonte de accion 16, ejecucion 8) |
| Tipos de cuantizacion | no disponible (pesos en fp32 durante entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robotica, sin entrada/salida de lenguaje) |
| Licencia | other (no estandar; revisar terminos del autor) |
| Formato de pesos | safetensors (estructura LeRobot `pretrained_model`: `config.json`, `model.safetensors`, procesadores, `train_config.json`) |

## Arquitectura y entrenamiento

Cada checkpoint es una Diffusion Policy oficial de LeRobot 0.4.2. La entrada consta de dos camaras (third_person y eye_in_hand) a 480x640, redimensionadas de forma bilineal a 240x320 y recortadas aleatoriamente a 216x288, procesadas por una ResNet18 independiente por camara. El estado es un vector de 28 dimensiones de posiciones articulares (n_obs 2) y la accion tambien es de 28 dimensiones, con horizonte de prediccion 16 y ejecucion de 8 pasos. La UNet tiene canales [512, 1024, 2048] y el proceso de difusion usa DDPM con 100 pasos.

El entrenamiento emplea Adam con learning rate 1e-4 y scheduler coseno, batch de 64, 300 epocas, semilla 42, precision fp32 y sin EMA. Se guarda un snapshot cada 50 epocas y se selecciona como `best` el que obtiene mas exitos sobre los episodios 0-9 del conjunto de evaluacion (en caso de empate, el mas tardio). La evaluacion final realiza 50 rollouts restaurando el estado inicial de los episodios 0-49, con un maximo de 3000 pasos y sin semilla fija. Los datos de entrenamiento son los 50 episodios de teleoperacion por tarea de `Dexverse-CSI/dv-demos-v0`, con layout `v0/teleop_lerobot/<categoria>/<Task>/<robot_type>/`. No se documenta el numero total de tokens ni de frames, ni si hubo RLHF/DPO (no aplica en este paradigma).

## Capacidades

- Generacion de acciones motoras continuas de 28 dimensiones para manos diestras a partir de observaciones visuales y propioceptivas.
- Control bimanual (tareas LiftCarton, LiftTray) y control funcional de una sola mano (HammerStrike, GraspKettle, GraspPan, PourMug, GraspTwoItems, GraspBleach, SlideUtilityKnife-v1, OpenFlatFolder-v1).
- Generalizacion entre seis morfologias de mano: wuji, shadow, inspire, allegro, leap y sharpa.
- Politica de imitacion por tarea: no hay un modelo unico multitarea, sino un checkpoint por par (tarea, mano).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico; es una politica de control motor.
- No tiene capacidades multilingues ni de vision semantica general; las camaras se usan como condicionamiento de la politica.
- No dispone de modo "thinking" ni etiquetas think; no es un modelo generativo de texto.

## Casos de uso

- Manipulacion bimanual en laboratorio: usar los checkpoints `LiftCarton` o `LiftTray` para levantar cajas o bandejas con dos manos, aprovechando tasas de exito de hasta 1,00 en wuji, shadow, allegro y leap para LiftCarton.
- Tareas funcionales de percusion: el checkpoint `HammerStrike` de inspire alcanza 0,94 (47/50), lo que lo hace adecuado para experimentos de golpeo controlado con esa morfologia.
- Agarre de objetos con asa: `GraspKettle` con shadow logra 0,84 (42/50), util para estudiar agarres de objetos con geometria compleja y asa.
- Transferencia entre morfologias: comparar el mismo checkpoint de tarea entre manos permite analizar que morfologia generaliza mejor (por ejemplo, inspire domina en HammerStrike y GraspPan; shadow en GraspKettle).
- Benchmark interno de politicas de imitacion: el repositorio sirve como linea base reproducible (semilla 42, 50 rollouts, criterios documentados) para comparar nuevas politicas de difusion.
- Investigacion en simulacion: los checkpoints entrenados en `vast-isaac` o `a4` permiten reproducir experimentos en Isaac Sim con las mismas condiciones de camara y estado.
- Docencia y prototipado: el formato LeRobot `pretrained_model` facilita cargar la politica en un pipeline existente sin reentrenar, aunque con las limitaciones de licencia indicadas.

## Benchmarks y rendimiento

Los resultados publicados son tasas de exito (exitos/50 rollouts) del checkpoint `best` por tarea y mano, actualizados el 2026-11-10.

| Tarea | wuji | shadow | inspire | allegro | leap | sharpa |
|---|---|---|---|---|---|---|
| LiftCarton | 1,00 (50/50) | 1,00 (50/50) | 0,98 (49/50) | 1,00 (50/50) | 1,00 (50/50) | 0,86 (43/50) |
| LiftTray | 0,92 (46/50) | 0,92 (46/50) | 0,94 (47/50) | 0,88 (44/50) | 0,42 (21/50) | 0,92 (46/50) |
| HammerStrike | 0,64 (32/50) | 0,50 (25/50) | 0,94 (47/50) | 0,40 (20/50) | 0,26 (13/50) | 0,34 (17/50) |
| GraspKettle | 0,32 (16/50) | 0,84 (42/50) | 0,64 (32/50) | 0,58 (29/50) | 0,58 (29/50) | 0,40 (20/50) |
| GraspPan | 0,38 (19/50) | 0,42 (21/50) | 0,72 (36/50) | 0,54 (27/50) | 0,04 (2/50) | 0,46 (23/50) |
| PourMug | 0,38 (19/50) | 0,38 (19/50) | 0,54 (27/50) | 0,42 (21/50) | no disponible | 0,28 (14/50) |
| GraspTwoItems | 0,04 (2/50) | 0,06 (3/50) | no disponible | 0,40 (20/50) | 0,00 (0/50) | 0,00 (0/50) |
| GraspBleach | 0,02 (1/50) | 0,06 (3/50) | 0,04 (2/50) | no disponible | 0,00 (0/50) | 0,02 (1/50) |
| SlideUtilityKnife-v1 | no disponible | 0,00 (0/50) | 0,00 (0/50) | 0,02 (1/50) | no disponible | 0,00 (0/50) |
| OpenFlatFolder-v1 | 0,18 (9/50) | 0,34 (17/50) | 0,22 (11/50) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar de robotica (por ejemplo, LIBERO, RoboMimic o Meta-World) en la informacion disponible; las cifras anteriores son evaluaciones internas del autor sobre el dataset de teleoperacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con backbone ResNet18 por camara y UNet de canales hasta 2048, la inferencia en fp32 requiere una GPU con al menos 8-16 GB en funcion del batch y del numero de pasos de difusion; no se documenta la cifra exacta.
- GPU recomendadas: no disponibles en la model card. El entrenamiento se realizo en infraestructura `vast-isaac` y `a4`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas (RTX 4080, RTX 4090) para inferencia con batch pequeno, aunque no esta verificado en la informacion proporcionada.
- Opciones de despliegue: LeRobot 0.4.2 como libreria principal; el formato `pretrained_model` es compatible con el ecosistema LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a politicas de robotica).
- Latencia y throughput: no disponibles. La evaluacion usa un maximo de 3000 pasos por rollout sin semilla, pero no se publican tiempos por paso ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dexverse-dp-image | Diffusion Policy (UNet) | no disponible | horizonte 16, ejecucion 8 | Tasas de exito por tarea y mano (ver tabla) | other | Hugging Face |
| Diffusion Policy original (Chi et al.) | Diffusion Policy (UNet) | no disponible | horizonte configurable | Resultados en RoboMimic/LIBERO, no comparables directamente | MIT (codigo) | Repositorio publico |
| ACT (Action Chunking Transformer) | Transformer de imitacion | no disponible | horizonte configurable | Usado como baseline en LeRobot | Apache 2.0 (LeRobot) | Hugging Face / LeRobot |
| Pi0 / pi0.5 | VLA (vision-language-action) | no disponible | contexto multimodal | Benchmarks generales de robotica | no disponible | Hugging Face |

La comparacion directa con estos modelos no es posible con los datos disponibles: no se han publicado evaluaciones cruzadas ni cifras en los mismos entornos. La ventaja de `dexverse-dp-image` es la cobertura sistematica de seis morfologias de mano diestra sobre tareas identicas, algo que los baselines genericos no ofrecen.

## Limitaciones y advertencias

- Licencia "other": no es una licencia estandar de codigo abierto; es imprescindible revisar los terminos del autor antes de uso comercial o redistribucion.
- Un checkpoint por par (tarea, mano): no hay un modelo multitarea unico, lo que multiplica el espacio de almacenamiento (118,5 GB en total) y complica el despliegue.
- Tasas de exito muy bajas en varias combinaciones: GraspBleach (0,02-0,06), SlideUtilityKnife-v1 (0,00-0,02) y GraspTwoItems (0,00-0,40) indican que la politica no es fiable en esas tareas.
- Fuerte dependencia de la morfologia: leap obtiene 0,04 en GraspPan y 0,42 en LiftTray, frente a 0,72 y 0,94 de inspire; no se debe asumir transferibilidad entre manos.
- Evaluacion limitada a 50 rollouts por checkpoint y sin semilla fija, lo que reduce la robustez estadistica de las cifras.
- Sin datos de sesgos, alucinacion o comportamiento fuera de distribucion: al ser una politica de robotica, el riesgo principal es la ejecucion de acciones inseguras en entornos fisicos, no la generacion de texto.
- No se documentan los terminos de uso, la procedencia exacta de los datos de teleoperacion ni las condiciones de seguridad para operar las manos reales.
- No hay soporte de lenguaje, tool calling ni agentes; no debe evaluarse con criterios de modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/dexverse-dp-image
- Dataset de demostraciones: https://huggingface.co/datasets/Dexverse-CSI/dv-demos-v0
- LeRobot (libreria): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original de Chi et al.): no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
