# helen9975/pi05_telearms_v5_full_recap0_bc

## Resumen
`pi05_telearms_v5_full_recap0_bc` es un modelo de robótica de tipo vision-language-action (VLA) —implementado sobre la librería LeRobot— que actúa como control de referencia (SFT control) de la ronda 0 del método RECAP. Lo desarrolla la usuaria `helen9975` y deriva de un ajuste fino del modelo base `helen9975/pi05_telearms_v5_full`, trabajando con datos del dataset `mliu48/telearms-yam-cube-v5-realistic`.

El modelo resuelve el problema de generar acciones de manipulación bimanual a partir de instrucciones en lenguaje natural e imágenes de tres cámaras (redimensionadas con letterbox a 224x224), usando chunks de 50 pasos de acción y acciones relativas con pinzas absolutas. Su relevancia ahora mismo es metodológica: sirve para aislar el efecto de las "advantage tags" (etiquetas de ventaja) frente a su modelo hermano `recap0`, del que se diferencia únicamente por esa condicionante.

Los pesos publicados ocupan 9,4 GB y contienen 4.143.404.816 parámetros. No hay información sobre licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con experto de acciones; el modelo card cita ajuste fino completo de LLM, visión y expert de acciones. Arquitectura interna del backbone no detallada |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/`, repositorio de 9,4 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino completo (LLM, codificador de visión y experto de acción) de `helen9975/pi05_telearms_v5_full` en el paso 195.313, con optimizador y planificador reiniciados. Del model card se desprende una arquitectura VLA con predicción de chunks de 50 pasos de acción, donde la salida se expresa en acciones relativas y valores absolutos de pinza. La entrada visual combina tres cámaras con letterbox a 224x224, y el entrenamiento emplea variantes de prompt por tarea.

El entrenamiento se hizo sobre 864.347 episodios (1.050 millones de frames a 30 Hz) del dataset `mliu48/telearms-yam-cube-v5-realistic` (revisión `052e5550`), sin episodios reservados para validación ni evaluación en simulación. Se ejecutaron 20.000 pasos en 16 H100 (2 nodos de 8), con batch global de 1.024 muestras por paso (total 20,48 millones de muestras), AdamW con beta 0,9/0,95 y weight decay 0,01, LR pico 2,5e-5 con 1.000 pasos de warmup y decaimiento coseno, además de bf16 y gradient checkpointing. La ronda RECAP 0 distingue este checkpoint de su gemelo `recap0` por la ausencia de advantage tags.

## Capacidades
- Generación de acciones de manipulación bimanual condicionadas por instrucción en lenguaje natural.
- Percepción visual multimodal con tres cámaras simultáneas a 224x224.
- Política de control en tiempo real con chunks de 50 pasos de acción y acciones relativas con pinzas absolutas.
- Condicionamiento mediante prompts con variantes por tarea.
- Control de referencia (baseline) para experimentos RECAP: permite comparar con y sin advantage tags.

## Casos de uso
- Manipulación bimanual de objetos (por ejemplo cúbica o similar, a partir del nombre del dataset) en laboratorio: el modelo genera las acciones por paso y controla dos brazos con pinzas independientes, ideal para experimentos con YAM bimanual.
- Investigación en aprendizaje por refuerzo con RECAP: sirve como control SFT para cuantificar la mejora atribuible a las advantage tags frente al modelo hermano.
- Reproducción experimental: con el dataset público y el código del repo `frodobots-org/telearms-roboplayground` (rama `v5-realistic`) se puede resumir el entrenamiento para comparar ablaciones de lr, steps o prompts.
- Estudio de robustez visual: tres cámaras a 224x224 permiten analizar cómo afecta el letterbox y la resolución a la precisión del control.
- Base para ajuste fino posterior y adaptación a nuevas tareas de recogida y colocación con un número reducido de episodios.
- Generación de datos sintéticos o evaluación offline de trayectorias: los chunks de 50 pasos permiten reconstruir secuencias de acción y comparar contra trayectorias reales.
- Benchmark interno de sistemas de aprendizaje robótico: como no hay evaluación en simulación, puede usarse como punto de partida para comparar pipelines de entrenamiento de VLA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Se puede estimar a partir de los 4,14 mil millones de parámetros: en bf16/fp16 rondaría los 8-9 GB solo en pesos; en int8, unos 4-5 GB.
- GPU para entrenamiento: 16 H100 (2 nodos de 8) según el model card.
- GPU para inferencia: no especificada. Con cuantización int8/int4 podría caber en GPUs de consumo como RTX 4090 o RTX 3090; con bf16 completa es más razonable en GPUs de 16 GB o superiores.
- Capacidad en GPU de consumo: probablemente sí en GPUs de 16-24 GB con cuantización, aunque no está verificado.
- Opciones de despliegue: librería LeRobot 0.6.1; el repo de entrenamiento es `frodobots-org/telearms-roboplayground`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El control de brazos robóticos a 30 Hz exige inferencia por debajo de ese periodo, pero no hay datos publicados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pi05_telearms_v5_full_recap0_bc | 4.143.404.816 | no disponible | no disponible | Control SFT de RECAP ronda 0, sin advantage tags |
| pi05_telearms_v5_full_recap0 | no disponible | no disponible | no disponible | Mismo entrenamiento que el anterior pero con advantage tags |
| pi05_telearms_v5_full | no disponible | no disponible | no disponible | Modelo base del que derivan ambos checkpoints |

## Limitaciones y advertencias
- No hay evaluación en simulación ni en robot real reportada, por lo que su rendimiento operativo es desconocido.
- Se ha entrenado con el 100% de los episodios disponibles para entrenamiento (sin partición de validación), lo que limita la evaluación de generalización.
- Licencia no declarada: antes de cualquier uso comercial o distribución es necesario contactar con el autor.
- Idiomas no especificados: la condición de prompt parece estar en inglés y depende de las variantes del dataset, sin cobertura multilingüe conocida.
- Sesgos en los datos de entrenamiento (un único dataset de laboratorio) no analizados.
- El nombre del repo y de los tags sugiere un dominio muy específico (YAM bimanual, manipulación de cubo), por lo que la transferencia fuera de ese entorno no está garantizada.
- El model card indica que el prompt debe hacerse con la instrucción simple; no se documentan formatos alternativos.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0_bc)
- [Modelo base: pi05_telearms_v5_full](https://huggingface.co/helen9975/pi05_telearms_v5_full)
- [Modelo hermano con advantage tags: pi05_telearms_v5_full_recap0](https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0)
- [Dataset: mliu48/telearms-yam-cube-v5-realistic](https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic)
- Repositorio de código citado en la model card: `frodobots-org/telearms-roboplayground`, rama `v5-realistic`, commit `1f331e0` (no se ha proporcionado URL directa en la información disponible)
