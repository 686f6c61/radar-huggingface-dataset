# MarBad/metaclip-2-worldwide-b16-384-eng-18158-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-18158-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-b16-384, el modelo de vision-lenguaje de Meta basado en CLIP con arquitectura ViT-B/16 y resolucion de entrada 384x384. La modificacion consiste en un recorte del vocabulario del tokenizador de texto: se conservan 18.158 tokens seleccionados a partir de su frecuencia de aparicion en el split de entrenamiento de Flickr30k, descartando el resto. El resto de pesos del modelo permanece identico al original.

El objetivo declarado es reducir el coste computacional y de memoria asociado a la torre de texto y a la capa de proyeccion de embeddings de tokens, manteniendo la calidad para textos cuyo vocabulario quede cubierto. Segun la model card, los textos integramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, de modo que la degradacion solo aparece con tokens fuera del conjunto conservado.

El modelo tiene 133.912.576 parametros en formato safetensors y un repositorio de aproximadamente 0,5 GB. Es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni licencia especificada, lo que limita su uso en produccion sin una verificacion previa de los terminos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (vision transformer) con torre de texto tipo CLIP, base facebook/metaclip-2-worldwide-b16-384 |
| Parametros totales | 133.912.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del limite de tokens de la torre de texto del modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible; el recorte de vocabulario se calculo sobre Flickr30k-train en ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 Worldwide en configuracion B/16 a 384 pixeles: un vision transformer de 12 capas y dimension oculta 768 para imagenes, emparejado con un transformer de texto de 12 capas y 512 de dimension, entrenado con objetivo contrastivo imagen-texto. El prefijo "worldwide" indica que el modelo base se entreno con datos multilingues a escala global, aunque esta ficha no dispone de los detalles exactos de composicion del dataset ni del numero de pares imagen-texto del entrenamiento original.

La intervencion de MarBad no reentrena el modelo: aplica un recorte de vocabulario (vocabulary trimming) sobre el tokenizador, conservando 18.158 tokens elegidos por su presencia en el split de entrenamiento de Flickr30k (categoria "all"). La capa de embeddings de tokens se reduce en consecuencia, mientras que el resto de pesos se mantiene identico. La model card afirma que la equivalencia de vectores es exacta para textos cubiertos por el vocabulario recortado. No se documentan pasos de RLHF, DPO ni fine-tuning adicional sobre pares imagen-texto.

## Capacidades

- Representaciones conjuntas imagen-texto para busqueda y recuperacion multimodal (texto a imagen e imagen a texto).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Calculo de similitud coseno entre embeddings de imagen y de texto.
- Procesamiento de imagenes a 384x384 pixeles con parcheado 16x16.
- Cobertura de vocabulario limitada a los 18.158 tokens conservados; los tokens fuera de ese conjunto no pueden representarse correctamente.
- Soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto libre, vision generativa y audio: no disponible (el modelo es exclusivamente contrastivo, no generativo).

## Casos de uso

- Recuperacion multimodal en dominios acotados: indexar un corpus de imagenes y consultas en ingles cuyo vocabulario quede dentro de los 18.158 tokens conservados, obteniendo embeddings equivalentes al modelo base con una torre de texto mas ligera.
- Clasificacion zero-shot de imagenes en pipelines de moderacion o etiquetado: usar prompts cortos y frecuentes en ingles, que previsiblemente caen dentro del vocabulario recortado, para asignar categorias sin entrenamiento supervisado.
- Filtrado y deduplicacion de datasets imagen-texto: calcular similitudes entre pares para descartar muestras de baja calidad o duplicadas, aprovechando la reduccion de memoria en la torre de texto.
- Prototipado de buscadores visuales en entornos con recursos limitados: el recorte de vocabulario reduce el tamano de la capa de embeddings y acelera la codificacion de texto en CPUs o GPUs de gama baja.
- Experimentos academicos sobre compression de vocabulario: servir como linea base para medir la perdida de calidad al recortar el tokenizador frente al modelo original de Meta.
- Sistemas de recomendacion visual basados en descripciones cortas: emparejar imagenes de catalogo con titulos breves en ingles, un escenario donde el vocabulario efectivo suele ser reducido.
- Evaluacion comparativa de robustez: contrastar los embeddings de este derivado con los del modelo base para cuantificar el impacto del recorte en tareas de recuperacion sobre Flickr30k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara equivalencia exacta de vectores para textos cubiertos por el vocabulario recortado, sin cifras de Recall@K, MMLU ni metricas de recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los 133,9 millones de parametros; en fp16 aproximadamente 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100; el cuello de botella real es el procesamiento de imagenes a 384x384, no el tamano del modelo.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con el modelo base facebook/metaclip-2-worldwide-b16-384 y sustitucion del tokenizador por el recortado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-18158-flickr30k-train | 133,9 M | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-b16-384 | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-B/32 de OpenAI | no disponible en esta ficha | no disponible | no disponible | Hugging Face / repositorio OpenAI |
| SigLIP Base de Google | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

La comparacion cuantitativa con CLIP y SigLIP no puede completarse porque esta ficha no dispone de sus recuentos de parametros ni de resultados de benchmarks verificados en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la representacion de cualquier texto con tokens fuera de los 18.158 conservados; no es un sustituto general del modelo base.
- El vocabulario se selecciono sobre Flickr30k-train en ingles, por lo que el sesgo hacia ese dominio y ese idioma es estructural; el rendimiento en otros idiomas o dominios puede caer de forma no documentada.
- No hay licencia declarada en el repositorio; el uso comercial exige verificar los terminos del modelo base de Meta y del dataset Flickr30k.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente de la equivalencia de embeddings declarada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en recuperacion cuando el texto de consulta usa vocabulario no cubierto.
- No se documentan sesgos demograficos, geograficos ni culturales especificos de este derivado; deben asumirse los del modelo base MetaCLIP 2 Worldwide.
- El modelo no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier caso de uso que requiera generacion debe combinarse con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
