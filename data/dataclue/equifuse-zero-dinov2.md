# DataClue/EquiFuse-Zero-DINOv2

## Resumen

EquiFuse-Zero-DINOv2 es un modelo de vision-lenguaje-accion (VLA) para manipulacion robotica desarrollado por DataClue (Ada Mao) sobre el backbone congelado `facebook/dinov2-small` (`dinov2_vits14`). Su propuesta central es sustituir hardware fisico adicional —una camara de muneca en movimiento y sensores de fuerza/par de 6 ejes— por dos mecanismos software: una vista sintetica "eye-in-hand" (`CalibratedSoftWrist`) y una supervision auxiliar de fisica de contacto (`Wrench Aux-Only`) que solo se usa durante el entrenamiento y no requiere entrada en inferencia.

El modelo se distribuye como checkpoint de LeRobot (`2000/checkpoint.pt`, repo de 0,2 GB) y se evalua en un programa empirico de 8 estudios, 5 datasets y 1.050 rollouts en MuJoCo 4.1, donde reporta 96,7% de exito en distribucion (ID), 22,5% fuera de distribucion (OOD) y 0% de objetos caidos, superando a una receta con camara de muneca fisica en la metrica combinada (59,6% frente a 52,1%).

Es relevante porque ataca un problema practico de despliegue: el coste, la calibracion y la fragilidad del hardware sensorial en robots manipuladores, ofreciendo una alternativa que solo necesita la camara fija de pecho y el estado de las articulaciones en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre backbone ViT congelado `dinov2_vits14` (`facebook/dinov2-small`) con modulo `EquiFuseWrapper` (foveator aprendido de 1 cabeza, `latent_dim=256`, `state_dim=14`, `aux_wrench_dim=6`) |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el backbone DINOv2-small tiene ~22 M de parametros, el resto no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`2000/checkpoint.pt`) para LeRobot |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` congelado como extractor visual y anade un `EquiFuseWrapper` que envuelve la politica. El wrapper aplica dos transformaciones: (1) un `SpatialFoveator` aprendido (`foveator="learned_1h"`) que genera una vista sintetica equivalente a una camara de muneca ("software eye-in-hand") a partir de la imagen fija de pecho, y (2) la eliminacion de la entrada cruda de fuerza/par en inferencia, sustituida por una perdida auxiliar (`aux_loss`) que supervisa la fisica de contacto solo durante el entrenamiento (`Wrench Aux-Only`). La dimension de estado es 14 y la latente 256.

El entrenamiento se enmarca en el programa descrito por el autor: 8 estudios, 5 datasets y 1.050 rollouts en MuJoCo 4.1, con evaluacion adicional en robots reales (AgiBotWorld2026 G2, humanoide movil, y EgoSteer-RealWorld, robot diestro de 5 dedos). No se detallan en la informacion disponible el numero de tokens, la composicion exacta de los datasets ni si hubo RLHF/DPO (no aplica a un modelo de politica). La innovacion tecnica destacable es precisamente el reemplazo software de sensores fisicos y la "ley de dualidad causal entrada-salida" que el autor usa para explicar el colapso causal de recetas con entradas crudas de fuerza o dedos.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica de imitacion) a partir de observacion visual fija y estado de articulaciones.
- Vision con backbone DINOv2 congelado (`dinov2_vits14`).
- Sintesis de vista "eye-in-hand" por software, sin camara de muneca fisica.
- Supervision auxiliar de fisica de contacto (fuerza/par) solo en entrenamiento, sin sensores en despliegue.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: auditoria de datasets (`equifuse-audit --demo`, "Stage 0 stillness & causal-shortcut dataset auditor"), integracion con LeRobot y MuJoCo, y verificacion en robots reales (AgiBotWorld2026 G2, EgoSteer-RealWorld).

## Casos de uso

- Manipulacion robotica de pick-and-place en laboratorio: el modelo ejecuta tareas de levantamiento y colocacion con 100% de exito en la tarea lift-to-place y 0% de objetos caidos, usando solo camara de pecho y estado articular, lo que simplifica el montaje experimental.
- Despliegue en robots sin camara de muneca: al generar la vista eye-in-hand por software, se evita el coste, el cableado y la calibracion de una camara adicional en el efector final.
- Robots sin sensor de fuerza/par: la supervision auxiliar de wrench solo se usa en entrenamiento, de modo que el robot en produccion no necesita sensor F/T de 6 ejes.
- Auditoria de datasets de imitacion: la herramienta `equifuse-audit` detecta "stillness" y atajos causales en datasets antes de entrenar, util para equipos que preparan datos propios.
- Investigacion en generalizacion OOD: el modelo reporta 22,5% OOD frente a 17,5% de la receta con camara de muneca fisica, lo que lo hace adecuado como linea base en estudios de robustez fuera de distribucion.
- Prototipado rapido con LeRobot: el paquete `pip install` y el wrapper de 5 lineas permiten integrar el checkpoint en pipelines existentes de LeRobot sin reescribir la politica.
- Evaluacion comparativa de recetas VLA: sirve como referencia en benchmarks de MuJoCo 4.1 frente a recetas con entradas crudas de fuerza o dedos, que colapsan causalmente (1,7% y 14,6% combinados).

## Benchmarks y rendimiento

Resultados de closed-loop en 15 modelos, 1.050 rollouts en MuJoCo 4.1 con `dinov2_vits14` congelado (datos de la model card):

| Modelo / receta | Camara muneca extra | Fuerza/dedos en test | ID | OOD | Lift-to-Place | Media combinada |
|---|---|---|---|---|---|---|
| `S3`: Chest + Raw 0.5 s Fingers (colapso causal) | 0 | Si | 3,3% | 0,0% | 33% / 0% | 1,7% |
| `S4`: Chest + Raw Wrench (colapso causal) | 0 | Si | 26,7% | 2,5% | 50% / 100% | 14,6% |
| `S0`: Single Fixed Chest RGB | 0 | 0 | 40,0% | 0,0% | 100% / 0% | 20,0% |
| `S5`: Chest + camara de muneca fisica | 1 fisica | 0 | 86,7% | 17,5% | 92,9% / 87,5% | 52,1% |
| `C6`: Fixed Chest + Wrench Aux-Only | 0 | 0 (solo train) | 86,7% | 15,0% | 92,9% / 75,0% | 50,8% |
| `C1`: Fixed Chest + Calibrated Soft-Wrist | 0 | 0 | 83,3% | 25,0% | 100% / 76,9% | 54,2% |
| `C8`: EquiFuse-Zero (Soft-Wrist + Wrench Aux-Only) | 0 | 0 (solo train) | 96,7% (29/30) | 22,5% (9/40) | 100% / 100% (0 caidas) | 59,6% (#1) |

Verificacion en robot real (DINOv2-small congelado):
- AgiBotWorld2026 G2 (humanoide movil real): `SpatialFoveator` sin calibrar con 2 manos (`DINO A1`) usa cero camaras de muneca y supera estadisticamente a camaras de muneca fisicas duales en OOD (+5,97 pp*).
- EgoSteer-RealWorld (robot diestro de 5 dedos real): `EquiFuse` (`DINO E3`) logra la primera ganancia OOD positiva del benchmark (+1,12%, +10,06 pp* frente a entrada cruda de dedos, `dir_cos 0,588*`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,2 GB y el backbone es DINOv2-small (~22 M de parametros), por lo que cabe holgadamente en GPU consumer de gama media.
- GPU recomendadas: no disponible; por tamano del backbone, cualquier GPU con >=4 GB de VRAM deberia ser suficiente (dato inferido, no publicado).
- Cabe en consumer GPU: si, previsiblemente en RTX 3060/4060 o superiores (no confirmado en la informacion).
- Opciones de despliegue: LeRobot (libreria principal), PyTorch, paquete `equifuse` (`pip install "git+https://github.com/OpenFindings/equifuse.git"`), entorno MuJoCo 4.1 para evaluacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media combinada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EquiFuse-Zero-DINOv2 (`C8`) | no disponible (backbone ~22 M) | no aplica | 59,6% (#1 del leaderboard) | Apache 2.0 | Hugging Face + GitHub |
| `S5`: Chest + camara de muneca fisica | no disponible | no aplica | 52,1% | no disponible | receta del mismo estudio |
| `C1`: Calibrated Soft-Wrist | no disponible | no aplica | 54,2% | no disponible | receta del mismo estudio |
| `S0`: Single Fixed Chest RGB | no disponible | no aplica | 20,0% | no disponible | receta del mismo estudio |

No se dispone de comparacion con modelos VLA externos (p. ej. otros VLA de manipulacion) en la informacion proporcionada; las alternativas listadas son recetas del mismo programa empirico.

## Limitaciones y advertencias

- Los resultados provienen de un unico programa empirico del autor (8 estudios, 5 datasets, 1.050 rollouts en MuJoCo 4.1); no hay replicacion independiente en la informacion disponible.
- El rendimiento OOD es bajo en terminos absolutos (22,5%), aunque sea el mejor del leaderboard; no es adecuado para entornos muy fuera de distribucion sin validacion previa.
- El modelo depende de `dinov2_vits14` congelado y de un wrapper especifico (`EquiFuseWrapper`); no es un modelo de proposito general ni soporta texto, codigo o vision abierta.
- No se detallan sesgos, composicion de datasets ni dominios de entrenamiento, por lo que el riesgo de alucinacion o de fallo en tareas no vistas no puede acotarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar terminos de los datasets subyacentes (no listados).
- El checkpoint incluido es `2000/checkpoint.pt`; no se documentan otros checkpoints ni versiones.
- Las afirmaciones de "primera ganancia OOD positiva en la historia del benchmark" y de superioridad estadistica (+5,97 pp*) son del autor y no se han verificado de forma independiente.
- El modelo card incluye un aviso de que parte del contenido se genero con asistencia de "Google Gemini4 Neon"; conviene tratar las cifras con cautela hasta replicarlas.

## Enlaces

- Hugging Face: https://huggingface.co/DataClue/EquiFuse-Zero-DINOv2
- Repositorio y paquete: https://github.com/OpenFindings/equifuse
- Monografia de 8 estudios: https://openfindings.org/papers/or:2026:898944d5
- Paper 8 (EquiFuse): https://openfindings.org/papers/or:2026:ddb2ff7c
- Datasets y auditorias Stage 0: https://dataclue.app
- Modelo base: https://huggingface.co/facebook/dinov2-small
