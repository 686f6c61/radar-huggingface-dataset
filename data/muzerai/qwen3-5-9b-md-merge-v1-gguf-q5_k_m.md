# muzerai/Qwen3.5-9B-MD-Merge-v1-GGUF-Q5_K_M

## Resumen

Qwen3.5-9B-MD-Merge-v1-GGUF-Q5_K_M es una cuantizacion GGUF Q5_K_M de un modelo resultante de una fusion selectiva de pesos (model merge) sobre la base Qwen/Qwen3.5-9B, publicado por el autor muzerai (jaycall). No se trata de un modelo entrenado desde cero: el autor combina las proyecciones FFN (gate/up/down) del donante Jackrong/Qwopus3.5-9B-v3.5 en las capas 0 a 15 con los pesos de la base Qwen3.5-9B, dejando el resto de grupos de tensores sin modificar. El checkpoint resultante mantiene la arquitectura, el numero de parametros y el proyector multimodal del modelo original.

El modelo es multimodal (acepta texto e imagen) y se distribuye en formato GGUF con cuantizacion mixta Q5_K_M para los pesos de lenguaje, acompanado de un fichero `mmproj-F16.gguf` para la entrada de imagenes. La inferencia solo de texto no requiere el proyector de imagen. Cuenta con 9.197.093.888 parametros y un repositorio de 7,6 GB.

Es relevante por su caracter experimental y por la transparencia metodologica: el autor documenta la receta de fusion, los criterios de seleccion lexicografica y una evaluacion acotada de 48 casos sinteticos en coreano. Los resultados no demuestran una mejora sustancial sobre la base (28/48 frente a 27/48 en la base Qwen3.5-9B), por lo que debe tratarse como un experimento reproducible mas que como una actualizacion de rendimiento consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), sin cambios de arquitectura respecto a la base |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q5_K_M (mezcla de tipos de tensor, no uniformemente 5 bits); proyector de imagen en F16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos de lenguaje Q5_K_M) + `mmproj-F16.gguf` para imagenes |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-9B, que se mantiene intacta: no hay cambios de arquitectura ni parametros adicionales. La operacion aplicada es una fusion aritmetica de pesos por grupo de tensores, calculada en FP32 y restaurada al dtype original del tensor: W_g = W_0,g + lambda_A,g (W_A,g - W_0,g) + lambda_B,g (W_B,g - W_0,g). En la receta elegida se toman las proyecciones FFN gate/up/down del donante Qwopus3.5-9B-v3.5 en las capas 0 a 15, con lambda_A = 1 y lambda_B = 0; el resto de grupos permanece en la base. El donante GLM Distill se evaluo durante la busqueda pero no aporta pesos al checkpoint final.

Los candidatos se seleccionan de forma lexicografica minimizando el negativo del recuento de aciertos, el numero de categorias con perdida de aciertos, la NLL media y el numero de grupos de receta modificados. Se cribaron 94 entradas candidatas que dieron lugar a 16 candidatos de seleccion, una busqueda acotada que no constituye un optimo global. Los 775 tensores del maestro BF16 pasaron verificacion aritmetica y de dtype; 48 difieren de la base. Vision, embeddings, LM head, normalizacion y MTP permanecen sin cambios en el maestro BF16, aunque la cuantizacion posterior altera los tensores soportados. No hubo entrenamiento adicional ni RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Entrada multimodal de imagenes mediante el proyector `mmproj-F16.gguf` (comprobaciones sinteticas basicas de color izquierda/derecha superadas).
- Razonamiento estructurado y adherencia de formato en tareas sinteticas (JSON con igualdad de objeto parseado, cadenas con coincidencia exacta).
- Tareas de trazado de codigo segun la evaluacion del autor (no generacion general de codigo).
- Modo thinking con etiquetas think, desactivable en decodificacion (la evaluacion se hizo con thinking desactivado).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de inferencia solo texto sin cargar el proyector de imagen.

## Casos de uso

- Prototipado de asistentes conversacionales en coreano e ingles: el modelo puede mantener dialogos multi-turno y probar variantes de fusion de pesos en tareas reales, con la salvedad de que el autor pide compartir prompts exitosos y fallidos.
- Experimentacion con tecnicas de model merging: sirve como caso reproducible para estudiar el efecto de sustituir proyecciones FFN de capas concretas por las de un donante, con receta y puntuaciones de seleccion publicadas.
- Evaluacion de cuantizacion GGUF: util para medir la perdida de aciertos al pasar de BF16 a Q5_K_M en tareas de formato estricto (el autor reporta 28/48 en ambos formatos).
- Despliegue local en hardware de consumo: con 7,6 GB de pesos y cuantizacion Q5_K_M puede ejecutarse en equipos con memoria unificada o GPU de gama alta, usando llama.cpp con un `llama-server` compatible con Qwen3.5.
- Tareas de extraccion y formato estructurado: la evaluacion se centra en coincidencia exacta de cadenas y JSON, por lo que encaja en pipelines que requieran adherencia de formato en coreano.
- Pruebas de entrada de imagen en entornos controlados: el proyector F16 permite comprobaciones sinteticas de vision, aunque el autor advierte que la seleccion de coeficientes no uso imagenes.
- Comparacion de backends de inferencia: el autor publica throughput de generacion en Apple M1 Max (64 GiB) para BF16 (26,68 tok/s), MLX 5 bits (65,99 tok/s) y GGUF (33,04 tok/s), util para calibrar expectativas de latencia.

## Benchmarks y rendimiento

| Modelo / formato | Aciertos / total | Precision | Tokens/s generacion |
|---|---:|---:|---:|
| Base Qwen3.5-9B | 27/48 | 56,25% | no comparado |
| Qwopus | 28/48 | 58,33% | no comparado |
| GLM Distill | 27/48 | 56,25% | no comparado |
| MD-Merge v0 BF16 | 28/48 | 58,33% | no comparado |
| v1 BF16 | 28/48 | 58,33% | 26,68 |
| v1 MLX 5 bits | 27/48 | 56,25% | 65,99 |
| v1 GGUF (este formato) | 28/48 | 58,33% | 33,04 |

Medido en Apple M1 Max (64 GiB) con 48 casos sinteticos estructurados en coreano, decodificacion greedy, thinking desactivado, semilla 42 y limite de 128 tokens. Cadenas con coincidencia exacta tras limpiar etiquetas think y espacios; JSON con igualdad de objeto parseado; respuestas truncadas fallan. El modelo seleccionado y v0 obtuvieron 28/48 con casos de exito y fallo identicos. Este formato supero 3/3 comprobaciones de texto basicas y 2/2 comprobaciones sinteticas de color de imagen. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos totales del repositorio: 7,6 GB (7,587 GB decimales segun el autor, incluyendo proyector o pesos MTP cuando se suministran).
- VRAM estimada para inferencia: no medida por el autor para este backend; como referencia, los pesos Q5_K_M ocupan aproximadamente 7,6 GB y requieren memoria adicional para contexto y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo reporta mediciones en Apple M1 Max con 64 GiB de memoria unificada.
- Cabe en GPU de consumo: no confirmado por el autor; el tamano de pesos es compatible con GPUs de 12-16 GB o superiores, pero no hay medicion publicada.
- Opciones de despliegue: llama.cpp con `llama-server` compatible con Qwen3.5 (probado con el commit `ec002f71ea36cde46c33e6da55aa0ccf325e6936`); MLX para el formato 5 bits; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 33,04 tokens/s de generacion en GGUF y 26,68 tokens/s en BF16 sobre M1 Max, excluyendo procesamiento de prompt y sin ser una comparativa controlada entre backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (48 casos) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen3.5-9B-MD-Merge-v1 GGUF Q5_K_M | 9,2 B | no disponible | 58,33% (28/48) | Apache 2.0 | Hugging Face (muzerai) |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | 56,25% (27/48) | no disponible en la informacion | Hugging Face (Qwen) |
| Jackrong/Qwopus3.5-9B-v3.5 (donante) | 9,2 B | no disponible | 58,33% (28/48) | no disponible en la informacion | Hugging Face (Jackrong) |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 (donante evaluado) | 9,2 B | no disponible | 56,25% (27/48) | no disponible en la informacion | Hugging Face (Jackrong) |

La comparativa se limita a los modelos evaluados por el autor en el mismo conjunto de 48 casos sinteticos; no hay datos de benchmarks estandar que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Las evaluaciones sinteticas de 48 casos no permiten establecer superioridad estadistica ni mejoras amplias en codigo, razonamiento o ausencia de alucinaciones.
- Las puntuaciones de coincidencia exacta incluyen formato; las tareas de codigo prueban trazado, no generacion general de codigo.
- Las ganancias de un solo grupo de tensores no tienen por que componerse; la busqueda cubre solo un subconjunto de capas y combinaciones y no es un optimo global.
- Los coeficientes de fusion no se seleccionaron con imagenes; preservar los pesos de vision no garantiza que todo el comportamiento multimodal se conserve.
- El metodo no establece un beneficio independiente de la dinamica de memoria ni novedad algoritmica.
- El modelo es experimental y no se ha demostrado como una mejora sobre v0: ambos obtienen 28/48 con los mismos casos de exito y fallo.
- La cuantizacion Q5_K_M mezcla tipos de tensor y no preserva necesariamente todas las respuestas del maestro BF16.
- Idiomas soportados limitados a coreano e ingles; no hay datos de rendimiento en castellano.
- La licencia Apache 2.0 se mantiene sin condiciones adicionales, aunque el autor solicita cortesia de citacion a jaycall (muzerai) y enlace al repositorio.
- No se ha medido la memoria pico de inferencia para este backend.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopcion practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muzerai/Qwen3.5-9B-MD-Merge-v1-GGUF-Q5_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Donante seleccionado: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5
- Donante evaluado (GLM Distill): https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Metodo completo: METHOD.md (en el repositorio)
- Receta de fusion: merge_recipe.json (en el repositorio)
- Puntuaciones de seleccion: selection-frozen.json (en el repositorio)
- Verificacion de pesos del maestro: weight-verification.json (en el repositorio)
- Provenance: provenance.json (en el repositorio)
- Respuestas de evaluacion: eval-heldout.json, eval-base.json, eval-v0.json (en el repositorio)
- Resultados de pruebas de texto e imagen: text-test-results.json, multimodal-test-results.json (en el repositorio)
