# Acro748/Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, desarrollado originalmente por el equipo Qwen. Esta publicacion concreta, a cargo del usuario Acro748, no es un modelo nuevo entrenado desde cero, sino el resultado de aplicar dos LoRA sobre el checkpoint base (una LoRA de refinamiento denominada Heretic V2 y una LoRA multilingue en su iteracion V3.2) y posteriormente cuantizar el resultado para el runtime de inferencia basalt.

El interes tecnico de esta ficha reside en el proceso de cuantizacion: los expertos enrutados se almacenan en NVFP4 con escalas de minimos cuadrados, los bloques densos en Q8_0, el lm_head en int8 y las hiperconexiones en fp8 E4M3. La variante recomendada sustituye la cuantizacion de las capas de borde (0-3 y 36-39) por MXFP8, lo que segun el autor mejora la calidad del multilingue frente a una mezcla uniforme. Ademas, incorpora una capa borrador MTP y un drafter DFlash2 para decodificacion especulativa.

El repositorio ocupa 92,4 GB y contiene dos packs: uno uniforme en NVFP4 de 41,63 GiB y otro hibrido NVFP4/MXFP8 de 44,44 GiB. La licencia es Apache-2.0, heredada del modelo base y de los repositorios de las LoRA fusionadas. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal y de atencion completa indexada; incluye capa borrador MTP y drafter DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible (el protocolo de calidad usa `--kv nvfp4 256k`, lo que sugiere soporte de hasta 256k) |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8 (capas 0-3 y 36-39 en la variante hibrida), Q8_0 (bloques densos), int8 (lm_head), E4M3 fp8 (hiperconexiones), q2_0 (expertos del borrador MTP) |
| Idiomas soportados | No disponibles (incluye LoRA multilingue V3.2, pero sin listado explicito) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (runtime basalt); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con atencion hibrida: las capas 0-2 son de atencion lineal y la capa 3 es la primera capa de atencion completa indexada, segun se detalla en la seleccion de capas del autor. El modelo incorpora hiperconexiones (pesos almacenados en fp8 E4M3 con escalas por fila) y una capa borrador MTP extraida de los tensores `mtp.*` del repositorio oficial de Qwen, ademas de una seccion drafter DFlash2 para decodificacion especulativa.

El entrenamiento original del modelo base no se detalla en la informacion disponible. Lo que si se documenta es el linaje de fusion: sobre Qwen4-35B-A3B se aplico la LoRA Heretic V2 (rank 3, capas 8-33, factor 1.5x) sobre el merge Heretic v1, y despues la LoRA multilingue V3.2 sobre `lm_head` con factor 1x. Todas las fusiones se realizaron en un unico checkpoint BF16 antes de la conversion. La cuantizacion de expertos usa NVFP4 con escalas de matriz por minimos cuadrados; el autor justifica la proteccion de las capas de borde con MXFP8 argumentando que extender MXFP8 a capas intermedias o usar un conjunto de calibracion centrado en ingles degradaba la salida multilingue.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos, lo que reduce el coste computacional por token.
- Procesamiento image-text-to-text: el repositorio incluye secciones `vision/mmproj` y `vision/text_vocab`, por lo que el pipeline declarado es multimodal.
- Soporte multilingue reforzado mediante la LoRA Multilingual V3.2 aplicada sobre `lm_head`.
- Decodificacion especulativa mediante capa borrador MTP y drafter DFlash2, orientada a reducir latencia en el runtime basalt.
- Refinamiento de estilo y comportamiento mediante la LoRA Heretic V2 (capas 8-33).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue multimodal en produccion: el pipeline image-text-to-text y las secciones de vision permiten procesar imagenes junto con texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Inferencia de bajo coste por token: al activar solo 3B de los 35B parametros, el modelo es adecuado para servir cargas concurrentes donde el coste por token es critico, siempre que se disponga del runtime basalt.
- Servicio multilingue: la LoRA Multilingual V3.2 sobre `lm_head` esta pensada para mejorar la coherencia entre idiomas en generacion y traduccion, aunque el listado exacto de idiomas no se especifica.
- Decodificacion de baja latencia: la capa MTP y el drafter DFlash2 permiten decodificacion especulativa, util en asistentes interactivos donde la latencia de primer token y la velocidad de generacion son determinantes.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas KLD y ratios de perplejidad frente al BF16 de referencia, lo que lo convierte en un caso de estudio para investigadores que comparan NVFP4 uniforme frente a mezclas NVFP4/MXFP8 en capas de borde.
- Fine-tuning posterior sobre el checkpoint fusionado: al estar bajo Apache-2.0 y partir de un linaje documentado, sirve como base para adaptaciones de dominio, aunque requeriria reconvertir los pesos al formato de entrenamiento.
- Prototipado de pipelines de vision-lenguaje en entornos con GPUs de gama alta, dado el tamano del repositorio (92,4 GB) y la necesidad de cargar los dos packs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica una suite de calidad propia de basalt, con 417 conversaciones y 205.459 filas, comparando la distribucion del modelo cuantizado contra la referencia BF16 de Qwen4-35B-A3B:

| Variante | KLD media | Mediana | p90 | p99 | Max | Top-1 coincidente | Ratio PPL |
|---|---|---|---|---|---|---|---|
| NVFP4 uniforme (baseline) | 0,129239 ± 0,006070 | 0,000903 | 0,333291 | 2,002383 | 15,550707 | 91,31 ± 0,32% | 1,108333 |
| MXFP8 en bordes 0-3, 36-39 | 0,127063 ± 0,005975 | 0,000844 | 0,325234 | 1,980895 | 13,475089 | 91,34 ± 0,32% | 1,105827 |

La variante con MXFP8 en bordes mejora mediana, p90, p95, p99 y el peor caso frente al baseline uniforme; la unica regresion es p99.9 (5,162 frente a 5,021), que el autor atribuye a ruido de cola.

## Requisitos de hardware

- VRAM estimada: el pack uniforme NVFP4 ocupa 41,63 GiB y el hibrido NVFP4/MXFP8 ocupa 44,44 GiB en disco; la VRAM necesaria para inferencia sera del mismo orden mas el espacio para cache KV (el protocolo de calidad usa `--kv nvfp4 256k`).
- GPU recomendadas: no disponibles de forma explicita. Por el tamano del pack, se requiere al menos una GPU con 48 GB o mas (A100 80GB, H100 80GB, L40S 48GB o similares); no cabe en GPUs de consumo de 24 GB sin offloading.
- Cabe en consumer GPU: no con los packs publicados; requeriria cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: el formato `.basalt` esta disenado para el runtime basalt, que es la unica via de inferencia documentada. No se proporcionan pesos en GGUF, safetensors ni cuantizaciones para llama.cpp, Ollama, vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles. La inclusion de MTP y DFlash2 sugiere que el autor optimiza la decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Acro748) | 35B | 3B | No disponible (hasta 256k en pruebas) | Apache-2.0 | `.basalt` | Dos packs NVFP4 y NVFP4/MXFP8, con MTP y DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B | 3B | No disponible | Apache-2.0 | safetensors (BF16) | Modelo base oficial, sin las LoRA Heretic ni Multilingual |
| synthetic0x/Qwen4-35B-A3B-Heretic | 35B | 3B | No disponible | Apache-2.0 | safetensors / GGUF | Merge Heretic v1, predecesor del linaje HereticV2 |
| Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf | 35B | 3B | No disponible | Apache-2.0 | GGUF | LoRA Dense v2 (rank 3, capas 8-33, 1.5x) en formato GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas KLD y PPL de la suite de calidad de basalt.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al derivar de un merge con LoRA denominada Heretic, el comportamiento alineado puede diferir del modelo base oficial.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni evaluaciones de fidelidad en la informacion disponible.
- El listado de idiomas soportados no se especifica, pese a incluir una LoRA multilingue; la cobertura real por idioma es desconocida.
- La cuantizacion introduce desviacion respecto al BF16: ratio de perplejidad de 1,105-1,108 y top-1 coincidente del 91,3%, lo que implica que aproximadamente un 8,7% de las predicciones top-1 difieren de la referencia.
- El formato `.basalt` limita el despliegue al runtime basalt; no hay pesos en safetensors, GGUF ni cuantizaciones para otros motores, lo que reduce la portabilidad y dificulta la integracion en stacks existentes.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los repositorios de las LoRA fusionadas y del modelo base antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay evidencia de validacion independiente de los packs.
- El contexto maximo efectivo no se declara; las pruebas usan 256k con cache KV en NVFP4, pero no se confirma el limite oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del linaje (Heretic v1): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA Dense v2 en GGUF: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
