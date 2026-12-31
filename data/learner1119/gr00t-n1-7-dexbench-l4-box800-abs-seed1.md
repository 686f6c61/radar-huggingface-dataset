# learner1119/gr00t-n1.7-dexbench-l4-box800-abs-seed1

## Resumen

Fine-tuning del modelo fundacional de robotica **NVIDIA GR00T N1.7 de 3B parametros** realizado por el usuario `learner1119` sobre el conjunto de datos **DexBench** (RLWRLD). El modelo esta especializado en una tarea muy concreta de manipulacion bimanual: `deliver_parcels_barcode_up`, concretamente en los segmentos correspondientes a "single-box" del nivel L4 de DexBench. Se trata de un "internal learnability check" con fines de validacion experimental, no de un checkpoint competitivo para el leaderboard.

El entrenamiento consistio en 30.000 pasos siguiendo la receta publica de DexBench para GR00T (commit `0acbcf9`), con acciones articulares absolutas, tres camaras y 800 segmentos derivados de las 160 demostraciones humanas publicadas. El repositorio ocupa 20,7 GB e incluye los pesos en safetensors de tres checkpoints (`checkpoint-20000`, `checkpoint-25000`, `checkpoint-30000`).

Su relevancia es limitada fuera del contexto de investigacion en el que se ha generado: sirve como ejemplo reproducible de adaptacion de GR00T N1.7 a una tarea robotica concreta con datos de manipulacion real, y muestra la cadena de herramientas necesaria (formato LeRobot, dataset DexBench, receta de fine-tuning).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA GR00T-N1.7-3B, vision-language-action) |
| Parametros totales | 3B (heredado del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base NVIDIA/GR00T-N1.7-3B) |
| Formato de pesos | safetensors |
| Datos de entrenamiento | RLWRLD/DexBench-datasets, 800 segmentos de single-box de la tarea `deliver_parcels_barcode_up` |
| Checkpoints publicados | checkpoint-20000, checkpoint-25000, checkpoint-30000 |
| Tamano del repositorio | 20,7 GB |
| Descargas | 0 |
| Likes | 2 |
| Fecha de creacion | 2026-12-31 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la model card. El modelo es un fine-tuning del checkpoint NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de la familia GR00T orientado a vision-language-action (VLA), que combina percepcion visual, comprension linguistica y generacion de acciones motoras. Al ser un fine-tuning, hereda la arquitectura, el tokenizador y el esquema de entrada/salida del modelo base, aunque los detalles concretos (tipo de backbone, numero de capas, mecanismo de fusion visual-linguistica) no estan documentados en el repositorio.

El entrenamiento consistio en 30.000 pasos con la receta publica del proyecto RLWRLD/DexBench-Isaac-GR00T (commit `0acbcf9`), configurada con acciones articulares absolutas y 3 camaras de entrada. Los datos proceden de 800 segmentos single-box extraidos de las 160 demostraciones humanas publicadas de la tarea `deliver_parcels_barcode_up`. No se mencionan tecnicas de RLHF, DPO ni otros refinamientos posteriores. El dataset original esta bajo licencia CC BY 4.0 (c) 2026 RLWRLD Inc.; los cambios realizados consisten en recortar los episodios en segmentos por caja y convertirlos al formato LeRobot de GR00T.

## Capacidades

- Control robotico de manipulacion bimanual para la tarea `deliver_parcels_barcode_up` (entrega de paquetes con codigo de barras y orientacion hacia arriba).
- Generacion de acciones articulares absolutas a partir de observaciones visuales (3 camaras) e instrucciones.
- Aprendizaje por imitacion supervisada a partir de demostraciones humanas (16.000+ pasos de receta DexBench).
- Ejecucion multi-paso encadenada en un episodio de manipulacion (segmentos single-box dentro de una tarea mayor).
- Capacidad de checkpoints intermedios para analisis de convergencia durante el entrenamiento.
- No hay soporte documentado de tool calling, agentes conversacionales, capacidades multilingues ni modo de razonamiento explicito; el modelo esta orientado a robotica.
- Capacidades de vision heredadas del modelo base (procesamiento de 3 camaras como entrada).

## Casos de uso

- Validacion de la receta publica de DexBench: permite reproducir el pipeline de fine-tuning (LeRobot + GR00T N1.7) con datos disponibles publicamente y comprobar la curva de aprendizaje en los checkpoints 20.000/25.000/30.000.
- Investigacion en imitacion robotica: utilizar los checkpoints como referencia para estudiar como converge GR00T en tareas de entrega de paquetes con una sola clase de objeto por episodio.
- Generacion de baselines internos: sirve como punto de partida para comparar variantes de datos (por ejemplo, single-box frente a multi-box) antes de lanzar entrenamientos mas costosos.
- Experimentos academicos de aprendizaje de manipulacion: al ser un modelo accesible (3B) y con datos publicos, permite a grupos con presupuestos limitados reproducir experimentos de VLA.
- Pruebas de integracion con simuladores: el modelo puede cargarse en pipelines de evaluacion con Isaac Sim/Isaac Lab para validar el formato de acciones absolutas y las 3 camaras.
- Demostracion educativa de fine-tuning VLA: ejemplifica el flujo completo desde datos crudos de DexBench hasta inferencia en robot simulado o real.
- Analisis de robustez y sensibilidad a hiperparametros: los tres checkpoints permiten estudiar el efecto del numero de pasos en el exito de la tarea (sin ser una entrada de leaderboard).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que se trata de un "internal learnability check" y que sus puntuaciones no son comparables con las puntuaciones publicadas de los cinco paquetes del leaderboard de DexBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (20,7 GB repartidos en 3 checkpoints de ~6-7 GB cada uno en safetensors) y un modelo de 3B parametros, se requiere aproximadamente 6-7 GB en pesos BF16/FP16 por checkpoint, mas overhead de activaciones y vision.
- GPU recomendadas: no disponibles en la documentacion; por tamano y dominio (robotica VLA) son habituales GPUs de datacenter (A100, H100, L40S) y, con cuantizacion o precision reducida, GPUs consumer de gama alta (RTX 4090 con 24 GB).
- Puede caber en GPU consumer (RTX 3090/4090, 24 GB) en FP16/BF16 para un solo checkpoint, con margen reducido por las camaras y las activaciones.
- Opciones de despliegue: no hay scripts de despliegue publicados en el repo; al usar safetensors y formato LeRobot, el camino natural es el pipeline de inferencia de GR00T (NVIDIA) y, en simulacion, Isaac Sim/Isaac Lab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| learner1119/gr00t-n1.7-dexbench-l4-box800-abs-seed1 | 3B | no disponible | no evaluado (learnability check) | other (base model) | HF, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | no disponible | NVIDIA GR00T (other) | HF, público |
| DexBench GR00T (receta RLWRLD) | 3B sobre GR00T | no disponible | puntuaciones publicadas de five-parcel | según receta | repo RLWRLD/DexBench-Isaac-GR00T |
| Otros VLA de manipulacion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso experimental: el propio autor lo describe como un "internal learnability check", no como un modelo listo para produccion.
- No comparable con resultados del leaderboard de DexBench: las puntuaciones no son equiparables a las de los cinco paquetes publicados.
- Especializado en una unica tarea (`deliver_parcels_barcode_up`) y en un unico tipo de objeto (single-box); no se ha validado en otras tareas ni en escenarios multi-paquete.
- Sesgos conocidos: no disponibles en la model card; al entrenar solo sobre 160 demostraciones humanas de la misma tarea, el modelo puede sobreajustar al entorno y a las condiciones de captura de esos episodios.
- Riesgo de sobreajuste a las tres camaras y a las acciones articulares absolutas utilizadas; el rendimiento en configuraciones de camara o espacio de acciones distinto no esta garantizado.
- Restricciones de licencia: la licencia es "other" y se rige por la del modelo base NVIDIA GR00T-N1.7-3B; el dataset original (DexBench) es CC BY 4.0 con la atribucion a RLWRLD Inc. Es necesario revisar los terminos del modelo base antes de uso comercial.
- El repositorio incluye solo pesos (no tokenizer, no configs de entrenamiento ni scripts de inferencia) en los tres checkpoints publicados.
- No hay informacion de idiomas, contexto ni benchmarks; no deben inferirse prestaciones no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-dexbench-l4-box800-abs-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/RLWRLD/DexBench-datasets
- Receta de entrenamiento DexBench GR00T: RLWRLD/DexBench-Isaac-GR00T (commit `0acbcf9`), referenciada en la model card
- Repositorio DexBench: no disponible como URL directa en la informacion proporcionada.
