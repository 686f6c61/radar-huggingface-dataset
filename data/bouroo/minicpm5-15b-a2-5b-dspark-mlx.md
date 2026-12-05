# bouroo/MiniCPM5-15B-A2.5B-DSpark-mlx

## Resumen

MiniCPM5-15B-A2.5B-DSpark-mlx es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario bouroo como reempaquetado byte a byte del drafter original openbmb/MiniCPM5-15B-A2.5B-DSpark, desarrollado por OpenBMB y ModelBest bajo licencia Apache 2.0. Su unica mision es acelerar la inferencia del modelo objetivo MiniCPM5-15B-A2.5B (un MoE de 15B parametros totales y 2.5B activos) en hardware Apple Silicon mediante el framework mlx-vlm.

El repositorio existe por una razon tecnica muy concreta: mlx-vlm resuelve los drafters como un identificador de repositorio de primer nivel y no acepta rutas del tipo `repo/subdir`. Al republicar el drafter como repositorio independiente, se puede pasar directamente con el flag `--draft-model`. No hay reentrenamiento ni recuantizacion: los pesos son identicos en BF16 (817 MB) a los del repositorio original.

La relevancia es practica: en pruebas sobre un M4 Pro de 48 GB con el modelo objetivo cuantizado oQ4e, el drafter eleva el throughput de 91,05 a 112,96 tokens por segundo (1,24x) con decodificacion greedy. Conviene subrayar que esa ganancia es una propiedad del backend MLX, no del drafter en si: en llama.cpp/GGUF el mismo modelo resulta mas lento que sin decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (drafter) para decodificacion especulativa, familia dflash detectada como dspark |
| Parametros totales | 428.633.601 (~0,43B) |
| Parametros activos | no aplica (el MoE es el modelo objetivo, no el drafter) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado); no se ha recuantizado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx, custom_code) |

Datos adicionales del drafter: 5 capas, comparte los embeddings de tokens y la LM head del modelo objetivo, genera 7 tokens por pasada forward (`block_size`) y toma estados ocultos de las capas [1, 7, 13, 19, 25] del objetivo (28 capas en total).

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa con arquitectura de transformer ligero de 5 capas que reutiliza los embeddings de tokens y la cabeza de lenguaje del modelo objetivo MiniCPM5-15B-A2.5B. En cada pasada forward propone un bloque de 7 tokens candidatos, que el modelo objetivo verifica en paralelo. La innovacion clave es el mecanismo de taps: el drafter consume los estados ocultos de cinco capas intermedias del objetivo (1, 7, 13, 19, 25), lo que le permite condicionar sus propuestas al contexto interno del modelo grande sin duplicar su coste computacional.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO en la informacion proporcionada. El modelo se distribuye como artefacto de inferencia ya entrenado; este repositorio concreto no incluye proceso de entrenamiento alguno, solo el reempaquetado de los pesos originales en BF16.

## Capacidades

- Generacion especulativa de tokens: propone bloques de 7 tokens por pasada para que el modelo objetivo los verifique.
- Aceleracion de inferencia en Apple Silicon mediante mlx-vlm 0.8.3 o superior.
- Aceptacion medida de 2,4 a 4,3 tokens por ronda, con un 46-59 % de tokens propuestos aceptados.
- No es un modelo autonomo: no genera texto por si solo ni puede usarse sin el modelo objetivo MiniCPM5-15B-A2.5B.
- Acoplamiento estricto al objetivo: los `target_layer_ids` estan fijados a las 5 capas de un transformer de 28 capas, por lo que solo funciona con MiniCPM5-15B-A2.5B.
- Idiomas: hereda el soporte de ingles y chino del modelo objetivo, aunque su funcion es puramente mecanica (proponer tokens), no linguistica.
- Sin soporte de tool calling, agentes ni vision por si mismo; esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: integrar el drafter con `--draft-model` en mlx-vlm para elevar el throughput de MiniCPM5-15B-A2.5B de 91 a 113 tok/s en un M4 Pro de 48 GB, reduciendo la latencia percibida en asistentes interactivos.
- Generacion de codigo en estaciones de trabajo Apple Silicon: el benchmark del autor usa prompts de programacion (por ejemplo, escribir `merge_sorted()` en Python); el drafter mantiene la calidad greedy mientras acelera la salida de codigo.
- Prototipado de pipelines de decodificacion especulativa: sirve como referencia reproducible para medir tasas de aceptacion y ganancias reales antes de invertir en infraestructura.
- Despliegue de bajo consumo en portatiles Mac: al ocupar 817 MB en BF16 y compartir embeddings con el objetivo, el coste de memoria adicional es minimo frente al modelo principal.
- Evaluacion comparativa de backends: util para contrastar el comportamiento de MLX frente a llama.cpp/GGUF en la misma tarea, dado que el autor documenta que en GGUF el drafter degrada el rendimiento.
- Reproduccion de resultados academicos: permite replicar las cifras del paper DSpark (arXiv 2607.05147) en hardware de consumo sin acceso a GPUs de datacenter.

## Benchmarks y rendimiento

Mediciones del autor en M4 Pro de 48 GB, en proceso con pesos calientes, greedy, 3 prompts de codigo x 2 ejecuciones, 200 tokens cada una, contra bouroo/MiniCPM5-15B-A2.5B-oQ4e:

| Configuracion | Tokens/s (mediana) | Factor |
|---|---:|---:|
| Sin drafter (MLX) | 91,05 | 1,00x |
| Con este drafter (MLX) | 112,96 | 1,24x |
| Sin drafter (llama.cpp/GGUF) | 95,1 | 1,00x |
| Con drafter (llama.cpp/GGUF) | 73,2 | 0,77x |

Aceptacion en MLX: 2,4-4,3 tokens aceptados por ronda, 46-59 % de tokens propuestos aceptados. En llama.cpp/GGUF la aceptacion cae al 29,6 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del artefacto: no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM/memoria unificada: 817 MB en BF16 para el drafter, adicionales a los del modelo objetivo MiniCPM5-15B-A2.5B.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El benchmark de referencia usa un M4 Pro con 48 GB de memoria unificada.
- GPU NVIDIA: no aplica; el repositorio esta empaquetado para MLX y no incluye pesos GGUF ni safetensors genericos para CUDA.
- Despliegue: exclusivamente mlx-vlm 0.8.3 o superior mediante `python -m mlx_vlm.generate --draft-model`. No es compatible con vLLM, TGI, Ollama ni llama.cpp (el autor documenta degradacion en este ultimo).
- Throughput medido: 112,96 tok/s de mediana en M4 Pro 48 GB con el objetivo oQ4e y decodificacion greedy.
- Memoria minima recomendada: suficiente para alojar el objetivo cuantizado oQ4e mas 817 MB del drafter; un M4 Pro de 48 GB es el punto de referencia validado.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Backend | Ganancia medida | Licencia |
|---|---|---:|---|---:|---|
| Este drafter (DSpark-mlx) | ~0,43B | Decodificacion especulativa | MLX | 1,24x | Apache 2.0 |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | ~0,43B | Decodificacion especulativa | MLX / otros | identico (byte a byte) | Apache 2.0 |
| MiniCPM5-15B-A2.5B (objetivo) | 15B totales / 2,5B activos | Generacion MoE | MLX, GGUF | no aplica | Apache 2.0 |
| Drafters EAGLE/Medusa genericos | variable | Decodificacion especulativa | varios | no disponible | variable |

La unica diferencia relevante frente al drafter original de OpenBMB es el empaquetado: este repositorio permite invocarlo directamente como `--draft-model` en mlx-vlm. No se dispone de datos comparativos con otros drafters de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin MiniCPM5-15B-A2.5B no produce ninguna salida util.
- Acoplamiento estricto: los taps en las capas [1, 7, 13, 19, 25] lo atan a un objetivo de 28 capas; no funciona con otros modelos.
- Rendimiento dependiente del backend: en llama.cpp/GGUF es mas lento que sin drafter (95,1 a 73,2 tok/s, 29,6 % de aceptacion). La ganancia de 1,24x es una propiedad de MLX.
- Sin benchmarks de calidad publicados: al ser un artefacto auxiliar, no hay MMLU, HumanEval ni GSM8K que evaluar de forma independiente.
- Idiomas limitados a ingles y chino en la metadata; no se declara soporte de castellano.
- Sesgos y alucinacion: no evaluables de forma aislada; cualquier sesgo del drafter se manifiesta a traves del modelo objetivo, que es quien valida las propuestas.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia y los terminos del modelo objetivo y del framework mlx-vlm en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria independiente de las cifras del autor.
- Requiere version concreta de mlx-vlm (0.8.3); versiones anteriores pueden no resolver correctamente el drafter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-DSpark-mlx
- Drafter original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Objetivo cuantizado usado en el benchmark: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-oQ4e
- Paper DSpark: https://arxiv.org/abs/2607.05147
