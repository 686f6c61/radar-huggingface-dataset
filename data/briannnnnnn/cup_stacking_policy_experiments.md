# Briannnnnnn/cup_stacking_policy_experiments

## Resumen

`Briannnnnnn/cup_stacking_policy_experiments` es un repositorio de Hugging Face que agrupa cuatro politicas de robotica entrenadas para una tarea de apilamiento de vasos (vaso azul sobre vaso rosa) con un brazo Franka en Isaac Sim. Lo publica el usuario Briannnnnnn como parte de un proyecto de curso y compara cuatro familias de politicas: ACT, Diffusion Policy, SmolVLA y GR00T N1.5, todas entrenadas con el mismo dataset (`Abner0501/cup_stacking_sm_v2`) y las mismas aumentaciones de brillo y contraste mediante LeRobot 0.4.4.

El resultado destacado es ACT, con 98 aciertos sobre 100 episodios de evaluacion publica (semilla 42), muy por encima de Diffusion Policy (52/100), SmolVLA (37/100) y GR00T N1.5 (4/100). El checkpoint ganador tambien se publica de forma independiente en `Briannnnnnn/cup_stacking_act_e6`. Es relevante como referencia practica de comparacion entre familias de politicas para manipulacion robotica en simulacion, no como un modelo de proposito general.

El repositorio ocupa 9,1 GB e incluye los checkpoints tal y como los guarda LeRobot, con `train_config.json` en cada carpeta. No dispone de descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro familias de politicas de robotica: ACT, Diffusion Policy (DDIM, 10 pasos de inferencia), SmolVLA (fine-tuned desde `lerobot/smolvla_base`) y GR00T N1.5 (vision y lenguaje congelados) |
| Parametros totales | No disponible (GR00T N1.5 carga `nvidia/GR00T-N1.5-3B`, 3B; SmolVLA carga su backbone SmolVLM2; ACT y Diffusion no especifican) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato de guardado de LeRobot; el repo incluye `train_config.json` por carpeta) |

## Arquitectura y entrenamiento

El repositorio contiene cuatro checkpoints independientes entrenados sobre el mismo dataset (`Abner0501/cup_stacking_sm_v2`) con la misma aumentacion de brillo y contraste y la misma version de libreria (LeRobot 0.4.4):

- **ACT** (`E6_act_v2_aug/`, `--policy_type=lerobot-act`): politica de imitacion tipo transformer con prediccion de acciones por chunking, la mejor del conjunto con 98/100.
- **Diffusion Policy** (`E10_diffusion_v2_aug/`, `--policy_type=lerobot-diffusion`): modelo generativo de acciones con DDIM y 10 pasos de inferencia; 52/100.
- **SmolVLA** (`E9_smolvla/`, `--policy_type=lerobot-smolvla`): fine-tuning de `lerobot/smolvla_base`, con backbone SmolVLM2 descargado del Hub en el primer uso; 37/100.
- **GR00T N1.5** (`E7_groot_v2/`, `--policy_type=lerobot-groot`): politica de NVIDIA cargada desde `nvidia/GR00T-N1.5-3B` con vision y lenguaje congelados; 4/100.

No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO: son modelos de imitacion entrenados a partir de demostraciones, no de lenguaje. Cada carpeta guarda el checkpoint tal y como lo serializa LeRobot, incluido `train_config.json` con la configuracion completa de entrenamiento.

## Capacidades

- Generacion de acciones de manipulacion robotica para una tarea concreta: colocar un vaso azul sobre uno rosa con un brazo Franka.
- Ejecucion en simulacion Isaac Sim mediante `scripts/rollout.py` del repositorio del curso.
- Evaluacion reproducible con 100 episodios y semilla 42.
- Carga mediante la libreria LeRobot 0.4.4 con los tipos de politica `lerobot-act`, `lerobot-diffusion`, `lerobot-smolvla` y `lerobot-groot`.
- Descarga selectiva de una sola variante con `hf download --include "E10_diffusion_v2_aug/*"`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues: es un conjunto de politicas de robotica, no un modelo de lenguaje.

## Casos de uso

- **Comparacion de familias de politicas en un mismo entorno**: el repositorio ofrece cuatro politicas entrenadas con el mismo dataset y aumentaciones, lo que permite medir de forma controlada el impacto de ACT frente a Diffusion Policy, SmolVLA y GR00T N1.5 en la misma tarea (98, 52, 37 y 4 aciertos sobre 100 episodios respectivamente).
- **Evaluacion reproducible de un checkpoint de robotica**: la evaluacion publica con 100 episodios y semilla 42 permite reproducir resultados y comparar cambios de entrenamiento sin reentrenar el resto de variantes.
- **Despliegue de una politica de imitacion para manipulacion pick-and-place**: el checkpoint de ACT (98/100) puede usarse como referencia para tareas de apilado o colocacion con precision de agarre de aproximadamente ±1,6 cm.
- **Estudio de modos de fallo en agarre**: el README documenta que Diffusion, SmolVLA y GR00T fallan principalmente al cerrar la pinza a 2-3 cm del vaso, y que SmolVLA ademas abre y cierra la pinza alrededor del agarre, lo que sirve como analisis diagnostico de politicas.
- **Integracion de politicas en simulacion Isaac Sim**: los comandos de `scripts/rollout.py` con `--enable_cameras --headless --eval_rounds=100` permiten lanzar rollouts automatizados en modo sin interfaz para validacion masiva.
- **Benchmarking de Fine-tuning de VLA**: SmolVLA y GR00T N1.5 son casos de estudio de fine-tuning de modelos vision-language-action sobre un dataset de demostraciones pequeno, midiendo cuanto aporta sobre una politica de imitacion clasica como ACT.

## Benchmarks y rendimiento

Evaluacion publica: 100 episodios, semilla 42, segun el README del autor.

| Politica | `--policy_type` | Aciertos (sobre 100) |
|---|---|---|
| ACT | `lerobot-act` | 98 |
| Diffusion Policy (DDIM, 10 pasos) | `lerobot-diffusion` | 52 |
| SmolVLA (fine-tuned desde `lerobot/smolvla_base`) | `lerobot-smolvla` | 37 |
| GR00T N1.5 (vision y lenguaje congelados) | `lerobot-groot` | 4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de una tarea de robotica en simulacion.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. El repositorio completo ocupa 9,1 GB en disco y mezcla cuatro checkpoints; GR00T N1.5 carga `nvidia/GR00T-N1.5-3B` (3B) y SmolVLA carga su backbone SmolVLM2 desde el Hub, por lo que requieren mas memoria que ACT o Diffusion Policy. No se especifican requisitos por variante.
- **GPU recomendadas**: no disponibles en la informacion proporcionada.
- **Ejecucion en GPU de consumo**: no confirmada; no se indica si alguna de las cuatro politicas cabe en una GPU consumer.
- **Opciones de despliegue**: libreria LeRobot 0.4.4 con los tipos `lerobot-act`, `lerobot-diffusion`, `lerobot-smolvla` y `lerobot-groot`, ejecutando `scripts/rollout.py` con `--device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. La unica referencia temporal es que Diffusion Policy usa DDIM con 10 pasos de inferencia.

## Comparativa con modelos similares

Dentro del propio repositorio se comparan las cuatro politicas en la misma tarea y con el mismo dataset:

| Modelo | Tipo | Fine-tuning / backbone | Aciertos (100 episodios, seed 42) | Licencia |
|---|---|---|---|---|
| ACT (`E6_act_v2_aug`) | Politica de imitacion | No indicado | 98 | No disponible |
| Diffusion Policy (`E10_diffusion_v2_aug`) | Generativa (DDIM, 10 pasos) | No indicado | 52 | No disponible |
| SmolVLA (`E9_smolvla`) | VLA | `lerobot/smolvla_base` (backbone SmolVLM2) | 37 | No disponible |
| GR00T N1.5 (`E7_groot_v2`) | VLA | `nvidia/GR00T-N1.5-3B`, vision y lenguaje congelados | 4 | No disponible |

No se dispone de comparaciones externas con otras politicas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Alcance estrecho**: las cuatro politicas estan entrenadas para una unica tarea (vaso azul sobre vaso rosa con Franka en Isaac Sim) y no se reportan capacidades de generalizacion fuera de ella.
- **Modos de fallo documentados**: Diffusion, SmolVLA y GR00T fallan mayoritariamente al cerrar la pinza 2-3 cm desviados del vaso, fuera del margen de aproximadamente ±1,6 cm; SmolVLA ademas abre y cierra la pinza durante el agarre.
- **Dependencias de descarga externa**: GR00T y SmolVLA necesitan descargar del Hub `nvidia/GR00T-N1.5-3B` y el backbone SmolVLM2 en el primer uso, ademas del entorno de simulacion.
- **Licencia no disponible**: no se declara licencia, por lo que no puede asumirse permiso para uso comercial ni redistribucion; conviene contactar con el autor antes de usarlo en produccion.
- **Idiomas no disponibles**: no aplica en sentido linguistico, pero la model card y las instrucciones estan en ingles.
- **Naturaleza academica**: proviene de un proyecto de curso (`abner0501/physical-final-project`), sin proceso de publicacion revisado ni evaluacion externa; las cifras son autoinformadas por el autor.
- **Idioma y contexto**: no se declara ninguna ventana de contexto ni soporte multilingue porque el modelo no procesa texto libre; es una politica de acciones.

## Enlaces

- Hugging Face: https://huggingface.co/Briannnnnnn/cup_stacking_policy_experiments
- Checkpoint independiente de ACT: https://huggingface.co/Briannnnnnn/cup_stacking_act_e6
- Dataset de entrenamiento: https://huggingface.co/datasets/Abner0501/cup_stacking_sm_v2
- Repositorio del proyecto (codigo y logs): https://github.com/abner0501/physical-final-project
- Punto de entrada de LeRobot (libreria): https://github.com/huggingface/lerobot
- Backbone de GR00T N1.5: https://huggingface.co/nvidia/GR00T-N1.5-3B
