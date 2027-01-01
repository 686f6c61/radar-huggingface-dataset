# jinzijie-bupt/deixis-pointer-negation

## Resumen

Deixis Pointer Negation es un modelo de vision-lenguaje especializado en grounding visual mediante punteros, desarrollado por jinzijie-bupt sobre Qwen3-VL-4B-Instruct mediante fine-tuning completo. Su tarea concreta es resolver instrucciones de robotica que implican negacion (por ejemplo, "selecciona el cuenco que no es negro") devolviendo un par de coordenadas (x, y) en una rejilla normalizada 0-1000 que indica el punto de agarre (pick) o de colocacion (place).

El modelo cuenta con 4.437.815.808 parametros, un repositorio de 8,9 GB en formato safetensors y licencia Apache 2.0. Se utiliza como modulo de percepcion: la politica robotica subyacente (LIBERO policy, X-VLA o π0.5) recibe los puntos generados y produce las acciones motrices. En la tercera bateria de pruebas de negacion de LIBERO alcanzo un 100,0% de aciertos en el primer pick sobre 324 episodios con X-VLA (semilla 0), y una media del 92,6% sobre tres semillas de puntero.

Es relevante ahora porque demuestra que un modelo de 4,4B de parametros, afinado con datos sinteticos balanceados, puede resolver instrucciones contrafactuales de negacion en escenarios simulados de manipulacion robotica, un caso especialmente propenso a errores por la ambiguedad del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.437.815.808 (4,44 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal Qwen3-VL en su variante Instruct de 4B de parametros, con componentes de vision y de lenguaje acoplados para tareas image-text-to-text. Sobre esa base se realizo un fine-tuning completo de todos los 4,4B parametros durante 3.000 pasos con AdamW (β = 0,9 y 0,95), batch size de 32, computo en bf16 con pesos maestros en fp32. El learning rate calienta durante 100 pasos hasta 1e-5 y luego sigue un schedule coseno hasta cero; el encoder de vision utiliza 0,2 veces esa tasa.

Los datos de entrenamiento proceden del dataset Deixis y suman 100.081 consultas etiquetadas. La ponderacion de muestreo es 82% datos base, 12% picks negados, 4% contrastes positivos sobre las mismas imagenes y 2% consultas de place. Los ejemplos de los grupos anadidos fueron reformulados con probabilidad 0,7. Las etiquetas de LIBERO usan centroides de mascara del simulador, desplazados sobre la mascara cuando era necesario. No se documenta el uso de RLHF o DPO.

## Capacidades

- Grounding visual para instrucciones de seleccion ("pick") y de colocacion ("place") de objetos en imagenes RGB.
- Razonamiento sobre negacion en instrucciones (p. ej. "elige el objeto que no es negro") devolviendo coordenadas del objetivo.
- Salida estructurada: un par de enteros (x, y) en rejilla normalizada 0-1000, con x creciendo hacia la derecha e y hacia abajo.
- Interpretacion de imagenes de simulador (instruye rotar 180 grados las imagenes crudas de LIBERO antes de la inferencia).
- Trabajo sobre una unica imagen de entrada y una consulta de texto en un mensaje de usuario.
- Soporte para pipelines image-text-to-text con transformers y endpoints compatibles.
- No se reportan capacidades de tool calling, agentes multi-paso, audio ni modo "thinking".

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el modelo genera los puntos de pick y place que una politica (X-VLA, π0.5) convierte en acciones de brazo articulado, eliminando la necesidad de un modulo especifico de deteccion.
- Tareas de negacion en entornos industriales: ante instrucciones como "coge la pieza que no es la de color rojo", el modelo selecciona el objetivo correcto en la imagen, escogiendolo entre dos candidatos plausibles.
- Preentrenamiento de politicas de manipuracion: los puntos generados pueden usarse como etiquetas de supercision para entrenar politicas de imitacion en escenarios simulados.
- Prototipado rapido de demostraciones interactivas mediante el script `scripts/point.py` sobre imagenes del usuario, con overlay para inspeccion visual.
- Validacion de datasets de robotica: comprobar consistencia de centroides de mascara en ejemplos de LIBERO o de conjuntos propios que sigan el mismo formato.
- Investigacion en razonamiento contrafactual: como banco de pruebas de modelos vision-lenguaje para evaluar sensibilidad a la negacion y a variaciones de fraseo.
- Generacion de recompensas o puntos de anclaje en pipelines de refuerzo visual, utilizando las coordenadas 0-1000 como objetivo para un modulo de control.

## Benchmarks y rendimiento

Solo se presentan resultados del tercer conjunto de pruebas de negacion de LIBERO (episodios y aciertos del primer pick).

| Test | Ambos (seed 0) | Pooled |
|---|---:|---:|
| X-VLA | 102/108 (94,4%) | 808/972 (83,1%) |
| π0.5 | 92/108 (85,2%) | 780/972 (80,2%) |

- Con puntero seed 0 y pooling de las tres semillas de politica: 91,7% para X-VLA y 86,1% para π0.5 (324 episodios cada uno).
- En 324 episodios de X-VLA, acierto del primer pick: 100,0% con la semilla 0 de puntero; media de 92,6% sobre tres semillas de puntero.
- No se han publicado resultados de benchmarks MMLU, HumanEval, GSM8K ni equivalentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9-10 GB (4,44B parametros a ~2 bytes por parametro mas activaciones de vision). Con cuantizacion INT8 o INT4 no se documenta soporte, pero el script oficial usa transformers y CUDA.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, o cualquier GPU consumer con al menos 12-16 GB (RTX 3090, RTX 4090) para inferencia en bf16.
- Cabe en consumer GPU: si, en gamas de 12 GB o superiores en bf16; con cuantizacion a 8 bits podria caber en tarjetas de 8 GB, aunque no esta documentado el proceso.
- Opciones de despliegue: transformers con el script oficial `scripts/point.py` (decodificacion greedy, limite de 24 tokens nuevos por rol), endpoints compatibles (etiqueta `endpoints_compatible`), y en general el ecosistema transformers.
- Latencia y throughput estimados: no disponibles en la documentacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se centra en caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licence | Especializacion |
|---|---|---|---|---|
| Deixis Pointer Negation | 4,44B | No disponible | Apache 2.0 | Grounding visual con negacion (robotica) |
| Qwen3-VL-4B-Instruct (base) | ~4B | No disponible | Apache 2.0 | Vision-lenguaje general |
| X-VLA | No disponible | No disponible | No disponible | Politica robotica LIBERO |
| π0.5 | No disponible | No disponible | No disponible | Politica robotica para manipulacion |

## Limitaciones y advertencias

- La negacion funciona bien con dos cuencos; con tres cuencos el objeto objetivo puede quedar ambiguo.
- El rendimiento varia con el fraseo de la instruccion.
- Las evaluaciones son solo en escenas simuladas de pick-and-place; no hay resultados en robotica real.
- La salida es un par de puntos (x, y); no describe angulo de agarre ni secuencia de movimiento.
- Los puntos deben revisarse con un overlay antes de usarlos con una politica; errores de coordenadas se traducen directamente en fallos motrices.
- El modelo se entrena unicamente en ingles.
- La longitud de contexto no esta documentada; el diseno espera una imagen y una instruccion corta.
- Los assets del simulador y las demostraciones originales del robot se distribuyen por separado.
- Aunque la licencia es Apache 2.0, se recomienda revisar los terminos del modelo base Qwen3-VL por condiciones de uso y atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de codigo: https://github.com/jinzijie-bupt/Deixis
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Paper: https://arxiv.org/abs/2612.46275
