# MISLab-MiiSLab/gr00t_grasp-fan_Le-010-10_10k_LoRA

## Resumen

El repositorio `MISLab-MiiSLab/gr00t_grasp-fan_Le-010-10_10k_LoRA` contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo de política visomotora orientado a robótica generalista. El adaptador ha sido desarrollado por el grupo MISLab-MiiSLab y su nombre sugiere un ajuste fino para una tarea específica de agarre (grasp) sobre un objeto concreto, con un volumen de entrenamiento del orden de 10 000 pasos o muestras (el sufijo "10k" es interpretable pero no está documentado de forma explícita).

La relevancia de esta ficha es limitada en términos de información pública: la model card es la plantilla por defecto de Hugging Face sin rellenar, no hay resultados de benchmarks, no se especifica licencia ni idiomas, y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Aun así, el adaptador es técnicamente relevante porque demuestra el patrón habitual de especialización de modelos fundacionales de robótica mediante PEFT: en lugar de reentrenar el modelo base de 3B parámetros, se publica un delta de bajo rango de aproximadamente 0,8 GB que se aplica sobre el checkpoint original.

El modelo base, NVIDIA GR00T-N1.7-3B, es un modelo de la familia GR00T (Generalist Robot 00 Technology) de NVIDIA, diseñado para control robótico a partir de instrucciones en lenguaje natural e imágenes. Esta ficha describe el adaptador y, cuando es necesario, hace referencia al modelo base, indicando explícitamente cuándo un dato no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base NVIDIA GR00T-N1.7-3B; la arquitectura del adaptador es PEFT/LoRA, la del modelo base es un modelo visomotor de robótica (no detallada en la información disponible) |
| Parámetros totales | no disponible (el adaptador LoRA no declara número de parámetros; el modelo base es de 3B según su identificador) |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamaño del repositorio | 0,8 GB |
| Librería | peft |
| Versión de PEFT | 0.21.0 |
| Modelo base | `nvidia/GR00T-N1.7-3B` (referenciado por ruta local en la model card) |
| Fecha de creación | 2026-12-13 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. LoRA congela los pesos del modelo base e introduce matrices de descomposición de bajo rango en determinadas capas, de modo que el ajuste fino se limita a un subconjunto reducido de parámetros. El repositorio ocupa 0,8 GB en safetensors, lo que es coherente con un adaptador de rango moderado sobre un modelo de 3B parámetros, aunque el rango, los módulos objetivo (`target_modules`) y el valor de alpha no están documentados en la model card.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, la composición de las trayectorias de demostración, ni sobre si se aplicó RLHF, DPO u otro tipo de alineamiento. El nombre del repositorio sugiere un entrenamiento específico para agarre de un objeto ("grasp-fan") con un volumen de 10k, pero esta interpretación no está confirmada por el autor. Tampoco se documentan hiperparámetros de entrenamiento, precisión mixta utilizada ni infraestructura de cómputo.

## Capacidades

- Al ser un adaptador sobre GR00T-N1.7-3B, hereda las capacidades del modelo base de robótica generalista, orientadas a la generación de acciones motrices a partir de observaciones visuales e instrucciones en lenguaje natural.
- Especialización presumible en tareas de agarre (grasp) sobre el objeto o configuración indicada en el nombre del repositorio.
- Soporte de tool calling / function calling: no disponible (no aplica al dominio robótico del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la documentación del adaptador; el modelo base es visomotor, pero no se detalla en la información proporcionada.

## Casos de uso

- Investigación en manipulación robótica: el adaptador permite reproducir un ajuste fino concreto sobre GR00T-N1.7-3B sin necesidad de reentrenar el modelo completo, útil para laboratorios que quieran comparar políticas especializadas frente al modelo base.
- Agarres específicos de objeto: el nombre "grasp-fan" sugiere un escenario de agarre de un ventilador o componente similar; el adaptador podría emplearse para evaluar la transferencia de una política especializada a un objeto concreto en un entorno controlado.
- Prototipado rápido con PEFT: al ser un delta de 0,8 GB, se puede cargar junto al modelo base en un servidor con GPU de gama alta y probar variantes de política sin duplicar el almacenamiento del checkpoint completo.
- Docencia y formación: sirve como ejemplo didáctico de cómo se publica y se aplica un adaptador LoRA sobre un modelo fundacional de robótica, incluyendo el flujo con la librería `peft` 0.21.0.
- Reproducibilidad de experimentos: investigadores que necesiten replicar el ajuste fino pueden descargar el adaptador y combinarlo con la versión concreta del modelo base referenciada (snapshot `2fc962b9...`).
- Evaluación comparativa de políticas: permite medir la degradación o mejora respecto al modelo base en tareas de agarre, siempre que se disponga de un entorno de simulación o un banco de pruebas físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,8 GB en disco; la inferencia requiere cargar el modelo base GR00T-N1.7-3B, por lo que la VRAM total depende del modelo base y de la precisión utilizada (no disponible en la información proporcionada).
- GPU recomendadas: no disponible; por el tamaño del modelo base (3B), serían razonables GPUs de 24 GB o superiores (RTX 4090, A100, H100), pero esta estimación no está confirmada por el autor.
- ¿Cabe en GPU de consumo? Probablemente sí en una RTX 4090 o similar para el modelo base en precisión reducida, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la librería declarada es `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y estas herramientas no están orientadas a modelos visomotores de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (gr00t_grasp-fan_Le-010-10_10k_LoRA) | Adaptador LoRA sobre base de 3B | no disponible | no disponible | Hugging Face, 0 descargas | Model card vacía, sin benchmarks |
| NVIDIA GR00T-N1.7-3B (modelo base) | 3B (según identificador) | no disponible | no disponible | Hugging Face (NVIDIA) | Modelo fundacional de robótica; el adaptador se construye sobre él |
| Otros adaptadores LoRA sobre GR00T | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la información proporcionada |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es la plantilla por defecto de Hugging Face y no contiene información sustantiva: no hay descripción, licencia, idiomas, datos de entrenamiento ni evaluación.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; además, la licencia del adaptador podría estar condicionada por la del modelo base NVIDIA GR00T-N1.7-3B.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en el mismo minuto, lo que sugiere un artefacto de investigación sin validación externa.
- El adaptador está vinculado a una ruta local concreta del autor (`/home/miislab-server10/...`), lo que puede dificultar la carga automática si no se ajusta la referencia al repositorio de Hugging Face del modelo base.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- Al tratarse de un adaptador de robótica, su uso en producción requiere un entorno físico o de simulación validado; no es un modelo de propósito general para texto.
- No se documentan los módulos objetivo ni el rango del LoRA, lo que limita la reproducibilidad exacta del ajuste.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-010-10_10k_LoRA
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Paper de LoRA citado en los tags: https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact#compute
- Librería PEFT: https://github.com/huggingface/peft
