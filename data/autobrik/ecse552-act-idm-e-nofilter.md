# Autobrik/ecse552-act-idm-E-nofilter

## Resumen

Autobrik/ecse552-act-idm-E-nofilter es un checkpoint de política robótica basado en Action Chunking Transformer (ACT), el modelo de imitación propuesto por Tony Z. Zhao en el repositorio original tonyzhaozh/act, reentrenado sin modificaciones arquitectónicas por el autor Autobrik para el proyecto de la asignatura ECSE 552 de la Universidad McGill titulado "Learning to Manipulate a New Object from Action-Free Videos". El modelo resuelve una tarea concreta de manipulación sobre el conjunto de datos Autobrik/ecse552-ocbench-block, aprendiendo políticas de control a partir de demostraciones y de objetivos pseudo-etiquetados.

La variante "idm-E-nofilter" se entrena únicamente con imágenes (el estado del robot se pone a cero) y utiliza acciones como objetivos articulares absolutos de 7 dimensiones, rellenadas con ceros hasta las 14 del ACT original. Emplea episodios de longitud variable y un chunk de 20 pasos a 10 Hz (2 segundos), equivalente al chunk de 100 a 50 Hz del ACT original. El repositorio ocupa 2,0 GB e incluye múltiples ejecuciones por número de demostraciones y semilla.

Es relevante para investigadores que trabajan en imitación visual y en el paradigma de aprender de vídeos sin acciones, ya que publica checkpoints seleccionados por validación junto con estadísticas del dataset y metadatos de procedencia, lo que facilita la reproducibilidad del experimento. No es un modelo de lenguaje: no procesa texto ni tiene capacidades generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) original, sin modificar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de 20 pasos de acción a 10 Hz (2 s) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch .ckpt) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.ckpt): policy_best.ckpt, policy_last.ckpt, selected.ckpt |
| Entradas | imágenes únicamente (estado del robot a cero) |
| Dimension de acciones | 7 dimensiones, rellenadas con ceros hasta 14 |
| Tipo de acciones | objetivos articulares absolutos |
| Frecuencia de control | 10 Hz |
| Dataset de entrenamiento | Autobrik/ecse552-ocbench-block (revisión d78127c54822c93b135ceb3aac5ae56e9f9030fa) |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un ACT sin modificaciones: un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales, con un codificador de imágenes y un decodificador de acciones que genera 20 pasos de control por inferencia. La adaptación al experimento consiste en cero relleno de las 7 dimensiones de acción propias hasta las 14 del ACT original, uso exclusivo de imágenes como entrada (el vector de estado del robot se anula) y manejo de episodios de longitud variable. El entrenamiento se realiza sobre el dataset Autobrik/ecse552-ocbench-block, con configuraciones por número de demostraciones (por ejemplo, n300) y semilla, y las acciones objetivo son absolutas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este contexto de imitación). El sufijo "nofilter" y la mención a "pseudo-labelled targets for (b)/(c)" indican que algunas ejecuciones usan objetivos pseudo-etiquetados y que la selección de checkpoints se hace por pérdida de validación y por rollouts de validación sobre el entorno fuente. Cada ejecución incluye dataset_stats.pkl, act_run.json (argumentos, split y colecciones de datos), history.json (pérdidas por época) y provenance.json.

## Capacidades

- Generación de secuencias de acciones de control robótico (chunks de 20 pasos a 10 Hz) a partir de imágenes.
- Imitación de políticas de manipulación entrenadas sobre demostraciones del dataset ocbench-block.
- Control con acciones articulares absolutas de 7 dimensiones.
- Aprendizaje a partir de objetivos pseudo-etiquetados en configuraciones sin acciones (variantes b/c del proyecto).
- Ejecución sobre varias colecciones de datos, listadas en act_run.json (data.collections).
- Carga mediante la API action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device).
- No soporta tool calling, function calling, agentes multi-paso, texto, visión general ni audio.

## Casos de uso

- Reproducción de experimentos académicos: cargar selected.ckpt de una ejecución concreta (por ejemplo, n300/seed0) y evaluar la política en el entorno de manipulación del proyecto ECSE 552, comparando con policy_best.ckpt y policy_last.ckpt.
- Estudio de imitación sin acciones: usar las ejecuciones con objetivos pseudo-etiquetados para analizar cuánto rendimiento se obtiene cuando no hay acciones ground-truth durante el entrenamiento.
- Análisis de curvas de aprendizaje: explotar history.json para estudiar la evolución de la pérdida por época en función del número de demostraciones y la semilla.
- Evaluación de selección de checkpoints: comparar la selección por pérdida de validación frente a la selección por rollouts de validación en el entorno fuente usando selection.json.
- Baseline para nuevos métodos de imitación visual: emplear este ACT como referencia fija sobre el dataset ocbench-block al proponer arquitecturas alternativas.
- Auditoría de reproducibilidad: reconstruir el pipeline exacto a partir de act_run.json y provenance.json, incluyendo splits y colecciones de datos, para verificar resultados publicados.
- Docencia en robótica: servir como ejemplo práctico de entrenamiento y despliegue de ACT en un curso de aprendizaje automático para robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 2,0 GB y contiene varios checkpoints, por lo que un único checkpoint es sustancialmente menor y cabe en GPUs de consumo con 8-16 GB.
- GPU recomendadas: no especificadas por el autor; para entrenamiento se requiere una GPU con suficiente memoria para el transformer visual, típicamente A100, H100 o RTX 4090 según el tamaño de lote.
- Cabe en GPU de consumo: probablemente sí para inferencia (RTX 3060/4060 en adelante), aunque no hay datos oficiales.
- Opciones de despliegue: carga nativa con action_free.act_original.ActPolicy; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponibles; el control opera a 10 Hz con chunks de 20 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autobrik/ecse552-act-idm-E-nofilter | no disponible | chunk de 20 pasos a 10 Hz | no disponible | MIT | Hugging Face |
| ACT original (tonyzhaozh/act) | no disponible | chunk de 100 pasos a 50 Hz | resultados publicados en el paper original | MIT (repositorio) | GitHub |
| Diffusion Policy (referencia habitual en imitación visual) | no disponible | horizonte de acciones configurable | no disponible en esta ficha | MIT | GitHub |
| VQ-BeT (referencia habitual en imitación visual) | no disponible | no disponible | no disponible en esta ficha | MIT | GitHub |

## Limitaciones y advertencias

- Modelo específico de una tarea y un dataset (ocbench-block); no generaliza a otros entornos sin reentrenamiento.
- No procesa texto ni imágenes generales: solo observaciones visuales del entorno de manipulación.
- El estado del robot se anula en la entrada, lo que puede limitar la precisión en tareas que requieren propriocepción.
- Riesgo de sobreajuste a las demostraciones y a las semillas concretas; se recomienda evaluar varias ejecuciones (n300/seed0, etc.).
- Las variantes con objetivos pseudo-etiquetados pueden acumular errores de etiquetado.
- Sesgos conocidos: no documentados por el autor; al ser un modelo de robótica, los sesgos se manifiestan como fallos de política en estados no vistos.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el despliegue físico recae en el usuario.
- Sin datos publicados de benchmarks ni de latencia en hardware concreto; no apto para producción sin validación previa en el entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Autobrik/ecse552-act-idm-E-nofilter
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Repositorio ACT original: https://github.com/tonyzhaozh/act
- Código del proyecto: https://github.com/BrikHMP18/ecse-552-project
