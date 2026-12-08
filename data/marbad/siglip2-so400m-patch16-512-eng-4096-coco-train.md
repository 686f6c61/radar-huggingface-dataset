# MarBad/siglip2-so400m-patch16-512-eng-4096-coco-train

## Resumen

`siglip2-so400m-patch16-512-eng-4096-coco-train` es una variante de poda de vocabulario del modelo vision-lenguaje SigLIP 2 de Google, concretamente del checkpoint `google/siglip2-so400m-patch16-512`. Lo desarrolla el usuario MarBad y su unica modificacion respecto al modelo base es la reduccion del vocabulario del tokenizer de texto a 4096 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de COCO. El resto de los pesos (torre de vision y torre de texto) permanece identico a la base.

El modelo pertenece a la familia SigLIP 2, una arquitectura de tipo transformer dual (encoder de vision ViT + encoder de texto) entrenada con una funcion de perdida sigmoidea en lugar de softmax contrastivo, lo que permite entrenamiento por pares independientes. Con 846 millones de parametros totales segun los safetensors del repositorio, se situa en el rango "so400m" (shape-optimized, 400M de parametros de vision aproximados) y procesa imagenes a 512x512 con parches de 16x16.

Su relevancia es acotada: no es un modelo nuevo ni un fine-tuning de capacidades, sino un experimento de eficiencia de tokenizer orientado a reducir el tamano del embedding de texto y el coste de decodificacion en tareas de recuperacion o clasificacion imagen-texto. Es util para quien necesite un SigLIP 2 con vocabulario minimo en ingles y flujos de inferencia con textos cortos, pero no aporta mejoras de rendimiento respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (ViT para vision + encoder de texto), perdida sigmoidea contrastiva |
| Parametros totales | 846.362.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SigLIP 2 usa secuencias de texto de 64 tokens; no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar tipo int8/fp16 por conversion, no documentada por el autor) |
| Idiomas soportados | ingles (vocabulario podado sobre textos en ingles de COCO; el tokenizer pasa el texto a minusculas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 512x512, parches de 16x16 |
| Tamano del vocabulario | 4096 tokens |
| Tamano del repositorio | 3.4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP 2: dos torres transformer independientes, una vision encoder de tipo ViT con parches de 16x16 sobre imagenes de 512x512 y una torre de texto, entrenadas conjuntamente con una perdida sigmoidea por pares en lugar del softmax contrastivo clasico de CLIP. Esta variante concreta no reentrena el modelo: parte de `google/siglip2-so400m-patch16-512` y solo sustituye el tokenizer y la matriz de embeddings de texto por una version podada a 4096 tokens.

El criterio de poda es la frecuencia de tokens en el split de entrenamiento de COCO en ingles, con objetivo de 4096 tokens retenidos. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo base, lo que preserva la coherencia de los embeddings para ese subconjunto. El tokenizer aplica minusculas al texto, igual que en el entrenamiento original de SigLIP 2. No se documentan datos de entrenamiento adicionales, regimen de RLHF/DPO ni innovaciones tecnicas mas alla de la poda de vocabulario.

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings alineados en un espacio comun, aptos para similitud coseno entre imagen y texto.
- Recuperacion imagen-texto y texto-imagen (retrieval) sobre vocabulario en ingles reducido.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Descripcion y emparejamiento de imagenes con frases cortas en ingles.
- No soporta generacion de texto libre ni decodificacion autoregresiva: es un encoder dual, no un modelo generativo.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingue limitada al ingles por construccion del vocabulario podado.
- Sin modo de razonamiento, vision adicional (video, audio) ni etiquetas think.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: indexar embeddings de imagenes y consultar con frases cortas en ingles; el vocabulario de 4096 tokens reduce el coste de la torre de texto en cada consulta.
- Moderacion o etiquetado automatico de contenido visual: clasificacion zero-shot contra un conjunto fijo de etiquetas cortas en ingles, donde el vocabulario reducido cubre la mayoria de los prompts.
- Filtrado de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados en pipelines de curacion de datos, con menor huella de memoria en la matriz de embeddings.
- Recomendacion visual en e-commerce: emparejar fotos de producto con descripciones breves en ingles y generar rankings por similitud.
- Deteccion de duplicados o near-duplicates visuales: usar los embeddings de imagen para agrupar contenido repetido en repositorios de medios.
- Prototipado en entornos con recursos limitados: al reducir el vocabulario, el checkpoint es mas ligero que la base y encaja en GPUs de gama media para experimentos de retrieval.
- Evaluacion de pipelines de vision-lenguaje: servir como baseline podado para medir la perdida de calidad frente al SigLIP 2 original en tareas de recuperacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (Recall@k), zero-shot ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,7 GB para los 846M de parametros, mas memoria de activaciones segun el tamano del lote y la resolucion 512x512.
- VRAM estimada en int8: aproximadamente 0,9 GB de pesos, con overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100, H100 o RTX 4090 para throughput alto y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas para lotes moderados.
- Opciones de despliegue: transformers (carga directa del checkpoint), ONNX Runtime y TensorRT para exportacion; no se documenta soporte especifico en vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-4096-coco-train | 846M | no disponible | 4096 | no disponible | Hugging Face (MarBad) |
| google/siglip2-so400m-patch16-512 | ~877M (no confirmado) | no disponible | vocabulario completo (no confirmado) | no disponible | Hugging Face (Google) |
| SigLIP original (so400m-patch14-384) | ~877M (no confirmado) | no disponible | vocabulario completo | no disponible | Hugging Face (Google) |

La comparativa se limita a la familia SigLIP porque no se dispone de datos de rendimiento de esta variante podada frente a alternativas de otros autores. La diferencia principal con el modelo base es el tamano del vocabulario y la consiguiente reduccion de la matriz de embeddings de texto; el resto de pesos es identico.

## Limitaciones y advertencias

- Solo ingles: el vocabulario podado sobre COCO en ingles degrada o invalida textos en otros idiomas.
- Perdida de cobertura: cualquier token fuera de los 4096 retenidos se mapea a un token desconocido, lo que puede alterar los embeddings de frases con vocabulario poco frecuente.
- Sin datos de licencia: no se especifica licencia en el repositorio, lo que impide confirmar el uso comercial; hay que remitirse a la licencia del modelo base de Google.
- Sin benchmarks: no hay evidencia publicada de la degradacion real frente al SigLIP 2 original en retrieval o zero-shot.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud imagen-texto puede producir emparejamientos erroneos en prompts ambiguos o fuera de dominio.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento documentado.
- No es un modelo generativo: no debe usarse para descripcion automatica, VQA generativa ni tareas que requieran decodificacion de texto.
- El tokenizer aplica minusculas, lo que elimina informacion de mayusculas y puede afectar a entidades o siglas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-4096-coco-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
