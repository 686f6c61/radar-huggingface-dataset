# 2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-empty10-step2000

## Resumen

Este checkpoint es un ajuste fino del modelo fundacional de robótica NVIDIA GR00T N1.7-3B, desarrollado por el usuario 2002pcm, orientado a la manipulación de una bolsa (pouch) con el robot humanoide Unitree G1 equipado con pinzas Dex1. Se trata de un modelo de visión-lenguaje-acción (VLA) que, a partir de tres cámaras y del estado articular medido, genera trayectorias de acción absolutas a 30 Hz para los dos brazos, las dos pinzas y la articulación de guiñada de la cintura.

El problema que aborda es concreto: evitar que el robot ejecute movimientos de recogida cuando la mesa está vacía, manteniendo la precisión cuando la bolsa está presente. Para ello se parte del checkpoint Nature Fliptable step-13.000 y se ajusta durante 2.000 pasos con un conjunto de datos que mezcla ejemplos aumentados de la bolsa con grabaciones reales de escenas vacías, asignando aproximadamente un 9,9 % de las ventanas de entrenamiento a escenas sin objeto.

Es relevante porque ejemplifica el flujo de trabajo de especialización de un VLA de 3.144 millones de parámetros sobre un embodiment concreto, con una evaluación offline documentada que compara el comportamiento con y sin ejemplos negativos. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en NVIDIA GR00T N1.7 (transformers con backbone Cosmos), ajuste fino |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea en ingles: "pick and place the pouch") |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (tamano del repo: 12,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T N1.7-3B, un VLA construido sobre la familia Cosmos de NVIDIA, que combina percepción visual multi-cámara, estado proprioceptivo y una instrucción de tarea en lenguaje natural para producir acciones motoras. En este checkpoint el embodiment queda definido por la etiqueta `new_embodiment` y por tres cámaras (`cam_left_high`, `cam_left_wrist`, `cam_right_wrist`), un vector de estado de 46 valores que incluye guiñada, alabeo y cabeceo medidos de la cintura, y una acción de 17 objetivos absolutos: 7 por brazo, 1 por pinza Dex1, y la guiñada de cintura en el índice 16 expresada en radianes.

El ajuste fino parte del checkpoint Nature Fliptable step-13.000 y se ejecuta durante 2.000 pasos sobre el dataset `2002pcm/nature_pouch_dreamdojo_augmented`, que mezcla clips aumentados de la bolsa con grabaciones reales de mesa y pinzas vacías. La programación finita de entrenamiento reserva aproximadamente un 9,9 % de las ventanas a escenas vacías, y las etiquetas de acción en reposo preservan la pose observada con pequeñas variaciones suaves derivadas del movimiento grabado. El reparto de datos es de 4.380 clips positivos de entrenamiento y 660 de validación, con clips vacíos procedentes de 16 grabaciones reales de entrenamiento y 3 reservadas. La tasa de acción es de 30 Hz con un horizonte de 40 pasos, mientras que el vídeo de entrenamiento se muestrea a 10 Hz. No se documentan en la información disponible detalles sobre RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de acciones motoras absolutas para un humanoide Unitree G1 con pinzas Dex1: 7 articulaciones por brazo, 1 por pinza y 1 de guiñada de cintura.
- Percepción visual multi-cámara con tres vistas sincronizadas (cabeza alta y muñeca izquierda y derecha).
- Condicionamiento por instrucción de tarea en lenguaje natural (la tarea entrenada es "pick and place the pouch").
- Fusión de estado proprioceptivo de 46 valores con la observación visual para producir la acción.
- Comportamiento de rechazo ante escenas vacías: el ajuste con ejemplos negativos reduce drásticamente el movimiento comandado cuando no hay objeto.
- Control de la cintura en guiñada como grado de libertad adicional al tren superior.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas ni visión de propósito general; el modelo está especializado en una única tarea de manipulación.

## Casos de uso

- Recogida y colocación de bolsas en línea de montaje: el modelo genera trayectorias absolutas a 30 Hz para ambas pinzas y la cintura, adecuado para ciclos repetitivos de pick-and-place sobre una mesa de trabajo.
- Detección implícita de ausencia de objeto: gracias al ajuste con escenas vacías, el robot permanece prácticamente inmóvil cuando la mesa está despejada, lo que evita falsos positivos en cadenas de producción donde la pieza no siempre está presente.
- Manipulación bimanual coordinada: al emitir 7 articulaciones por brazo más las dos pinzas, permite tareas que requieren coordinación de ambos brazos sobre la misma pieza.
- Control con orientación de cintura: la inclusión de la guiñada de cintura en la acción permite alcanzar posiciones laterales sin depender solo de los brazos, útil en estaciones de trabajo con espacio reducido.
- Investigación en especialización de VLA: sirve como referencia reproducible de ajuste fino sobre GR00T N1.7 con un dataset mixto de ejemplos positivos y negativos, para estudiar el efecto de los ejemplos negativos en el comportamiento en reposo.
- Evaluación offline de políticas robóticas: el checkpoint y sus métricas permiten comparar el comportamiento comandado frente a un modelo de referencia sin ejemplos vacíos, como paso previo a pruebas en robot real.
- Prototipado en simulación con Isaac-GR00T: al requerir el procesador, el mapeo de embodiment y las estadísticas de normalización del ecosistema Isaac-GR00T, se integra en pipelines de simulación antes del despliegue físico.

## Benchmarks y rendimiento

La model card incluye una evaluación offline comparando este checkpoint con el checkpoint de referencia con guiñada entrenado sin ejemplos de mesa vacía. Las condiciones usan 15 ventanas sobre tres grabaciones reservadas y tres semillas de inferencia por ventana.

| Metrica | Referencia (waist) | Empty10 (este modelo) |
|---|---:|---:|
| Mesa vacía, alguna articulación de brazo comandada a moverse más de 5 grados en los primeros 8 pasos | 26/45 | 1/45 |
| Mesa vacía, desplazamiento medio comandado del brazo derecho en los primeros 8 pasos | 1,85 grados | 0,93 grados |
| Mesa vacía, desplazamiento medio comandado de la cintura en los primeros 8 pasos | 1,03 grados | 0,86 grados |
| Bolsa presente, error medio del objetivo del brazo derecho en los primeros 8 pasos | 1,76 grados | 1,73 grados |

Prueba de estrés: al sustituir las imágenes manteniendo el estado articular de inicio de recogida, el desplazamiento medio comandado del brazo derecho aumentó de 2,23 a 3,93 grados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que se trata de un modelo de robótica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors, aproximadamente 12,6 GB de pesos): en torno a 13-16 GB considerando activaciones y buffers, dependiendo del framework.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; una RTX 4090 (24 GB) es suficiente para cargar los pesos en precisión nativa.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque no se documentan recetas de cuantización para este checkpoint.
- Opciones de despliegue: ecosistema Isaac-GR00T N1.7 con el procesador, el mapeo de embodiment y las estadísticas de normalización proporcionadas; el contrato de despliegue de salida de guiñada es `ikea_naturepouchnew`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo emite acciones motoras y no texto.
- Latencia y throughput: la política opera a 30 Hz con horizonte de 40 pasos, pero no se publican cifras de latencia de inferencia ni throughput medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (2002pcm) | 3,14 B | no disponible | Pick-and-place de bolsa con G1 + Dex1 | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3 B (aproximado) | no disponible | VLA fundacional generalista | NVIDIA Open Model License | Hugging Face |
| 2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-30hz-h40-step2000 | no disponible | no disponible | Misma tarea sin ejemplos de mesa vacía | NVIDIA Open Model License | Hugging Face |

La comparación con otros VLA de terceros no está disponible en la información proporcionada. Frente al modelo base y al checkpoint de referencia, la diferencia medible es la reducción de movimientos en mesa vacía (de 26/45 a 1/45 episodios con movimiento superior a 5 grados) sin degradación apreciable del error con bolsa presente (1,76 frente a 1,73 grados).

## Limitaciones y advertencias

- El comportamiento en robot real no está verificado: los resultados proceden de inferencia offline y el propio autor indica que el comportamiento con poses iniciales distintas sigue sin validar.
- La prueba de estrés con imágenes desincronizadas del estado articular muestra un aumento del movimiento comandado (de 2,23 a 3,93 grados), lo que sugiere sensibilidad a la coherencia entre percepción y propriocepción.
- El modelo está especializado en una única tarea ("pick and place the pouch") y un único embodiment; no es un VLA generalista.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo visual hereda los sesgos de los datos de grabación, no disponibles en detalle.
- Riesgo de alucinación motora: como toda política VLA, puede generar acciones plausibles pero incorrectas ante distribuciones de entrada no vistas.
- Restricciones de licencia: la NVIDIA Open Model License condiciona el uso comercial; es necesario revisar los archivos LICENSE y NOTICE del repositorio antes de un despliegue productivo.
- El modelo depende de las estadísticas de normalización y del mapeo de embodiment del ecosistema Isaac-GR00T; un uso fuera de ese contrato puede producir acciones inválidas.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-empty10-step2000
- Modelo base NVIDIA GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- NVIDIA Cosmos Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Checkpoint de referencia con guiñada sin ejemplos vacíos: https://huggingface.co/2002pcm/gr00t-n1.7-g1-dex1-nature-pouch-dreamdojo-absarm-waist-30hz-h40-step2000
- Dataset de entrenamiento: https://huggingface.co/datasets/2002pcm/nature_pouch_dreamdojo_augmented
