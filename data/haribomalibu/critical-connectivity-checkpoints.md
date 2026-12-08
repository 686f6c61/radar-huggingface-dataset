# haribomalibu/critical-connectivity-checkpoints

## Resumen

`critical-connectivity-checkpoints` es una coleccion de pesos de investigacion publicada por el usuario haribomalibu en Hugging Face, derivada del estudio *critical-connectivity* sobre dinamica de entrenamiento y grokking. No se trata de un modelo de proposito general, sino de 16 checkpoints seleccionados de un total de 525 ejecuciones de entrenamiento, en los que se estudia como pequenos transformers aprenden la tarea de aritmetica modular `a + b mod p`. Cada "cluster" contiene 8 transformers pequenos que suman aproximadamente 64 millones de parametros.

El interes del artefacto es cientifico: permite reproducir y analizar el fenomeno del grokking (transicion subita de memorizacion a generalizacion) y la relacion entre conectividad critica y dinamica de entrenamiento. Los pesos se distribuyen en formato safetensors con precision bfloat16, acompanados de ficheros `config.json`, `summary.json` y `index.json` con los pasos de entrenamiento y hashes sha256 de los checkpoints originales en `.pt`.

Es relevante ahora porque el grokking y la interpretabilidad de la dinamica de entrenamiento son areas activas de investigacion, y disponer de checkpoints intermedios documentados (punto de memorizacion, snapshots a 1K, 2K, 5K, 10K, 20K, 50K pasos, primer paso con accuracy de evaluacion superior al 50 %, candidato a grokking y estado final) facilita estudios de mechanistic interpretability sin tener que reentrenar. La licencia MIT y la publicacion del dataset companero de las 525 ejecuciones refuerzan su utilidad para la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers pequenos personalizados agrupados en clusters (8 por cluster), con variantes `cross`, `pmix`, `crossrand` y `crosshash`; se menciona mixture-of-experts en las tags |
| Parametros totales | ~64M por cluster (8 transformers pequenos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | no disponible (tarea sintetica de aritmetica modular, sin NLP) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16), con configuracion JSON asociada; checkpoints originales en `.pt` referenciados por hash |

## Arquitectura y entrenamiento

La arquitectura es personalizada y no corresponde a ningun modelo publico estandar: se trata de clusters de 8 transformers pequenos que, en conjunto, suman unos 64M de parametros. Las variantes documentadas incluyen `cross`, `pmix`, `crossrand` y `crosshash`, y las tags del repositorio mencionan mixture-of-experts, aunque la model card no detalla la composicion exacta de cada variante. La tarea de entrenamiento es aritmetica modular `a + b mod p`, con modulos p distintos (por ejemplo, p = 113 en el grupo P7).

El entrenamiento se organiza en 525 ejecuciones, de las cuales se publican 16. Para cada ejecucion se incluyen snapshots en hitos concretos: el punto de prediccion `t0` (paso de memorizacion, limitado a 2.000), snapshots a 1K, 2K, 5K, 10K, 20K y 50K pasos, el primer paso con accuracy de evaluacion superior al 50 %, el candidato a grokking mas 5K pasos, y el estado final. Los ficheros `summary.json` recogen T_mem, T_grok y las accuracy finales. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

Una innovacion metodologica destacable es la trazabilidad: `index.json` lista cada fichero con su paso de entrenamiento y el sha256 del checkpoint `.pt` original, coincidente con `experiments/ARTIFACTS.tsv` del repositorio. Ademas, la model card advierte de que el entrenamiento `pmix` no es bit-reproducible por el uso de `index_add` en CUDA (incidencia T-015 del repositorio), y de que los ficheros son copias en bfloat16 de pesos entrenados en fp32, por lo que la accuracy medida puede diferir ligeramente de la reportada (verificado en 3 ejecuciones: identica en 2, y 0,9426 frente a 0,9405 en `p4_exp02_cross_r0.0612245_i0m0o0`).

## Capacidades

- Estudio de grokking: los checkpoints permiten analizar la transicion de memorizacion a generalizacion en la tarea `a + b mod p`.
- Analisis de dinamica de entrenamiento: snapshots intermedios documentados con pasos concretos y metricas T_mem y T_grok.
- Investigacion de conectividad critica: los clusters de 8 transformers permiten estudiar propiedades de conectividad entre submodelos.
- Reproducibilidad parcial: carga determinista mediante `build_model` del repositorio y `load_state_dict` con `strict=True`.
- Aritmetica modular: el modelo resuelve sumas modulo p para los valores de p entrenados.
- No soporta tool calling, function calling, agentes, capacidades multilingues ni modo thinking; no es un modelo de lenguaje de proposito general.
- No dispone de vision, audio ni otras capacidades multimodales.

## Casos de uso

- Investigacion de mechanistic interpretability: cargar los snapshots intermedios y analizar la evolucion de representaciones internas antes y despues del grokking, aprovechando los hitos a 1K, 2K, 5K, 10K, 20K y 50K pasos.
- Reproduccion de experimentos de grokking: usar los checkpoints finales y los candidatos a grokking para validar resultados publicados sin reentrenar las 525 ejecuciones.
- Estudio de la relacion entre conectividad y generalizacion: comparar los clusters `cross`, `pmix`, `crossrand` y `crosshash` para aislar el efecto de la topologia de conectividad en la transicion de memorizacion a generalizacion.
- Analisis de robustez a la precision: comparar la accuracy medida en bfloat16 frente a la reportada en fp32 en `summary.json`, como hace la propia model card en 3 ejecuciones.
- Docencia y formacion: utilizar los checkpoints como ejemplo practico de dinamica de entrenamiento y del fenomeno de grokking en cursos de aprendizaje profundo.
- Validacion de pipelines de evaluacion: emplear `index.json` y los hashes sha256 para verificar la integridad de artefactos de entrenamiento en flujos de investigacion reproducibles.
- Estudio de no determinismo: analizar la variabilidad de `pmix` por `index_add` en CUDA reentrenando con la misma semilla y comparando con los checkpoints publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de las ejecuciones (T_mem, T_grok y accuracy final), sin comparaciones estandarizadas tipo MMLU, HumanEval o GSM8K, que no aplican a esta tarea sintetica.

## Requisitos de hardware

- VRAM estimada: cada cluster de ~64M parametros en bfloat16 ocupa aproximadamente 128 MB de pesos; el repositorio completo de 8,7 GB incluye los 16 checkpoints y sus snapshots.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para cargar un cluster individual; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual, como muestra el ejemplo de carga con `device="cpu"`.
- Opciones de despliegue: carga mediante PyTorch y `safetensors.torch.load_file` con el codigo del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser checkpoints de investigacion no se han publicado mediciones de rendimiento en produccion.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (checkpoints de investigacion sobre grokking en aritmetica modular con arquitecturas personalizadas).

## Limitaciones y advertencias

- No es un modelo de proposito general: la model card indica explicitamente que son checkpoints de investigacion para estudiar dinamica de entrenamiento.
- Requiere el codigo del repositorio de GitHub para construir la arquitectura; no se puede cargar con `transformers` de forma estandar.
- El entrenamiento `pmix` no es bit-reproducible por el uso de `index_add` en CUDA, por lo que reentrenar con la misma semilla produce un modelo cercano pero distinto.
- Los pesos son copias en bfloat16 de entrenamientos en fp32, por lo que la accuracy medida puede diferir ligeramente de la reportada en `summary.json`.
- Tarea limitada a aritmetica modular `a + b mod p`; no hay capacidades de lenguaje natural, vision ni audio.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento multilingue, dado que no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero al tratarse de artefactos de investigacion su valor practico en produccion es nulo.
- El repositorio ocupa 8,7 GB, lo que puede ser relevante para el almacenamiento local si se descarga completo.

## Enlaces

- Hugging Face: https://huggingface.co/haribomalibu/critical-connectivity-checkpoints
- Dataset companero de las 525 ejecuciones: https://huggingface.co/datasets/haribomalibu/critical-connectivity-runs
- Repositorio de codigo: https://github.com/jinsan02/critical-connectivity
