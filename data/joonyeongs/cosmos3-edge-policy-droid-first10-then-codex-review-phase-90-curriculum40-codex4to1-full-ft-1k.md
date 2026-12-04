# joonyeongs/cosmos3-edge-policy-droid-first10-then-codex-review-phase-90-curriculum40-codex4to1-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de politica (policy model) para control robotico desarrollado por NVIDIA, disenado para generar secuencias de acciones de 32 pasos a partir de observaciones visuales y descripciones de tarea. Esta ficha concreta es un fine-tuning completo realizado por el usuario joonyeongs sobre el checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID`, empleando la receta DROID de RoboLab sobre el dataset PyRUA-SOL-FIXED-150.

El modelo parte de la familia Cosmos3-Omni de NVIDIA, con 3.859 millones de parametros totales, y se entrena con un curriculum de datos en dos fases: los primeros 400 updates se centran en los 10 primeros demos por tarea (17.178 ventanas de trayectoria completa) y los 600 restantes incorporan datos de revision con fases Codex sobremuestreadas 4:1. El entrenamiento completo se ejecuto en 2 GPUs A100-80GB durante 8 horas, con un batch global de 64 y un learning rate de 2e-5.

Es relevante porque demuestra un flujo reproducible de fine-tuning de politicas roboticas sobre hardware asequible (2 A100), con receta de curriculum, checkpoints intermedios y servidor de evaluacion RoboLab incluido. La licencia OpenMDW 1.1 permite uso comercial con condiciones, lo que lo hace atractivo para investigacion aplicada en manipulacion robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Omni (diffusers, transformer multimodal con torre de comprension congelada y generador de acciones) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repo de 9.2 GB, mismo layout que el checkpoint base) |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Omni, una arquitectura multimodal que combina una torre de comprension (understanding tower) y un generador de acciones. En este fine-tuning se congelan los pesos de la torre de comprension (con cache de K/V de texto) y se ajustan todos los pesos del lado generador, es decir, un full fine-tuning del generador. La salida es un chunk de 32 pasos de posiciones articulares (joint positions), pensado para control de manipuladores roboticos.

El entrenamiento sigue la receta RoboLab DROID sobre el dataset `droid_plus_lerobot_640x360_20260412`, con un curriculum en dos fases sobre un unico schedule de 1.000 updates: updates 0-399 (40%) entrenan solo con los 10 primeros demos por tarea de `joonyeongs/cosmos3-edge-pyrua-sol-fixed-150` (60 episodios, 17.178 ventanas), y updates 400-999 continuan el mismo run (modelo, optimizador y schedule de LR preservados) sobre `joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90`, con fases Codex sobremuestreadas 4:1 (80% ventanas iniciadas en frame Codex/PyRUA-Lean, 20% en frame Cosmos3-Edge). Se aplica replay de fuentes `cosmos3` con fraccion 0.2 y padding 0. Hiperparametros: LR 2e-5 con warmup lineal de 50 pasos y decaimiento lineal a 0, batch global 64 (2 GPUs x 32 x grad-accum 1), checkpoints cada 200 pasos, hardware 2x A100-80GB durante 8 horas.

## Capacidades

- Generacion de trayectorias de accion robotica: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y prompt de tarea.
- Control visuomotor para manipulacion: tareas como apilar bloques, clasificar objetos en contenedores o recoger objetos.
- Comprension multimodal: hereda la torre de comprension de Cosmos3-Omni para interpretar imagenes de camara y texto de instruccion.
- Soporte de curriculum y fases privilegiadas: el entrenamiento incorpora fases Codex (PyRUA-Lean) que actuan como datos de revision.
- Servido via servidor RoboLab: incluye `action_policy_server_robolab` para evaluacion cerrada.
- Reanudable: reenviar el job continua desde el ultimo checkpoint bajo `RESUME_ROOT` (la primera fase se omite si ya esta hecha).
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, vision general, audio ni multilingue en la informacion disponible.

## Casos de uso

- Manipulacion robotica en laboratorio: servir el checkpoint con `action_policy_server_robolab` para que un manipulador ejecute tareas DROID como apilar bloques o clasificar objetos, usando la prediccion de chunks de 32 pasos como politica de control.
- Investigacion en aprendizaje por imitacion: usar la receta de curriculum en dos fases (first10 + codex review) como referencia reproducible para estudiar el efecto del sobremuestreo de fases en politicas visuomotoras.
- Fine-tuning sobre nuevos datasets roboticos: partir de este checkpoint (o del base `nvidia/Cosmos3-Edge-Policy-DROID`) y aplicar la misma receta RoboLab DROID con 2 A100-80GB en ~8 horas, un coste asequible para laboratorios academicos.
- Evaluacion de robustez con datos de revision: emplear el modelo para comparar el rendimiento cuando el 80% de las ventanas de entrenamiento arrancan en frames Codex frente a la mezcla natural, midiendo el impacto en MAE de acciones predichas.
- Generacion de datos sinteticos de trayectoria: usar las predicciones del modelo como propuestas de trayectoria para aumentar datasets de demostracion antes de un entrenamiento posterior.
- Benchmarking de politicas roboticas: servir el modelo en RoboLab y medir exito cerrado (closed-loop success) frente a otros checkpoints de la misma familia, dado que el autor aun no ha publicado esa metrica.
- Despliegue en pipelines de investigacion con reanudacion: aprovechar la capacidad resumable para entrenamientos largos interrumpidos, continuando desde el ultimo checkpoint sin repetir la primera fase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de exito en tareas en la informacion disponible. El autor incluye una comprobacion de exportacion (no una evaluacion de politica) que compara chunks predichos de 32 pasos con acciones demostradas, reportando error absoluto medio (MAE, radianes):

| Episodio | Frame | Tarea | MAE |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0.0446 |
| 0 | 69 | Put the lizard away in the bin | 0.0908 |
| 25 | 0 | Put the canned food in the grey bin | 0.0308 |
| 25 | 60 | Put the canned food in the grey bin | 0.0641 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.0638 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0.0413 |
| 75 | 0 | Put all the red things in the grey bin | 0.1997 |
| 75 | 225 | Put all the red things in the grey bin | 0.1020 |
| | | Media | 0.0796 |

RoboLab closed-loop success no ha sido evaluado todavia segun la model card.

## Requisitos de hardware

- Entrenamiento: 2x A100-80GB durante 8 horas (batch global 64, full fine-tuning del generador).
- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 9.2 GB en safetensors, por lo que en fp16 se requiere aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache de K/V.
- GPU recomendadas: A100-80GB o H100 para servir con margen; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: servidor oficial `cosmos_framework.scripts.action_policy_server_robolab` (puerto 8000, `--format-prompt-as-json True`, `--guidance-interval 960 1001`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Importante: servir con el flip de gripper por defecto (no pasar `--no-flip-gripper`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (joonyeongs/cosmos3-edge-policy-droid-...) | 3.859 M | no disponible | Politica robotica DROID | OpenMDW 1.1 | Hugging Face, 25 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible en esta ficha | no disponible | Politica robotica DROID | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible | no disponible | Politica robotica (fase previa) | no disponible | Hugging Face |
| Otros modelos de politica robotica open source (p. ej. pi0, OpenVLA) | no disponible | no disponible | Politica visuomotora | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (exito cerrado) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha evaluado el exito en tareas cerradas (closed-loop success); la unica metrica publicada es MAE de exportacion, que no mide rendimiento real de la politica.
- El MAE en el episodio 75 (0.1997) es notablemente superior al resto, lo que sugiere dificultad en tareas con multiples objetos ("Put all the red things in the grey bin").
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre DROID y PyRUA-SOL-FIXED-150, puede sobreajustar a las tareas y entornos de esos datasets.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo, pero si en predicciones de trayectoria fisicamente invalidas fuera de la distribucion de entrenamiento.
- Limitaciones de idioma: no se documentan idiomas soportados; el prompt de tarea se pasa como JSON.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial con condiciones; revisar los terminos en openmdw.ai antes de produccion.
- El checkpoint solo difiere del base en los shards del transformer; el resto del layout es identico al base.
- Requiere servir con el flip de gripper por defecto; pasar `--no-flip-gripper` puede degradar el control.
- Creado y actualizado el 2026-12-02; solo 25 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-first10-then-codex-review-phase-90-curriculum40-codex4to1-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset fase 1: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Checkpoint fase 1: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400
- Dataset fase 2: https://huggingface.co/joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90
- Codigo de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases (rama `robolab-droid-train-edge-privileged-phases`, commit `95bad15`)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
