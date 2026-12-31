# Mohaaxa/sidr-math-1.5b-soup-unlearn

## Resumen

`sidr-math-1.5b-soup-unlearn` (clave interna `U7-04`) es un ajuste fino de 1.777 millones de parametros derivado de `Mohaaxa/sidr-math-1.5b-soup`, un modelo de la familia Qwen2 orientado a matematicas y razonamiento en ingles. Lo desarrolla Mohammed Faisal Parvez (`Mohaaxa`) dentro del proyecto `sidr-rsi` y su aportacion principal es una tecnica de *unlearning* denominada negacion de vectores de fallo emparejados, que resta a los pesos la direccion asociada a rollouts erroneos o en bucle.

El modelo esta pensado para problemas de palabras de nivel escolar y matematicas de varios pasos en contexto corto. Segun la propia model card, sacrifica 1,60 puntos en el benchmark fuera de dominio MATH-500 (no significativo, p=0,2005) a cambio de ganar 1,75 puntos en GSM8K (significativo, p=0,0363), reducir a la mitad la truncacion (9,3% a 4,5%) y generar un 24,9% menos de tokens. Es relevante porque demuestra empiricamente que el desaprendizaje selectivo de trayectorias erroneas puede mejorar la eficiencia de inferencia en modelos pequenos sin datos del conjunto de test.

La arquitectura subyacente es un transformer decoder-only de tipo Qwen2 con 1.777.088.000 parametros totales y licencia Apache 2.0. Se distribuye en formato safetensors y es compatible con `transformers` y con la infraestructura de Text Generation Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (~1,5B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (las evaluaciones usan 4K en GSM8K y 16K en MATH-500) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tamano del repo 3,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `Mohaaxa/sidr-math-1.5b-soup` y aplica sobre sus pesos una actualizacion de negacion de vectores de fallo emparejados con la formula `W - 3,50 * (Δ_bad - Δ_good)`. Los vectores Δ se obtienen de 170 rollouts estrictamente emparejados (respuesta correcta frente a respuesta erronea o en bucle) extraidos del split de entrenamiento de `openai/gsm8k`, sin fuga de datos de test. La geometria medida indica que `COSINE(Δ_good, Δ_bad) = +0,0230` (88,7 grados, practicamente ortogonales) y que la perturbacion relativa de pesos es pequena: `||W_new - W_base|| / ||W_base|| = 0,00479`.

Los controles de la ronda 6 (evaluados a 2K) muestran el efecto sinergico de la combinacion: usar solo la direccion erronea (`U-C1`) resta 0,76 puntos, aplicar solo SFT sobre las trayectorias buenas (`U-G1`) resta 0,46 puntos, mientras que las variantes emparejadas obtienen +0,68 (`U-03`) y +1,14 puntos (`U-04`). El entrenamiento se ha gestionado con la herramienta `sidr-rsi` del autor. No se especifica en la informacion disponible el numero total de tokens de preentrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico de nivel escolar y problemas de palabras de varios pasos (GSM8K).
- Resolucion de problemas de competicion (MATH-500), con un rendimiento ligeramente inferior al modelo base `sidr-math-1.5b-soup`.
- Reduccion de rollouts en bucle o truncados gracias al desaprendizaje de trayectorias erroneas.
- Generacion mas concisa: 1.319 tokens de media en GSM8K frente a 1.757 del base (-24,9%).
- Compatibilidad con `transformers` y con Text Generation Inference (tag `text-generation-inference`, `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, capacidades multimodales, audio ni modo thinking.

## Casos de uso

- Evaluacion controlada de tecnicas de unlearning: replica el experimento de negacion de vectores emparejados usando GSM8K train y compara con el modelo base `U7-00` para validar la reproducibilidad de las metricas publicadas.
- Tutoria de matematicas escolares en ingles: sesiones cortas de resolucion de problemas de palabras, donde el menor numero de tokens generados reduce el coste y la latencia en produccion.
- Generacion de soluciones en pipelines por lotes: al ser un modelo de ~1,8B con pesos safetensors, puede ejecutarse en una sola GPU y procesar grandes baterias de ejercicios de GSM8K para generar datos sinteticos o etiquetas de referencia.
- Base para experimentos de destilacion o mezcla con otros modelos matematicos: la perturbacion relativa de pesos de 0,00479 permite usarlo como punto de partida (`soup`) a partir del cual aplicar nuevas direcciones de fallo.
- Analisis de efectos de sinergia entre direcciones: el modelo sirve para contrastar pares `Δ_good`/`Δ_bad` y estudiar la ortogonalidad de direcciones de comportamiento en modelos Qwen2 de 1,5B.
- Aplicaciones educativas embebidas en ingles: dado que el autor recomienda el modelo para contexto corto, encaja en asistentes de escritorio o servicios ligeros que resuelven problemas aritmeticos simples sin depender de un LLM grande.
- Uso como modelo de referencia en evaluacion de truncacion: el modelo tiene 0,0% de truncacion en MATH-500 (16K, temp=0,6) y 4,5% en GSM8K (4K, greedy), por lo que puede usarse en pruebas comparativas de estabilidad de generacion.

## Benchmarks y rendimiento

| Modelo | GSM8K (n=1.319, 4K, greedy) | GSM trunc. / tokens medios | MATH-500 (n=500, 16K, temp=0,6) | MATH trunc. / tokens medios |
|---|---:|---:|---:|---:|
| `sidr-math-1.5b-soup-unlearn` (`U7-04`, λ=3,50) | 88,25% (+1,75, p=0,0363) | 4,5% / 1.319 (-24,9%) | 81,40% (-1,60, p=0,2005) | 0,0% / 2.648 (-13,2%) |
| `sidr-math-1.5b-soup` (`U7-00`, base) | 86,50% | 9,3% / 1.757 | 83,00% | 0,2% / 3.052 |

Controles de sinergia (ronda 6, evaluados a 2K):

| Configuracion | Delta frente al base (2K) |
|---|---:|
| Solo direccion erronea (`U-C1`) | -0,76 puntos |
| Solo direccion buena con SFT (`U-G1`) | -0,46 puntos |
| Emparejado (`U-03`) | +0,68 puntos |
| Emparejado (`U-04`) | +1,14 puntos |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, etc.) ni comparaciones con modelos ajenos al proyecto `sidr`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo ocupa 3,6 GB en safetensors de precision completa, por lo que la carga en `float16` o `bfloat16` requiere del orden de 3,5 GB de VRAM solo para pesos.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs consumer con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4090) en precision nativa o cuantizada; tambien en A100 o H100 si se busca throughput alto.
- Cabe en consumer GPU: si, siempre que se disponga de al menos 8 GB de memoria o se cuantice a 4 bits.
- Opciones de despliegue: compatible con `transformers` y con Text Generation Inference segun los tags del Hub; el autor no documenta recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles numericamente. La reduccion de tokens generados (-24,9% en GSM8K y -13,2% en MATH-500) implica una mejora proporcional en el tiempo de decodificacion respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia |
|---|---:|---:|---:|---:|---|
| `sidr-math-1.5b-soup-unlearn` | 1,777B | no disponible | 88,25% | 81,40% | Apache 2.0 |
| `sidr-math-1.5b-soup` (`U7-00`) | 1,777B | no disponible | 86,50% | 83,00% | Apache 2.0 (no disponible en la ficha) |
| `sidr-math-1.5b-soup-ortho` | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor recomienda `soup-ortho` y `soup` para matematicas de competicion fuera de dominio, dado que `unlearn` pierde 1,60 puntos en MATH-500. No se dispone de comparaciones con otros modelos de 1,5B en la informacion suministrada.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`language: en`); no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion no documentado por el autor; al ser un modelo de 1,8B entrenado con datos de GSM8K, es probable que degrade en problemas fuera de su distribucion, como indican los -1,60 puntos en MATH-500.
- La ganancia en GSM8K tiene un p-valor de 0,0363 y la perdida en MATH-500 un p-valor de 0,2005 (no significativa); los resultados provienen de una unica ejecucion y no hay replicas independientes publicadas.
- La longitud de contexto efectiva no esta documentada en la model card; las evaluaciones usan 4K y 16K, pero el contexto maximo nativo del modelo base no se indica.
- El tamano del repo (3,6 GB) y la precision de los pesos no se aclaran; sin cuantizaciones publicadas, el despliegue en GPU consumer exige conversion manual.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: no existe verificacion comunitaria ni casos de uso reportados.
- Para aplicaciones de matematicas de competicion o fuera de dominio, el propio autor desaconseja `unlearn` y recomienda los modelos `soup-ortho` o `soup`.
- La licencia Apache 2.0 permite uso comercial sin restricciones documentadas, pero no hay garantia de exactitud de las salidas matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup-unlearn
- Modelo base: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup
- Modelo recomendado para OOD: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup-ortho
- Repositorio del proyecto: https://github.com/faisalhacks/sidr-rsi
- Dataset de entrenamiento: `openai/gsm8k` (referenciado en la model card)
