# MohammadAminDHM/granite-docling-v2-500m-llama.cpp

## Resumen

Granite Docling V2 500M es un modelo de comprensión y parseo de documentos desarrollado originalmente por IBM Research, publicado en Hugging Face como `ibm-granite/granite-docling-v2-500m`. La ficha que nos ocupa no es el modelo original, sino una conversión a formato GGUF realizada por el usuario MohammadAminDHM para su uso con `llama.cpp` a través del sistema `mtmd` (multimodal). El modelo resuelve el problema de convertir imágenes de páginas de documentos en representaciones estructuradas legibles por máquina, mediante un formato propietario de etiquetas denominado DocTag.

Arquitectónicamente es un modelo multimodal imagen-texto de 500 millones de parámetros que combina un codificador visual de estilo SigLIP con un decodificador de lenguaje de 28 capas y dimensión oculta de 1024. Su vocabulario es de 133.800 tokens y está especializado en inglés. La relevancia actual radica en que permite ejecutar parseo de documentos en hardware modesto, incluyendo GPU de consumo, gracias a la cuantización Q4_K_M que reduce el modelo de texto a unos 265 MB.

Esta conversión concreta tiene una limitación importante: el soporte de arquitectura para este modelo en `llama.cpp` reside en un pull request abierto (ggml-org/llama.cpp#33607) y no forma parte de una release estable. La versión estándar de Ollama no carga esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto: torre visual SigLIP-style (12 capas) + decodificador transformer de 28 capas |
| Parametros totales | 500 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 y Q4_K_M (texto); proyector mmproj solo en F16 |
| Idiomas soportados | Ingles (segun model card); verificado ademas con una pagina en persa (RTL) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y mmproj por separado) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual de 12 capas de estilo SigLIP con tres tomas deepstack en las capas [3, 7, 10], y dos rutas de conector (coarse y fine) que producen distintos números de tokens por tile de 512 px: la ruta coarse genera 64 tokens por tile (factor de escala 4) y la ruta fine genera 256 tokens por tile (factor de escala 2). El decodificador de texto tiene 28 capas, dimensión oculta de 1024 y un vocabulario de 133.800 tokens, con un `embedding_multiplier = 12` plegado en los embeddings de imagen.

La conversión a GGUF se realizó con el conversor del PR #33607 (`conversion/granite.py`). No se incluyen las cabezas de decodificación especulativa `mtp.*` ni los tensores `model.density_router.*`. El modelo original tampoco carga las claves `mtp.*` (están en `_keys_to_ignore_on_load_unexpected`). El checkpoint original incluye un enrutador de densidad que predice la ruta en tiempo de inferencia, pero es una heurística de tiling que no forma parte del forward pass y no se incluye en estos GGUF, por lo que la ruta debe seleccionarse explícitamente con el flag `--fine-route`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Parseo de documentos: convierte imágenes de páginas en salida estructurada DocTag.
- Soporte de los modos de prompt `<doclang>`, `<doctag>` y `<otsl>` (este último orientado a tablas).
- Comprensión de tablas mediante el formato OTSL.
- Procesamiento de documentos con escritura no latina, incluyendo páginas en persa con dirección RTL (verificado por el autor de la conversión).
- Dos rutas de conector seleccionables (coarse y fine) para equilibrar coste computacional y detalle.
- Capacidad multimodal imagen-texto a través de `mtmd` en `llama.cpp`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalización de archivos administrativos: el modelo procesa imágenes de páginas escaneadas y emite DocTag estructurado, lo que permite indexar y buscar contenido en repositorios documentales sin OCR tradicional ni reglas heurísticas.
- Extracción de tablas financieras: con el modo `<otsl>` convierte tablas de balances e informes en una representación estructurada apta para su carga en bases de datos o hojas de cálculo.
- Pipeline de ingesta documental en servidor: mediante `llama-server` con `LLAMA_ARG_FINE_ROUTE=1` se puede desplegar un servicio HTTP que reciba imágenes y devuelva DocTag, integrándose en flujos ETL.
- Procesamiento en hardware de consumo: la cuantización Q4_K_M (265 MB de modelo de texto más 347 MB de proyector) permite ejecutar el modelo en portátiles y equipos sin GPU dedicada, útil para prototipado y pruebas locales.
- Análisis de documentos multilingües con escritura RTL: la verificación con una página en persa sugiere utilidad en corpus que mezclan escrituras latinas y no latinas, aunque el soporte declarado es solo inglés.
- Extracción de estructura para RAG: la salida DocTag puede alimentar un pipeline de recuperación aumentada, convirtiendo páginas en fragmentos estructurados con jerarquía preservada.
- Verificación de conversiones y control de calidad: los hashes SHA-256 publicados y la comparación de embeddings con la referencia HF (similitud coseno ~1.000000) permiten validar despliegues en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una verificación de fidelidad: los embeddings finales que alimentan al decodificador coinciden con la referencia de Hugging Face para ambas rutas (coarse `64 x 4096` y fine `256 x 4096`), con similitud coseno de ~1.000000 en el flujo base y en los tres flujos deepstack.

## Requisitos de hardware

- VRAM estimada: el modelo de texto en Q4_K_M ocupa 265.754.112 bytes (~254 MB) y el proyector F16 347.105.600 bytes (~331 MB), lo que suma unos 585 MB en disco; en VRAM hay que añadir la caché KV y los buffers de inferencia.
- El modelo de texto en F16 ocupa 777.612.992 bytes (~742 MB), más el proyector F16 (~331 MB).
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y también en CPU.
- GPU recomendadas para producción: no se especifican; por tamaño, cualquier GPU moderna es suficiente. Para lotes grandes se puede usar A100 o H100, aunque el cuello de botella será el preprocesado de imagen, no el modelo.
- Opciones de despliegue: `llama-mtmd-cli` para CLI y `llama-server` con `LLAMA_ARG_FINE_ROUTE=1` para servidor. Requiere una build de `llama.cpp` del PR #33607 o posterior a su merge. La versión estándar de Ollama no carga esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 500M (esta conversion) | 500 M | No disponible | Apache 2.0 | GGUF | Requiere build de llama.cpp con PR #33607 |
| ibm-granite/granite-docling-v2-500m (original) | 500 M | No disponible | Apache 2.0 | Safetensors (HF) | Referencia oficial, incluye enrutador de densidad y cabezas mtp |
| Otros parsers de documentos open source | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Soporte de arquitectura no upstream: el modelo solo carga con una build de `llama.cpp` del PR #33607 o posterior a su merge; la release estándar de Ollama no lo soporta.
- El enrutador de densidad del checkpoint original no se incluye en estos GGUF, por lo que la ruta coarse/fine debe elegirse manualmente con `--fine-route`.
- No se incluyen las cabezas de decodificación especulativa `mtp.*`, por lo que no se aprovecha esa aceleración.
- El proyector debe mantenerse en F16; el autor advierte que no se recomienda cuantizar a baja precisión los mergers deepstack.
- Idioma declarado: solo inglés. El uso con otras escrituras (persa RTL) está verificado anecdóticamente pero no soportado oficialmente.
- Riesgo de alucinación en la estructura DocTag: al ser un modelo generativo, puede omitir o inventar etiquetas en documentos complejos o de baja calidad.
- No se documentan sesgos específicos, pero al estar entrenado principalmente en inglés puede degradarse con documentos en otras lenguas o con tipografías no latinas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y términos del modelo base original de IBM.
- El repositorio de la conversión tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Conversión GGUF: https://huggingface.co/MohammadAminDHM/granite-docling-v2-500m-llama.cpp
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33607
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
