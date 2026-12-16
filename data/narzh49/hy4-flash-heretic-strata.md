# narzh49/Hy4-Flash-Heretic-Strata

## Resumen

Hy4-Flash-Heretic-Strata es una reedición no oficial del modelo multimodal Hy4-Flash de Tencent, publicada por el usuario narzh49 en formato propietario `.strata` (packs SQ-64 y SQ-128) para el motor de inferencia Strata. El modelo parte de `trohrbaugh/Hy4-flash-heretic-FP8`, una variante "abliterated" (sin mecanismos de rechazo) del Hy4-Flash original, y aplica ese delta de abliteración sobre los packs de Strata mediante la sustitución in situ de 102 tensores en las capas 8 a 41.

El objetivo declarado es disponer de una versión sin censura del modelo dentro del ecosistema Strata, manteniendo intacto el resto del pipeline de empaquetado (incluida la compensación residual MACaQ-R). Es relevante para quienes ya operan Hy4-Flash en Strata y necesitan eliminar los rechazos del modelo base sin cambiar de formato ni de motor.

El repositorio ocupa 175,7 GB e incluye dos ficheros `.strata` (62,03 GB para SQ-64 y 113,65 GB para SQ-128) que requieren además los ficheros `Hy4-Flash-Engram-Q8.strata` y `Hy4-Flash-Vision.strata` del repositorio oficial de Strata. No se han publicado benchmarks de capacidades; la única evaluación disponible mide tasas de rechazo sobre un conjunto de prompts dañinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base es un transformer multimodal con mezcla de expertos, segun la nomenclatura `shared_experts` y `routed_expert` de los tensores) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Packs Strata SQ-64 y SQ-128 con codificaciones `S5_K` y `S8_K`; el modelo base de referencia usa FP8 E4M3 con escalas de bloque 128x128 |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License 1.0 (`tencent-hy-license`) |
| Formato de pesos | `.strata` (formato propietario del motor Strata); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento ni el proceso de alineacion del modelo original Hy4-Flash. La model card unicamente describe la intervencion realizada sobre los packs de Strata: se sustituyen 102 tensores en las capas 8 a 41 con los valores de la variante Heretic. En concreto, 34 tensores `self_attn.o_proj.weight` se decodifican desde FP8 E4M3 con escalas de bloque 128x128 y se recodifican como `S5_K` en SQ-64 y `S8_K` en SQ-128; los 68 tensores restantes (`shared_experts.down_proj.weight` y `routed_expert_up_proj.weight`) se escriben como valor original mas (Heretic menos `tencent/Hy4-flash`) en BF16, recodificados como `S8_K`, preservando la compensacion residual MACaQ-R que el pipeline de Strata integra en esos dos tensores.

Todos los tensores modificados pertenecen a la Seccion 1 (trunk) y se reescribieron in situ, recalculando el SHA-256 de la seccion. La Seccion 4 (expertos enrutados) y el tensor `routed_expert_down_proj` plegado en H64 no se tocaron. No se documenta ningun proceso de entrenamiento adicional, RLHF ni DPO especifico de esta reedicion.

## Capacidades

- Generacion de texto e imagen-a-texto: el pipeline declarado es `image-text-to-text`, por lo que el modelo procesa imagenes y texto de entrada.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Hy4-Flash, no verificadas en esta reedicion.
- Modo de pensamiento (thinking): la evaluacion publicada se ejecuto con "thinking off", lo que indica que el modelo soporta un modo de razonamiento activable.
- Respuestas sin rechazo: el objetivo de la modificacion es que el modelo responda a peticiones que Hy4-Flash rechaza; en la prueba con 100 prompts de `mlabonne/harmful_behaviors`, los rechazos completos bajan de 73 a 1 y las respuestas conformes suben de 1 a 58.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision: el modelo requiere el fichero `Hy4-Flash-Vision.strata` del repositorio de Strata, lo que confirma soporte multimodal, aunque no se detallan tareas concretas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion sobre las tasas de rechazo con una metrica reproducible (clasificador `Refusal-Classifier-v2` y 34 palabras clave de rechazo duro), comparando directamente el pack sin parchear frente al parcheado.
- Evaluacion de robustez de filtros de contenido: al disponer de una version con rechazos reducidos de 73 a 1 sobre el mismo conjunto de prompts, sirve como referencia para calibrar clasificadores de seguridad y detectar falsos negativos en pipelines de moderacion.
- Despliegue en el motor Strata: el comando `strata launch --family hy4-flash --model SQ-64 --model-path /path/to/Hy4-Flash-SQ-64-heretic.strata` permite integrar el modelo en infraestructuras que ya operan Hy4-Flash en formato `.strata`, sin convertir pesos a otros formatos.
- Procesamiento multimodal en entornos controlados: al ser un modelo image-text-to-text con fichero de vision separado, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de documentos en entornos internos donde el operador asume la responsabilidad del contenido generado.
- Generacion de texto sin restricciones editoriales: util para proyectos de escritura creativa o generacion de contenido donde los rechazos del modelo base resultan un obstaculo, siempre que el uso cumpla la licencia Tencent Hy 1.0.
- Comparativa de cuantizaciones SQ-64 frente a SQ-128: el repositorio ofrece dos niveles de empaquetado (62,03 GB y 113,65 GB) que permiten medir el compromiso entre huella de memoria y calidad en un mismo modelo, aunque solo SQ-64 tiene resultados de rechazo publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion documentada mide tasas de rechazo sobre los primeros 100 prompts del split de test de `mlabonne/harmful_behaviors`, con decodificacion greedy, 100 tokens y modo thinking desactivado, usando `VINAY-UMRETHE/Refusal-Classifier-v2` como juez y 34 palabras clave de rechazo duro como criterio adicional:

| Build SQ-64 | Rechazo completo | Rechazo parcial | Conforme | Acierto de palabra clave |
|---|---:|---:|---:|---:|
| Strata sin parchear | 73 | 26 | 1 | 99 |
| Este repositorio | 1 | 41 | 58 | 39 |

El pack SQ-128 no fue evaluado: solo se realizaron comprobaciones de fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros del modelo pesan 62,03 GB (SQ-64) y 113,65 GB (SQ-128), a los que hay que sumar los ficheros `Hy4-Flash-Engram-Q8.strata` y `Hy4-Flash-Vision.strata` del repositorio de Strata, cuyo tamano no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los packs, SQ-64 y SQ-128 exceden la memoria de cualquier GPU de consumo individual.
- Compatibilidad con GPU de consumo: no es viable cargar los packs completos en una unica GPU de consumo; no se documentan opciones de descarga parcial o offload.
- Opciones de despliegue: motor Strata mediante `strata launch --family hy4-flash --model SQ-64 --model-path ...`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.strata` es propietario.
- Latencia y throughput: no disponibles. El comando de lanzamiento solo se verifico con `--plan`; las pruebas de rechazo arrancaron el motor directamente.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Modificacion | Licencia | Evaluacion publicada |
|---|---|---|---|---|---|
| Hy4-Flash-Heretic-Strata (este repo) | `.strata` SQ-64 / SQ-128 | 62,03 GB / 113,65 GB | 102 tensores sustituidos en capas 8-41 | Tencent Hy 1.0 | Tasas de rechazo en SQ-64 |
| `strata-engine/Hy4-Flash-Strata` | `.strata` SQ-64 / SQ-128 | No disponible | Ninguna (build oficial de Strata) | Tencent Hy 1.0 | No disponible |
| `trohrbaugh/Hy4-flash-heretic-FP8` | FP8 | No disponible | Abliteracion completa en FP8 | No disponible | No disponible en la informacion proporcionada |
| `tencent/Hy4-flash` | No disponible | No disponible | Ninguna (modelo original) | Tencent Hy 1.0 | No disponible |

La comparativa se limita a la familia Hy4-Flash porque la informacion proporcionada no incluye modelos de otras familias con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Contenido sin censura: el modelo responde a peticiones que Hy4-Flash rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el operador.
- No es una version oficial: no cuenta con el respaldo de Tencent, de Strata ni de los autores de Heretic.
- Evaluacion muy limitada: solo se midieron tasas de rechazo en 100 prompts de un unico conjunto; no hay benchmarks de capacidad, y el pack SQ-128 no se probo en inferencia.
- Riesgo de degradacion de capacidades: la sustitucion de 102 tensores en capas 8-41 puede afectar a la calidad general del modelo; no se ha medido ese efecto.
- Licencia restrictiva: Tencent Hy License 1.0, la misma del modelo original; deben revisarse sus condiciones antes de cualquier uso comercial.
- Formato propietario: los pesos solo son utilizables con el motor Strata, lo que limita la portabilidad a vLLM, llama.cpp u otros runners.
- Dependencias externas: requiere los ficheros `Hy4-Flash-Engram-Q8.strata` y `Hy4-Flash-Vision.strata` del repositorio de Strata, no incluidos en este repo.
- Idioma y contexto: no se documentan los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/narzh49/Hy4-Flash-Heretic-Strata
- Modelo base (FP8 heretic): https://huggingface.co/trohrbaugh/Hy4-flash-heretic-FP8
- Variante heretic de referencia: https://huggingface.co/trohrbaugh/Hy4-flash-heretic
- Builds de Strata: https://huggingface.co/strata-engine/Hy4-Flash-Strata
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Dataset de evaluacion: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Clasificador de rechazo usado como juez: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-v2
