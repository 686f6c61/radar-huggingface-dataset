# geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5 es un ajuste fino (fine-tune) del modelo fundacional de robotica nvidia/GR00T-N1.7-3B, publicado por el usuario geonmin-kim. Se trata de un modelo de accion vision-lenguaje (VLA, Vision-Language-Action) orientado a control de manipuladores: recibe imagenes de camaras e instrucciones en lenguaje natural y predice secuencias de acciones articulares para un brazo robotico. En concreto, este checkpoint esta especializado en una tarea muy acotada: un brazo DUCO GCR5-910 que pulsa uno de cinco controles en el panel lateral de un asiento de coche, en un entorno simulado con Isaac Sim y fondos 3DGS.

El modelo se ha entrenado sobre los 100 episodios (44.695 fotogramas) del dataset geonmin-kim/brils-seat-button-press-gcr5. Solo se han ajustado el projector y la cabeza de difusion de acciones, manteniendo congelados el LLM y el codificador visual, que es el procedimiento por defecto de GR00T. El resultado es un policy especializado de 3B parametros (segun el nombre del modelo base) con una ventana de accion de 16 pasos y un error medio absoluto de 0,294 grados en evaluacion open-loop sobre episodios de entrenamiento.

Su relevancia es acotada pero ilustrativa: muestra el flujo completo de adaptacion de un VLA fundacional a una tarea industrial concreta con hardware de consumo (4x RTX 3090 de 24 GB) y el ecosistema LeRobot/Isaac-GR00T, lo que sirve como referencia practica para equipos que quieran replicar el pipeline en sus propios entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en GR00T N1.7: codificador visual + LLM congelados + projector y cabeza de difusion de acciones entrenables |
| Parametros totales | 3B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (las instrucciones de entrenamiento estan en ingles, segun la dataset card) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License Agreement) |
| Formato de pesos | safetensors (libreria lerobot; tamano del repo 6,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un backbone vision-lenguaje que procesa observaciones multimodales (imagenes de camaras `top` y `wrist` del frame actual, mas la instruccion textual) y una cabeza de difusion que genera chunks de acciones. En este fine-tune, el estado y la accion son 6 posiciones articulares en radianes; la accion se emite como un chunk de 16 pasos relativo al estado actual. Las instrucciones de entrenamiento son especificas por control (por ejemplo, "press the round knob on the seat side panel"). El embodiment se registra con la etiqueta `NEW_EMBODIMENT` y las configuraciones `brils_gcr5_config.py` y `modality.json`.

El entrenamiento se realizo con el codigo NVIDIA/Isaac-GR00T `main` (`gr00t/experiment/launch_finetune.py`), 20.000 pasos con batch global de 64, learning rate 1e-4 con warmup del 5% y decaimiento coseno, weight decay 1e-5, sobre 4x RTX 3090 de 24 GB con DeepSpeed ZeRO-2. Solo se ajustaron el projector y la cabeza de difusion de acciones; el LLM y el codificador visual permanecieron congelados. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de acciones roboticas: predice chunks de 16 pasos de 6 articulaciones en radianes a partir de observaciones visuales e instruccion textual.
- Percepcion multimodal: consume imagenes de dos camaras (`top` y `wrist`) y texto.
- Seguimiento de instrucciones en lenguaje natural para seleccionar uno de cinco controles del panel lateral del asiento.
- Control de manipulador de 6 articulaciones (DUCO GCR5-910) en simulacion (Isaac Sim con fondos 3DGS).
- Integracion con el ecosistema LeRobot e Isaac-GR00T (`Gr00tPolicy`, `EmbodimentTag.NEW_EMBODIMENT`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; el modelo esta especializado en la tarea de control descrita.

## Casos de uso

- Automatizacion de pruebas en simulacion de interiores de vehiculo: el modelo permite ejecutar en Isaac Sim la pulsacion repetida de controles del asiento para validar diseno ergonomico o accesibilidad antes de fabricar prototipos fisicos, aprovechando que la tarea esta modelada con 5 controles y 100 episodios de demostracion.
- Generacion de datos sinteticos de manipulacion: al ser un policy entrenado en simulacion con fondos 3DGS, puede usarse para rodar rollouts adicionales y aumentar el dataset de la tarea antes de transferir a un brazo real.
- Referencia de pipeline de fine-tuning VLA: sirve como plantilla reproducible (script `launch_finetune.py`, configuracion de modality, DeepSpeed ZeRO-2 en 4x RTX 3090) para adaptar GR00T N1.7 a nuevas tareas de pulsacion de botones o paneles.
- Control de bajo nivel en brazos DUCO GCR5-910: el checkpoint emite directamente posiciones articulares en radianes, por lo que puede conectarse al controlador del brazo en un lazo de 16 pasos por inferencia.
- Evaluacion comparativa de checkpoints: la tabla de MSE/MAE por paso (de 2.000 a 20.000) permite seleccionar un checkpoint intermedio (por ejemplo, el de 14.000 pasos con MAE de 0,517 grados) si se busca un equilibrio entre ajuste y coste de entrenamiento.
- Investigacion en aprendizaje por imitacion con pocos datos: con 100 episodios y 44.695 fotogramas se obtiene un error de 0,294 grados en open-loop, lo que lo convierte en un caso de estudio de cuanto ajuste se logra con un dataset pequeno y modulos congelados.

## Benchmarks y rendimiento

Evaluacion open-loop del autor: acciones predichas frente a grabadas en los episodios [0, 10, 20, 30, 40, 50, 60, 70, 80, 90], horizonte de ejecucion 16 y 4 pasos de denoising. El autor advierte que estos episodios forman parte del conjunto de entrenamiento, por lo que la metrica mide ajuste, no generalizacion.

| Checkpoint (pasos) | MSE (rad²) | MAE (rad) | MAE (grados) |
|---|---|---|---|
| 2000 | 0,007297 | 0,03568 | 2,044 |
| 4000 | 0,006333 | 0,03015 | 1,727 |
| 6000 | 0,003425 | 0,02095 | 1,200 |
| 8000 | 0,003006 | 0,01970 | 1,129 |
| 10000 | 0,001520 | 0,01398 | 0,801 |
| 12000 | 0,001708 | 0,01279 | 0,733 |
| 14000 | 0,000761 | 0,00902 | 0,517 |
| 16000 | 0,000314 | 0,00698 | 0,400 |
| 18000 | 0,000202 | 0,00545 | 0,312 |
| 20000 | 0,000181 | 0,00513 | 0,294 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es esperable en un modelo de robotica especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 6,9 GB en safetensors; con pesos en fp16 el modelo base de 3B rondaria los 6 GB, pero el autor no publica mediciones de VRAM en inferencia.
- GPU recomendadas para entrenamiento: 4x RTX 3090 de 24 GB con DeepSpeed ZeRO-2, segun la model card.
- Cabe en GPU de consumo: si, el propio entrenamiento se hizo con RTX 3090; para inferencia es razonable esperar que quepa en GPUs de 24 GB, aunque no hay cifras confirmadas.
- Opciones de despliegue: `Gr00tPolicy` de `gr00t.policy.gr00t_policy` con `device="cuda"` y `EmbodimentTag.NEW_EMBODIMENT`; el ecosistema es LeRobot / Isaac-GR00T. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa 4 pasos de denoising y horizonte de ejecucion 16, pero no se reportan tiempos por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 | 3B (no verificado) | no disponible | MAE 0,294 grados en open-loop sobre episodios de entrenamiento | nvidia-open-model-license | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | no disponible en la informacion proporcionada | nvidia-open-model-license | Hugging Face (oficial NVIDIA) |
| Otros VLA de robotica (p. ej. RT-2, OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no esta respaldada por datos en la informacion proporcionada; el unico contraste directo documentado es con el modelo base nvidia/GR00T-N1.7-3B, del que este checkpoint es un fine-tune con modulos de accion y projector ajustados.

## Limitaciones y advertencias

- Las metricas publicadas se calculan sobre episodios incluidos en el entrenamiento; no hay evaluacion de generalizacion a episodios no vistos ni a un brazo fisico real.
- El modelo esta especializado en una unica tarea (pulsar uno de cinco controles de un panel lateral de asiento) y un unico embodiment (DUCO GCR5-910 con camaras `top` y `wrist`); fuera de ese dominio no hay garantias de funcionamiento.
- Todo el entrenamiento se realizo en simulacion (Isaac Sim con fondos 3DGS); el gap sim-a-real no esta medido.
- La licencia NVIDIA Open Model License Agreement impone condiciones adicionales para uso comercial; conviene revisar el texto completo antes de desplegar.
- El modelo card incluye una nota de confidencialidad y propiedad de Nota Inc. (2026) que puede afectar a la redistribucion o uso del artefacto.
- El recuento de parametros de 3B procede del nombre del modelo base y no esta verificado.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de las instrucciones de entrenamiento (en ingles).
- Riesgo de alucinacion en el sentido de predicciones de accion plausibles pero incorrectas: el error open-loop de 0,294 grados es sobre datos de entrenamiento y no acota el error en ejecucion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5
- Run de entrenamiento en Weights & Biases: https://wandb.ai/lifelongeek/vla-training-device-farm/runs/brils-gcr5-1797694249
- Repositorio de codigo (NVIDIA Isaac-GR00T): https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
