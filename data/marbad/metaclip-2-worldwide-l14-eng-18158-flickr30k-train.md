# MarBad/metaclip-2-worldwide-l14-eng-18158-flickr30k-train

## Resumen

`MarBad/metaclip-2-worldwide-l14-eng-18158-flickr30k-train` es un derivado de `facebook/metaclip-2-worldwide-l14`, el modelo de vision-lenguaje contrastivo (CLIP) de Meta AI presentado en 2024 dentro de la familia MetaCLIP 2. La unica modificacion respecto al modelo base es un recorte del vocabulario del tokenizador de texto: se conservan 18.158 tokens seleccionados a partir del corpus Flickr30k-train (objetivo "all"), eliminando el resto del vocabulario original. La torre de vision y el resto de pesos son identicos al modelo base.

El modelo resultante mantiene la arquitectura ViT-L/14 para imagenes y un transformer de texto, con unos 403,6 millones de parametros totales almacenados en safetensors (1,6 GB de repositorio). Su proposito es reducir el tamano del embedding de tokens y acelerar la tokenizacion en pipelines de recuperacion imagen-texto donde el dominio linguistico esta acotado al ingles y a vocabulario frecuente en descripciones visuales.

Es relevante para desarrolladores que despliegan CLIP en produccion con requisitos estrictos de memoria o latencia y cuyo corpus de consultas esta dominado por un subconjunto cerrado de terminos. Al ser un fine-tune de vocabulario, los textos cuyos tokens estan completamente cubiertos producen exactamente los mismos vectores que el modelo base, lo que permite sustituirlo de forma casi transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-L/14 para vision + transformer de texto), derivado de MetaCLIP 2 |
| Parametros totales | 403.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el nombre del modelo sugiere ingles, "eng", pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/metaclip-2-worldwide-l14`: un codificador de imagen ViT-L/14 y un codificador de texto transformer entrenados con objetivo contrastivo para alinear pares imagen-texto. MetaCLIP 2 se entrena sobre datos web a escala con curacion de datos basada en un vocabulario de referencia, lo que produce un alineamiento multilingue mas robusto que CLIP original; el modelo base "worldwide" esta disenado para cubrir multiples idiomas.

La intervencion de `MarBad` no reentrena los pesos: aplica *vocabulary trimming*. Se calcula la frecuencia de tokens sobre el split de entrenamiento de Flickr30k (objetivo "all") y se retienen 18.158 tokens, eliminando el resto del vocabulario del tokenizador y las filas correspondientes de la matriz de embeddings de texto. Segun la model card, los textos cuyos tokens quedan completamente cubiertos producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre volumen de entrenamiento adicional, RLHF ni innovaciones de decodificacion.

## Capacidades

- Recuperacion imagen-texto (image-text retrieval) mediante similitud coseno en espacio compartido.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Generacion de embeddings de imagen y de texto para busqueda semantica multimodal.
- Filtrado y deduplicacion de datasets imagen-texto por similitud.
- Tokenizacion restringida a un vocabulario de 18.158 tokens; los textos con tokens fuera de ese conjunto no se representan fielmente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; el sufijo "eng" sugiere orientacion al ingles.
- Capacidades especiales (thinking mode, vision generativa, audio): no disponible.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar imagenes con el codificador visual y consultar con texto en ingles; el vocabulario reducido acelera la tokenizacion de consultas frecuentes y reduce el embedding de tokens.
- Moderacion de contenido asistida: calcular similitud entre imagenes subidas y un conjunto de prompts de referencia; el recorte de vocabulario mantiene los vectores identicos para textos cubiertos.
- Deduplicacion de datasets de imagenes con caption en ingles: comparar embeddings de imagen entre pares para detectar duplicados; el modelo es ligero (403 M parametros) y cabe en una sola GPU consumer.
- Clasificacion zero-shot en pipelines de etiquetado: asignar categorias a imagenes sin entrenamiento supervisado usando etiquetas de vocabulario frecuente.
- Recuperacion en aplicaciones de archivo multimedia: buscar fotos por descripcion textual en ingles con baja latencia gracias al vocabulario reducido.
- Baseline de investigacion en vision-lenguaje: punto de partida para experimentos de recorte de vocabulario y estudios de ablacion sobre el impacto del tokenizador en retrieval.
- Filtrado de pares imagen-texto en crawling web: puntuar la relevancia de captions para descartar pares ruidosos antes de entrenar modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB para los pesos (403,6 M parametros x 2 bytes) mas activaciones y buffers; en la practica 2-4 GB segun tamano de lote y resolucion de imagen.
- VRAM estimada en fp32: aproximadamente 1,6 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son suficientes y sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TensorRT, vLLM (soporte CLIP limitado), llama.cpp no aplica (no es un modelo de lenguaje generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `MarBad/metaclip-2-worldwide-l14-eng-18158-flickr30k-train` | 403,6 M | no disponible | no disponible | Hugging Face (0 descargas) |
| `facebook/metaclip-2-worldwide-l14` (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | ~428 M | 77 tokens de texto | MIT (pesos) | Hugging Face / OpenAI |
| SigLIP ViT-L/16 | ~878 M (variante base) | no disponible | Apache 2.0 (segun variante) | Hugging Face |

La comparativa con alternativas concretas no esta documentada por el autor; los datos de las filas de modelos ajenos son orientativos y no provienen de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- El vocabulario recortado a 18.158 tokens implica que textos con terminos fuera de ese conjunto no se representan correctamente; el rendimiento en dominios distintos de Flickr30k-train puede degradarse sin aviso.
- La model card solo garantiza equivalencia exacta de vectores para textos completamente cubiertos por el vocabulario; el resto de casos no esta caracterizado.
- No hay informacion sobre sesgos; al derivar de un modelo entrenado con datos web, es probable que herede sesgos de genero, raza y cultura, pero no se documentan.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto libre), pero la similitud coseno puede producir falsos positivos en retrieval.
- Licencia no declarada: no se puede confirmar si permite uso comercial; debe verificarse con el autor y con la licencia del modelo base `facebook/metaclip-2-worldwide-l14`.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de validacion externa ni de uso en produccion.
- Idiomas soportados no declarados; el sufijo "eng" sugiere que el vocabulario recortado esta orientado al ingles.
- Al ser un fine-tune de tokenizador, cualquier pipeline que dependa del vocabulario completo del modelo base fallara o producira resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
