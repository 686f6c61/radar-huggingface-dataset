# data-archetype/tinylatcap

## Resumen

TinyLatCap es un modelo de generacion de descripciones de imagenes (image captioning) desarrollado por data-archetype. Se trata de un adaptador multimodal que combina un codificador latente de vision (dinac3_96, un autoencoder semantico de parches de 16x16 alineado con DINOv3) con el modelo de lenguaje Qwen3-0.6B-Base congelado, al que se anaden un vision tower, bloques de atencion cruzada con compuertas y adaptadores de bajo rango (174M parametros entrenados).

El modelo destaca por su eficiencia: procesa imagenes a traves de atencion cruzada, por lo que una imagen de 1024 pixeles no consume contexto adicional, y alcanza unas 30 imagenes por segundo en una unica RTX 4090 con lotes de 128. Genera tanto descripciones en lenguaje natural como layouts JSON con regiones delimitadas por cajas y el texto leido en la imagen.

Es relevante ahora porque demuestra que es posible entrenar un captioner competitivo de forma independiente con una sola GPU sobre unos 25 millones de pares imagen-texto, y porque su huella de memoria (1,5 GiB de pesos, picos de unos 2,9 GiB por caption) lo hace viable en GPUs muy modestas para etiquetado, indexacion y pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal sobre Qwen3-0.6B-Base congelado: vision tower + bloques de atencion cruzada con compuertas + LoRA |
| Parametros totales | 174M entrenados (adaptador) sobre Qwen3-0.6B-Base congelado; el recuento de parametros del Hub no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la imagen se lee por atencion cruzada y no consume contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (solo captions en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, config.json, release.json) |

## Arquitectura y entrenamiento

TinyLatCap mantiene Qwen3-0.6B-Base sin modificar y le anade un vision tower que consume los latentes producidos por el encoder de dinac3_96, un autoencoder semantico de parches de 16x16 cuyos canales alineados con DINOv3 ya organizan objetos y escenas. Sobre el modelo de lenguaje se insertan bloques de atencion cruzada con compuertas y adaptadores de bajo rango, sumando 174M parametros entrenados. La imagen se lee mediante atencion cruzada, de modo que su resolucion no incrementa la longitud de contexto; imagenes de distinto tamano se decodifican en paralelo y las filas que terminan un caption se rellenan inmediatamente con la siguiente imagen.

El entrenamiento se realizo en una sola GPU sobre un dataset de aproximadamente 25 millones de pares imagen-caption, con captions y layouts generados por modelos de vision de gran tamano altamente valorados. La version actual (1.0) corresponde al paso 210.860 de preentrenamiento (54,0M imagenes vistas, 100% del plan) seguido de dos epocas de entrenamiento por preferencias RLHF-V (1.494 pasos). El paquete incluye `tinylatcap.training` con el paso interno de entrenamiento (packing, perdida Triton fusionada y configuracion del optimizador Dion) para fine-tuning en entrenadores propios.

## Capacidades

- Generacion de descripciones de imagenes en lenguaje natural en ingles.
- Generacion de layouts JSON con resumen, regiones con cajas delimitadoras y texto leido en la imagen.
- Procesamiento por lotes con decodificacion paralela de imagenes de distinto tamano.
- Lectura de texto en imagenes (OCR aproximado integrado en el layout).
- Comprension de escenas y objetos gracias a los canales alineados con DINOv3 del autoencoder latente.
- No soporta tool calling, function calling ni razonamiento multi-paso como tales; es un modelo especializado de image-to-text.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- Etiquetado de grandes colecciones de imagenes y datasets de entrenamiento: el modelo procesa lotes de 128 imagenes a unas 30 imagenes por segundo en una RTX 4090, lo que permite generar captions y tags para corpus de millones de imagenes en horas.
- Indexacion y busqueda de fototecas locales: los captions y layouts JSON generados alimentan indices de texto para busqueda semantica sobre bibliotecas personales o corporativas sin salir del equipo.
- Primeros borradores rapidos para revision humana o de un modelo mayor: un caption de 0,49 s por imagen sirve como preetiquetado que un revisor o un VLM mas grande verifica y corrige.
- Comprension de imagenes en agentes locales y pipelines pequenos: con 1,5 GiB de pesos y picos de 2,9 GiB, cabe en GPUs modestas junto a otros componentes de un agente.
- Extraccion de texto y estructura de documentos escaneados: el formato LAYOUT_JSON devuelve regiones con cajas y el texto contenido, util para digitalizar formularios o carteles con tolerancia a errores.
- Enriquecimiento de metadatos en pipelines de datos de vision: los layouts con cajas y texto permiten anotar regiones para tareas posteriores de deteccion o generacion aumentada por recuperacion.
- Prototipado de producto en hardware limitado: la compilacion con `compile=False` (unas tres veces mas lenta) permite ejecutar en entornos sin cache de compilacion, y el modelo completo cabe en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad y memoria en RTX 4090 (release 0.2, compilado; captions simples de unos 100 tokens, layouts de unos 790):

| Escenario | Plain caption | Layout JSON |
|---|---|---|
| Una imagen (`caption`) | 0,49 s | 3,9 s |
| Una imagen, eager (`compile=False`) | 1,6 s | 12,9 s |
| Lote de 32 | 22,5 imagenes/s, 3,6 GiB | 4,1 imagenes/s, 7,1 GiB |
| Lote de 64 | 27,5 imagenes/s, 5,7 GiB | 5,9 imagenes/s, 10,7 GiB |
| Lote de 128 | 30,2 imagenes/s, 9,9 GiB | no disponible |

## Requisitos de hardware

- Pesos: 1,5 GiB de memoria GPU (incluye Qwen3-0.6B, 1,1 GiB, y el encoder latente).
- Pico de memoria por caption: aproximadamente 2,9 GiB; por lotes, de 3,6 GiB (lote 32, caption simple) a 10,7 GiB (lote 64, layout JSON).
- GPU recomendada: RTX 4090 para las cifras publicadas; el modelo cabe en GPUs consumer muy modestas por su huella de 1,5 GiB de pesos.
- Solo GPUs CUDA; no hay soporte documentado para CPU ni otras aceleradoras.
- Despliegue: paquete Python `tinylatcap` con `TinyLatCap.from_pretrained`; requiere Linux, Python 3.12 y PyTorch 2.13 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,49 s por imagen en caption simple y 3,9 s en layout JSON en RTX 4090 compilado; la primera compilacion tarda unos 65 s (22 s con cache caliente).
- Throughput: hasta 30,2 imagenes/s en lotes de 128 para captions simples.
- Para trabajos por lotes largos conviene fijar `max_new_tokens`, ya que la cache de cada fila crece hasta el caption mas largo en vuelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen3-0.6B-Base (Apache 2.0, 0,6B parametros) y en el autoencoder dinac3_96 del mismo autor; no se conocen alternativas comparables documentadas en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte de texto mal leido, nombres incorrectos de obras, modelos y personas, y detalles inventados.
- Solo genera captions en ingles.
- Solo funciona en GPUs CUDA.
- Las imagenes menores que el tamano minimo admitido no estan soportadas (la model card corta la frase en ese punto).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Qwen3-0.6B-Base y dinac3_96 se descargan aparte en commits fijados y tienen sus propias licencias.
- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- En produccion conviene fijar `max_new_tokens` en lotes largos para controlar el crecimiento de la cache.
- La compilacion inicial anade latencia (65 s la primera vez); `compile=False` evita esperas pero es unas tres veces mas lento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/tinylatcap
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Etiqueta de release v1.0: https://huggingface.co/data-archetype/tinylatcap/tree/v1.0
- Ejemplos (EXAMPLES.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/EXAMPLES.md
- Manual (MANUAL.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/MANUAL.md
- Informe tecnico (TECHNICAL_REPORT.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/TECHNICAL_REPORT.md
- Notas de version (RELEASES.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/RELEASES.md
