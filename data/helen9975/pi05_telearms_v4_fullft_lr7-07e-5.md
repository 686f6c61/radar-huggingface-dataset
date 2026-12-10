# helen9975/pi05_telearms_v4_fullft_lr7.07e-5

## Resumen

pi05_telearms_v4_fullft_lr7.07e-5 es un ajuste fino completo del modelo fundacional de robotica π₀.₅ (`lerobot/pi05_base`) sobre el conjunto de datos `mliu48/telearms-yam-cube-v4`, compuesto por 53.832 demostraciones bimano con brazos YAM, 48 tareas distintas, capturadas a 30 Hz con tres camaras de 224×224. El autor, identificado en Hugging Face como helen9975, lo publica como checkpoint final (paso 99.486) del entrenamiento, empaquetado en el formato `pretrained_model/` que consume LeRobot 0.6.1.

El modelo resuelve el problema de control visuomotor de proposito general en un entorno concreto: manipular cubos y bloques con dos brazos en el simulador YAM de RoboEval. No es un modelo de lenguaje conversacional, sino una politica de accion (vision-language-action) que, dada una instruccion en lenguaje natural y las imagenes de las camaras, predice trozos de 25 acciones. Su relevancia esta en que demuestra que un ajuste fino completo del modelo base π₀.₅ con 16 H100 y ~100.000 pasos mejora de forma medible a una linea base similar en el mismo banco de simulacion (86% frente a 68% de exito agregado).

El checkpoint ocupa 9,4 GB en safetensors y contiene 4.143.404.816 parametros, coherente con un transformer multimodal que integra un LLM, un codificador visual y un "expert" de acciones. La model card no documenta licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ de LeRobot; LLM + vision encoder + action expert |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (observacion: 3 camaras de 224×224; horizonte de accion de 25 pasos) |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en el dataset de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | safetensors (estructura `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA que combina un modelo de lenguaje, un codificador visual y un modulo especializado en prediccion de acciones. El ajuste fino es completo: se actualizan LLM, vision y action expert, en bf16 y con gradient checkpointing. El entrenamiento se ejecuto en 16 H100 (2 nodos de 8), con batch de 16 por GPU (global 256), durante 99.486 pasos, equivalentes a una epoca sobre los datos seleccionados. Se uso un pico de learning rate de 7,07e-5 con decaimiento coseno hasta 7,07e-06 y 1.000 pasos de calentamiento.

Los datos de entrenamiento son 53.832 demostraciones bimano del dataset `telearms-yam-cube-v4`, con 48 tareas, frecuencia de 30 Hz y tres camaras de 224×224. Las acciones se representan de forma relativa, salvo las pinzas, que se codifican en valores absolutos. El pipeline usa LeRobot 0.6.1 en el commit `e40b58a8` con un parche propio del repositorio `helen9975/RoboEval-telearms`, rama `PI05_training`, y el script `training/train_pi.py`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones bimano para manipulacion de cubos y bloques en el simulador YAM, condicionada por instruccion de tarea e imagenes de tres camaras.
- Prediccion de trozos de accion de 25 pasos con control relativo de posicion y pinzas absolutas.
- Ejecucion de 48 tareas distintas del dataset `telearms-yam-cube-v4` (colocacion de cubos, empuje secuencial, rotacion de bloques, alineacion de caras, formacion de lineas).
- Percepcion visual multi-camara a 224×224 con tres vistas simultaneas.
- Integracion nativa con LeRobot 0.6.1 y su API de politicas para evaluacion en simulacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingues: no disponibles; las instrucciones de tarea provienen del dataset de entrenamiento.

## Casos de uso

- Evaluacion de politicas visuomotoras en simulacion: el checkpoint se carga en RoboEval con `training/evaluate_pi.py`, con semillas y limites de pasos fijos, para comparar variantes de ajuste fino en tareas de manipulacion bimano.
- Investigacion en ajuste fino completo de VLA: sirve como referencia reproducible de un full fine-tune de π₀.₅ con receta documentada (LR, batch, pasos, hardware) para estudiar el efecto de la escala de datos en el exito de tareas.
- Generacion de datos sinteticos de manipulacion: ejecutando la politica en el simulador YAM se pueden recolectar trayectorias etiquetadas para ampliar datasets de entrenamiento o para aprendizaje por imitacion.
- Pruebas de robustez ante variaciones de semilla: el modelo permite medir la varianza de exito por tarea (por ejemplo, 6/10 en rotacion de bloques frente a 10/10 en colocacion de cubos) y detectar tareas fragiles.
- Benchmarking interno de infraestructura: con 4.143 millones de parametros y pesos safetensors de 9,4 GB, es util para medir latencia y throughput de pipelines LeRobot en distintos aceleradores.
- Educacion y divulgacion en robotica: al estar basado en un modelo abierto de LeRobot y acompanarse de scripts de entrenamiento y evaluacion, facilita replicar el flujo completo desde datos hasta evaluacion en simulador.

## Benchmarks y rendimiento

Evaluacion en simulador RoboEval YAM, checkpoint final (paso 99.486), 10 episodios por tarea, semillas 900000001–900000010, limite de 1.800 pasos, trozos de 25 acciones; exito si se alcanza la tarea en cualquier momento tras el reinicio.

| Tarea | Este modelo | Baseline* |
|---|---|---|
| Cube Patch Placement | 10/10 | 10/10 |
| Sequential Push Block to Target | 10/10 | 9/10 |
| Rotate Letter Block | 6/10 | 8/10 |
| Letter Face Alignment | 7/10 | 5/10 |
| Front To Back Cube Line | 10/10 | 2/10 |
| Total | 43/50 = 86% | 34/50 = 68% |

*Baseline: `pi05_all_a40x7_v4_simtime_20260914_vision_v4_100k`, segun `docs/training/FULL_FINETUNE_STEPS.md` del repositorio de entrenamiento; no re-ejecutado, mismas semillas.

Advertencias del autor: con 10 episodios por tarea, un episodio equivale a 10 puntos porcentuales. En Rotate Letter Block, las semillas 900000001, 900000005 y 900000006 arrancan practicamente resueltas (exito en 3–6 pasos de simulador para todos los modelos evaluados) y se cuentan como exitos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 4.143 millones de parametros en bf16 requieren unos 8,3 GB solo para pesos, mas activaciones y buffers de vision; en fp32 serian unos 16,6 GB.
- GPU de entrenamiento documentadas: 16 × H100 (2 nodos × 8), bf16 con gradient checkpointing.
- GPU recomendadas para inferencia: no disponibles; por tamano, cabria esperar viabilidad en GPUs de 24 GB o mas (RTX 4090, L40S, A100, H100), aunque no esta confirmado en la model card.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, no confirmado.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio `helen9975/RoboEval-telearms`; scripts `training/train_pi.py` y `training/evaluate_pi.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Exito en RoboEval YAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v4_fullft_lr7.07e-5 | 4.143 M | 25 acciones por trozo | 86% (43/50) | no disponible | Hugging Face |
| pi05_all_a40x7_v4_simtime_20260914_vision_v4_100k (baseline) | no disponible | 25 acciones por trozo | 68% (34/50) | no disponible | referenciado en repo de entrenamiento |
| lerobot/pi05_base (modelo base) | no disponible | no disponible | no evaluado en esta comparativa | no disponible | Hugging Face / LeRobot |

## Limitaciones y advertencias

- Especifico de dominio: entrenado solo con el dataset `telearms-yam-cube-v4` (48 tareas de cubos y bloques en simulador YAM); no se espera generalizacion a otros robots, objetos o entornos sin nuevo ajuste fino.
- Evaluacion limitada: 10 episodios por tarea, con alta varianza (un episodio = 10 puntos); tres semillas de Rotate Letter Block arrancan casi resueltas, lo que infla el exito agregado.
- Rendimiento irregular por tarea: 6/10 en Rotate Letter Block frente a 10/10 en tres de las cinco tareas; no es un modelo uniformemente fiable.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del modelo base π₀.₅ y del dataset de entrenamiento debe verificarse por separado.
- Idiomas no documentados: las instrucciones de tarea estan en el dataset; no hay evidencia de robustez multilingue.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o fuera de distribucion, no evaluado en la model card.
- Dependencia de version: requiere LeRobot 0.6.1 en el commit `e40b58a8` con un parche propio; otras versiones pueden romper la carga del checkpoint.
- Sin datos de sesgos, latencia, throughput ni cuantizacion; no apto para produccion sin evaluacion adicional en el robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v4_fullft_lr7.07e-5
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v4
- Repositorio de codigo y evaluacion: `helen9975/RoboEval-telearms`, rama `PI05_training` (scripts `training/train_pi.py` y `training/evaluate_pi.py`; documento `docs/training/FULL_FINETUNE_STEPS.md`)
- LeRobot 0.6.1: https://github.com/huggingface/lerobot (commit `e40b58a8`)
