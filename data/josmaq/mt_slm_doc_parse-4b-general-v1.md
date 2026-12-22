# josmaq/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo de vision-lenguaje de 4B de parametros, desarrollado por el usuario josmaq, especializado en la conversion de imagenes de paginas de documento a Markdown estructurado con cajas delimitadoras (bounding boxes) por cada bloque. Se construye como un fine-tuning LoRA sobre Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), con adaptadores de rango 128 en el modelo de lenguaje y rango 64 en la torre de vision, fusionados posteriormente en los pesos base.

El modelo resuelve un problema concreto de pipelines de digitalizacion: la extraccion fiel de estructura (titulos, parrafos, tablas, listas) a partir de una imagen de pagina, devolviendo Markdown y las coordenadas de cada bloque en una sola pasada. Su relevancia practica reside en que combina OCR, layout analysis y serializacion a Markdown en un unico modelo de 4B, lo que permite ejecutarlo en hardware modesto frente a alternativas de mayor tamano.

El entrenamiento se realizo en cuatro etapas sobre paginas generadas con un renderizador propio, un dataset publico de arena, conjuntos publicos de escritura manuscrita y paginas en chino derivadas de FineWeb-2, con un total acumulado de decenas de miles de paginas por pasada. La decodificacion recomendada es greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 safetensors |
| Idiomas soportados | no disponible de forma explicita; el entrenamiento incluye paginas en chino e ingles presumiblemente por las fuentes citadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16; los 48 tensores que el modelo base almacena en F32 se guardan en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un modelo de lenguaje transformer acoplado a una torre de vision, con entrada de imagen y texto y salida de texto. El fine-tuning se aplico mediante LoRA (rango 128 en el LM, rango 64 en la torre de vision) entrenando unicamente sobre los tokens de respuesta, y los adaptadores se fusionaron en los pesos base, manteniendo los nombres y formas de tensor del modelo original. El repositorio ocupa 9,3 GB y se carga con `AutoModelForImageTextToText`.

El entrenamiento consta de cuatro etapas: (1) 40.726 paginas x 2 pasadas, 5.090 pasos de batch 16, LR pico 0,0001; (2) 48.206 paginas x 1 pasada, 3.012 pasos, LR pico 3,3e-05; (3) 6.166 paginas x 1 pasada, 385 pasos, LR pico 2e-05, incluyendo 2.166 paginas en chino; (4) 2.097 paginas x 1 pasada, 131 pasos, LR pico 2e-05, con 297 filas de una patente china reetiquetadas y 800 paginas en chino. Los pesos publicados son la media de los deltas LoRA de las etapas D-000111 y D-000131. Los datos provienen de paginas generadas con un renderizador propio (pagina, Markdown y cajas desde una misma fuente), un dataset publico de arena, conjuntos publicos de escritura manuscrita y texto chino de FineWeb-2; las etiquetas publicas de una patente china, que eran ruido de OCR, se reetiquetaron caja por caja con el modelo base. Toda la trazabilidad esta en `training/data/sources.json`.

## Capacidades

- Conversion de imagen de pagina a Markdown con cajas delimitadoras por bloque.
- Reconocimiento de layout de documento (titulos, parrafos, listas, tablas, bloques).
- Entrada multimodal imagen-texto con salida conversacional de texto.
- Soporte de paginas en chino e ingles en el entrenamiento (2.166 + 800 paginas chinas en etapas 3 y 4).
- Manejo de escritura manuscrita (conjuntos publicos incluidos en los datos).
- Capacidad de reetiquetado de cajas sobre documentos con etiquetas ruidosas (demostrada en la etapa 4).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo procesa imagenes de pagina y devuelve Markdown con coordenadas, lo que permite reconstruir indices buscables y enlazar cada bloque con su region en la imagen original.
- Extraccion de tablas y listas en informes financieros: al devolver cajas por bloque, un pipeline puede separar tablas del texto corrido y aplicar post-procesado especifico sin volver a pasar OCR.
- Procesamiento de formularios y documentos administrativos: la salida estructurada con bounding boxes facilita el mapeo campo-valor y la validacion automatica de posiciones.
- Pipelines de RAG sobre PDF escaneados: convertir paginas a Markdown limpio con marcas de bloque mejora la segmentacion en chunks y la trazabilidad de citas.
- Digitalizacion de manuscritos: los conjuntos de escritura manuscrita del entrenamiento permiten abordar cuadernos y notas con OCR limitado en modelos genericos.
- Documentos en chino: las etapas 3 y 4 incorporan paginas en chino, lo que habilita su uso en digitalizacion de documentacion china sin un modelo adicional.
- Reetiquetado de datasets: como el propio autor demuestra con la patente china, el modelo puede regenerar cajas y Markdown sobre documentos con anotaciones ruidosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9-10 GB solo para pesos (4,66B x 2 bytes), mas overhead de activaciones y de la torre de vision; en la practica, 12-16 GB en bf16.
- En cuantizacion de 8 bits: ~5-6 GB de pesos; en 4 bits: ~3-4 GB de pesos (la model card no publica cuantizaciones, pero al ser safetensors bf16 es convertible con herramientas estandar).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 (16-24 GB) tambien viables.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: `AutoModelForImageTextToText` de Transformers; vLLM y TGI para servidor; llama.cpp/Ollama solo si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,66B | no disponible | Documento a Markdown con cajas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros modelos de doc parsing de 3-7B | no disponible | no disponible | Documento a Markdown | variable | no disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base Qwen/Qwen3.5-4B, del que hereda arquitectura y licencia; la diferencia es la especializacion en parsing de documentos con salida de cajas. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento incluye mayoritariamente paginas generadas sinteticamente, lo que puede introducir sesgo hacia layouts y tipografias del renderizador propio.
- Riesgo de alucinacion: relevante en OCR y transcripcion de texto; la decodificacion greedy reduce variabilidad pero no elimina errores de lectura.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada; el soporte multilingue se limita a lo observado en los datos (ingles y chino), sin garantia para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados en `training/data/sources.json` (arena publica, FineWeb-2, conjuntos de escritura manuscrita).
- Caveat de produccion: el modelo tiene 2 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay benchmarks publicados ni validacion externa, por lo que se recomienda evaluacion propia antes de desplegarlo.
- Los pesos se publican solo en bf16 safetensors; no hay GGUF ni cuantizaciones oficiales, lo que exige conversion manual para despliegues en CPU o GPU de baja VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josmaq/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de entrenamiento: incluido en el propio repositorio del modelo, carpeta `training/` (receta, fuentes de datos y configuracion y metricas por etapa)
