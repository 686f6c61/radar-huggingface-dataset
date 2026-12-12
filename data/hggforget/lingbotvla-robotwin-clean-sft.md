# hggforget/lingbotvla-robotwin-clean-sft

## Resumen

LingbotVLA es un modelo de vision-lenguaje-accion (VLA) desarrollado por el usuario hggforget sobre el backbone Qwen3-VL-4B-Instruct, orientado al control de robots manipuladores. Este repositorio concreto contiene los checkpoints de ajuste supervisado (SFT) entrenados sobre el subconjunto limpio del dataset RoboTwin 2.0 en formato LeRobot (configuracion `demo_clean`, unas 549.000 muestras). El modelo resuelve el problema de mapear instrucciones en lenguaje natural e imagenes de camara a secuencias de acciones de robot de 55 dimensiones.

La arquitectura `LingbotVlaV2Policy` parte del VLM Qwen3-VL-4B y le anade una mezcla de expertos a nivel de token (32 expertos, top-4) y una cabeza de accion dedicada de dimension 128 con 32 cabezas de atencion. El modelo genera chunks de 50 acciones con un unico paso de observacion, lo que permite ejecutar politicas de imitacion de forma eficiente en bucle cerrado.

Es relevante porque publica un resultado de exito del 74,0% (370 de 500 episodios) en el benchmark RoboTwin 2.0 con instrucciones vistas, e incluye los artefactos completos de entrenamiento y evaluacion. El repositorio ocupa 51,1 GB e incluye 12 checkpoints independientes (cada 1.000 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LingbotVlaV2Policy (backbone Qwen3-VL-4B con MoE a nivel de token, 32 expertos top-4, y cabeza de accion dedicada) |
| Parametros totales | no disponible (backbone de 4B mas expertos MoE y cabeza de accion) |
| Parametros activos | top-4 de 32 expertos (numero exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded, con `model.safetensors.index.json`) |
| Dimension de accion | 55 |
| Tamano de chunk | 50 |
| Pasos de observacion | 1 |
| Funcion de perdida | L1_fm |
| Atencion | flex / block-causal, flash-attention-2 para la torre de vision |
| Tamano del repositorio | 51,1 GB |
| Checkpoints incluidos | 12 (global_step_1000 a global_step_12000) |

## Arquitectura y entrenamiento

El modelo se construye sobre el VLM Qwen3-VL-4B-Instruct, que aporta la comprension conjunta de imagen y texto. Sobre ese backbone se anade una mezcla de expertos a nivel de token con 32 expertos y enrutamiento top-4, junto con una cabeza de accion de dimension 128 y 32 cabezas de atencion que produce vectores de accion de 55 dimensiones. La atencion es de tipo flex y block-causal, y la torre de vision utiliza flash-attention-2. La politica emite chunks de 50 acciones a partir de una unica observacion (`n_obs_steps = 1`), lo que reduce la frecuencia de inferencia necesaria durante la ejecucion.

El entrenamiento es un ajuste supervisado por imitacion sobre el subconjunto limpio del dataset RoboTwin 2.0 (configuracion `demo_clean`, aproximadamente 549.000 frames). Se emplea una perdida L1_fm y estadisticas de normalizacion calculadas exclusivamente sobre ese subconjunto limpio (`robotwin_clean_norm.json`). El repositorio incluye las curvas de TensorBoard, los logs de entrenamiento y normalizacion, y los logs de evaluacion, pero no incluye estados del optimizador ni pesos en formato de entrenamiento crudo. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Percepcion visual y comprension de instrucciones en lenguaje natural mediante el backbone Qwen3-VL-4B.
- Generacion de secuencias de acciones roboticas de 55 dimensiones en chunks de 50 pasos.
- Politica de imitacion para manipulacion robotica en entornos tipo RoboTwin 2.0.
- Ejecucion en bucle cerrado con una unica observacion por chunk.
- Enrutamiento MoE a nivel de token con 4 expertos activos de 32.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso mas alla del bucle de control robotico.
- Capacidades multilingues: no disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Manipulacion robotica de proposito general en simulacion: el modelo traduce instrucciones en lenguaje natural e imagenes de camara en trayectorias de accion de 55 dimensiones, adecuado para tareas de pick-and-place y ensamblaje en entornos RoboTwin 2.0.
- Investigacion en imitacion visual-motora: los 12 checkpoints intermedios permiten estudiar la evolucion del aprendizaje y comparar curvas de exito a lo largo del entrenamiento.
- Evaluacion reproducible de politicas VLA: el repositorio incluye logs de evaluacion y estadisticas de normalizacion, lo que facilita replicar el protocolo de 50 tareas por 10 episodios.
- Generacion de datos sinteticos de demostracion: la politica puede ejecutarse en simulacion para producir rollouts etiquetados que alimenten pipelines de aprendizaje por refuerzo o destilacion.
- Prototipado de control por chunks: con `chunk_size = 50` y `n_obs_steps = 1`, encaja en arquitecturas de control que reducen la latencia de inferencia ejecutando bloques de acciones entre observaciones.
- Base para ajuste fino en dominios roboticos especificos: al partir de Qwen3-VL-4B-Instruct y licencia Apache 2.0, sirve como punto de partida para SFT sobre otros datasets LeRobot.
- Despliegue en laboratorio con multiples GPUs: el protocolo de evaluacion usa 7 slots de inferencia en paralelo, lo que permite paralelizar barridos de evaluacion sobre muchas tareas.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| RoboTwin 2.0 (`demo_clean`, instrucciones vistas) | 50 tareas x 10 episodios, fp32 + compile, checkpoint `global_step_10000` | 370 / 500 = 74,0% de exito |

La evaluacion se realizo el 2026-10-16 con 7 slots de inferencia en GPU. No se han publicado en la informacion disponible resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- El backbone es un VLM de 4B parametros mas expertos MoE y cabeza de accion; el repositorio completo ocupa 51,1 GB, aunque cada checkpoint individual es sustancialmente menor.
- La evaluacion oficial se ejecuto en fp32 con compilacion y 7 slots de inferencia en paralelo, lo que implica varias GPU para reproducir el protocolo completo.
- VRAM estimada para inferencia: no disponible de forma explicita; en fp32 un backbone de 4B requiere del orden de 16 GB solo para pesos, mas overhead de activaciones y vision.
- GPU recomendadas: no disponible en la informacion; por el uso de flash-attention-2 y flex attention se requieren GPU compatibles con dichas extensiones (serie A100/H100 o equivalentes).
- Compatibilidad con GPU de consumo: no confirmada; el requisito de flex attention y flash-attention-2 limita las opciones.
- Opciones de despliegue: requiere el codebase `lingbot-vla-v2` con el tipo de modelo personalizado `lingbotvla`, `transformers >= 4.57`, flash-attention-2 y soporte de flex attention. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingbotVLA (este modelo) | 4B + MoE + cabeza de accion | no disponible | VLA para RoboTwin 2.0, 74,0% de exito | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | VLM generalista, sin control motor | Apache 2.0 | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos VLA comparables (por ejemplo, variantes de OpenVLA o pi0) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El resultado del 74,0% corresponde a instrucciones vistas en el benchmark RoboTwin 2.0; no se reporta rendimiento en instrucciones no vistas ni en entornos reales.
- El modelo esta entrenado exclusivamente sobre el subconjunto limpio del dataset RoboTwin 2.0, por lo que su generalizacion fuera de esa distribucion (robots, camaras o tareas distintas) no esta documentada.
- No se documentan sesgos especificos, pero al heredar el backbone Qwen3-VL-4B puede arrastrar sesgos del corpus de preentrenamiento del VLM.
- Riesgo de alucinacion: no evaluado para este modelo; en tareas de control motor los errores se manifiestan como acciones invalidas o trayectorias fallidas.
- Requiere un codebase y un tipo de modelo personalizados (`lingbotvla`), lo que limita la portabilidad a stacks estandar.
- Depende de flash-attention-2 y flex attention, lo que restringe el hardware compatible.
- Los estados del optimizador y los pesos en formato de entrenamiento crudo no estan incluidos, lo que dificulta reanudar el entrenamiento exactamente desde un checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Idiomas soportados no documentados; el uso previsto es la interpretacion de instrucciones de tarea en el benchmark, no conversacion multilingue general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hggforget/lingbotvla-robotwin-clean-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codebase de inferencia y evaluacion: https://github.com/lingbot-ai/lingbot-vla-v2
- Dataset RoboTwin 2.0 (LeRobot, configuracion `demo_clean`): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
