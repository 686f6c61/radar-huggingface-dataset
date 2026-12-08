# MarBad/metaclip-2-worldwide-l14-eng-4096-flickr30k-train

## Resumen

Este modelo es un fine-tune derivado de `facebook/metaclip-2-worldwide-l14`, el modelo de vision-lenguaje de Meta basado en CLIP con arquitectura ViT-L/14 y entrenamiento a escala mundial. El autor, MarBad, ha aplicado una tecnica de poda de vocabulario (vocabulary trimming) sobre el tokenizador de texto, reduciendo el vocabulario a los 4.096 tokens mas frecuentes presentes en el split de entrenamiento de flickr30k, con el objetivo de aligerar la cabeza de embeddings de texto y acelerar la inferencia sin alterar el resto de pesos.

El modelo conserva intacta la torre de vision y el resto de la arquitectura del modelo base; solo se modifica la matriz de embeddings del tokenizador de texto. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo original, lo que lo hace util como sustituto directo en tareas de recuperacion y clasificacion de imagenes cuando el dominio linguistico se limita al ingles y a vocabulario comun.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin pipeline asignado. Su relevancia es acotada: sirve como ejemplo de tecnica de compresion de vocabulario aplicada a CLIP, pero no cuenta con validacion publica de rendimiento ni con documentacion de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (vision) + transformer de texto, base MetaCLIP 2 |
| Parametros totales | 392.816.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (vocabulario reducido a tokens de flickr30k-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 1,6 GB |
| Modelo base | facebook/metaclip-2-worldwide-l14 |
| Vocabulario de texto | 4.096 tokens (frente al original de MetaCLIP 2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 en su variante worldwide L/14: un codificador de vision ViT-L/14 y un codificador de texto transformer que se alinean mediante contraste imagen-texto. El modelo base fue entrenado por Meta con datos multilingues a escala mundial; este derivado no reentrena la torre de vision ni el codificador de texto, sino que unicamente sustituye el vocabulario del tokenizador por un subconjunto de 4.096 tokens seleccionados a partir de las frecuencias observadas en el split de entrenamiento de flickr30k.

La innovacion tecnica es el vocabulary trimming: se eliminan los tokens del vocabulario original que no aparecen en el corpus de referencia, reduciendo el tamano de la matriz de embeddings de texto y, con ello, el coste de la cabeza de texto. La model card afirma que los textos cuyos tokens quedan completamente cubiertos por el vocabulario reducido generan exactamente los mismos embeddings que el modelo base; no se documenta el proceso de seleccion de tokens, el numero de tokens descartados ni si hubo reentrenamiento o ajuste fino adicional. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para recuperacion y similitud semantica.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval), heredada del modelo base.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Procesamiento de texto en ingles con vocabulario comun, limitado a los 4.096 tokens retenidos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Recuperacion de imagenes por descripcion textual en ingles: se codifican las imagenes con la torre de vision y las consultas con la torre de texto podada; util para buscadores internos de fotografia o catalogos de producto donde el vocabulario de consulta es comun.
- Clasificacion zero-shot de imagenes: se construyen prompts con etiquetas de clase en ingles y se compara la similitud con el embedding de la imagen; adecuado para prototipado rapido de clasificadores sin datos etiquetados.
- Filtrado y deduplicacion de datasets multimodales: se calculan embeddings de pares imagen-texto para detectar duplicados o pares mal alineados antes de entrenar otros modelos.
- Moderacion de contenido asistida: se compara la similitud entre imagenes candidatas y descripciones de politicas en ingles para priorizar revision humana.
- Indexacion semantica de archivos multimedia: se generan embeddings para un motor de busqueda vectorial (FAISS, Milvus) sobre bibliotecas de imagenes con metadatos en ingles.
- Experimentacion academica sobre compresion de vocabulario: sirve como punto de partida para estudiar el impacto del vocabulary trimming en tareas de recuperacion, dado que el resto de pesos es identico al modelo base.
- Evaluacion comparativa de robustez linguistica: al limitar el vocabulario, permite medir la degradacion en consultas con tokens fuera del subconjunto retenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,6 GB solo para pesos, mas activaciones y buffers; el repo ocupa 1,6 GB en safetensors.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para lotes grandes se recomienda A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4 GB o mas.
- Opciones de despliegue: al no haber variantes GGUF publicadas, el despliegue directo seria con `transformers`, `open_clip` o `timm` cargando los safetensors; para servicio en produccion se puede envolver en TorchServe o un servidor FastAPI propio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-4096-flickr30k-train | 392.816.896 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-l14 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base oficial) |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens de texto | MIT (pesos abiertos) | Hugging Face, open_clip |
| SigLIP ViT-L/16 | ~878 M (variante base) | no disponible | Apache 2.0 (segun variante) | Hugging Face |

La comparativa con CLIP y SigLIP es orientativa por categoria (modelos de alineacion imagen-texto de escala similar); no se dispone de resultados de benchmarks de este derivado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El vocabulario reducido a 4.096 tokens implica que cualquier texto con tokens fuera de ese subconjunto puede degradar la calidad del embedding de texto; no se documenta el comportamiento en ese caso.
- El modelo esta pensado para ingles y para el dominio de flickr30k-train; su uso en otros idiomas o dominios no esta validado.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; hay que contactar con el autor o consultar la licencia del modelo base.
- No hay resultados de benchmarks ni evaluaciones publicas que respalden el rendimiento.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- Riesgo de sesgos heredados del modelo base MetaCLIP 2, no documentados en esta ficha.
- Riesgo de alucinacion en la generacion de descripciones si se usa como modelo generativo; en realidad es un modelo de embeddings, no un generador de texto libre.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la consulta, lo que sugiere un posible error en los metadatos del repositorio.
- No se documenta soporte para tool calling, agentes ni contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
