# JanTamis/rove-name-suggest

## Resumen

Rove name suggestions es un modelo de clasificación de tokens (token classification) desarrollado por JanTamis, pensado para sugerir nombres de archivo a partir del contenido de los mismos dentro del gestor de archivos Rove. El modelo se obtiene mediante ajuste fino (fine-tuning) del encoder multilingüe `intfloat/multilingual-e5-small`, con un vocabulario reducido y un conjunto de etiquetas propio definido en `labels.json`.

El paquete se distribuye en dos formatos: `tagger.onnx`, un clasificador de tokens cuantizado a 8 bits, y `tagger.mlmodelc`, el mismo clasificador compilado como Core ML ML Program (macOS 14 o superior) para tres longitudes fijas de entrada (64, 128 y 400 piezas). Además incluye vectores de texto de frases precalculadas con `google/siglip2-base-patch16-256` (`photo-vectors.bin` y `photo-scenes.bin`), pensados para búsqueda o etiquetado de fotografías.

Su relevancia es acotada: no es un modelo generativo generalista, sino un componente especializado de una aplicación concreta, con 0 descargas y 0 likes en el momento de la consulta, y sin licencia declarada en la página del repositorio. Su interés principal para desarrolladores radica en el patrón de despliegue (un encoder pequeño fine-tuneado, exportado a ONNX y Core ML con pesos de 8 bits y vocabulario recortado) para tareas de extracción de entidades o etiquetado en local y con latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `intfloat/multilingual-e5-small`) para clasificación de tokens |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base e5-small tiene aproximadamente 118 millones, dato no explicitado en el repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible. Para la variante Core ML se indican entradas fijas de 64, 128 o 400 piezas |
| Tipos de cuantizacion | Pesos de 8 bits en ONNX y en Core ML (INT8). No se anuncian otras precisiones |
| Idiomas soportados | Neerlandes (nl) e ingles (en) |
| Licencia | No disponible para el modelo; el modelo base se declara MIT y `google/siglip2-base-patch16-256` bajo Apache 2.0 |
| Formato de pesos | ONNX (`tagger.onnx`), Core ML ML Program compilado (`tagger.mlmodelc`), JSON de etiquetas (`labels.json`) y de piezas (`pieces.json`), binarios de embeddings (`photo-vectors.bin`, `photo-scenes.bin`) y ficheros TSV asociados |

## Arquitectura y entrenamiento

El componente principal es un clasificador de tokens construido por ajuste fino del encoder `intfloat/multilingual-e5-small`. El autor indica que se emplea un vocabulario reducido (fichero `pieces.json`) y un conjunto de etiquetas definido en `labels.json`, lo que apunta a un preprocesado con tokenizador adaptado al subconjunto de idiomas de interés (neerlandés e inglés) y a una cabeza de clasificación secuencial sobre las representaciones de cada token.

Se ofrecen dos implementaciones exportadas: un grafo ONNX cuantizado a 8 bits y un `mlmodelc` compilado para macOS 14 o superior, con tamaños de entrada fijos de 64, 128 y 400 piezas. No hay información pública sobre el volumen de datos de entrenamiento, la composición del conjunto, ni sobre si se aplicó algún tipo de optimización posterior (RLHF, DPO u otra), lo cual es esperable en un modelo de clasificación. Tampoco se detallan hiperparámetros, régimen de entrenamiento ni métricas de evaluación.

El paquete incluye además artefactos auxiliares de recuperación visual: `photo-vectors.bin` y `photo-scenes.bin` almacenan embeddings de texto de las frases descritas en los ficheros TSV correspondientes, calculados con `google/siglip2-base-patch16-256` (licencia Apache 2.0). Estos vectores no forman parte del clasificador de tokens, sino del subsistema de etiquetado o búsqueda de fotografías del gestor Rove.

## Capacidades

- Clasificación de tokens (etiquetado a nivel de pieza) orientada a extraer términos representativos del contenido de un archivo y proponer un nombre.
- Integración en flujo de gestión de archivos: el modelo se invoca sobre el contenido ya tokenizado para devolver etiquetas interpretables mediante `labels.json`.
- Soporte multilingüe limitado a neerlandés e inglés.
- Ejecución local en dos runtimes: ONNX Runtime (multiplataforma) y Core ML en macOS 14 o superior con entradas de longitud fija (64, 128 o 400 piezas).
- Componente auxiliar de embedding de texto (vectores SigLIP2 precalculados) para búsqueda o sugerencia de escenas en fotografías.
- No consta soporte de tool calling, function calling, razonamiento multi-paso, modo de pensamiento (etiquetas think), visión integrada en el propio modelo, generación de texto libre ni audio. La única relación con visión es el uso de embeddings de texto de SigLIP2 para el subsistema de fotos.

## Casos de uso

- Sugerencia automática de nombres de archivo en un gestor de archivos: es el caso principal y el propósito declarado del paquete. El clasificador etiqueta el contenido y las etiquetas resultantes se mapean a nombres legibles mediante `labels.json`.
- Organización local de carpetas de documentos en neerlandés o inglés: al ejecutarse con ONNX Runtime o Core ML no requiere red, lo cual encaja en aplicaciones de escritorio que procesan contenido sensible en local.
- Etiquetado de fotografías mediante similitud de texto: los vectores de `photo-vectors.bin` y `photo-scenes.bin`, junto con los TSV de frases, permiten comparar la descripción textual de una imagen con un catálogo cerrado de escenas predefinidas en la aplicación.
- Prototipado de extracción de entidades en textos cortos: el formato ONNX de 8 bits y el vocabulario reducido permiten incrustar un tagger ligero en aplicaciones de escritorio o en procesos de escritorio sin GPU, siempre que el dominio esté alineado con las etiquetas del modelo.
- Integración en pipelines de macOS con Core ML: la variante `mlmodelc` permite compilar contra Neural Engine o GPU sin dependencias de terceros, con entradas de 64, 128 o 400 piezas según la longitud del contenido.
- Preprocesado para indexación en buscadores personales: las predicciones del tagger pueden alimentar índices sobre contenido de archivos junto con los vectores de texto, reduciendo la necesidad de invocar modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos de 8 bits y un encoder del orden de `multilingual-e5-small`, el footprint de memoria es pequeño (del orden de centenares de megabytes en disco para `tagger.onnx` y `tagger.mlmodelc`), pero el repo no publica cifras de memoria en ejecución.
- GPU recomendadas: no disponibles. El caso de uso declarado es local en escritorio; no se mencionan GPU de centro de datos (A100, H100) ni consumidoras (RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada. La variante Core ML puede ejecutarse en Neural Engine o GPU de Apple Silicon según la configuración de Core ML, pero el autor no detalla la selección de dispositivo.
- Opciones de despliegue: ONNX Runtime para `tagger.onnx` y Core ML para `tagger.mlmodelc` (macOS 14 o superior). No se mencionan vLLM, TensorRT-LLM, llama.cpp, Ollama, TGI ni ningún servidor de inferencia HTTP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JanTamis/rove-name-suggest | Clasificador de tokens (ONNX/Core ML, 8 bits) | No disponible (base e5-small) | No disponible (entradas fijas de 64/128/400 piezas en Core ML) | No disponible | No disponible | Repositorio HF con 0 descargas y 0 likes |
| intfloat/multilingual-e5-small (modelo base) | Encoder de embeddings multilingüe | En torno a 118 millones (dato del modelo base, no del clasificador) | No disponible en esta ficha | No disponible en la información proporcionada | MIT | Ampliamente disponible en Hugging Face |
| google/siglip2-base-patch16-256 (usado para los embeddings auxiliares) | Modelo multimodal de visión y lenguaje | No disponible | No disponible | No disponible en la información proporcionada | Apache 2.0 | Ampliamente disponible en Hugging Face |

No se dispone de datos públicos de rendimiento para comparar el clasificador con alternativas equivalentes de etiquetado de nombres de archivo o extracción de términos.

## Limitaciones y advertencias

- Licencia no declarada en la página del repositorio: no se puede asumir libertad de uso comercial sin contactar con el autor, pese a que el modelo base sea MIT y SigLIP2 sea Apache 2.0.
- Cobertura lingüística muy restringida: solo neerlandés e inglés, lo que invalida su uso en contenidos en castellano u otros idiomas.
- Vocabulario reducido (`pieces.json`) y etiquetas cerradas (`labels.json`): el modelo está acotado al esquema del gestor Rove, por lo que las etiquetas más allá de ese catálogo no serán recuperables.
- Longitudes de entrada fijas en la variante Core ML (64, 128 o 400 piezas): habrá que truncar o segmentar contenidos largos, con posible pérdida de contexto.
- Sin datos de evaluación ni de calibración: no hay métricas de precisión, cobertura ni fiabilidad publicadas, lo que impide estimar tasas de error en producción.
- Riesgo de predicciones espurias en contenidos atípicos (binarios, código, idiomas no soportados, texto muy corto), dado el carácter cerrado de las etiquetas y la ausencia de documentación sobre el conjunto de entrenamiento.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: ausencia de comunidad de usuarios y de validación externa; conviene tratar el repositorio como experimental.
- Dependencia de Core ML (macOS 14+) en la variante nativa: en Linux o Windows debe usarse el grafo ONNX.
- Los artefactos de fotos son vectores de texto precalculados sobre un listado fijo de frases: no admiten consultas arbitrarias ni actualización sin regenerar los binarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanTamis/rove-name-suggest
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo de visión y lenguaje usado para los embeddings auxiliares: https://huggingface.co/google/siglip2-base-patch16-256
