# MercuriusDream/reasoning-extraction-mlx

## Resumen

`reasoning-extraction-mlx` es la distribucion cuantizada para Apple Silicon de `MercuriusDream/reasoning_extraction`, un modelo decoder de 97,6 millones de parametros disenado para una tarea muy concreta: extraer y citar una frase relevante de un pasaje corto en ingles a partir de una pregunta. No es un chatbot general ni un modelo de proposito general; su funcion es acotada y su propia model card advierte de que puede repetir texto, copiar la frase equivocada o inventar una respuesta.

El modelo emplea una arquitectura denominada Block AttnRes, implementada directamente en el runner de MLX sin pasar por PyTorch. La distribucion incluye cinco checkpoints distintos (`main`, `base`, `tight-kl`, `plain-control` y `unpinned-rep1`), cada uno en BF16 y en cuatro precisiones afines de MLX (3, 4, 6 y 8 bits), con tamanos de fichero que van de 49,0 MB a 195,2 MB. El limite de entrada es de 192 tokens (incluidos los marcadores) y la generacion maxima es de 64 tokens.

Su relevancia es fundamentalmente practica y de investigacion: sirve como banco de pruebas reproducible para estudiar tecnicas de cuantizacion, variantes de entrenamiento (con y sin fijacion KL, controles sin razonamiento) y el comportamiento de la extraccion de evidencia en modelos muy pequenos que caben en cualquier Mac con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder tipo transformer con Block AttnRes (implementacion propia en MLX) |
| Parametros totales | 97,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens de entrada (incluidos marcadores); hasta 64 tokens generados |
| Tipos de cuantizacion | Afines MLX de 3, 4, 6 y 8 bits, ademas de BF16 |
| Idiomas soportados | Ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (MLX); existe release GGUF separada |
| Libreria | MLX 0.32.5 (con adaptador opcional para mlx-lm 0.32.2) |
| Tamano del repo | 2,5 GB (incluye las cinco variantes en todas las precisiones) |
| Modelo base | MercuriusDream/reasoning_extraction |

## Arquitectura y entrenamiento

El modelo es un decoder de 97,6 millones de parametros que implementa Block AttnRes (una variante de atencion por bloques con residuales) directamente en el codigo del runner de MLX, sin conversion desde PyTorch. La model card no detalla el numero de capas, dimensiones de atencion, cabezas ni el regimen de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO); esa informacion no esta disponible en la documentacion proporcionada.

La distribucion es interesante desde el punto de vista metodologico porque publica cinco checkpoints que parecen corresponder a distintas condiciones experimentales: `main`, `base`, `tight-kl` (probablemente con una restriccion KL mas estricta), `plain-control` (control sin el mecanismo de razonamiento) y `unpinned-rep1`. La model card enlaza a diagramas tecnicos, notas de implementacion y un working paper, pero no se incluyen en la informacion disponible los hiperparametros ni los datos de entrenamiento.

## Capacidades

- Extraccion de citas: dada una pregunta y un pasaje breve en ingles, el modelo intenta devolver la frase relevante del pasaje.
- Generacion de texto condicionada por instruccion de cita (se puede desactivar con `--raw`).
- Ejecucion en CPU o GPU de Apple Silicon mediante el runner `run_mlx.py` y el flag `--cpu`.
- Integracion opcional con `mlx-lm` a traves de un adaptador que usa `mlx_lm.generate.generate_step` para una unica secuencia sin padding.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: comparar las precisiones de 3, 4, 6 y 8 bits frente a BF16 en la misma tarea de extraccion permite medir la degradacion de calidad por bit con un modelo que cabe en memoria de sobra.
- Investigacion reproducible sobre Block AttnRes: al implementar el bloque directamente en MLX sin PyTorch, el codigo sirve como referencia minima para validar la arquitectura en Apple Silicon.
- Prototipado de pipelines de question answering extractivo: el modelo puede usarse como extractor de evidencia en un sistema mayor que luego pase la frase citada a un LLM de mayor tamano para redactar la respuesta final.
- Banco de pruebas de robustez: las variantes `plain-control` y `tight-kl` permiten estudiar como cambia el comportamiento cuando se elimina o se restringe el mecanismo de razonamiento durante el entrenamiento.
- Educacion y docencia: con 97,6 M de parametros y ficheros de 49 a 195 MB, es un modelo manejable para explicar en clase el funcionamiento de un decoder, la cuantizacion afin y el formateo de prompts con marcadores.
- Despliegue local en Mac: cualquier portatil con Apple Silicon puede ejecutar el modelo en inferencia local sin GPU dedicada, util para demos sin conexion o entornos con requisitos de privacidad.
- Analisis de citas en documentos cortos: en flujos internos con parrafos de menos de 192 tokens, puede usarse para localizar la frase que responde a una consulta concreta antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, EM ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: entre 49,0 MB (3 bits) y 195,2 MB (BF16) de pesos por checkpoint; el pico de memoria en inferencia es ligeramente superior por el estado de atencion y los buffers de generacion, pero en cualquier caso inferior a 1 GB.
- GPU recomendadas: no requiere GPU dedicada. Esta pensado para ejecutarse en Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; tambien admite ejecucion en CPU con `--cpu`.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) si se porta el runner, aunque el formato publicado es MLX y no esta pensado para CUDA.
- Opciones de despliegue: `run_mlx.py` incluido en el repo, adaptador opcional para `mlx-lm` 0.32.2, y una release GGUF separada para `llama.cpp` u otros runners compatibles.
- Latencia y throughput: no se han publicado datos en la informacion disponible; dado el tamano (97,6 M) y el limite de 64 tokens generados, se espera una latencia muy baja en Apple Silicon, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos en la informacion proporcionada. Como referencia estructural, se puede comparar con modelos de extraccion de respuestas de tamano similar, pero no hay cifras que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| reasoning-extraction-mlx | 97,6 M | 192 tokens entrada / 64 salida | CC-BY-4.0 | Safetensors MLX, GGUF | Especializado en citar frases de un pasaje |
| Alternativas de extraccion QA de ~100 M | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la informacion disponible |

## Limitaciones y advertencias

- El modelo puede repetir texto, copiar la frase equivocada o inventar una respuesta; la propia model card lo advierte de forma explicita.
- No es un chatbot general: no debe usarse para conversacion abierta ni para tareas fuera de la extraccion de citas.
- Contexto muy limitado: 192 tokens de entrada y 64 de salida, lo que restringe su uso a pasajes cortos.
- Solo ingles; no hay soporte multilingue declarado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos exactos y las notas de cada checkpoint (`notices/*.md`) antes de integrarlo en produccion.
- El adaptador para `mlx-lm` no anade `mlx_lm.load`, descubrimiento de modelos por CLI, batching ni cache de KV; para produccion habria que implementar esas piezas.
- El modelo se publico en diciembre de 2026 y no tiene descargas ni likes registrados; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Riesgo de alucinacion relevante en una tarea que exige fidelidad al texto fuente: cualquier despliegue deberia validar que la frase devuelta aparece literalmente en el pasaje.

## Enlaces

- Hugging Face: https://huggingface.co/MercuriusDream/reasoning-extraction-mlx
- Modelo base: https://huggingface.co/MercuriusDream/reasoning_extraction
- Release GGUF: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf
- Repositorio GitHub: https://github.com/MercuriusDream/reasoning_extraction
- Diagramas tecnicos: https://github.com/MercuriusDream/reasoning_extraction/tree/main/docs/mechanisms
- Notas de implementacion del adaptador: https://github.com/MercuriusDream/reasoning_extraction/blob/main/tools/mlx_lm_adapter.md
- Working paper: https://extraction.mercuriusdream.com/paper/
