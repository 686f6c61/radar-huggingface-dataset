# data-archetype/tinylatcap

## Resumen

TinyLatCap es un modelo de generacion de descripciones de imagenes (image captioning) y layouts JSON desarrollado por data-archetype, publicado como preview en version 0.9. Se construye sobre Qwen3-0.6B-Base, que permanece congelado, y anade sobre el un vision tower, bloques de cross-attention con compuertas y adaptadores de bajo rango, sumando 174M parametros entrenados. El modelo no procesa pixeles directamente: las imagenes pasan por el encoder del autoencoder semantico dinac3_96, de parches 16x16 y canales alineados con DINOv3, que alimenta al vision tower con caracteristicas que ya organizan objetos y escenas.

Su relevancia practica radica en el coste: los pesos ocupan 1,5 GiB de VRAM y una generacion de caption alcanza un pico de unos 2,9 GiB, con un rendimiento de aproximadamente 30 imagenes por segundo en una RTX 4090 en modo compilado. Esto lo situa en el segmento de modelos locales para hardware modesto, orientado a etiquetado masivo de colecciones de imagenes, indexacion de fototecas y primeras pasadas que luego se verifican manualmente o con un modelo mayor.

El modelo se entreno en una sola GPU con un conjunto de unos 25 millones de pares imagen-caption, donde las descripciones y layouts fueron generados por modelos de vision grandes de alta valoracion. Es una version preview: el autor advierte explicitamente de errores en la lectura de texto dentro de imagenes, nombres propios y detalles inventados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM congelado (Qwen3-0.6B-Base) + vision tower + bloques de cross-attention con compuertas + adaptadores de bajo rango (LoRA) |
| Parametros totales | No disponible de forma verificada; 174M parametros entrenados (vision tower, cross-attention y adaptadores) sobre Qwen3-0.6B-Base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la imagen se lee por cross-attention, por lo que una imagen de 1024 pixeles no consume contexto adicional |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (solo captions en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, config.json, release.json) |

## Arquitectura y entrenamiento

TinyLatCap combina tres piezas. Primero, el encoder del autoencoder semantico dinac3_96 (parches de 16x16, canales alineados con DINOv3), que convierte la imagen en latentes con estructura semantica. Segundo, un vision tower propio que procesa esos latentes. Tercero, Qwen3-0.6B-Base congelado, que recibe la informacion visual mediante bloques de cross-attention con compuertas y adaptadores de bajo rango. Esta separacion permite que la imagen no ocupe tokens de contexto: el coste de una imagen de 1024 pixeles es el mismo en terminos de ventana que el de una imagen menor, y las imagenes de distinto tamano pueden decodificarse en paralelo en filas de batch que se rellenan a medida que terminan los captions.

El entrenamiento se realizo en una unica GPU sobre aproximadamente 25 millones de pares imagen-caption, con captions y layouts generados por modelos de vision grandes de alta valoracion. Los pesos publicados en la version 0.9 son la media movil exponencial (EMA) del modelo en el paso 210.860, el final del pre-entrenamiento, tras haber visto 54,0M de imagenes. El autor indica que a continuacion se realizaria una ronda corta de RLHF-V (arXiv:2312.00849), por lo que los pesos actuales no incorporan esa fase. El repositorio incluye `tinylatcap.training` con el paso de entrenamiento interno: empaquetado, funcion de perdida fusionada en Triton y configuracion del optimizador Dion.

## Capacidades

- Generacion de captions en lenguaje natural para imagenes, con longitud variable.
- Generacion de layouts en JSON: resumen, regiones con cajas delimitadoras y texto leido en la imagen.
- Procesamiento por lotes con decodificacion paralela de imagenes de distinto tamano.
- Lectura de imagenes a traves de latentes semanticos (encoder dinac3_96), sin consumo extra de contexto por resolucion.
- Inferencia compilada con `torch.compile` (arranque de unos 65 s la primera vez, unos 22 s con cache caliente; `compile=False` es aproximadamente tres veces mas lento).
- API de inferencia en Python: `caption()`, `caption_batch()` y formato `CaptionFormat.LAYOUT_JSON`.
- No dispone de tool calling, modo de razonamiento extendido, vision de video, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Etiquetado masivo de colecciones de imagenes: con unos 30 imagenes por segundo en una RTX 4090 en lotes de 128, el modelo permite generar captions y tags para cientos de miles de imagenes en pocas horas, util para preparar datasets de entrenamiento o catalogos.
- Indexacion y busqueda en fototecas locales: los captions generados alimentan indices de texto que permiten buscar fotos por contenido sin subir las imagenes a servicios externos, algo viable porque el modelo cabe en GPUs de gama media.
- Primer borrador de descripciones para revision humana: en flujos de accesibilidad o catalogacion editorial, el modelo produce un caption inicial que una persona corrige, reduciendo el tiempo de redaccion.
- Extraccion de texto y estructura en imagenes de documentos o capturas: el formato `LAYOUT_JSON` devuelve regiones con cajas y el texto leido, util como paso previo en pipelines de extraccion, siempre con verificacion posterior dado que el modelo falla al leer texto.
- Comprension de imagen para agentes locales pequenos: un agente que corre en la misma GPU puede consultar el contenido de una imagen mediante caption o layout y decidir acciones, con el limite de que el modelo no razona de forma multi-paso.
- Filtrado y curaduria de datasets visuales: generar captions para detectar imagenes duplicadas, mal etiquetadas o fuera de dominio antes de entrenar otros modelos.
- Analisis de imagenes en entornos con restricciones de privacidad: al ejecutarse en local con 1,5 GiB de pesos, es adecuado para datos que no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de velocidad y memoria en una RTX 4090, release 0.2, modo compilado, con captions planos de unas 100 tokens de media y layouts de unas 790 tokens:

| Escenario | Plain caption | Layout JSON |
|---|---|---|
| Una imagen (`caption`) | 0,49 s | 3,9 s |
| Una imagen, eager (`compile=False`) | 1,6 s | 12,9 s |
| Lote de 32 | 22,5 imagenes/s, 3,6 GiB | 4,1 imagenes/s, 7,1 GiB |
| Lote de 64 | 27,5 imagenes/s, 5,7 GiB | 5,9 imagenes/s, 10,7 GiB |
| Lote de 128 | 30,2 imagenes/s, 9,9 GiB | No disponible |

Los pesos ocupan 1,5 GiB de VRAM, incluido Qwen3-0.6B (1,1 GiB) y el encoder de latentes. Los picos corresponden a memoria asignada por PyTorch.

## Requisitos de hardware

- VRAM para inferencia: 1,5 GiB en reposo para los pesos; pico de unos 2,9 GiB para un caption individual; 3,6 GiB en lote de 32 con captions planos; 5,7 GiB en lote de 64; 9,9 GiB en lote de 128. Los layouts JSON consumen mas: 7,1 GiB en lote de 32 y 10,7 GiB en lote de 64.
- GPU recomendadas: RTX 4090 para los datos de rendimiento publicados; el consumo de memoria permite GPUs consumer de gama media y baja (cualquier GPU NVIDIA con al menos unos 4-6 GiB para captions y 8-12 GiB para layouts en lote).
- Cabe en GPU consumer: si, segun las cifras de memoria anteriores.
- Requisitos de entorno: Linux, GPU NVIDIA (solo CUDA), Python 3.12 y PyTorch 2.13 o superior.
- Opciones de despliegue: paquete Python propio `tinylatcap` con API de inferencia y `tinylatcap.training` para fine-tuning; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,49 s por imagen individual en caption plano y 3,9 s en layout JSON en RTX 4090 compilado; hasta 30,2 imagenes/s en lote de 128. El primer arranque compila en unos 65 s (22 s con cache caliente).

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se apoya en Qwen3-0.6B-Base (Apache 2.0, 0,6B parametros) y en el encoder dinac3_96, ambos descargados automaticamente en commits fijados y no incluidos en el repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyLatCap 0.9 | 174M entrenados sobre Qwen3-0.6B-Base | No disponible | Apache 2.0 | Hugging Face (data-archetype/tinylatcap) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Version preview (0.9): el autor advierte de errores al leer texto en imagenes, nombres incorrectos de obras concretas, modelos de coche y personas, y detalles inventados. Los pesos actuales son el final del pre-entrenamiento, sin la ronda de RLHF-V prevista.
- Solo genera captions en ingles.
- Solo funciona en GPUs NVIDIA con CUDA; no hay soporte documentado para CPU ni para otras aceleradoras.
- Riesgo de alucinacion en detalles finos y en texto leido: no debe usarse sin verificacion en aplicaciones donde la precision literal sea critica.
- En trabajos por lotes largos conviene fijar `max_new_tokens`, porque la cache de cada fila crece hasta el caption mas largo en vuelo, lo que incrementa el consumo de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3-0.6B-Base (Apache 2.0) y del autoencoder dinac3_96, que se descargan por separado; conviene revisar sus condiciones.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- La model card aparece truncada en la seccion de limitaciones, por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/tinylatcap
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Autoencoder de latentes: https://huggingface.co/data-archetype/dinac3_96
- Paper RLHF-V: https://arxiv.org/abs/2312.00849
- Tags de versiones: https://huggingface.co/data-archetype/tinylatcap/tree/v0.9 (y v0.75, v0.4, v0.25, v0.2)
- Documentacion incluida en el repositorio: EXAMPLES.md, MANUAL.md, TECHNICAL_REPORT.md, RELEASES.md
