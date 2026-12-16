# Fichtl00/GR00T-N1.7-CubeStack-X1

## Resumen

GR00T-N1.7-CubeStack-X1 es un modelo de vision-lenguaje-accion (VLA) para robotica, obtenido mediante fine-tuning de `nvidia/GR00T-N1.7-3B` sobre tareas de apilado de cubos (cube stacking) con un robot humanoide Unitree G1 equipado con manos Dex3 en el simulador Isaac Lab. Lo publica el usuario Fichtl00 como resultado final de su proyecto de master `Masterprojekt_G1_CubeStack`.

El modelo parte de una base de aproximadamente 3.144 millones de parametros y se entrena especificamente para generar objetivos de posicion articular absolutos de brazos y manos a partir de una camara de cabeza (`cam_left_high`) y un estado de 28 dimensiones. La relevancia practica radica en que demuestra un pipeline completo de generacion de datos sinteticos con un experto IK en Isaac Lab (541 episodios) combinado con 50 demostraciones reales, y publica checkpoints intermedios con evaluacion en bucle cerrado.

El checkpoint principal (run X1c2, checkpoint-60000, 150k pasos totales) alcanza 5/10 de exito en evaluacion cerrada, un resultado modesto pero documentado de forma transparente, con todos los checkpoints de la familia X1 disponibles para reproducir o continuar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (transformer multimodal con cabezal de accion; detalles internos no disponibles) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos almacenados y ejecutados en bf16 |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas declaradas) |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de tipo VLA que combina percepcion visual, comprension de instrucciones y generacion de acciones motoras. En este fine-tuning solo se entrena el cabezal de accion, que representa el 51.5 % de los parametros; el resto de la red permanece congelado. La configuracion de modalidad usa unicamente la camara de cabeza `cam_left_high`, un vector de estado de 28 dimensiones con `state_dropout_prob` de 0.2 y objetivos de posicion articular absolutos para ambos brazos y manos. El chunk de accion es de 16 pasos en la familia X1 (con una variante X1h40 de chunk 40 que requiere `delta_indices = range(0, 40)`).

Los datos de entrenamiento (`lerobot_cubestack_x1`) constan de 591 episodios y 334.633 fotogramas a 30 Hz: 541 demostraciones sinteticas generadas por un experto IK con script en Isaac Lab (`Fichtl00/Cube_Stacking_synth_expert_v1`) y 50 demostraciones reales de `unitreerobotics/G1_Dex3_BlockStacking_Dataset` (episodios 0-49), con las articulaciones de las manos remapeadas a la convencion `unitree_g1` de GR00T. El entrenamiento se realizo con batch global de 8, learning rate de 1e-4, warmup del 5 % y una unica GPU L40S. La familia de runs incluye X1 (30k pasos desde la base), X1c (60k adicionales desde X1 ckpt-30000, 90k totales), X1c2 (60k adicionales desde X1c ckpt-60000, 150k totales) y X1h40 (30k con chunk 40). No se mencionan tecnicas de RLHF, DPO ni innovaciones adicionales de decodificacion.

## Capacidades

- Generacion de acciones motoras para robotica manipulativa: produce objetivos de posicion articular absolutos para brazos y manos Dex3 del Unitree G1.
- Percepcion visual monocamara: procesa imagenes de la camara de cabeza `cam_left_high`.
- Condicionamiento por estado propioceptivo: consume un vector de estado de 28 dimensiones.
- Ejecucion de tareas de apilado de cubos (colocar el cubo amarillo sobre el cubo rojo) en bucle cerrado.
- Generacion de chunks de accion de 16 pasos (o 40 en la variante X1h40).
- Capacidades de lenguaje natural, tool calling, agentes, razonamiento, codigo o matematicas: no disponibles en esta ficha; el modelo esta especializado en robotica y no se documentan.

## Casos de uso

- Investigacion en aprendizaje por imitacion con datos sinteticos: el modelo sirve como referencia reproducible de un pipeline que combina un experto IK en Isaac Lab con demostraciones reales, util para validar tecnicas de generacion de datos antes de escalar a tareas mas complejas.
- Apilado de cubos en simulacion con Unitree G1: se usa directamente con `run_gr00t_server.py` y la configuracion de modalidad `cubestack_config_abs.py` para evaluar politicas en Isaac Lab con fisica B (friccion 1.0, masa de cubo 0.1 kg, rango de aparicion "wide").
- Punto de partida para fine-tuning en tareas de manipulacion similares: al estar entrenado solo el cabezal de accion y publicarse todos los checkpoints intermedios, es una base razonable para adaptar a otras tareas de apilado o agarre con la misma morfologia G1 + Dex3.
- Estudio de escalado de chunk de accion: la comparacion entre X1 (chunk 16) y X1h40 (chunk 40) permite analizar el efecto del horizonte de accion en el exito en bucle cerrado (3/10 a 30k pasos para X1h40 frente a 1/10 para X1c a 30k).
- Analisis de curvas de aprendizaje y estancamiento: la tabla de evaluacion por checkpoint (0/10 a 10k, 5/10 a 60k en X1c2) documenta un caso de mejora tardia tras reinicios de warmup, util para disenar estrategias de entrenamiento.
- Banco de pruebas de despliegue de politicas VLA en hardware de gama profesional: el modelo cabe en una L40S y se ejecuta en bf16, lo que permite medir latencia y throughput de inferencia en un entorno controlado antes de llevar la politica a un robot fisico.
- Evaluacion comparativa de politicas de robotica en entornos academicos: al publicar checkpoints y configuraciones, sirve como baseline documentado para comparar metodos de generacion de datos sinteticos o tecnicas de fine-tuning de VLA.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado en Isaac Lab (fisica B, 40 s por episodio a 30 Hz, 10 episodios por checkpoint, reinicio de escena entre episodios; exito = cubo amarillo sobre cubo rojo):

| Run | 10k | 20k | 30k | 40k | 50k | 60k |
|---|---|---|---|---|---|---|
| X1c | 0/10 | 0/10 | 1/10 | 1/10 | 1/10 | 1/10 |
| X1c2 | 0/10 | 0/10 | 0/10 | 1/10 | 1/10 | 5/10 |
| X1h40 | 0/10 | 0/10 | 3/10 | – | – | – |

El autor advierte que con 10 episodios por checkpoint las diferencias son estadisticamente inciertas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.144 millones de parametros en bf16 el peso ocupa aproximadamente 6.3 GB, por lo que la inferencia completa con buffers y vision deberia situarse en el rango de 10-20 GB, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L40S; no se documentan otras GPU probadas.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos en bf16 es plausible en GPU con 24 GB o mas (por ejemplo RTX 4090), pero no hay datos publicados.
- Opciones de despliegue: servidor de inferencia propio de GR00T mediante `python gr00t/eval/run_gr00t_server.py --model-path Fichtl00/GR00T-N1.7-CubeStack-X1 --embodiment-tag new_embodiment --modality-config-path modality_configs/cubestack_config_abs.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-CubeStack-X1 | 3.144 M | no disponible | 5/10 exito en apilado de cubos (Isaac Lab) | nvidia-open-model-license | Hugging Face (Fichtl00) |
| nvidia/GR00T-N1.7-3B | ~3B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face (NVIDIA) |
| Otros VLA de robotica (no especificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de benchmarks de alternativas de la misma categoria.

## Limitaciones y advertencias

- Exito en bucle cerrado bajo: 5/10 en el mejor checkpoint (X1c2 ckpt-60000) y 1/10 en la mayoria de checkpoints intermedios; no es adecuado para despliegue en robot fisico sin mejoras adicionales.
- Evaluacion con solo 10 episodios por checkpoint: el propio autor indica que las diferencias son estadisticamente inciertas.
- Entrenado en simulacion (Isaac Lab) con fisica B concreta (friccion 1.0, masa 0.1 kg): el rendimiento en el mundo real o con otras condiciones fisicas no esta validado.
- Dependencia de una unica camara (`cam_left_high`) y de una morfologia concreta (Unitree G1 + manos Dex3): no es transferible directamente a otros robots o configuraciones de sensores sin reentrenamiento.
- Datos de entrenamiento mayoritariamente sinteticos (541 de 591 episodios): posible brecha de dominio respecto a demostraciones reales.
- Licencia `nvidia-open-model-license`: es necesario revisar sus terminos antes de cualquier uso comercial; la etiqueta de Hugging Face es `other`.
- No se documentan capacidades linguisticas, de tool calling ni de agentes; el modelo no debe evaluarse con benchmarks de texto.
- El repositorio ocupa 67.0 GB e incluye todos los checkpoints de la familia X1; descargar solo el checkpoint raiz puede requerir seleccion manual de archivos.
- Las rutas locales en `experiment_cfg/` se sustituyeron por marcadores `<DATA_ROOT>`, `<OUTPUT_ROOT>` y `<HOME>`, por lo que hay que reconfigurarlas antes de ejecutar la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-X1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset sintetico: https://huggingface.co/datasets/Fichtl00/Cube_Stacking_synth_expert_v1
- Repositorio del proyecto: https://github.com/Fichtl00/Masterprojekt_G1_CubeStack
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset real de referencia: `unitreerobotics/G1_Dex3_BlockStacking_Dataset` (episodios 0-49; no se proporciona URL en la informacion disponible)
