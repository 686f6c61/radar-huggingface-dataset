# learner1119/gr00t-n1.7-square-repaired4-200-end-s103

## Resumen

`gr00t-n1.7-square-repaired4-200-end-s103` es un modelo de politica robotica derivado de GR00T N1.7 (NVIDIA), publicado por el usuario `learner1119` en Hugging Face. Se trata de un ajuste fino (fine-tuning) de la variante de 3B de parametros de GR00T N1.7 sobre la tarea Square de robomimic en simulacion, con un brazo unico, 200 demostraciones generadas por script y sin ruido anadido. El autor indica que estas demostraciones provienen de una version 4 anterior del codigo de recogida de datos.

El ajuste emplea dos camaras (externa y de muneca), la pose de la mano y la apertura de los dedos como estado de observacion, etiqueta de encarnacion `LIBERO_PANDA`, 16 acciones por paso a 20 Hz, batch de 64 y tasa de aprendizaje de 1e-4. Todos los pasos de cada demostracion se usan como entrada y las acciones posteriores al final repiten la ultima; el loader publico omite los ultimos 15 pasos.

Es relevante para desarrolladores e investigadores que trabajen en manipulacion robotica simulada, aprendizaje por imitacion y experimentos de fine-tuning de politicas vision-language-action (VLA) de codigo abierto. El repositorio ocupa 12,6 GB en safetensors, pero la informacion publicada no incluye licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) basada en GR00T N1.7 (no disponible detalle interno) |
| Parametros totales | Aproximadamente 3B (modelo base `nvidia/GR00T-N1.7-3B`; no disponible desglose del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 12,6 GB |
| Pipeline | No disponible |
| Encarnacion / etiqueta | `LIBERO_PANDA` |
| Frecuencia de accion | 20 Hz, 16 acciones por paso |
| Entradas | Dos camaras (outside, wrist), pose de la mano, apertura de los dedos |
| Hiperparametros de entrenamiento | Batch 64, learning rate 1e-4, 200 demostraciones |
| Autor | learner1119 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El checkpoint parte de `nvidia/GR00T-N1.7-3B`, un modelo de NVIDIA de la familia GR00T orientado a control robotico mediante aprendizaje por imitacion con entradas visuales y de estado. La model card no detalla la arquitectura interna mas alla de las entradas de dos camaras, la pose y apertura de la mano, y la salida de 16 acciones por paso a 20 Hz.

El entrenamiento es un fine-tuning supervisado sobre la tarea Square de robomimic en simulacion, con un brazo unico, 200 demostraciones generadas por scripts de una version 4 del codigo de recogida y sin ruido. Se usa la etiqueta de encarnacion `LIBERO_PANDA`, batch de 64 y learning rate de 1e-4. Cada paso de una demostracion se emplea como entrada y las acciones mas alla del final repiten la ultima; el loader publico excluye los ultimos 15 pasos. No consta informacion sobre RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de acciones de control robotico a partir de observaciones visuales (dos camaras) y de estado (pose y apertura de la mano).
- Ejecucion de la tarea Square de robomimic en simulacion con un unico brazo, segun la model card.
- Salida de 16 acciones por paso a 20 Hz, coherente con una politica de control natural.
- Uso de etiqueta de encarnacion `LIBERO_PANDA` para condiciones de cuerpo/robot.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision general mas alla de las dos camaras de entrada, audio ni modo de razonamiento (thinking).
- Capacidades multilingues no disponibles.

## Casos de uso

- Evaluacion reproducible de fine-tuning VLA en simulacion: cargar el checkpoint con el loader de robomimic/GR00T y medir la tasa de exito en la tarea Square bajo los mismos ajustes (16 acciones, 20 Hz, dos camaras).
- Experimentos de imitacion con pocos datos: el modelo sirve como referencia para comparar el efecto de entrenar con 200 demostraciones sin ruido frente a conjuntos con ruido o de distinto tamano.
- Estudio de manejo de finales de episodio: permite analizar la estrategia de repetir la ultima accion tras el final de la demostracion y el efecto de omitir los ultimos 15 pasos en el loader publico.
- Integracion en pipelines de evaluacion simulada: puede conectarse en bucle con el entorno robomimic para ejecutar rollouts automatizados y registrar metricas de exito.
- Desarrollo de la cuota de politicas para el brazo Panda/LIBERO: sirve como base inicial para nuevos fine-tunings sobre tareas relacionadas de manipulacion.
- Validacion de infraestructura de entrenamiento: se usa para comprobar que el flujo de datos (dos camaras, estado de mano, 16 acciones) y los hiperparametros (batch 64, LR 1e-4) producen checkpoints cargables en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 12,6 GB en safetensors; la inferencia en precision nativa requiere aproximadamente 12 a 14 GB de VRAM o mas para margen de activaciones y buffers. No hay datos oficiales de cuantizacion.
- GPU recomendadas: no disponible por parte del autor; por tamano del checkpoint serian necesarias GPUs con al menos 16 GB de VRAM y, para entrenamiento, configuraciones de gama alta tipo A100/H100.
- GPU de consumo: encaja potencialmente en GPUs de 16 a 24 GB (por ejemplo, RTX 4090 o RTX A5000) solo en inferencia si el checkpoint se carga en precision completa; no disponible confirmacion.
- Despliegue: soporte de vLLM, llama.cpp, Ollama o TGI no disponible ni documentado; el uso previsto es el loader de GR00T/robomimic.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-repaired4-200-end-s103` | Aproximadamente 3B | No disponible | Manipulacion Square (simulacion) | No disponible | Hugging Face |
| `nvidia/GR00T-N1.7-3B` (base) | Aproximadamente 3B | No disponible | Politica VLA general | No disponible | Hugging Face (referenciado en la model card) |
| Otros fine-tunings de GR00T N1.7 | No disponible | No disponible | Varias tareas | No disponible | Hugging Face |

La comparativa se limita al modelo base citado; no hay datos de rendimiento publicados para este checkpoint ni para alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- Modelo ajustado a una unica tarea (Square) y a un entorno de simulacion; no se documenta generalizacion a tareas, objetos o robots distintos.
- Entrenado con 200 demostraciones generadas por script y sin ruido; el dominio es estrecho y probablemente no cubra variaciones fuera de la distribucion de esas trayectorias.
- Sin licencia publicada: no se puede confirmar si el uso comercial esta permitido; el modelo base es de NVIDIA y sus terminos deben consultarse aparte.
- Sin datos en la model card sobre sesgos, tasas de exito ni evaluacion cuantitativa.
- Uso restringido a la configuracion documentada (dos camaras, `LIBERO_PANDA`, 16 acciones, 20 Hz); cambios de sensores, frecuencia o encarnacion no estan respaldados.
- El repositorio fue creado y actualizado el mismo dia (2026-12-29), con 0 descargas y 0 likes: no hay validacion externa.
- Riesgo de sobreajuste al conjunto de demostraciones y de fallos en condiciones de final de episodio, donde se repite la ultima accion.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired4-200-end-s103
- Modelo base citado: https://huggingface.co/nvidia/GR00T-N1.7-3B (referencia indicada en la model card)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
