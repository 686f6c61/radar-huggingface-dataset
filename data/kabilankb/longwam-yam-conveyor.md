# kabilanKB/longwam-yam-conveyor

## Resumen

Long-WAM-YAM · Conveyor fine-tune es un ajuste fino de la politica robotica Long-WAM-YAM, desarrollado por el usuario kabilanKB, para una tarea concreta de manipulacion bimanual: recoger un cubo rojo de una cinta transportadora en movimiento (4-7 cm/s) y depositarlo en una papelera azul. El modelo base es Efficient-Large-Model/Long-WAM-YAM, una arquitectura world-action-model (WAM) que combina un experto de video de 5 B de parametros con un experto de accion. El fine-tune entrena unicamente el experto de accion y el adaptador de propriocepcion (1,02 B de parametros), manteniendo congelado el experto de video.

El modelo se ha entrenado sobre 200 demostraciones scripted (79.063 fotogramas a 30 Hz) en el simulador Isaac Sim 6 / Isaac Lab 3, con aleatorizacion de velocidad de cinta, pose del cubo, posicion de la papelera e iluminacion. La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino de un modelo de robotica de gran tamano sobre hardware profesional (2x RTX PRO 6000 de 96 GB) con un coste de computo muy bajo (27,40 USD); por otro, sus resultados de evaluacion en bucle cerrado son negativos (0/10 exitos), lo que lo convierte en un ejemplo instructivo de los limites del ajuste fino de solo el experto de accion cuando el experto de video permanece congelado.

El repositorio no contiene los pesos completos (12 GB) sino deltas de accion (~2 GB en bf16) que deben fusionarse con el bundle base para obtener un checkpoint servible. La licencia es "other" y hereda los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) con experto de video congelado y experto de accion entrenable |
| Parametros totales | 12 GB en el bundle base; el delta de accion es de 1,02 B de parametros (~2 GB en bf16) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (historial de 1,6 s, 21 de 81 fotogramas) |
| Tipos de cuantizacion | bf16 (unico formato documentado) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades de lenguaje) |
| Licencia | other (hereda los terminos de Efficient-Large-Model/Long-WAM-YAM) |
| Formato de pesos | .pt (PyTorch), con metadatos .json y .sha256 por checkpoint |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Long-WAM-YAM: un world-action model en el que un experto de video de 5 B de parametros procesa observaciones visuales y un experto de accion genera comandos motores. En este fine-tune solo se entrena el experto de accion y el adaptador de propriocepcion (1,02 B de parametros en total); el experto de video permanece congelado y la perdida de video se desactiva. La entrada son tres camaras (top, muneca izquierda, muneca derecha) a 224x224 cada una, mosaicadas a 384x320, con un historial de 1,6 s (21 de 81 fotogramas) y un estado de 14 dimensiones. La salida es un chunk de 32 pasos de acciones (objetivos articulares absolutos de 14 dimensiones, con pinza entre 0 y 1 donde 1 = abierta).

El entrenamiento usa AdamW (betas 0,9 y 0,95, weight decay 0,01), learning rate 1e-4 con decaimiento coseno y 5 % de warmup, clipping de 1,0 y bf16. El batch efectivo es de 128 (8 por GPU x 2 GPUs x 8 acumulaciones), con 2 epocas y 1.216 pasos totales. Se ejecuto en 2x RTX PRO 6000 de 96 GB durante unas 3 h 20 min de entrenamiento (5,21 h de facturacion total, 27,40 USD). La perdida de accion (flow-matching, media sobre ventanas de 200 pasos) descendio de 0,0243 en los pasos 10-200 a 0,0050 en los pasos 1010-1200.

## Capacidades

- Generacion de acciones motoras bimanuales: chunk de 32 pasos de objetivos articulares absolutos de 14 dimensiones para un robot YAM.
- Control de pinza: salida continua entre 0 y 1 (1 = abierta).
- Percepcion visual multi-camara: tres vistas (top, muneca izquierda, muneca derecha) a 224x224.
- Seguimiento de objetos en movimiento: el modelo entrenado sigue el cubo con el brazo derecho sobre la cinta, aunque no desciende ni cierra la pinza.
- Estabilizacion de brazo inactivo: el brazo izquierdo permanece quieto (movimiento articular mediano de 0,07 rad) como en las demostraciones.
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en manipulacion dinamica: el modelo sirve como referencia de fine-tune de un world-action model sobre una tarea de cinta transportadora, util para estudiar por que el ajuste fino de solo el experto de accion no logra cerrar el bucle de agarre.
- Reproduccion de experimentos de robotica: el repositorio incluye configuracion resuelta, curva de perdida y evaluaciones en bucle cerrado por checkpoint, lo que permite reproducir el pipeline completo en Isaac Sim 6 / Isaac Lab 3.
- Estudio de congelacion del experto de video: al mantener el experto de video congelado, el modelo es un caso controlado para medir el impacto de entrenar solo el experto de accion en tareas que requieren timing preciso.
- Despliegue en hardware embebido: el delta de accion de 1,02 B de parametros (~2 GB en bf16) se sirvio desde una Jetson AGX Thor, lo que lo hace adecuado para probar inferencia en el borde en entornos de simulacion.
- Generacion de datos sinteticos de politicas: las 200 demostraciones scripted y los checkpoints intermedios (paso 250 y paso 1.216) pueden usarse como puntos de partida para experimentos de destilacion o de ajuste con mas datos.
- Docencia y divulgacion: el bajo coste de computo (27,40 USD) y la documentacion detallada del workflow lo convierten en un ejemplo practico de fine-tune de robotica accesible para laboratorios con presupuesto limitado.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado en el simulador YAMLab, con 600 pasos de control (20 s) por episodio, aleatorizacion de iluminacion activa y politica servida desde una Jetson AGX Thor:

| Checkpoint | Exitos | Alcanzo el agarre |
|---|---|---|
| Long-WAM-YAM (pretrained, sin fine-tune) | 0 / 10 | 0 / 10 |
| Paso 250 | 0 / 10 | 0 / 10 |
| Final (paso 1.216) | 0 / 10 | 0 / 10 |

Perdida de accion (flow-matching, media sobre ventanas de 200 pasos):

| Pasos | 10-200 | 210-400 | 410-600 | 610-800 | 810-1000 | 1010-1200 |
|---|---|---|---|---|---|---|
| Perdida | 0,0243 | 0,0116 | 0,0090 | 0,0068 | 0,0059 | 0,0050 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo de robotica sin capacidades de lenguaje.

## Requisitos de hardware

- VRAM para el bundle base completo: ~12 GB en bf16; el delta de accion ocupa ~2 GB.
- Entrenamiento: 2x RTX PRO 6000 de 96 GB (batch efectivo de 128, ~9,7 s por paso).
- Inferencia en el borde: se sirvio desde una Jetson AGX Thor en la evaluacion documentada.
- GPU consumer: no se documenta su uso; el delta de accion de 1,02 B de parametros podria caber en GPUs consumer de 8-12 GB, pero no hay datos publicados.
- Opciones de despliegue: el repositorio proporciona el script `eval/thor/merge_action_delta.py` para fusionar el delta con el bundle base; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Long-WAM-YAM · Conveyor fine-tune (este) | 1,02 B entrenables (delta); 12 GB bundle base | Historial de 1,6 s (21 de 81 fotogramas) | 0/10 exitos en simulacion | other | Hugging Face (deltas) |
| Long-WAM-YAM (base) | 5 B experto de video + experto de accion | no disponible | 0/10 exitos en la misma tarea | other | Hugging Face |
| Otros world-action models para manipulacion bimanual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no logra completar la tarea: 0/10 exitos y 0/10 agarres alcanzados en la evaluacion en bucle cerrado, tanto en el checkpoint final como en el intermedio.
- El brazo derecho sigue el cubo pero nunca desciende ni cierra la pinza (comando minimo de pinza 0,92-0,94, donde 1 = abierta).
- El ajuste fino de solo el experto de accion, con el experto de video congelado, parece insuficiente para aprender el timing de agarre sobre una cinta en movimiento.
- La licencia es "other" y hereda los terminos de Efficient-Large-Model/Long-WAM-YAM; es necesario revisar esos terminos antes de cualquier uso comercial.
- El repositorio solo contiene deltas de accion, no pesos completos; requiere fusion con el bundle base (revision e104e72dab1991a166e81e2941f7539e4edb8d68) para ser servible.
- Entrenado exclusivamente en simulacion (Isaac Sim 6 / Isaac Lab 3); no hay evidencia de transferencia a robot real.
- No dispone de capacidades de lenguaje, por lo que no aplican sesgos linguisticos ni riesgos de alucinacion textual; el riesgo principal es de comportamiento fisico incorrecto en produccion.
- El dataset de entrenamiento es scripted (200 demostraciones), lo que limita la diversidad de comportamientos aprendidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabilanKB/longwam-yam-conveyor
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
- Dataset de entrenamiento: https://huggingface.co/datasets/kabilanKB/yam_conveyor_cube_rand_longwam
- Repositorio GitHub: https://github.com/kabilankb/longwam-dynamic-manipulation
- Pagina del proyecto: https://kabilankb.github.io/longwam-dynamic-manipulation/
