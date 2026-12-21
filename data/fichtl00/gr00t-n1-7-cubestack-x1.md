# Fichtl00/GR00T-N1.7-CubeStack-X1

## Resumen

GR00T-N1.7-CubeStack-X1 es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T N1.7-3B (Vision-Language-Action, VLA) orientado a una tarea concreta: apilar cubos (cube stacking) con un robot humanoide Unitree G1 equipado con manos Dex3, simulado en Isaac Lab. El autor, Fichtl00, lo publica como resultado final de su proyecto de master "G1 Dex3 Cube Stacking", entrenando el cabezal de accion sobre el modelo base congelado.

El modelo recibe observaciones visuales (una unica camara de cabeza, `cam_left_high`) y un vector de estado articular de 28 dimensiones, y predice posiciones articulares absolutas para brazos y manos en forma de "chunks" de accion (16 o 40 pasos). Con 3.144 millones de parametros totales, el checkpoint raiz del repositorio ("Expert-Mix 150k") alcanza una tasa de exito de 5/10 episodios en evaluacion en bucle cerrado dentro de Isaac Lab.

Su relevancia es doble: por un lado muestra un flujo reproducible de adaptacion de un VLA fundacional a una tarea de manipulacion diestra con datos sinteticos de un experto scriptado combinados con 50 demostraciones reales; por otro, documenta de forma transparente los checkpoints intermedios y sus curvas de exito, incluyendo resultados negativos, algo poco habitual en publicaciones de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en GR00T N1.7; backbone congelado y cabezal de accion entrenable (51,5 % de los parametros) |
| Parametros totales | 3.144.016.000 (3,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de robotica; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible; los pesos se almacenan y ejecutan en bf16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional) |
| Licencia | nvidia-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura VLA de GR00T N1.7 de NVIDIA: un backbone multimodal que combina percepcion visual y estado propioceptivo con un cabezal de prediccion de acciones. En este ajuste fino solo se entrena el cabezal de accion (51,5 % de los parametros), manteniendo el resto congelado. La configuracion es fija para todas las ejecuciones: una unica camara (`cam_left_high`), vector de estado de 28 dimensiones, `state_dropout_prob` de 0,2 y objetivos de posicion articular absolutos para ambos brazos y manos. El entrenamiento se hizo con batch global de 8, tasa de aprendizaje 1e-4, warmup del 5 % y una sola GPU L40S.

Los datos de entrenamiento (`lerobot_cubestack_x1`) constan de 591 episodios y 334.633 fotogramas a 30 Hz: 541 demostraciones sinteticas generadas por un experto IK scriptado en Isaac Lab (dataset `Fichtl00/Cube_Stacking_synth_expert_v1`) y 50 demostraciones reales de `unitreerobotics/G1_Dex3_BlockStacking_Dataset` (episodios 0-49), con las articulaciones de mano remapeadas a la convencion `unitree_g1` de GR00T. El entrenamiento se organizo en etapas encadenadas con reinicio de warmup: X1 (30k pasos, chunk 16), X1c (60k adicionales, total 90k) y X1c2 (60k adicionales, total 150k, checkpoint raiz). En paralelo se probo una variante con chunk de accion 40 (X1h40 y X1h40c, hasta 90k pasos). No se menciona RLHF ni DPO; el ajuste es supervisado sobre demostraciones.

## Capacidades

- Prediccion de acciones de manipulacion bimanual para el robot Unitree G1 con manos Dex3 en la tarea especifica de apilar cubos.
- Control en bucle cerrado a 30 Hz con horizonte de accion de 16 pasos (o 40 pasos en las variantes Chunk-40).
- Percepcion visual desde una unica camara de cabeza (`cam_left_high`) combinada con estado articular de 28 dimensiones.
- Salida de posiciones articulares absolutas para brazos y manos.
- Robustez parcial a ruido en el estado gracias al `state_dropout_prob` de 0,2 durante el entrenamiento.
- No soporta tool calling, agentes de texto, generacion de codigo, matematicas ni capacidades multilingues: es un modelo de robotica, no un LLM de proposito general.

## Casos de uso

- Investigacion en manipulacion diestra simulada: punto de partida para experimentos de apilado de cubos con G1 y Dex3 en Isaac Lab, con checkpoints intermedios ya evaluados para comparar estrategias de entrenamiento.
- Aprendizaje por imitacion con datos sinteticos: el modelo demuestra que un experto IK scriptado (541 episodios) combinado con 50 demostraciones reales basta para obtener una politica funcional (5/10 de exito), util como referencia metodologica en proyectos academicos.
- Benchmark de chunking de acciones: las variantes con chunk 16 y chunk 40 permiten estudiar el compromiso entre frecuencia de replanificacion y precision en tareas de precision subcentimetrica (tolerancias de 3 cm lateral y 4 ± 1 cm en altura).
- Base para transferencia a otros objetos o tareas: al estar entrenado sobre el backbone GR00T N1.7, se puede reajustar el cabezal de accion con nuevos datasets manteniendo la misma configuracion de modalidades.
- Evaluacion de sim-to-real: las 50 demostraciones reales incluidas en el entrenamiento permiten estudiar hasta que punto el modelo generaliza del simulador al robot fisico.
- Docencia y reproduccion: el repositorio incluye configuraciones de modalidad, checkpoints por etapa y scripts de evaluacion, adecuado para cursos de robotica de aprendizaje o trabajos fin de master.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado en Isaac Lab (fisica B: friccion 1,0, masa de cubo 0,1 kg, rango de aparicion "wide", 40 s por episodio a 30 Hz, 10 episodios por checkpoint, reinicio de escena entre episodios). Exito = torre completa rojo-abajo, amarillo-medio, verde-arriba con tolerancias de 3 cm lateral y 4 ± 1 cm en altura.

| Pasos totales | 30k | 40k | 60k | 90k | 150k |
|---|---|---|---|---|---|
| Expert-Mix (chunk 16) | – | 0/10 | 1/10 | 1/10 | **5/10** |
| Expert-Mix Chunk-40 | 3/10 | 0/10 | 0/10 | 2/10 | – |

El autor advierte que con 10 episodios por checkpoint las diferencias no son estadisticamente concluyentes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,14 mil millones de parametros en bf16 se situa en torno a 6-7 GB solo para pesos, mas las activaciones del backbone VLA.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia se espera que quepan en GPUs consumer de gama alta (RTX 4090, 24 GB) aunque el dato no esta confirmado en la model card.
- Cabe en GPU consumer: probablemente si en tarjetas con 12-24 GB en bf16, aunque no hay medicion publicada.
- Opciones de despliegue: el autor proporciona el servidor de evaluacion `gr00t/eval/run_gr00t_server.py` con `--embodiment-tag new_embodiment` y la configuracion de modalidades `modality_configs/cubestack_config_abs.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA).
- Latencia y throughput: no disponibles; la evaluacion se ejecuta a 30 Hz en Isaac Lab, pero no se reportan tiempos de inferencia aislados.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| GR00T-N1.7-CubeStack-X1 | 3,14 B | Apilado de cubos con G1 y Dex3 | nvidia-open-model-license | Hugging Face (51 descargas) |
| nvidia/GR00T-N1.7-3B | ~3 B | VLA fundacional de robotica | nvidia-open-model-license | Hugging Face (modelo base) |
| Otros VLA de robotica (p. ej. OpenVLA, pi0) | no disponible en la informacion | Manipulacion generalista | no disponible | no disponible |

La comparativa detallada con alternativas como OpenVLA o pi0 no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base NVIDIA GR00T N1.7-3B, del que este checkpoint es un ajuste fino especializado en una unica tarea.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo sabe apilar cubos en la configuracion G1 + Dex3 + `cam_left_high`; fuera de ese escenario su comportamiento no esta garantizado.
- Rendimiento modesto: 5/10 de exito en el mejor checkpoint, con alta incertidumbre estadistica por evaluar solo 10 episodios.
- Dependencia del simulador: la evaluacion es exclusivamente en Isaac Lab; no hay resultados en robot fisico.
- Requiere la configuracion de modalidades correcta: los checkpoints con chunk 40 necesitan `delta_indices = range(0, 40)`; usar la configuracion equivocada produce predicciones incorrectas.
- Licencia NVIDIA Open Model License: conviene revisar sus terminos antes de uso comercial o redistribucion; el repositorio la etiqueta como `other`.
- Idiomas y contexto de texto no disponibles: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Sesgos: no documentados por el autor; al entrenarse mayoritariamente con datos sinteticos de un experto scriptado, puede heredar las limitaciones de ese experto (por ejemplo, rigidez en trayectorias).
- El repositorio ocupa 89,8 GB por incluir todos los checkpoints intermedios; descargar solo el checkpoint raiz reduce considerablemente el espacio necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-X1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset sintetico: https://huggingface.co/datasets/Fichtl00/Cube_Stacking_synth_expert_v1
- Repositorio del proyecto: https://github.com/Fichtl00/Masterprojekt_G1_CubeStack
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset real de referencia: `unitreerobotics/G1_Dex3_BlockStacking_Dataset` (episodios 0-49)
