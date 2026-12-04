# Mihai-LeanZero/Inkling-2-Mini-MLX-head-8bit-LeanZero

## Resumen

Inkling-2-Mini-MLX-head-8bit-LeanZero es una cuantizacion parcial del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por LeanZero. A diferencia de la mayoria de cuantizaciones MLX que recuantizan el modelo completo, esta build conserva los 1.243 tensores oficiales byte a byte (incluido el tower de vision y los expertos NVFP4 y MXFP8 tal como los distribuye el autor original) y solo modifica el almacenamiento de la cabeza de salida, que pasa de BF16 a cuantizacion afina de 8 bits con tamano de grupo 64.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad image-text-to-text, orientado a inferencia en Apple Silicon mediante la libreria MLX. Cuenta con 17.597.909.544 parametros totales y un repositorio de 19,8 GB repartido en dos shards de safetensors mas un fichero mtp.safetensors con la cabeza de borrador oficial.

La relevancia de esta publicacion es acotada: es un experimento de cuantizacion de la cabeza de salida, no un modelo nuevo ni un fine-tuning. El propio autor advierte que no ha publicado cifras de velocidad, memoria ni calidad, y que la build solo se ha ejecutado en un fork no liberado del motor Rapid-MLX. No obstante, ilustra una tecnica util para reducir el peso del repositorio sin tocar el resto de pesos del checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Inkling 2 Mini |
| Parametros totales | 17.597.909.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cabeza de salida en 8 bits afino (group size 64); resto de tensores en formato oficial (NVFP4, MXFP8, BF16, FP32) sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | safetensors (MLX), mas mtp.safetensors |
| Tamano del repo | 19,8 GB (shards de 18,60 GB y 0,49 GB, mas 0,64 GB de mtp.safetensors) |
| Libreria | mlx |
| Revision base | fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con torre de vision, disenado para tareas image-text-to-text. Segun la model card, los pesos oficiales incluyen expertos en formato NVFP4 y MXFP8, y el resto de tensores en BF16 o FP32. El checkpoint oficial almacena la cabeza de salida (201.024 x 2.304) en BF16 bajo el nombre `model.llm.unembed.weight`, y ademas incluye una cabeza de borrador (draft head) en `mtp.safetensors`, presumiblemente para decodificacion especulativa, aunque el fork utilizado por LeanZero no la emplea todavia.

Esta build concreta no introduce entrenamiento adicional: no hay fine-tuning, merging ni datos de calibracion. La unica transformacion es la cuantizacion afina de 8 bits (group size 64) de la cabeza de salida mediante la llamada `nn.quantize` de MLX, almacenada bajo los nombres estandar `lm_head.weight`, `lm_head.scales` y `lm_head.biases`. El autor verifico que los logits coinciden con los del modelo cuantizado en memoria sobre 256 tokens, con una diferencia maxima de 0,0. El resto de tensores se copia byte a byte desde el checkpoint oficial.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text) a nivel de arquitectura, aunque el autor no ha probado la entrada de imagen con esta build.
- Razonamiento y respuesta en formato instructivo, heredado del modelo base.
- Soporte de decodificacion especulativa potencial mediante la cabeza de borrador incluida en `mtp.safetensors` (no utilizada por el fork del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion de la cabeza permiten ejecutar el modelo en Macs con memoria unificada suficiente, reduciendo el peso del repositorio en unos 0,44 GB respecto al checkpoint oficial.
- Investigacion sobre cuantizacion selectiva: sirve como referencia para estudiar el impacto de cuantizar unicamente la cabeza de salida frente a recuantizar el modelo completo, comparando con la variante de 4 bits del mismo autor.
- Evaluacion de motores de inferencia MLX: util para probar la compatibilidad de cargadores (mlx-lm, mlx-vlm, Rapid-MLX) con nombres de tensor no estandar como `lm_head.*`.
- Desarrollo de aplicaciones de vision-lenguaje en local: el tower de vision se conserva intacto, por lo que puede emplearse en prototipos de descripcion de imagenes o VQA una vez validado el cargador.
- Reproduccion de experimentos: al mantener los pesos oficiales byte a byte, permite aislar el efecto de la cuantizacion de la cabeza en mediciones de calidad.
- Base para builds derivadas: otros autores pueden partir de esta estructura para generar variantes con distintas precisiones de cabeza sin alterar el resto del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica cifras de velocidad, memoria ni calidad para esta build, y que las cifras anteriores fueron retiradas por proceder de scripts de prueba propios y no de la aplicacion Elzi.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,8 GB, por lo que se requiere al menos esa cantidad de memoria mas overhead de inferencia; en la practica, un Mac con 32 GB o mas de memoria unificada es el escenario razonable.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; el formato MLX esta pensado para Apple Silicon. En Macs de gama alta (M2 Ultra, M3 Max con 64-128 GB) es viable.
- Opciones de despliegue: fork no liberado de Rapid-MLX (unico entorno probado), potencialmente mlx-lm o mlx-vlm si se adapta el cargador; la aplicacion Elzi (no probada aun). Stock mlx-lm no soporta Inkling 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-head-8bit-LeanZero | 17,6 B | no disponible | Cabeza 8 bits, resto oficial | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini-MLX-head-4bit-LeanZero | 17,6 B (base) | no disponible | Cabeza 4 bits, resto oficial | Apache 2.0 | Hugging Face (MLX) |
| Sawfwair/Inkling-2-Mini-Q8-Head | 17,6 B (base) | no disponible | Cabeza 8 bits, revision 6e7c8248 | Apache 2.0 | Hugging Face (mere.run) |
| thinkingmachines/Inkling-2-Mini (oficial) | 17,6 B | no disponible | BF16/NVFP4/MXFP8 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad de cargadores: stock mlx-lm no soporta Inkling 2; mlx-vlm espera el nombre oficial `model.llm.unembed.weight` y no `lm_head.*`, por lo que el snippet del Hub probablemente no cargue esta build. Solo se ha probado en un fork no liberado de Rapid-MLX.
- Entrada de imagen no validada: aunque el tower de vision se incluye sin cambios, el fork utilizado lo carga solo como texto y el autor no ha probado imagenes con esta build.
- `hf_quant_config.json` es el oficial y sigue listando un `model.llm.unembed.weight` en BF16 que esta build no contiene; solo es correcto para los otros 1.243 tensores.
- Sin cifras de calidad, velocidad ni memoria publicadas; el autor retiro las anteriores por no proceder de la aplicacion Elzi.
- Cabeza de borrador (`mtp.safetensors`) incluida pero no utilizada por el fork del autor.
- Riesgo de alucinacion y sesgos: no documentados para esta build; heredados del modelo base.
- Restricciones de uso: Apache 2.0 con la Model Acceptable Use Policy de Thinking Machines, que aplica a esta build igual que al modelo oficial.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mihai-LeanZero/Inkling-2-Mini-MLX-head-8bit-LeanZero
- Variante de 4 bits: https://huggingface.co/Mihai-LeanZero/Inkling-2-Mini-MLX-head-4bit-LeanZero
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build similar de Sawfwair: https://huggingface.co/Sawfwair/Inkling-2-Mini-Q8-Head
- LeanZero: https://leanzero.net
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
