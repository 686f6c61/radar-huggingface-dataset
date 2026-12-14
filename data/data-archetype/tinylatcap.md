# data-archetype/tinylatcap

## Resumen

TinyLatCap es un modelo de subtitulado de imagenes (image captioning) de tipo preview, desarrollado por data-archetype, que combina un codificador visual basado en latentes semánticos con un modelo de lenguaje congelado. Concretamente, parte de Qwen3-0.6B-Base y le añade una torre de visión, bloques de atención cruzada con compuertas y adaptadores de bajo rango, sumando 174 millones de parámetros entrenados sobre el modelo base. Está diseñado para funcionar en hardware muy modesto: los pesos ocupan 1,5 GiB de VRAM y una caption individual pico alcanza unos 2,9 GiB.

El modelo resuelve dos tareas: generar descripciones en lenguaje natural de una imagen y producir layouts en JSON con regiones delimitadas por cajas y el texto leído en la imagen. Su rasgo distintivo es la eficiencia: lee las imagenes a través de atención cruzada, de modo que una imagen de 1024 píxeles no consume contexto adicional, y procesa imagenes de distintos tamaños en paralelo, alcanzando unas 30 imagenes por segundo en una RTX 4090.

Es relevante ahora porque demuestra que un captioner útil puede entrenarse en una sola GPU con un dataset de unos 25 millones de pares imagen-texto, usando captions y layouts generados por modelos de visión grandes de alta valoración. No obstante, se trata de una versión temprana (0.75, paso 175.000 de entrenamiento) que aún no ha completado el preentrenamiento ni la fase de RLHF-V, por lo que presenta errores conocidos en lectura de texto y nombres específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3-0.6B-Base congelado + torre de visión + bloques de atención cruzada con compuertas + adaptadores de bajo rango |
| Parametros totales | no disponible (174M parámetros entrenados sobre el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (captions solo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Codificador visual | dinac3_96 (autoencoder semántico de parches 16x16, alineado con DINOv3) |
| Tamaño del repo | 1,4 GB |
| Requisitos de ejecución | Linux, GPU NVIDIA, Python 3.12, PyTorch 2.13 o superior |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

TinyLatCap no procesa píxeles directamente: las imágenes pasan por el codificador de dinac3_96, un autoencoder semántico de parches de 16x16 cuyos canales alineados con DINOv3 proporcionan a la torre de visión características que ya organizan objetos y escenas. Sobre el modelo de lenguaje Qwen3-0.6B-Base, que permanece congelado y sin modificar, se añaden una torre de visión, bloques de atención cruzada con compuertas y adaptadores de bajo rango, lo que suma 174 millones de parámetros entrenables. La imagen se lee mediante atención cruzada, de forma que su tamaño no incrementa el contexto de decodificación.

El entrenamiento se realizó en una única GPU sobre un dataset de aproximadamente 25 millones de pares imagen-caption, con captions y layouts redactados por modelos de visión grandes de alta valoración. Los pesos actuales corresponden al paso 175.000 (EMA), aproximadamente el 83% del entrenamiento planificado, tras haber visto 44,8 millones de imágenes. Quedan unos 35.000 pasos de preentrenamiento y una ronda corta de RLHF-V (arXiv:2312.00849). El paquete incluye `tinylatcap.training` con el núcleo del paso de entrenamiento (empaquetado, pérdida Triton fusionada y configuración del optimizador Dion) para ajuste fino en entrenadores propios.

## Capacidades

- Generación de descripciones en lenguaje natural de imágenes, con captions fluidos que describen escenas.
- Generación de layouts en JSON con resumen, regiones delimitadas por cajas y el texto escrito en la imagen.
- Procesamiento por lotes con decodificación paralela de imágenes de distintos tamaños y relleno de filas a medida que terminan las captions.
- Lectura de latentes mediante un codificador visual alineado semánticamente con DINOv3.
- Inferencia rápida: unas 30 imágenes por segundo en RTX 4090 con lotes de 128 para captions simples.
- Núcleo de entrenamiento incluido para ajuste fino.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- No dispone de modo thinking, visión adicional, audio ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Etiquetado y captioning de grandes colecciones de imágenes y datasets de entrenamiento: el modelo procesa lotes de hasta 128 imágenes a unas 30 imágenes por segundo, lo que permite anotar corpus masivos en hardware de gama media.
- Búsqueda e indexación de fototecas locales: las captions y los layouts JSON generados permiten construir índices textuales sobre los que buscar por contenido, texto en imagen o regiones.
- Primeros borradores rápidos para revisión humana o por un modelo mayor: dado su bajo coste (0,49 s por caption en RTX 4090), sirve como etapa de pre-anotación que luego se valida.
- Comprensión de imágenes para agentes locales pequeños y pipelines: su huella de 1,5 GiB de pesos y 2,9 GiB de pico permite integrarlo en entornos con GPU modesta.
- Extracción de texto y estructura de documentos o capturas: el formato de layout JSON con cajas y texto leído facilita tareas de indexación de contenido textual en imágenes, con la advertencia de que aún falla al leer texto.
- Prototipado e investigación en captioning eficiente: el núcleo de entrenamiento incluido permite reproducir y ajustar el modelo en entrenadores propios sobre una sola GPU.
- Generación de metadatos para catalogación de archivos multimedia: descripciones y regiones estructuradas que alimentan sistemas de gestión documental o DAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente proporciona mediciones de velocidad y memoria en RTX 4090 (release 0.2, compilado):

| Escenario | Caption simple | Layout JSON |
|---|---|---|
| Una imagen (`caption`) | 0,49 s | 3,9 s |
| Una imagen, eager (`compile=False`) | 1,6 s | 12,9 s |
| Lote de 32 | 22,5 img/s, 3,6 GiB | 4,1 img/s, 7,1 GiB |
| Lote de 64 | 27,5 img/s, 5,7 GiB | 5,9 img/s, 10,7 GiB |
| Lote de 128 | 30,2 img/s, 9,9 GiB | no disponible |

Las captions simples promedian unos 100 tokens y los layouts unos 790. El primer arranque compila en unos 65 s; con caché caliente, unos 22 s.

## Requisitos de hardware

- VRAM estimada: 1,5 GiB para los pesos; pico de unos 2,9 GiB por caption individual; 3,6 GiB con lote de 32 y 9,9 GiB con lote de 128 para captions simples.
- GPU recomendadas: RTX 4090 para las cifras publicadas; cualquier GPU NVIDIA con suficiente VRAM para los picos indicados.
- Cabe en GPU de consumo: sí, con al menos unos 3 GiB libres para captions individuales y más para lotes grandes.
- Opciones de despliegue: paquete Python propio `tinylatcap` con PyTorch 2.13 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,49 s por caption simple y 3,9 s por layout en RTX 4090; hasta 30,2 img/s en lotes de 128. Con `compile=False` es unas tres veces más lento.
- Requisitos de sistema: Linux, GPU NVIDIA (solo CUDA), Python 3.12.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos en la información disponible, por lo que no es posible establecer una comparación cuantitativa fiable con alternativas de la misma categoría. Como referencia estructural, el modelo se apoya en Qwen3-0.6B-Base (Apache 2.0) como motor de lenguaje congelado y en el codificador dinac3_96 para la visión, ambos descargados automáticamente en commits fijados y no incluidos en el repositorio.

## Limitaciones y advertencias

- Versión preview temprana (0.75): se esperan errores de lectura de texto en imágenes, nombres incorrectos de obras, modelos de coche y personas, y detalles inventados.
- Solo genera captions en inglés.
- Solo funciona en GPU CUDA; no hay soporte para CPU ni otros aceleradores.
- Rechaza imágenes menores que los buckets de 256 píxeles (aproximadamente 256 píxeles en el lado corto).
- Riesgo de alucinación: la propia model card advierte de detalles añadidos que no están en la imagen.
- En trabajos por lotes largos debe fijarse `max_new_tokens`, ya que la caché de cada fila crece hasta la caption más larga en curso.
- Los pesos actuales serán reemplazados por versiones posteriores tras completar el preentrenamiento y la fase de RLHF-V.
- Licencia Apache 2.0, que permite uso comercial, aunque la inmadurez del modelo desaconseja producción sin validación humana.
- El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/tinylatcap
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Codificador visual dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Paper RLHF-V: https://arxiv.org/abs/2312.00849
- Ejemplos (EXAMPLES.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/EXAMPLES.md
- Manual (MANUAL.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/MANUAL.md
- Informe técnico (TECHNICAL_REPORT.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/TECHNICAL_REPORT.md
- Notas de versión (RELEASES.md): https://huggingface.co/data-archetype/tinylatcap/blob/main/RELEASES.md
- Etiqueta de versión v0.75: https://huggingface.co/data-archetype/tinylatcap/tree/v0.75
