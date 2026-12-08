# MarBad/siglip2-giant-opt-patch16-384-eng-8192-coco-train

## Resumen

`siglip2-giant-opt-patch16-384-eng-8192-coco-train` es un derivado del modelo de vision-lenguaje SigLIP 2 de Google, concretamente de la variante giant con backbone ViT-opt de parches 16x16 y resolucion de entrada 384x384. Lo desarrolla el usuario MarBad y su unica modificacion respecto al modelo base es el truncado del vocabulario del tokenizer de texto a 8192 tokens, seleccionados a partir de los que aparecen en el split de entrenamiento de COCO. El resto de pesos, arquitectura y comportamiento del encoder de imagen permanecen sin cambios.

La relevancia de esta ficha es acotada: se trata de un experimento de reduccion de vocabulario sobre un modelo de alineacion imagen-texto, con cero descargas y cero likes en el momento de la consulta, y sin model card detallada mas alla de una nota breve. No es un modelo generativo de texto ni un LLM, sino un encoder dual (imagen y texto) pensado para tareas de retrieval, clasificacion zero-shot y similitud multimodal. Por tanto, las secciones de capacidades generativas, tool calling o agentes no aplican y se indican como no disponibles.

El modelo tiene 1.586.410.610 parametros segun los safetensors publicados y el repositorio ocupa 6,3 GB. La fecha de creacion registrada es 2026-12-07. La licencia no aparece declarada en la informacion disponible, lo que constituye un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual imagen-texto, ViT con atencion tipo SigLIP, backbone "opt" con parches 16x16) |
| Parametros totales | 1.586.410.610 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto SigLIP 2 trabaja con secuencias truncadas; el valor exacto no consta en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la variante se etiqueta como "eng" y el vocabulario se trunca sobre COCO en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-giant-opt-patch16-384`: un par de encoders, uno visual basado en Vision Transformer con parches de 16x16 y resolucion de 384x384, y otro textual, entrenados con la funcion de perdida sigmoidea de SigLIP en lugar del contraste softmax de CLIP. La variante "giant" es la de mayor tamano de la familia SigLIP 2 y el sufijo "opt" hace referencia a la configuracion de backbone optimizada que Google emplea en esa gama. El modelo produce embeddings de imagen y de texto en un espacio comun, no genera tokens.

La unica modificacion respecto al modelo base es el truncado del vocabulario del tokenizer a 8192 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de COCO. Segun la model card, el tokenizer pasa el texto a minusculas, igual que en el entrenamiento original de SigLIP 2, y los textos cuyos tokens estan completamente cubiertos por el vocabulario truncado producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre el proceso de seleccion de tokens mas alla de la fuente (COCO train), ni sobre reentrenamiento adicional de los pesos de embedding tras el truncado, ni sobre el numero de tokens de entrenamiento original. Tampoco se indica si hubo ajuste fino posterior; la model card afirma que "el resto del modelo es identico a la base".

## Capacidades

- Generacion de embeddings de imagen: codifica imagenes de 384x384 en vectores utilizables para retrieval, clustering o clasificacion.
- Generacion de embeddings de texto: codifica texto en el mismo espacio latente, con tokenizer en minusculas y vocabulario reducido a 8192 tokens.
- Similitud imagen-texto: permite calcular puntuaciones de alineacion entre pares imagen-texto, base para retrieval y zero-shot.
- Clasificacion zero-shot de imagenes: mediante prompts textuales comparados contra los embeddings de imagen.
- Busqueda multimodal: indexacion y recuperacion de imagenes a partir de consultas en lenguaje natural, y viceversa.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la variante esta orientada a ingles y el vocabulario truncado sobre COCO limita aun mas la cobertura lexica.
- Capacidades especiales (thinking mode, vision generativa, audio): no disponibles; solo codificacion y similitud.

## Casos de uso

- Busqueda de imagenes por texto en un catalogo: se precalculan los embeddings de las imagenes con el encoder visual y se codifica la consulta del usuario con el encoder de texto; la similitud coseno ordena los resultados. El truncado de vocabulario no afecta al encoder de imagen, por lo que la calidad visual se mantiene.
- Etiquetado zero-shot de un dataset de imagenes: se construyen prompts por clase, se codifican y se comparan contra cada imagen para asignar la etiqueta mas probable sin entrenamiento adicional.
- Filtrado de contenido y moderacion asistida: comparar embeddings de imagenes candidatas contra embeddings de textos de referencia (descripciones de contenido no permitido) para priorizar revision humana.
- Deduplicacion y clustering de imagenes: agrupar imagenes visualmente similares usando solo el encoder de imagen, util en pipelines de curacion de datos.
- Verificacion de alineacion imagen-caption en datasets: detectar pares mal emparejados calculando la similitud entre la imagen y su descripcion, como paso de control de calidad antes de entrenar otros modelos.
- Prototipado de sistemas RAG multimodales: usar los embeddings como recuperador inicial de imagenes relevantes que luego se pasan a un modelo generativo con vision para responder preguntas.
- Evaluacion comparativa de truncado de vocabulario: el propio modelo sirve como caso de estudio para medir cuanto degrada la reduccion de vocabulario en tareas de retrieval en ingles, comparandolo contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 6,3 GB solo para pesos, mas activaciones; se recomienda al menos 8-10 GB para el par de encoders.
- En fp16/bf16: aproximadamente 3,2 GB de pesos, por lo que cabe en GPUs consumer con 8 GB o mas.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con lotes moderados.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16; en cuantizacion de 8 bits cabria en GPUs de 6 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: al ser un modelo de tipo SigLIP, es compatible con `transformers` (clase Siglip2Model / SiglipModel), con `sentence-transformers` para pipelines de embeddings y con servidores de inferencia tipo TGI o vLLM siempre que soporten la arquitectura SigLIP 2. No se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del tamano de lote y de si se ejecuta solo el encoder de imagen, solo el de texto o ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-8192-coco-train | 1.586 M | no disponible | Embeddings imagen-texto | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 (base) | 1.586 M (misma arquitectura) | no disponible | Embeddings imagen-texto | no disponible en la informacion proporcionada | Hugging Face, modelo de referencia |
| SigLIP 2 en variantes base/large/so400m | no disponible en la informacion proporcionada | no disponible | Embeddings imagen-texto | no disponible en la informacion proporcionada | Hugging Face |
| CLIP ViT-L/14 | no disponible en la informacion proporcionada | no disponible | Embeddings imagen-texto | no disponible en la informacion proporcionada | Hugging Face / OpenAI |

La comparacion directa mas relevante es contra el modelo base de Google: misma arquitectura y mismos pesos salvo el tokenizer, con la diferencia de que el derivado reduce el vocabulario a 8192 tokens en ingles. No se dispone de datos de rendimiento que permitan cuantificar la perdida o ganancia respecto al base.

## Limitaciones y advertencias

- El vocabulario truncado a 8192 tokens limita la cobertura lexica: palabras o subpalabras fuera de ese conjunto se tokenizan de forma distinta al modelo base y pueden degradar la calidad de los embeddings de texto.
- La seleccion de tokens se hizo sobre COCO train en ingles, por lo que el sesgo de dominio y de idioma es alto; el rendimiento en otros dominios o idiomas no esta caracterizado.
- El tokenizer pasa el texto a minusculas, lo que elimina informacion de capitalizacion y puede afectar a tareas sensibles a mayusculas (nombres propios, siglas, codigo).
- No se declara licencia en la informacion disponible: no se puede asumir uso comercial sin verificar los terminos del modelo base de Google y del derivado.
- El modelo no es generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; usarlo para esas tareas no es posible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud imagen-texto puede producir falsos positivos en retrieval y clasificacion zero-shot, especialmente con prompts ambiguos.
- Sesgos conocidos: los heredados del dataset de entrenamiento original de SigLIP 2 y de COCO, no documentados en esta ficha.
- Sin descargas ni likes y con model card minima: no hay evidencia de validacion por parte de la comunidad ni de reproducibilidad de los resultados del truncado.
- Fecha de creacion registrada en 2026-12-07, posterior a la mayoria de referencias publicas de SigLIP 2; conviene verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-8192-coco-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
