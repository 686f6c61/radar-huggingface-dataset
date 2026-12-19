# cyang203912/SimpleTouch

## Resumen

SimpleTouch es un modelo de visión-lenguaje-acción (VLA) orientado a manipulación robótica con contacto intensivo, desarrollado por el laboratorio PIER-Lab (autores: Chen Yang, Linzhe Shi, Changjie Wu y colaboradores) y aceptado en ICLR 2027. El modelo parte de la política preentrenada π0.5 y le añade un "experto táctil" que aprende manipulación rica en contacto a partir de demostraciones de tarea, sin necesidad de preentrenamiento adicional de política táctil. La representación táctil se obtiene mediante un codificador T3 congelado que procesa dos imágenes táctiles RGB, y el experto de acción lee el contexto por capas del experto táctil.

La innovación principal es que la predicción de tacto futuro actúa como supervisión auxiliar durante el entrenamiento y no se ejecuta en inferencia, lo que reduce el coste computacional del despliegue. El repositorio publica checkpoints de inferencia de 20.000 pasos para seis tareas del simulador UniVTAC (Lift Bottle, Pull-out Key, Lift Can, Put Bottle, Insert Hole, Insert Tube), con horizontes de ejecución de 50 o 25 acciones por consulta de política. También incluye checkpoints destilados de TacitTouch, un estudiante solo-visión que imita al profesor SimpleTouch.

El modelo es relevante porque aborda una pregunta abierta en robótica: si los VLA pueden dominar tareas de contacto sin preentrenamiento táctil específico. Su tamaño de repositorio (175,9 GB) refleja el empaquetado completo de múltiples checkpoints y configuraciones, no un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action basada en π0.5 con experto táctil añadido; codificador T3 congelado para imágenes táctiles RGB |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`full_weights.pt`), con `config.yaml` y `norm_stats.json` por tarea |

## Arquitectura y entrenamiento

SimpleTouch se construye sobre la política preentrenada π0.5 y le incorpora un experto táctil dedicado. Un codificador T3 congelado (T3-large Mini) transforma dos imágenes táctiles RGB en representaciones que el experto de acción consume a través del contexto por capas del experto táctil. Durante el entrenamiento se aplica supervisión auxiliar mediante predicción de tacto futuro, que no se ejecuta en inferencia. El entrenamiento se realiza con demostraciones de tarea en el simulador UniVTAC, sin preentrenamiento adicional de política táctil.

Los checkpoints publicados corresponden a 20.000 pasos de entrenamiento por tarea. El horizonte de ejecución es de 50 acciones por consulta en Lift Bottle, Pull-out Key, Lift Can y Put Bottle, y de 25 acciones en Insert Hole e Insert Tube. El ensemble temporal está desactivado y todos los checkpoints usan la ruta de inferencia "Fast". No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Manipulación robótica con contacto intensivo en seis tareas de UniVTAC: Lift Bottle, Pull-out Key, Lift Can, Put Bottle, Insert Hole e Insert Tube.
- Percepción táctil mediante dos imágenes táctiles RGB procesadas por un codificador T3 congelado.
- Política de visión-lenguaje-acción basada en π0.5, con planificación de acciones en bloques de 25 o 50 pasos.
- Predicción de tacto futuro como supervisión auxiliar solo en entrenamiento.
- Variante destilada TacitTouch que ejecuta la política solo con visión (cámaras head y, en algunas tareas, wrist).
- Soporte de evaluación multi-GPU con reparto de episodios y fusión de resultados.
- Idioma: inglés (etiqueta `en` en la model card).
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas ni generación de texto general.

## Casos de uso

- Evaluación de manipulación en simulación UniVTAC: ejecutar los checkpoints con el loader de SimpleTouch y el entorno UniVTAC para reproducir los resultados de las seis tareas publicadas, usando `TASK=<tarea>` y el script `evaluate_univtac.sh`.
- Investigación en VLA con tacto: usar SimpleTouch como línea base para estudiar si el preentrenamiento táctil es necesario en tareas de contacto, comparando con políticas sin experto táctil.
- Destilación a políticas solo-visión: emplear los checkpoints de TacitTouch (por ejemplo, Pull-out Key con 42/100 éxitos e Insert Hole con 25/100) para desplegar estudiantes que no requieren sensores táctiles en inferencia.
- Desarrollo de pipelines de evaluación multi-GPU: repartir los 100 episodios de evaluación entre varias GPU con `SIMPLETOUCH_EVAL_GPUS` y fusionar resultados en un único directorio.
- Pruebas de humo y validación de bundles: ejecutar con `TOTAL_NUM=3` para verificar la carga de checkpoints, configuración y estadísticas de normalización antes de lanzar evaluaciones completas.
- Integración en flujos de investigación reproducibles: combinar el loader de SimpleTouch con el repositorio de código para validar bundles de inferencia y comparar horizontes de ejecución (H50 frente a H25).
- Estudio de ablaciones de horizonte de ejecución: comparar el rendimiento con 50 acciones por consulta frente a 25 en tareas como Insert Hole, donde el evaluador replanifica cada 25 acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta, para la variante destilada TacitTouch, 42/100 ensayos exitosos en Pull-out Key y 25/100 en Insert Hole (Tabla 6 del paper de TacitTouch). No hay datos de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 175,9 GB, pero incluye múltiples checkpoints y configuraciones, no un único modelo.
- GPU recomendadas: no disponible. La evaluación soporta una o varias GPU (`GPU_ID` o `SIMPLETOUCH_EVAL_GPUS`).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: evaluación mediante el loader de SimpleTouch y el entorno UniVTAC; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTouch | no disponible | no disponible | no disponible (solo TacitTouch: 42/100 y 25/100) | no disponible | Hugging Face, checkpoints por tarea |
| π0.5 (política base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| TacitTouch (destilado) | no disponible | no disponible | 42/100 Pull-out Key, 25/100 Insert Hole | no disponible | Hugging Face, checkpoints por tarea |

No se dispone de datos suficientes para comparar parámetros, contexto o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los checkpoints están pensados para sus tareas correspondientes en UniVTAC y no para despliegue directo en robots físicos.
- La licencia no está disponible, por lo que el uso comercial queda sin clarificar.
- El modelo solo declara soporte de inglés.
- Requiere dependencias externas: codificador T3-large Mini, tokenizador PaliGemma y el entorno de simulación UniVTAC, que no se incluyen en los bundles de pesos.
- Los modelos, datasets y dependencias de terceros mantienen sus propias licencias y requisitos de acceso.
- No se incluyen estados de optimizador ni ficheros de reanudación de entrenamiento distribuido.
- El ensemble temporal está desactivado y la predicción de tacto futuro no se ejecuta en inferencia.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cyang203912/SimpleTouch
- Página del proyecto: https://simpletouch-robot.github.io/
- Paper (PDF): https://arxiv.org/pdf/2610.02784
- arXiv: https://arxiv.org/abs/2610.02784
- Código: https://github.com/PIER-Lab/SimpleTouch
- TacitTouch: https://pier-lab.github.io/tacittouch/
- Paper TacitTouch: https://arxiv.org/abs/2611.28697
- Integración TacitTouch (PR): https://github.com/PIER-Lab/SimpleTouch/pull/4
- Codificador T3-large Mini: https://huggingface.co/datasets/alanz-mit/FoundationTactile/tree/main/models/t3_large
- Entorno UniVTAC: https://github.com/univtac/UniVTAC
