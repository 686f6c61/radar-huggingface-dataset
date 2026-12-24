# davidstroka/agentic-robotics-group27-pa2

## Resumen

`davidstroka/agentic-robotics-group27-pa2` es un repositorio de checkpoints y datasets para el Ejercicio 2 (aprendizaje por imitacion) de la asignatura Agentic Robotics de la Universidad de Stuttgart (Uni Stuttgart). No es un modelo de lenguaje generativo, sino un paquete experimental con dos politicas de robotica entrenadas para tareas de manipulacion sobre un entorno simulado llamado Magni: un modelo ACT (Action Chunking Transformer) y una variante C de SmolVLA (vision-language-action).

Los datos disponibles describen 302 demostraciones humanas (75.040 fotogramas) con un split train/val a nivel de layout (semilla 84, fraccion de validacion 0,15). El autor reporta resultados de validacion sobre layouts no vistos: 80,4 % de exito en Task 3 (ACT en lazo abierto) y 78,3 % en Task 4 (SmolVLA variante C con 10 pasos de accion).

Su relevancia es acotada al ambito academico y de investigacion en robotica: sirve como referencia reproducible de un flujo completo de imitacion (demostraciones humanas, entrenamiento de politicas y evaluacion en layouts retenidos). No se dispone de arquitectura, parametros, contexto, licencia, idiomas ni benchmarks estandar publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) para Task 3; SmolVLA variante C (camera + 27 valores LiDAR en el estado) para Task 4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion: K = 20 en ACT; n-action-steps = 10 en SmolVLA C) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; checkpoint ACT en `task3_act/best.pt` |

## Arquitectura y entrenamiento

El repositorio agrupa dos politicas y sus datasets asociados. Task 3 usa ACT (Action Chunking Transformer) entrenado sobre `dataset/magni_demos_xin` con K = 20 y evaluacion en modo `--execution open_loop`. El checkpoint `task3_act/best.pt` es el original sin modificar (SHA-256 `1ac521c6…`) y almacena temporal ensemble como ejecucion por defecto, por lo que es obligatorio pasar `--execution open_loop` para reproducir los resultados de Task 3.

Task 4 usa una variante C de SmolVLA, entrenada sobre `dataset/magni_vla_C` (derivado de `dataset/magni_demos`), en la que el estado incluye camara y 27 valores LiDAR, con `--n-action-steps 10`. Los dos datasets contienen las mismas 302 demostraciones humanas (75.040 fotogramas) y el mismo split a nivel de layout (semilla 84, fraccion de validacion 0,15); como el orden de fusion es distinto, los indices de episodio difieren y cada modelo debe evaluarse con su propio dataset. No se indica el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones (camara; en SmolVLA C tambien 27 valores LiDAR en el estado).
- Ejecucion en lazo abierto con horizonte fijo: K = 20 chunks en ACT, 10 pasos de accion en SmolVLA C.
- Evaluacion sobre layouts retenidos (no vistos) con protocolo reproducible por `eval_policy.py`.
- Visualizacion de politicas mediante `visualize_policy.py`.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se declara modo thinking, vision general ni audio; el unico input visual es la camara del entorno Magni.

## Casos de uso

- Reproduccion de resultados academicos: replica los resultados de validacion (80,4 % y 78,3 %) ejecutando `scripts/eval_policy.py` con los datasets correspondientes y los flags indicados.
- Estudio de aprendizaje por imitacion con demostraciones humanas: util para analizar como 302 demostraciones (75.040 fotogramas) se traducen en politicas con distintos horizontes de accion (K = 20 frente a 10 pasos).
- Comparativa ACT frente a VLA: permite contrastar un Action Chunking Transformer clasico con una variante SmolVLA que incorpora 27 valores LiDAR en el estado sobre el mismo conjunto base de demostraciones.
- Investigacion sobre evaluacion generalizada: el split a nivel de layout (semilla 84, 15 % de validacion) sirve para medir exito en layouts no vistos.
- Fusion multimodal de vision y sensores: la variante C demuestra el uso de camara + LiDAR como estado de entrada en una politica VLA.
- Docencia y trabajo en grupo: el repositorio empaqueta checkpoints, datasets, splits y scripts para que otros estudiantes reproduzcan el ejercicio desde la carpeta `ex2_imitation_learning`.

## Benchmarks y rendimiento

| Tarea | Episodios | Exito | Colisiones | Timeouts |
|---|---|---|---|---|
| Task 3 (ACT, lazo abierto) | 56 (14 layouts × 4 inicios) | 45/56 (80,4 %) | 8 | 3 |
| Task 4 (SmolVLA C, n = 10) | 46 | 36/46 (78,3 %) | 0 | 10 |

Son resultados de validacion del autor sobre layouts retenidos, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1.1 GB en disco, lo que da una cota inferior del espacio de almacenamiento, no de VRAM.
- GPU recomendadas: no disponible.
- Incompatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios `scripts/eval_policy.py` y `scripts/visualize_policy.py` desde la carpeta `ex2_imitation_learning` (codigo en GitHub de TIK, rama `main`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | ACT (Task 3) | SmolVLA C (Task 4) |
|---|---|---|
| Base | Action Chunking Transformer | SmolVLA variante C (camera + 27 LiDAR) |
| Dataset | `dataset/magni_demos_xin` | `dataset/magni_vla_C` |
| Horizonte | K = 20, `--execution open_loop` | `--n-action-steps 10` |
| Exito en validacion | 45/56 (80,4 %) | 36/46 (78,3 %) |
| Colisiones | 8 | 0 |
| Timeouts | 3 | 10 |
| Checkpoint | `task3_act/best.pt` | `task4_smolvla/C/pretrained_model` |
| Licencia | no disponible | no disponible |

Ambos comparten las mismas 302 demostraciones (75.040 fotogramas) y split por layout (semilla 84, 15 % de validacion). No se dispone de terceros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica como modelo de lenguaje; el riesgo relevante es el fallo de politica (8 colisiones y 3 timeouts en ACT; 10 timeouts sin colisiones en SmolVLA C).
- Limitacion de contexto: no disponible; el horizonte de accion es fijo (K = 20 en ACT, 10 pasos en SmolVLA C).
- Indices de episodio inconsistentes entre datasets: las mismas demostraciones se fusionaron en distinto orden, por lo que cada modelo debe evaluarse con su propio dataset.
- `task3_act/best.pt` almacena temporal ensemble por defecto; es obligatorio `--execution open_loop` para reproducir Task 3.
- La configuracion `magni_vla.json` espera el dataset en `data/magni_demos`: hay que copiar `hf/dataset/magni_demos` a esa ruta antes de evaluar Task 4.
- Licencia no indicada: no se puede asumir permiso para uso comercial ni redistribucion.
- Alcance academico: es un paquete de ejercicio (Uni Stuttgart, Group 27) sin pipeline, idiomas ni versionado de modelo declarados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidstroka/agentic-robotics-group27-pa2
- Codigo de evaluacion y visualizacion: GitHub de TIK, rama `main` (no se proporciona URL directa en la informacion disponible).
