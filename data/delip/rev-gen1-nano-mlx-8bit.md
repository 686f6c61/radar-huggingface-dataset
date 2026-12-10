# delip/Rev-gen1-nano-MLX-8bit

## Resumen

Rev-gen1-nano-MLX-8bit es la version cuantizada a 8 bits para Apple silicon de Rev-gen1-nano, un modelo de decision desarrollado por el usuario delip y afinado a partir de Qwen3.5-0.8B. No es un modelo generativo: dado un contenido, una pregunta sobre el y las descripciones de las respuestas permitidas, devuelve una probabilidad para cada respuesta en decisiones de tipo binario (Noul), nominal (Choice) u ordinal (Score). Esto lo situa en la categoria de modelos juez (llm-as-a-judge) y modelos de recompensa.

La relevancia de esta variante concreta es practica: reduce el peso del repositorio de 1,5 GB (BF16) a 0,8 GB manteniendo exactamente la misma precision reportada (75,10% en el split de test publico de typed-decisions) y una coincidencia del 99,60% en la respuesta mas probable respecto a la version de referencia en BF16/FP32. El modelo usa la libreria MLX y el tipo de modelo `qwen3_5` en su configuracion, con 752.393.024 parametros totales.

Con licencia Apache 2.0 y solo idioma ingles declarado, esta pensado para ejecutarse en hardware Apple (probado en un Apple M4 Max) mediante mlx-lm, lo que lo hace util para evaluacion local de respuestas, filtrado por rubricas y puntuacion de candidatos sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `qwen3_5`, derivado de Qwen3.5-0.8B); modelo de decision con cabeza de lectura Yes/No |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina (affine), group size 64; tambien existe variante BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `rev_readout.json` para la lectura FP32 |

## Arquitectura y entrenamiento

El modelo base Rev-gen1-nano es un ajuste fino de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,75 mil millones de parametros. La innovacion clave no esta en el backbone sino en la cabeza de decision: el modelo no genera texto, sino que puntua cada respuesta candidata de forma independiente calculando `logit(Yes) − logit(No)` en el ultimo token de una entrada construida especificamente para esa respuesta. Una softmax sobre las puntuaciones de una misma pregunta produce la distribucion de probabilidad entre las respuestas permitidas.

El ajuste se realizo sobre el dataset LocalLLaMA/typed-decisions, orientado a decisiones tipadas con rubricas. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. En esta variante MLX, el scorer calcula cada puntuacion en FP32 a partir del estado oculto final y de las filas de embedding FP32 de los tokens `Yes` y `No` de la release original (almacenadas en `rev_readout.json`), de modo que solo el backbone se ejecuta a la precision cuantizada del repositorio. La conversion se hizo con `mlx_lm.convert` de mlx-lm 0.32.2.

## Capacidades

- Puntuacion de decisiones binarias (Noul): devuelve la probabilidad de si/no ante una pregunta sobre un contenido dado.
- Decisiones nominales (Choice): asigna probabilidad a cada categoria definida por el usuario mediante descripciones y criterios.
- Decisiones ordinales (Score): puntua respuestas en una escala ordenada.
- Evaluacion tipo llm-as-a-judge: permite juzgar correccion, tipo de error u otras rubricas definidas en la instruccion.
- Modelo de recompensa: las puntuaciones por respuesta sirven para ranking y filtrado de candidatos.
- Clasificacion de texto: el pipeline declarado es text-classification.
- No genera texto libre; su salida es una distribucion de probabilidad sobre respuestas predefinidas.
- Soporte de tool calling, agentes, vision o audio: no disponible (no declarado).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Evaluacion automatica de respuestas factuales: con una decision de tipo Noul y la instruccion "Is the answer factually correct?", el modelo devuelve la probabilidad de correccion de cada respuesta, util para filtrar salidas de un LLM generativo antes de publicarlas.
- Clasificacion de tipos de error: usando una decision Choice con criterios como "factual", "logical" o "none", se puede etiquetar automaticamente el fallo de una respuesta y alimentar paneles de calidad.
- Puntuacion de candidatos en pipelines de RLHF o RLAIF: las probabilidades por respuesta permiten ordenar multiples generaciones y seleccionar la mejor sin intervencion humana.
- Moderacion y cumplimiento de politicas: definiendo criterios binarios o nominales sobre el contenido, el modelo actua como filtro local en ingles para decidir si un texto cumple una politica concreta.
- Evaluacion de rubricas en educacion o formacion: dado un enunciado y una respuesta de un alumno, se puntua con una escala ordinal segun criterios predefinidos, ejecutandose en un portatil Apple sin GPU dedicada.
- Control de calidad en atencion al cliente: clasificar respuestas de un bot como correctas, incorrectas o fuera de alcance antes de enviarlas, aprovechando que el modelo es pequeno (0,8 GB) y puede correr en local.
- Investigacion en interpretabilidad de jueces: al ser un modelo de 752 M de parametros con pesos abiertos, sirve como banco de pruebas reproducible para estudiar el comportamiento de modelos juez a pequena escala.

## Benchmarks y rendimiento

| Version | Pesos | Tamano | Precision en typed-decisions | Misma respuesta top que el original |
|---|---|---:|---:|---:|
| Rev-gen1-nano-MLX-bf16 | BF16 | 1,5 GB | 75,10% | 99,45% |
| Rev-gen1-nano-MLX-8bit | 8 bits (affine, group size 64) | 0,8 GB | 75,10% | 99,60% |
| Rev-gen1-nano (referencia) | BF16 y FP32 | no disponible | 75,15% | no disponible |

Las mediciones se realizaron sobre las 2.000 preguntas del split de test publico de typed-decisions con `rev_score_mlx.py` en un Apple M4 Max. La fila de referencia corresponde a la precision reportada para Rev-gen1-nano con los pesos safetensors originales en GPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 0,8 GB en 8 bits; la variante BF16 ocupa 1,5 GB.
- Hardware de referencia: probado en un Apple M4 Max con memoria unificada.
- Cabe en cualquier Mac con Apple silicon con al menos unos pocos GB de memoria unificada disponibles.
- En GPUs consumer (RTX 4090, etc.) no es la ruta prevista: los pesos estan en formato MLX, orientado a Apple silicon; para CUDA habria que usar la release original en safetensors.
- Despliegue: mlx-lm (probado con 0.32.2), cargando el scorer `rev_score_mlx.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles. El scorer reutiliza la cache del prefijo compartido entre respuestas de una misma pregunta y entre preguntas de un mismo estado, lo que reduce el computo redundante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision typed-decisions | Licencia | Formato |
|---|---|---|---|---|---|
| Rev-gen1-nano-MLX-8bit | 752 M | no disponible | 75,10% | Apache 2.0 | safetensors MLX 8 bits |
| Rev-gen1-nano-MLX-bf16 | 752 M | no disponible | 75,10% | Apache 2.0 | safetensors MLX BF16 |
| Rev-gen1-nano (original) | 752 M | no disponible | 75,15% | Apache 2.0 | safetensors BF16/FP32 |

No se dispone de informacion sobre otros modelos juez o de recompensa comparables en la documentacion proporcionada; esa comparativa figura como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta garantizado.
- No genera texto: cualquier caso de uso que requiera generacion libre queda fuera de su alcance.
- Al ser un modelo juez, hereda los sesgos del dataset typed-decisions y del backbone Qwen3.5-0.8B; no se documentan evaluaciones de sesgo.
- Riesgo de calibracion imperfecta: la precision del 75,10% implica que aproximadamente una de cada cuatro decisiones no coincide con la etiqueta de referencia en el test publico.
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas en produccion.
- Los pesos estan en formato MLX: no son directamente utilizables en ecosistemas CUDA sin recurrir a la release original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y del dataset de entrenamiento antes de desplegar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/delip/Rev-gen1-nano-MLX-8bit
- Modelo base: https://huggingface.co/delip/Rev-gen1-nano
- Variante BF16: https://huggingface.co/delip/Rev-gen1-nano-MLX-bf16
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
