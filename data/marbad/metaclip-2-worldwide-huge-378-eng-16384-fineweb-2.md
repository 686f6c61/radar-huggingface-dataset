# MarBad/metaclip-2-worldwide-huge-378-eng-16384-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-16384-fineweb-2 es un derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado dentro de la familia MetaCLIP 2. La intervencion del autor consiste en un recorte de vocabulario (vocabulary trimming): se conservan 16.384 tokens del tokenizador original, seleccionados a partir de su frecuencia en el corpus fineweb-2 para el idioma ingles, y se descartan el resto. El resto de los pesos, segun la model card, permanece identico al modelo base.

El modelo cuenta con 952.898.304 parametros (algo menos de mil millones) y un repositorio de 3,8 GB en formato safetensors. Es un modelo de tipo CLIP, es decir, un par de codificadores (imagen y texto) entrenados con objetivo contrastivo, no un modelo generativo de lenguaje. Su utilidad principal es la alineacion entre embeddings de imagen y de texto para tareas de recuperacion, clasificacion zero-shot y filtrado multimodal.

La relevancia de esta variante es practica: al reducir el vocabulario a 16.384 tokens se disminuye el tamano de la matriz de embeddings de texto y se acelera la tokenizacion en dominios donde el vocabulario completo es innecesario. La model card advierte de una propiedad importante: los textos cuyos tokens quedan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (codificador de imagen + codificador de texto) basado en MetaCLIP 2 |
| Parametros totales | 952.898.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte de vocabulario se calculo sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 worldwide huge 378: un modelo contrastivo de dos torres en el que un codificador visual procesa imagenes (la variante "378" hace referencia a la resolucion de entrada de 378 pixeles, segun la nomenclatura de la familia) y un codificador de texto procesa las descripciones. Ambos se proyectan a un espacio comun donde se optimiza la similitud coseno entre pares imagen-texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

La modificacion de este repositorio es exclusivamente de tokenizacion: se parte del vocabulario del modelo base y se retienen 16.384 tokens considerados relevantes segun su mineria en fineweb-2 para ingles. No se indica que se haya realizado reentrenamiento, fine-tuning adicional ni ajuste de los pesos de las torres; la model card afirma que el resto del modelo es identico a la base. Esto implica que la matriz de embeddings de texto queda reducida y que los identificadores de token cambian respecto al original, por lo que el tokenizador debe usarse conjuntamente con estos pesos y no con los del modelo base.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido para tareas de similitud.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Filtrado y deduplicacion de datasets multimodales por similitud semantica.
- Tokenizacion reducida a 16.384 tokens para el dominio ingles de fineweb-2, con menor huella en la matriz de embeddings de texto.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y multi-step reasoning: no disponible (no aplica).
- Capacidades multilingues: no disponibles; el recorte de vocabulario se calculo sobre ingles.
- Capacidades especiales (vision, audio, thinking mode): vision si (codificador de imagen); audio y thinking mode no disponibles.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan los embeddings visuales de las imagenes y se consultan con embeddings de texto; el modelo es adecuado porque su espacio contrastivo esta optimizado para la similitud entre modalidades.
- Clasificacion zero-shot de imagenes en produccion: se definen etiquetas como prompts de texto y se asigna la clase con mayor similitud, sin necesidad de entrenar un clasificador especifico.
- Curacion de datasets multimodales: se calcula la similitud entre pares imagen-texto para descartar pares mal alineados o duplicados antes del entrenamiento de otros modelos.
- Moderacion y filtrado de contenido visual: se comparan embeddings de imagenes con descripciones de categorias prohibidas para marcar candidatos a revision.
- Sistemas de recomendacion visual: se generan embeddings de productos e imagenes de usuario para recuperar articulos visualmente o semanticamente proximos.
- Etiquetado automatico de imagenes a gran escala: se asigna a cada imagen la descripcion textual mas proxima de un vocabulario controlado, aprovechando la reduccion de vocabulario para agilizar la tokenizacion en textos en ingles.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de menos de mil millones de parametros y con embeddings de texto recortados, el coste de despliegue es menor que el de variantes mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,8 GB solo para pesos, mas activaciones y buffers; en fp16/bf16 se reduce a unos 1,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con margen; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090, siempre en fp16 o con cuantizacion.
- Opciones de despliegue: al ser un modelo CLIP con safetensors, se puede cargar con la libreria transformers (clase de modelo CLIP correspondiente) o con open_clip si el tokenizador recortado se integra correctamente; no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-16384-fineweb-2 | 952.898.304 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | aproximadamente 428 millones | 77 tokens de texto | licencia MIT (segun publicacion original) | Hugging Face, open_clip |
| SigLIP (variantes base/large) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

La comparacion con alternativas se limita a datos generales de categoria; no se dispone de resultados de benchmark de este derivado que permitan una comparacion cuantitativa con CLIP ViT-L/14 ni con SigLIP.

## Limitaciones y advertencias

- El recorte de vocabulario altera los identificadores de token: los textos que contengan tokens eliminados no se tokenizaran igual que en el modelo base y sus embeddings no coincidiran con los de la base.
- La model card solo garantiza identidad de vectores para textos completamente cubiertos por el vocabulario recortado; fuera de ese caso el comportamiento puede degradarse.
- El vocabulario se selecciono sobre fineweb-2 en ingles, por lo que el rendimiento en otros idiomas puede verse afectado de forma no documentada.
- No es un modelo generativo; no debe usarse para tareas de generacion de texto, codigo o razonamiento.
- Riesgo de sesgos inhererentes a los datos de entrenamiento del modelo base (imagenes y textos de internet), no evaluado en este derivado.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de falsos positivos en similitud cuando las distribuciones de imagen o texto se alejan de las del entrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre cuantizaciones soportadas ni sobre el pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
