# Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_held-out

## Resumen

DexJoCo-X_combined_Joint_smolvla_held-out es un checkpoint de politica de manipulacion robotica desarrollado por Dexverse-CSI sobre la arquitectura SmolVLA (Vision-Language-Action). El modelo se disena para generalizacion composicional en tareas de manipulacion diestra, combinando tareas de un solo brazo y bimanuales del benchmark DexJoCo-X en una unica politica entrenada en espacio articular ("Joint") sin especificar el tipo de mano.

La particularidad del checkpoint es su regimen de evaluacion: fue entrenado en 36 de las 42 celdas (tarea, mano) posibles durante 30.000 pasos, dejando 6 celdas fuera (held-out), lo que permite medir directamente la capacidad de generalizacion a combinaciones no vistas de tarea y mano. Los resultados publicados muestran un 0,0 % de exito en las celdas held-out (0/150 unimanuales y 0/150 bimanuales), frente a un 44,3 % en unimanual entrenado (399/900) y un 6,0 % en bimanual entrenado (54/900).

Es relevante como evidencia negativa y de referencia: cuantifica el grado de fracaso de la generalizacion composicional en politicas VLA entrenadas con cobertura parcial de combinaciones tarea-mano, algo critico para quien disene pipelines de entrenamiento en robotica de manipulacion multi-mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA, basada en transformer) |
| Parametros totales | 450.076.896 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura SmolVLA, un modelo Vision-Language-Action que combina un backbone de vision-lenguaje con un modulo de accion para generar comandos de movimiento a partir de observaciones visuales e instrucciones. El entrenamiento se realizo en espacio articular ("Joint", sin indicar espacio de mano) sobre tareas de manipulacion diestra de DexJoCo-X, tanto de un brazo como bimanuales.

Se entrenaron 36 de las 42 celdas (tarea, mano) durante 30.000 pasos. Las 6 celdas retenidas como held-out son: `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`, `bimanual_microwave_cook:xhand`, `bimanual_photograph:allegro` y `bimanual_unlock_ipad:wuji`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones e instrucciones, en tareas unimanuales y bimanuales.
- Ejecucion de tareas de manipulacion diestra con multiples modelos de mano (xhand, allegro, wuji) en espacio articular.
- Politica unica multi-tarea: una sola politica para tareas de un brazo y bimanuales.
- Capacidad de generalizacion composicional a combinaciones (tarea, mano) no vistas: segun los resultados publicados, practicamente nula (0,0 % held-out).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo think, vision, audio): vision implicitamente (arquitectura VLA); no se detallan otras.

## Casos de uso

- Referencia de investigacion en generalizacion composicional: usar el checkpoint como linea base para medir cuanto cuesta dejar combinaciones (tarea, mano) fuera del entrenamiento, dado que publica un 0,0 % de exito en las 6 celdas held-out frente a un 44,3 % en unimanual entrenado.
- Entrenamiento de politicas multi-mano unificadas: sirve como punto de partida para evaluar politicas en espacio articular capaces de operar con xhand, allegro y wuji sin heads especificos de mano.
- Evaluacion de tareas bimanuales: el 6,0 % de exito en bimanual entrenado (54/900) permite cuantificar la brecha frente a tareas unimanuales y priorizar mejoras de datos o arquitectura en ese regimen.
- Diseno de datasets de robotica de manipulacion: los resultados por celda (`eval/metrics.json`) ayudan a decidir que combinaciones tarea-mano requieren mayor cobertura para no perder rendimiento en despliegue.
- Integracion en pipelines LeRobot: al ser un checkpoint `pretrained_model` de LeRobot, puede cargarse en ese ecosistema para reproducir las cifras publicadas o reentrenar sobre nuevas celdas.
- Analisis de transferencia entre morfologias de mano: permite estudiar si el entrenamiento compartido en espacio articular facilita o perjudica el desempeno cuando la mano cambia entre xhand, allegro y wuji.

## Benchmarks y rendimiento

Resultados publicados en la model card (50 episodios por celda):

| Celdas | Single-arm | Bimanual |
|---|---|---|
| Held-out (3 + 3) | 0/150 (0,0 %) | 0/150 (0,0 %) |
| Entrenadas (18 + 18) | 399/900 (44,3 %) | 54/900 (6,0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 450.076.896 parametros (880 MB aprox. en FP16/BF16 por pesos); en cuantizacion a 8 bits rondaria 450 MB y a 4 bits unos 225 MB, sin contar overhead de activaciones del backbone VLA (no disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU consumer con >=8 GB seria suficiente en FP16.
- Cabe en GPU consumer: si, por tamano de parametros cabe en GPUs consumer modernas; no se especifica modelo concreto en la informacion del repo.
- Opciones de despliegue: LeRobot (formato `pretrained_model`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este checkpoint de robotica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_Joint_smolvla_held-out | 450 M | no disponible | 0,0 % held-out; 44,3 % uni / 6,0 % bimanual entrenado | no disponible | Hugging Face |
| Otros checkpoints SmolVLA de DexJoCo-X (p. ej. variantes por mano) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes de modelos comparables en la informacion proporcionada para elaborar una comparativa con cifras.

## Limitaciones y advertencias

- Generalizacion composicional practicamente nula: 0/150 en single-arm held-out y 0/150 en bimanual held-out.
- Rendimiento bimanual muy bajo incluso en celdas entrenadas (6,0 %, 54/900), lo que limita su uso en produccion para tareas bimanuales.
- Licencia no disponible: no debe asumirse uso comercial sin comprobar los terminos del repositorio o del proyecto.
- Idiomas soportados no disponibles.
- No se especifican sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion proporcionada.
- Checkpoint de investigacion con 0 descargas y 0 likes; no se ofrece informacion de soporte ni mantenimiento.
- La model card no detalla datos de entrenamiento, hiperparametros ni procedimiento de evaluacion mas alla del recuento de exitos por celda.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_smolvla_held-out
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
