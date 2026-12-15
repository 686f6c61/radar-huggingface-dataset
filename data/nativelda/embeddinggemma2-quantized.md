# nativelda/embeddinggemma2-quantized

## Resumen

`nativelda/embeddinggemma2-quantized` es una redistribución cuantizada del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario `nativelda` en formato propietario `.eg2` (EG2B v1). El objetivo declarado es ofrecer ejecución sin ONNX en entornos Go, Rust y SIMD, con paquetes que cubren torres de texto, visión y audio. La publicación incluye variantes en INT4 (bloques de 32 con cuantización simétrica) e INT8 por fila, además de una referencia en FP16 en safetensors.

El modelo resuelve el problema de extraer representaciones vectoriales (pipeline `feature-extraction`) para búsqueda semántica y recuperación de información, con soporte declarado para inglés, persa (farsi) y multilingüe. Su relevancia actual radica en la reducción de huella en disco (de 1488,9 MB en FP32 a 185,0 MB en INT4 de texto) manteniendo una similitud coseno de 0,9825 frente al modelo original, lo que facilita el despliegue en entornos con memoria limitada.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `google/embeddinggemma-2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (bloques de 32, simetrica), INT8 (por fila), FP16 de referencia |
| Idiomas soportados | Ingles, persa (farsi), multilingue |
| Licencia | no disponible |
| Formato de pesos | `.eg2` (EG2B v1, binario empaquetado), `.safetensors` (FP16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base `google/embeddinggemma-2` ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la metodologia de cuantizacion aplicada por el autor: cuantizacion simetrica INT4 en bloques de 32 para los paquetes principales y INT8 por fila para las variantes de alta precision.

El formato `.eg2` (EG2B v1) es un binario empaquetado con alineacion a lineas de cache de 64 bytes, disenado para ejecucion directa en Go, Rust y SIMD sin necesidad de ONNX. Los artefactos incluyen `config.json` y `tokenizer.json` embebidos en el binario, y se distribuyen paquetes separados para la torre de texto y para el paquete multimodal completo (texto, vision y audio).

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion semantica y similitud.
- Soporte multimodal declarado: torres de texto, vision y audio en los paquetes `multimodal`.
- Soporte multilingue con enfasis en ingles y persa (farsi).
- Extraccion de caracteristicas en dimensiones de 768 y 256 (segun los benchmarks reportados).
- Ejecucion nativa sin ONNX en Go, Rust y SIMD mediante el formato `.eg2`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica en produccion: el paquete INT4 de texto (185,0 MB en disco, 137,8 MB comprimido) permite desplegar un indice vectorial en entornos con memoria limitada manteniendo un 100% de Top-1 en persa a 256 dimensiones y un 88% a 768 dimensiones.
- Recuperacion de informacion multilingue: el soporte declarado de ingles, persa y multilingue lo hace adecuado para sistemas de busqueda que cruzan consultas en varios idiomas.
- Sistemas de recomendacion basados en contenido: los embeddings de 256 dimensiones reducen el coste de almacenamiento y comparacion en indices vectoriales grandes.
- Procesamiento multimodal en el borde: el paquete multimodal INT4 (639,8 MB, 352,9 MB comprimido) permite indexar texto, imagenes y audio en un unico espacio vectorial en dispositivos con recursos restringidos.
- Integracion en servicios Go o Rust: el formato `.eg2` con alineacion a lineas de cache de 64 bytes elimina la dependencia de ONNX y simplifica el despliegue en microservicios compilados.
- Clasificacion y agrupamiento de documentos: los embeddings de texto pueden alimentar pipelines de clustering o clasificacion zero-shot mediante similitud coseno.
- Deduplicacion y deteccion de near-duplicates: la similitud coseno de 0,9999 frente a FP32 en las variantes Q8 garantiza fidelidad suficiente para tareas de deduplicacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en recuperacion semantica en persa e ingles:

| Variante | Disco (MB) | Gzip (MB) | Coseno vs FP32 | Top-1 persa (768d) | Top-1 persa (256d) | SQNR de pesos (dB) |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch FP32 | 1488.9 | 1488.9 | 1.0000 | 88% | 100% | 99.9 |
| EG2 Text Q8 | 305.4 | 252.5 | 0.9999 | 88% | 100% | 41.6 |
| EG2 Multimodal Q8 | 944.7 | 534.2 | 0.9999 | 88% | 100% | 42.0 |
| EG2 Text Q4 | 185.0 | 137.8 | 0.9825 | 75% | 75% | 19.9 |
| EG2 Multimodal Q4 | 639.8 | 352.9 | 0.9825 | 75% | 75% | 20.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el paquete de texto INT4 ocupa 185,0 MB en disco y el multimodal INT4 639,8 MB, por lo que la huella en memoria es proporcionalmente reducida.
- GPU recomendadas: no disponibles en la documentacion.
- Compatibilidad con GPU de consumo: los tamanos de los paquetes INT4 (185 MB texto, 640 MB multimodal) sugieren que caben en cualquier GPU de consumo moderna, aunque el autor no lo confirma.
- Opciones de despliegue: ejecucion nativa en Go, Rust y SIMD mediante el formato `.eg2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria. La informacion proporcionada solo incluye comparativas internas entre las variantes cuantizadas del propio modelo (FP32, Q8 y Q4).

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, lo que impide confirmar si se permite uso comercial; debe verificarse en el modelo base `google/embeddinggemma-2`.
- La cuantizacion INT4 reduce el Top-1 en persa del 88% al 75% (768d) y del 100% al 75% (256d), con una similitud coseno de 0,9825 frente a FP32; para tareas sensibles a la precision conviene usar las variantes Q8.
- El SQNR de pesos en Q4 es de 19,9-20,0 dB frente a 41,6-42,0 dB en Q8, lo que indica una perdida de fidelidad numerica considerable.
- El formato `.eg2` es propietario del autor y requiere herramientas especificas para su carga; no es compatible con frameworks estandar como PyTorch, ONNX o llama.cpp.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni riesgos de alucinacion (el modelo es de embeddings, no generativo).
- La longitud de contexto y la arquitectura del modelo base no estan disponibles, lo que limita la evaluacion para casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/nativelda/embeddinggemma2-quantized
- Modelo base: https://huggingface.co/google/embeddinggemma-2
