# alexLam03/Spark-X2.6-4B-DSpark-MLX-4bit

## Resumen

Spark-X2.6-4B-DSpark-MLX-4bit es una conversion no oficial a MLX con cuantizacion de 4 bits del modelo borrador (draft model) XHToken/Spark-X2.6-4B-DSpark, publicada por el usuario alexLam03. No es un modelo autonomo de generacion de texto: es un borrador disenado para acelerar la decodificacion especulativa de Spark-X2.6-4B, proponiendo hasta 7 tokens por pasada que el modelo objetivo verifica en paralelo.

El modelo resuelve el cuello de botella de latencia en inferencia autoregresiva sobre Apple Silicon. Al ser un borrador, las propuestas incorrectas se descartan, de modo que el borrador afecta a la velocidad y no al contenido generado por el modelo objetivo. Con un tamano de repositorio de 0.4 GB (aproximadamente 351 MB segun la model card), esta pensado para ejecutarse junto a Spark-X2.6-4B en equipos con memoria unificada de Apple.

Su relevancia radica en que permite reducir el tiempo de generacion en tareas predecibles (matematicas, codigo estructurado) sin cambiar la calidad de las respuestas, y en que ilustra el ecosistema incipiente de decodificacion especulativa con implementaciones nativas en Swift y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DSpark) con cabeza de Markov; transformer con lectura de estados ocultos de capas del modelo objetivo |
| Parametros totales | No disponible (el autor no publica recuento verificado; el repo ocupa 0.4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (group size 64, redondeo afin estandar de MLX, sin calibracion); normas y cabeza de confianza en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificacion especulativa. Propone hasta 7 tokens en una sola pasada y el modelo objetivo (Spark-X2.6-4B) los verifica simultaneamente. La implementacion DSpark requiere que el runtime lea los estados ocultos de las capas del objetivo indicadas en `target_layer_ids`. Incluye una cabeza de Markov y una cabeza de confianza que permanecen en BF16 en esta conversion.

La conversion, realizada a partir de la revision `53ba6d0641c3edd6d19d673b084e8328de09e435` del modelo original, cuantiza a 4 bits las capas lineales y la cabeza de Markov con group size 64, redondeo afin estandar de MLX y sin calibracion. Los nombres de tensor se mantienen sin cambios y se omite `embed_tokens`, que se toma del modelo objetivo. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Proposicion de hasta 7 tokens por pasada para verificacion por parte del modelo objetivo.
- Aceleracion de inferencia en tareas de texto predecible (matematicas y codigo estructurado).
- Modelo borrador, no genera respuestas finales por si mismo.
- Requiere un runtime con implementacion de DSpark que lea los estados ocultos indicados en `target_layer_ids`.
- Orientado a Apple Silicon mediante MLX y una app nativa en Swift sobre mlx-swift-lm.
- Soporte de tool calling, agentes, vision o thinking mode: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia matematica local en Apple Silicon: el borrador permite ganancias de hasta x2.4 en velocidad relativa al modelo objetivo en tareas matematicas, segun las mediciones del autor en un Apple M4 Pro con 24 GB.
- Generacion de codigo estructurado en desarrollo local: en tareas de codigo las mediciones indican x1.0, por lo que no aporta ganancia pero tampoco penaliza de forma apreciable; util como borrador por defecto en entornos con mucho codigo.
- Despliegue de asistentes en portatiles Mac sin GPU dedicada: permite ejecutar Spark-X2.6-4B con decodificacion especulativa aprovechando la memoria unificada y el backend MLX.
- Integracion en apps nativas Swift con mlx-swift-lm: el autor valida el modelo en una app nativa Swift, lo que lo hace adecuado para productos macOS o iOS que integren el runtime.
- Experimentacion e investigacion en decodificacion especulativa: permite estudiar el comportamiento de un drafter con cabeza de Markov y cabeza de confianza sobre estados ocultos del objetivo.
- Evaluacion de politicas de longitud de borrador: la model card indica que la longitud del borrador se elige automaticamente, hasta desactivarlo del todo, lo que sirve para estudiar el equilibrio entre velocidad y coste de verificacion.

## Benchmarks y rendimiento

Velocidad relativa respecto al modelo objetivo solo, medida en un Apple M4 Pro con 24 GB, en una app nativa Swift sobre mlx-swift-lm con el modo thinking desactivado:

| Tarea | Matematicas | Codigo | Texto libre |
|---|---:|---:|---:|
| Velocidad relativa | x2.4 | x1.0 | x0.9 |

El autor advierte de que estas cifras son aproximadas: tres prompts por columna y otra carga ejecutandose en la misma GPU. El texto predecible es el que mas gana; en texto libre no hay ganancia y puede llegar a ser mas lento. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 0.4 GB (aproximadamente 351 MB segun la model card) y debe sumarse al consumo del modelo objetivo Spark-X2.6-4B.
- GPU recomendadas: Apple M4 Pro con 24 GB es el hardware de referencia mencionado por el autor; no se aportan datos de otras GPU.
- Cabe en GPU de consumo: disenado para Apple Silicon con memoria unificada; no hay datos para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX y mlx-swift-lm. No se incluye script en Python ni se ha probado con otros runtimes de MLX.
- Latencia y throughput: no disponible; solo se publican factores de velocidad relativa (x2.4, x1.0 y x0.9 segun tarea).

## Comparativa con modelos similares

| Modelo | Relacion | Cuantizacion | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-DSpark (original de XHToken) | Borrador para Spark-X2.6-4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B | Modelo objetivo | No disponible | Referencia (x1.0) | No disponible | Hugging Face |
| alexLam03/Spark-X2.6-4B-DSpark-MLX-4bit | Esta ficha | 4-bit MLX | x2.4 matematicas / x1.0 codigo / x0.9 texto libre | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador y no un modelo autonomo: requiere Spark-X2.6-4B y un runtime con soporte DSpark.
- El port en Swift del borrador no forma parte de este repositorio, y no se incluye ningun script en Python.
- No se ha probado con otros runtimes de MLX distintos de MLX y mlx-swift-lm.
- En texto libre no hay ganancia de velocidad y puede ser mas lento (x0.9).
- Las cifras de velocidad son aproximadas y se obtuvieron con otra carga en la misma GPU.
- La cuantizacion a 4 bits se realizo sin calibracion, lo que puede afectar a la fidelidad del borrador.
- Conversion no oficial y no respaldada por XHToken.
- `embed_tokens` no esta incluido en el repo: debe tomarse del modelo objetivo.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un borrador, las propuestas erroneas se descartan, pero no hay evaluacion del efecto en la calidad final.
- Licencia Apache 2.0, la misma que el original; uso comercial permitido bajo los terminos de la licencia.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/alexLam03/Spark-X2.6-4B-DSpark-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-4B
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
