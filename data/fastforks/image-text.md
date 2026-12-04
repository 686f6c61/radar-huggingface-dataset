# fastforks/image-text

## Resumen

`fastforks/image-text` no es un modelo entrenado por su autor, sino una model card de distribucion que agrupa cinco variantes de codificadores conjuntos imagen-texto de terceros: tres de OpenAI CLIP (ViT-B/32, ViT-B/16 y ViT-L/14) y dos de Google SigLIP 2 (ViT-B/16 y ViT-L/16, ambos a 256 px). El repositorio no aloja pesos: la libreria `fastforks` descarga los ficheros originales desde los repositorios de los autores y verifica su integridad mediante SHA-256 declarados en el `card.toml`.

El proposito es ofrecer una interfaz unificada de embeddings multimodales para recuperacion texto-imagen, clasificacion zero-shot y reconocimiento visual de lugares. Cada variante expone `encode_image` (descriptor global unitario de L2), `encode_text` (embedding de una lista de cadenas en el mismo espacio), `zero_shot` (softmax para CLIP, sigmoid por etiqueta para SigLIP 2) y `search` (ranking por similitud coseno sobre descriptores almacenados). El producto interno entre ambos embeddings equivale a la similitud coseno imagen-texto.

Es relevante porque estandariza el acceso a dos familias de referencia en vision-lenguaje bajo dos backends (`portable` y `kernels` con CUDA) y porque explicita las licencias de cada variante, algo poco habitual en paquetes de retrieval. El tier declarado es experimental y la tarea principal es retrieval, con salida de tipo `descriptor`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (codificador de imagen ViT + codificador de texto), entrenamiento contrastivo |
| Parametros totales | No disponible (depende de la variante; CLIP ViT-B/32, B/16 y L/14; SigLIP 2 ViT-B/16 y L/16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto se trunca segun el tokenizador de cada variante; no se especifica limite) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta por variante: CLIP MIT, SigLIP 2 Apache-2.0; codigo del paquete Apache-2.0; licencia del repo `other` (`mixed-see-variant-table`) |
| Formato de pesos | CLIP B/32 y B/16 en `pytorch_model.bin`; CLIP L/14 y SigLIP 2 en `model.safetensors`; tokenizadores en `vocab.json` + `merges.txt` (CLIP) y `tokenizer.json` (SigLIP 2) |

## Arquitectura y entrenamiento

Cada variante es un modelo de dos torres con entrenamiento contrastivo: un Vision Transformer procesa la imagen y un codificador de texto procesa la consulta, y ambos proyectan a un espacio comun donde el producto interno aproxima la similitud semantica. CLIP emplea preprocesado bicubico con recorte central sobre el lado corto; SigLIP 2 reescala la imagen completa a 256 x 256. La funcion de perdida difiere en la etapa de clasificacion: CLIP aplica softmax sobre las etiquetas, mientras que SigLIP 2 aplica sigmoid independiente por etiqueta, lo que cambia el comportamiento en conjuntos de clases grandes o desbalanceados.

Los datos de entrenamiento no son propiedad de este repositorio. La model card cita WIT (WebImageText), 400 millones de pares imagen-texto recogidos de la web por OpenAI para el paper de CLIP, sin liberacion publica. Para SigLIP 2 no se detalla la composicion del dataset en la informacion disponible. No se documentan etapas de RLHF ni DPO, dado que son modelos de representacion y no generativos. La innovacion practica del paquete es la capa de verificacion por SHA-256 y la doble implementacion de kernels (`portable` y `kernels` con CUDA) para el calculo de similitudes y el top-k en GPU.

## Capacidades

- Extraccion de descriptores globales de imagen con norma L2 unitaria, aptos para indexacion y busqueda por similitud coseno.
- Embeddings de texto alineados con el espacio visual, para busqueda texto-a-imagen.
- Clasificacion zero-shot mediante `zero_shot`, con softmax (CLIP) o sigmoid por etiqueta (SigLIP 2).
- Recuperacion top-k y emparejamiento (`top_k`, `pairs`) sobre descriptores almacenados, ejecutado en GPU.
- Reconocimiento visual de lugares (visual place recognition) a partir del descriptor global.
- Verificacion de integridad de pesos descargados mediante SHA-256 declarados.
- Soporte de dos backends de ejecucion: `portable` y `kernels` (CUDA, PyTorch).
- No incluye generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente.

## Casos de uso

- Busqueda texto-a-imagen en catalogos: se indexan los descriptores de todas las imagenes del catalogo y se consulta con `encode_text` y `search` para devolver las coincidencias mas probables por similitud coseno.
- Moderacion y etiquetado zero-shot: definir un conjunto de etiquetas textuales y usar `zero_shot` para asignar probabilidades por imagen; SigLIP 2 resulta preferible cuando el numero de etiquetas es alto por su sigmoid independiente.
- Deduplicacion y near-duplicate detection: comparar descriptores de un corpus de imagenes para detectar copias o variantes con pequenas transformaciones.
- Reconocimiento visual de lugares: usar el descriptor global como firma de una ubicacion y emparejar consultas contra una base de referencias geoetiquetadas.
- Recuperacion en sistemas de gestion documental: indexar miniaturas o capturas y permitir consultas en lenguaje natural sobre el archivo visual.
- Filtrado previo en pipelines de anotacion: preclasificar imagenes por categoria antes de un modelo mas costoso, reduciendo el volumen que llega a la etapa siguiente.
- Prototipado de interfaces de busqueda visual: integrar `encode_image` en un servicio que devuelva resultados en tiempo real usando el backend CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, las variantes ViT-B (CLIP B/32, B/16, SigLIP 2 B/16) son las mas ligeras y las ViT-L (CLIP L/14, SigLIP 2 L/16) las mas pesadas; no se documentan cifras exactas.
- GPU recomendadas: no especificadas. El backend `kernels` requiere CUDA y PyTorch; el backend `portable` no exige GPU.
- Cabe en GPU de consumo: probable para las variantes ViT-B, no confirmado para ViT-L en la informacion disponible.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/image-text` (CLIP B/32, B/16, L/14) | No disponible | No disponible | Embeddings imagen-texto, retrieval, zero-shot | MIT (pesos CLIP) | Via fastforks, pesos en repos de OpenAI |
| `fastforks/image-text` (SigLIP 2 B/16, L/16) | No disponible | No disponible | Embeddings imagen-texto, retrieval, zero-shot | Apache-2.0 | Via fastforks, pesos en repos de Google |
| CLIP original (OpenAI) | No disponible | No disponible | Embeddings imagen-texto | MIT | Hugging Face, uso directo |
| SigLIP 2 original (Google) | No disponible | No disponible | Embeddings imagen-texto | Apache-2.0 | Hugging Face, uso directo |

La comparativa se limita a las variantes que agrupa el propio repositorio, ya que no se aportan datos de rendimiento frente a alternativas externas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; sin la libreria `fastforks` y acceso a los repositorios de los autores no es utilizable.
- Licencia mixta: el campo `license` del repo es `other` y la licencia real depende de cada variante (MIT para CLIP, Apache-2.0 para SigLIP 2); hay que revisar la tabla de variantes antes de cualquier uso comercial.
- Los datos de entrenamiento (WIT, 400M pares de OpenAI) no son publicos, lo que impide auditar sesgos de origen.
- Riesgo de sesgo en el espacio de embeddings: CLIP y SigLIP 2 heredan sesgos de los datos web en la asociacion imagen-texto.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; no admite tool calling ni flujo de agente.
- El descriptor es global, sin regiones ni localizacion de objetos; para tareas de deteccion o segmentacion no es adecuado.
- El tier declarado es experimental, lo que desaconseja su uso en produccion sin validacion previa.
- No se documentan idiomas soportados ni limites de contexto, lo que dificulta garantizar comportamiento multilingue.
- El preprocesado difiere entre familias (recorte central en CLIP frente a reescalado completo en SigLIP 2), lo que puede alterar resultados al cambiar de variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/image-text
- Codigo de la libreria: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Configuracion de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/image_text/card.toml
- Codigo original de Transformers: https://github.com/huggingface/transformers
- Pesos CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Pesos CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- Pesos CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Pesos SigLIP 2 ViT-B/16 256: https://huggingface.co/google/siglip2-base-patch16-256
- Pesos SigLIP 2 ViT-L/16 256: https://huggingface.co/google/siglip2-large-patch16-256
- Licencia de referencia CLIP: https://github.com/openai/CLIP/blob/d05afc436d78f1c48dc0dbf8e5980a9d471f35f6/LICENSE
