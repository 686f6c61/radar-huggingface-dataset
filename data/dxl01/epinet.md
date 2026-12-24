# dxl01/epinet

## Resumen

EpiNet v2 (etiqueta de versión `v0.19.0`) es una familia de codificadores neuronales de glifos de epigrafía china antigua, ultraligeros (entre 1,50 MB y 1,87 MB en int8), desarrollados por el usuario dxl01 y entrenados de extremo a extremo con tinygrad sobre 257.967 glifos multiépoca de permisos abiertos. Cubre escritura oracular (jiaguwen), bronce (jinwen), bambú de Chu, guwen arcaico, tablillas Qin, sello menor (zhuanshu), clerical y 49 compendios históricos de sello, con tarea de extracción de características de imagen y despliegue en Rust sin dependencias en tiempo de ejecución a 5,5-7,8 ms por glifo en un núcleo de CPU.

El problema que resuelve es la recuperación y comparación visual de glifos históricos entre libros y épocas distintas, un caso de uso de paleografía y filología en el que los modelos de visión genéricos rinden mal. La relevancia actual reside en su tamaño sub-2 MB, su soporte de cuantización int8 y su capacidad de ejecutarse en el navegador y en dispositivos de borde, además de publicar índices preconstruidos sin solapamiento con los libros de evaluación.

La familia incluye dos arquitecturas (RepVGG-Tiny v2 y ConvNeXtV2-Micro v2) y un conjunto de índices preconstruidos de hasta 257.967 glifos y 16.903 entradas canónicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional ligera; dos variantes: RepVGG-Tiny v2 (12 convoluciones 3x3 con ramas plegadas, sin ramas en inferencia) y ConvNeXtV2-Micro v2 (7x7 depthwise + GRN) |
| Parametros totales | 1,48 M (RepVGG-Tiny v2), 1,83 M (ConvNeXtV2-Micro v2), 3,31 M (ensamblado de ambos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de extraccion de caracteristicas de imagen; entrada fija de 4 x 64 x 64 canales) |
| Tipos de cuantizacion | int8 simetrica por canal de salida (paridad de coseno 0,99974 frente a FP32); pesos en FP32 e int8 |
| Idiomas soportados | zh, ja |
| Licencia | mitnc-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (tinygrad); indices propietarios `.epin` (EPIN0001) y `.epidx` (EPIDX004) |
| Dimension de embedding | 128 dimensiones con recorte Matryoshka a 64 dimensiones |
| Entrada | 4 canales de 64 x 64: mascara, esqueleto suave de 1 px, L-inf SDF y decaimiento de frontera |
| Tamano del repositorio | 0,3 GB |
| Libreria | tinygrad |
| Tarea (pipeline) | image-feature-extraction |

## Arquitectura y entrenamiento

Las dos variantes son redes convolucionales compactas entrenadas para aprendizaje metrico multi-tarea. RepVGG-Tiny v2 pliega sus ramas 3x3, 1x1 e identidad en convoluciones equivalentes durante la exportacion, con paridad de coseno 1,000000 en FP32. ConvNeXtV2-Micro v2 emplea convoluciones depthwise de 7x7 con normalizacion GRN. Ambas comparten un stem 3x3 con stride 1, seguido del backbone, un pooling cuadrante con signo (1x1 y 2x2, promedio y maximo), una capa BNNeck1d y normalizacion L2 que produce un vector de 128 dimensiones con recorte Matryoshka a 64.

El entrenamiento se realizo sobre un corpus multiépoca de permisos abiertos de 257.967 glifos: 133.879 glifos base de sello de xilografia (46 libros), 13.390 volumenes adicionales de CODH, 80.085 SVG de escrituras antiguas CC0/CC-BY de `zhouyongh/hanzi-glyphs` y 30.613 recortes de bambu y seda de Chu bajo Apache-2.0 de `chen-yingfa/CHUBS`. La canonicalizacion de variantes paleograficas mediante `Unihan_Variants` agrupo 6.822 clusters en 16.903 clases canonicas. La cabecera de entrenamiento, descartada al exportar, incluia Sub-Center CosFace (K=2, s=28), Matryoshka (64 y 128 d), PK SupCon entre libros y epocas, multietiqueta ASL de 1.018 componentes IDS CJKVI, una cabeza de layout IDC de 12 clases y aumentos de deformacion de recipiente curvo, bandas de vidriado y degradacion fisica en tres niveles, ademas de Polyak EMA.

## Capacidades

- Extraccion de embeddings de glifos de escrituras chinas antiguas (oraculo, bronce, bambu de Chu, guwen, Qin, sello, clerical) en vectores de 128 o 64 dimensiones.
- Recuperacion visual entre libros y entre epocas (cross-book y cross-era retrieval) sobre galerias de hasta 257.967 glifos.
- Coincidencia de variantes paleograficas y normalizacion de clases canonicas mediante agrupacion de 16.903 entradas unificadas.
- Indexacion y busqueda vectorial local con indices preconstruidos `.epin` (int8 por vector) y fusión hibrida con el indice estructural libre de modelo `EPIDX004`.
- Ejecucion en CPU de un nucleo en Rust (`epigraphy-kit`) a 5,5-7,8 ms por glifo, y en navegador sin backend (`Epigraphy Browser Space`).
- Soporte de cuantizacion int8 para despliegue en borde y bajo consumo de memoria.
- No es un modelo de generacion de texto: no ofrece razonamiento, codigo, matematicas ni tool calling.

## Casos de uso

- Transcripcion asistida en archivos y bibliotecas: dado un recorte de glifo de un volumen xilografico desconocido, el modelo devuelve los glifos mas cercanos del indice de 257.967 objetos para identificar la entrada canonica y la obra de origen.
- Filologia comparada entre epocas: comparar una forma de sello menor con formas de oraculo o bronce mediante el indice multiépoca y observar variantes historicas de un mismo caracter.
- Digitalizacion de inscripciones sobre hueso oracular: los glifos de jiaguwen del corpus permiten recuperar paralelos en otros libros y apoyar la lectura de inscripciones fragmentarias.
- Arqueologia de campo con dispositivo de borde: el modelo cabe en 1,5-1,9 MB int8 y se ejecuta en Rust en una CPU, lo que permite busqueda local en portatiles o equipos sin GPU durante excavaciones.
- Indexacion de corpus para investigacion: generacion de embeddings de 64 o 128 dimensiones para construir indices vectoriales propios y buscar por similitud estructural entre glifos de distintas colecciones.
- Aplicaciones web de consulta paleografica: integracion en el navegador mediante el espacio sin backend, permitiendo a cualquier usuario consultar glifos sin infraestructura de servidor.
- Agrupacion y limpieza de datasets epigraficos: el espacio de embeddings metrico sirve para deduplicar o agrupar glifos por similitud, aprovechando los indices ya deduplicados (46 libros, 133.879 glifos, 12.895 entradas).

## Benchmarks y rendimiento

Resultados publicados en `EpiBench` sobre libros de evaluacion estrictamente no vistos (`TE00002`, `TE00004`, `TE00005`) frente a la galeria base disjunta de 133.879 glifos. El parrafo de la model card describe ademas una prueba de permutacion de 10.000 iteraciones con `p = 0,0001` frente a `EPIDX004 v0.17.1`. La informacion de la model card esta truncada en las columnas de `EPIDX004` y `DINOv2-S/14`, por lo que los campos no presentes se marcan como no disponibles.

| Metodo | Parametros | CB-600 R@1 | CB-600 R@5 | CB-600 R@20 | CB-600 MRR | PD-300 R@1 | PD-300 R@20 | PD-300 MRR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `epinet_repvgg_tiny_int8.safetensors` | 1,48 M | 59,17 % (61,8 % con TTA) | no disponible | 88,83 % | 0,6920 (0,7081 con TTA) | 36,00 % (38,3 % con TTA) | 62,00 % | 0,4332 (0,4528 con TTA) |
| `epinet_convnextv2_micro_int8.safetensors` | 1,83 M | 59,83 % (61,0 % con TTA) | no disponible | 89,67 % (90,2 % con TTA) | 0,7063 (0,7145 con TTA) | 34,00 % (36,7 % con TTA) | 62,33 % | 0,4233 (0,4432 con TTA) |
| Ensamblado de 2 modelos v2 | 3,31 M | 62,67 % | no disponible | 91,50 % | 0,7257 | 39,33 % | 65,33 % | 0,4723 |
| Hibrido (2 modelos v2 + EPIDX004) | 3,31 M | 63,33 % | no disponible | 91,00 % | 0,7254 | 39,33 % | 65,67 % | 0,4705 |
| `DINOv2-S/14` (zero-shot) | 22 M | 20,8 % | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `EPIDX004 v0.17.1` (libre de modelo) | no disponible | 40,00 % | 60,67 % | 71,67 % | 0,4930 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM o memoria para inferencia: los modelos pesan 1,50 MB (RepVGG-Tiny v2) y 1,87 MB (ConvNeXtV2-Micro v2) en int8; el ensamblado suma 3,37 MB. La arquitectura es de tamano reducido y no requiere GPU dedicada.
- GPU recomendadas: no disponible; el despliegue documentado es en CPU. Cabe sobradamente en cualquier GPU consumer (RTX 4090, RTX 4060 y similares), aunque no se proporcionan cifras de rendimiento en GPU.
- GPU consumer: cabe en cualquier GPU consumer y en CPU de un solo nucleo, con latencias documentadas de 5,48 ms por glifo (RepVGG-Tiny v2), 7,81 ms (ConvNeXtV2-Micro v2), 13,3 ms (ensamblado) y unos 160 ms en modo hibrido (2 modelos v2 mas EPIDX004).
- Despliegue: `epigraphy-kit` en Rust con cero dependencias en tiempo de ejecucion, espacios de Hugging Face sin backend en navegador, y tinygrad para inferencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son entornos de modelos de lenguaje.
- Memoria de indice: los ficheros `.epin` preconstruidos ocupan 35,6 MB (galeria multiépoca de 258k), 18,5 MB (galeria de 36 libros) y 99 MB (indice estructural `EPIDX004`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o entrada | R@1 en CB-600 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| EpiNet v2 (RepVGG-Tiny v2) | 1,48 M | Imagen 4 x 64 x 64, embedding de 128 d | 59,17 % | mitnc-1.0 | Hugging Face, tinygrad y Rust |
| EpiNet v2 (ConvNeXtV2-Micro v2) | 1,83 M | Imagen 4 x 64 x 64, embedding de 128 d | 59,83 % | mitnc-1.0 | Hugging Face, tinygrad y Rust |
| `DINOv2-S/14` (zero-shot) | 22 M | Imagen, sin adaptacion al dominio | 20,8 % | licencia de DINOv2 (no disponible en la informacion) | Hub de modelos |
| `EPIDX004 v0.17.1` (libre de modelo) | no disponible | Descriptor estructural de glifo | 40,00 % | no disponible | Indice `.epidx` incluido en el repositorio |

## Limitaciones y advertencias

- El modelo esta especializado en glifos de escrituras chinas antiguas (zh, ja). No es un modelo de lenguaje y no debe usarse para generacion de texto, razonamiento ni codigo.
- Los resultados de recuperacion son modestos en degradacion fisica (`PD-300`: R@1 de 34-39 %) y en libros de evaluacion no vistos (`CB-600`: R@1 de 59-63 %), por lo que la busqueda debe combinarse con revision humana en produccion.
- La licencia es `mitnc-1.0`, etiquetada como "other" en Hugging Face; deben revisarse las condiciones exactas del archivo LICENSE del repositorio antes de uso comercial.
- El corpus de entrenamiento proviene de varias fuentes con licencias distintas (CC0, CC-BY, Apache-2.0 y compendios de xilografia); se declara "100 % permisivo", pero conviene verificar la trazabilidad de cada conjunto.
- Ambas variantes estan cuantizadas a int8 con una paridad de coseno de 0,99974 frente a FP32; no se publican pesos en otros formatos ni variantes en FP16 o BF16.
- El modelo depende de la libreria tinygrad y de los ficheros propietarios `.epin`/`.epidx` para la busqueda; la portabilidad a otros formatos de inferencia no esta documentada.
- El rendimiento se ha evaluado contra una galeria base concreta de 133.879 glifos; cambiar el corpus de referencia altera las metricas.
- Los numeros de la model card aparecen truncados en varias columnas y no se han podido verificar integramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dxl01/epinet
- Espacio de demostracion en navegador: https://huggingface.co/spaces/dxl01/epigraphy-kit
- Repositorio de despliegue en Rust: https://github.com/dx-li/epigraphy-kit
- tinygrad: https://github.com/tinygrad/tinygrad
- Corpus de glifos antiguos: https://huggingface.co/datasets/zhouyongh/hanzi-glyphs
- Corpus de bambu y seda de Chu: https://huggingface.co/datasets/chen-yingfa/CHUBS
