# kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K

## Resumen

CLIP-ViT-B-32-laion2B-s34B-b79K es un modelo de vision-lenguaje desarrollado originalmente por LAION mediante OpenCLIP, reempaquetado por kjarni-ai para su uso con la libreria nativa Kjarni. El modelo proyecta imagenes y descripciones textuales en un mismo espacio de embeddings, lo que permite busqueda de imagenes por descripcion en lenguaje natural y clasificacion zero-shot. Se trata de la version ViT-B/32 de CLIP, con aproximadamente 151 millones de parametros y un tamano de repositorio de 0,6 GB.

La relevancia de este reempaquetado reside en su modo de ejecucion: funciona desde una libreria nativa sin necesidad de runtime de Python, PyTorch, ONNX Runtime ni servidor, con bindings para Python, Rust, C#, C++ y Go. Esto lo hace adecuado para aplicaciones de escritorio, herramientas ofimaticas o entornos embebidos donde desplegar un stack de deep learning completo resulta inviable.

Los pesos, la configuracion, el preprocesador y el tokenizer son identicos byte a byte a los del modelo original de LAION en la revision `1a25a446712ba5ee05982a381eed697ef9b435cf`; la unica diferencia es el README y la omision de las copias OpenCLIP y PyTorch de los pesos. Alcanza un 66,6 % de precision top-1 zero-shot en ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (transformer de vision + encoder de texto) |
| Parametros totales | 151.277.439 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (limite estandar del encoder de texto CLIP) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | ingles (las descripciones funcionan mejor en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Dimension del embedding | no disponible |
| Resolucion de imagen de entrada | no disponible (procesador original de CLIP) |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

CLIP combina un encoder de vision basado en Vision Transformer (ViT-B/32, con parches de 32x32) y un encoder de texto transformer, entrenados de forma contrastiva para alinear pares imagen-texto en un espacio comun de embeddings. El modelo fue entrenado por LAION con OpenCLIP sobre LAION-2B, la parte en ingles de LAION-5B, compuesta por dos mil millones de pares imagen-descripcion extraidos de la web.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de texto procesados, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor remite a la model card original de LAION para datos de entrenamiento, evaluacion, limitaciones y sesgos. La innovacion del reempaquetado es de ingenieria de despliegue: inferencia nativa sin dependencias de Python ni frameworks de deep learning, con embeddings cuya similitud coseno supera 0,9999 respecto a los de transformers, sin diferencias por elemento superiores a 0,001.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio vectorial comun.
- Busqueda de imagenes por descripcion en lenguaje natural (text-to-image retrieval).
- Clasificacion zero-shot de imagenes mediante etiquetas textuales.
- Indexacion incremental de directorios: al reindexar solo se embeben archivos nuevos o modificados.
- Persistencia de indices entre ejecuciones mediante `save` y `load`.
- Lectura de imagenes JPEG y PNG, con redimensionado y recorte segun el procesador original.
- Soporte multi-lenguaje de integracion: Python, Rust, C#, C++23 y Go.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre; es exclusivamente un modelo de representacion (embedding).

## Casos de uso

- Busqueda en fototecas personales: indexar un directorio de fotos y recuperar imagenes describiendo su contenido en ingles (por ejemplo, "a red car"), con puntuaciones de similitud coseno para ordenar resultados.
- Organizacion automatica de archivos multimedia: clasificar imagenes en categorias predefinidas mediante zero-shot, sin entrenar un clasificador especifico por dominio.
- Aplicaciones de escritorio offline: integrar busqueda visual en herramientas nativas (C#, C++, Rust, Go) sin empaquetar Python ni PyTorch, reduciendo el tamano del instalador y los requisitos de runtime.
- Moderacion y filtrado de contenido: comparar embeddings de imagenes subidas contra descripciones de categorias prohibidas para un primer cribado automatico.
- Sistemas de recomendacion visual: generar embeddings de catalogo y de consultas textuales del usuario para recuperar productos similares por similitud vectorial.
- Investigacion en vision-lenguaje: usar el modelo como baseline reproducible de CLIP ViT-B/32 con pesos verificados byte a byte frente al original de LAION.
- Herramientas de accesibilidad: permitir a usuarios describir verbalmente una imagen que buscan dentro de una coleccion local, ejecutandose en el propio dispositivo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ImageNet-1k zero-shot top-1 | 66,6 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o generacion, dado que el modelo no realiza esas tareas. Tampoco se proporcionan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 151 millones de parametros y pesos de 0,6 GB, la huella es reducida y cabe en GPUs de consumo, aunque la model card no detalla el backend de computo de Kjarni.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente en terminos de memoria.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,6 GB; no confirmado en la documentacion proporcionada.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Notas |
|---|---|---|---|---|
| kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K | 151 M | 77 tokens | MIT | Reempaquetado nativo de Kjarni; pesos identicos al original |
| laion/CLIP-ViT-B-32-laion2B-s34B-b79K | 151 M | 77 tokens | MIT | Modelo original; requiere stack Python/PyTorch u OpenCLIP |
| Otros CLIP ViT-B/32 (variantes) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo original de LAION, del que este es copia exacta de pesos. No se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: LAION recomienda precaucion en usos desplegados; la model card original explica los motivos (sesgos y riesgos).
- Sesgos conocidos: al entrenarse sobre pares imagen-texto extraidos de la web, hereda sesgos sociales y culturales del dataset LAION-2B; no se detallan en la informacion disponible.
- Riesgo de alucinacion: no aplica a generacion de texto, pero la recuperacion puede devolver resultados poco relevantes; las puntuaciones de similitud coseno son bajas incluso para buenas coincidencias, por lo que solo importa su orden relativo.
- Limitacion de idioma: las descripciones funcionan mejor en ingles; el rendimiento en castellano no esta documentado.
- Limitacion de contexto: el encoder de texto tiene un limite de 77 tokens, insuficiente para descripciones largas.
- Licencia MIT: permite uso comercial, pero el autor declara que Kjarni y este alojamiento no estan afiliados ni respaldados por LAION.
- Dependencia del ecosistema Kjarni: aunque los pesos son estandar, el uso documentado esta ligado a la libreria Kjarni; fuera de ella habria que usar el modelo original de LAION.
- Sin datos de cuantizacion ni de backend de computo, lo que dificulta planificar el despliegue en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K
- Modelo original de LAION: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
