# MyEcoria/olala-VL-GGUF

## Resumen

olala-VL-GGUF es la colección de cuantizaciones GGUF del modelo multimodal MyEcoria/olala-VL (v4), un vision-language model de arquitectura híbrida Mamba3 y Mixture of Experts con codificador visual SigLIP2-SO400M-NaFlex. El modelo base combina unos 6.775 millones de parámetros totales con aproximadamente 1.000 millones de parámetros activos en texto gracias a 256 expertos enrutados, lo que permite ejecutar inferencia multimodal en GPUs de consumo. El autor, MyEcoria, lo entrenó de extremo a extremo en una única AMD Radeon RX 9070 de 16 GB.

El repositorio publica 23 variantes de cuantización con calibración imatrix y protección dinámica de tensores (nomenclatura UD), desde BF16 hasta 2 bits, junto con tres proyectores visuales mmproj (BF16, F16 y Q8_0) que se emparejan con cualquier cuantización del lenguaje. La relevancia práctica reside en la amplia matriz de idiomas declarada (ocho idiomas con chat visual nativo y generalización zero-shot adicional en neerlandés, coreano, árabe y polaco), en el soporte de conversaciones multi-turno con visión y modo de razonamiento, y en que las variantes de 4 a 6 bits caben en GPUs de 8 GB de VRAM.

La licencia Apache 2.0 y el pipeline image-text-to-text lo sitúan como una alternativa abierta y desplegable localmente frente a VLMs propietarios. No obstante, la activación de visión exige compilar un fork específico de llama.cpp con un parche incluido, por lo que la integración no es directa en herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba3 + MoE con codificador visual SigLIP2-SO400M-NaFlex y 36 bloques VisionFFN |
| Parametros totales | 6.775.272.608 (metadatos del Hub) |
| Parametros activos | Aproximadamente 1.000 millones en ruta de texto (256 expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 23 variantes: BF16, Q8_K_XL, Q8_0, Q6_K_XL, Q6_K, Q5_K_XL, Q5_K_M, Q5_K_S, Q4_K_XL, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_XL, IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_M y otras hasta 2 bits; proyectores mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | en, fr, es, de, it, pt, zh, ja (nativos) y generalización zero-shot declarada del 99,2% en nl, ko, ar, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf), más parche olala-vl-llama-cpp.patch para llama.cpp |

## Arquitectura y entrenamiento

olala-VL v4 emplea una arquitectura híbrida que combina capas Mamba3 con una capa Mixture of Experts de 256 expertos enrutados en la rama de texto, de los cuales solo una fracción se activa por token (unos 1.000 millones de parámetros activos sobre 6.775 millones totales). La rama visual utiliza el codificador SigLIP2-SO400M-NaFlex con un MLP de Unshuffle 2×2 y un token image_newline, y el modelo añade 36 bloques VisionFFN en las capas de visión. La cuantización se ha realizado con una matriz imatrix calibrada con 120 fragmentos multilingües y protección dinámica de tensores (capas ffn_latent_up, attn_output y ffn_down_shexp en BF16, capas pico blk.0, blk.1, blk.5 y blk.19 protegidas, y los 36 bloques VisionFFN en Q6_K, Q8_0 y BF16).

El entrenamiento se realizó de extremo a extremo en una sola AMD Radeon RX 9070 de 16 GB. La model card menciona correcciones específicas de la versión v4: chat visual nativo en ocho idiomas con generalización zero-shot, respuestas en frases completas por defecto (frente a formato restringido cuando se solicita), corrección del multi-turno en visión y modo de razonamiento, y 256 expertos de texto congelados y exactos. No se especifican el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos están marcados como no disponibles.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Conversaciones multi-turno con visión, con corrección específica del multi-turno en la versión v4.
- Modo de razonamiento (thinking) con etiquetas think, según la model card.
- Respuestas en frases completas por defecto y formato restringido cuando se solicita.
- Multilingüismo nativo en en, fr, es, de, it, pt, zh y ja, con generalización zero-shot declarada del 99,2% en nl, ko, ar y pl.
- Matemáticas y razonamiento numérico (evaluado en GSM8K y CountBenchQA).
- Comprensión de imágenes con conteo de objetos y preguntas de atributos (evaluado en RePOPE y CountBenchQA).
- Capacidad de tool calling y function calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible como característica declarada, aunque el modo thinking puede habilitar cadenas de razonamiento.

## Casos de uso

- Asistente de atención al cliente con imágenes: el modelo procesa capturas de pantalla o fotos de productos y mantiene conversaciones multi-turno con contexto de imagen, útil para soporte de e-commerce donde el usuario adjunta una foto del defecto o del pedido.
- Generación de descripciones y etiquetado de contenido visual: para catálogos de productos o archivos de imágenes, el modelo produce descripciones en ocho idiomas nativos, lo que permite etiquetado multilingüe sin modelos separados.
- Extracción de información de documentos con imagen: facturas, formularios o tickets fotografiados pueden convertirse en texto estructurado con preguntas guiadas en los idiomas del usuario.
- Análisis de accesibilidad y contenido para revisión humana: precribado de imágenes con conteo de objetos y preguntas de atributos (capacidad evaluada en RePOPE y CountBenchQA) para priorizar revisiones.
- Razonamiento matemático sobre problemas con contexto visual: ejercicios de libros o pizarras fotografiadas, aprovechando que las cuantizaciones mantienen rendimiento en GSM8K (76% en BF16, 80% en Q6_K) con tamaños de 6 GB.
- Despliegue local en estaciones de trabajo con GPU de consumo: las variantes UD-Q4_K_M (4,62 GiB) y UD-IQ4_NL (4,33 GiB) caben en GPUs de 8 GB y ofrecen 33-38,7 tokens por segundo en una RX 9070, adecuadas para prototipos y uso profesional individual.
- Asistentes de razonamiento en idiomas minoritarios dentro de Europa: con generalización zero-shot en neerlandés, polaco y coreano, el modelo puede atender consultas en idiomas no incluidos en el entrenamiento declarado con una tasa de acierto del 99,2% según el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor con mmproj-Q8_0 en una AMD Radeon RX 9070 (ROCm), según la tabla comparativa de las 23 cuantizaciones. Las métricas de ARC-Challenge (n=50), GSM8K (n=25), RePOPE (n=30) y CountBenchQA (n=20) son evaluaciones reducidas.

| Variante | Tamano | WikiText-2 PPL (fidelidad) | ARC-C | GSM8K | RePOPE | Count | Overall | Velocidad RX 9070 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 12,66 GiB | 15,13 (100,0%) | 68% | 76% | 96,7% | 70% | 77,7% | 29,5 t/s |
| Q8_0 | 6,40 GiB | 15,13 (100,0%) | 72% | 76% | 96,7% | 65% | 77,4% | 37,9 t/s |
| UD-Q6_K_XL | 6,39 GiB | 15,15 (99,9%) | 74% | 76% | 96,7% | 70% | 79,2% | 37,5 t/s |
| UD-Q5_K_XL | 6,23 GiB | 15,17 (99,7%) | 68% | 68% | 96,7% | 70% | 75,7% | 49,2 t/s |
| UD-Q4_K_M | 4,62 GiB | 15,48 (97,7%) | 70% | 72% | 96,7% | 70% | 77,2% | 33,0 t/s |
| UD-IQ4_NL | 4,33 GiB | 15,51 (97,5%) | 68% | 68% | 96,7% | 70% | 75,7% | 38,7 t/s |
| UD-IQ3_S | 3,96 GiB | 16,57 (91,3%) | 76% | 64% | 96,7% | 75% | 77,9% | 37,1 t/s |
| UD-IQ3_XXS | 3,83 GiB | 17,47 (86,6%) | 68% | 72% | 93,3% | 60% | 73,3% | 37,5 t/s |
| UD-Q2_K_XL | 4,34 GiB | 17,44 (86,8%) | 64% | 60% | 93,3% | 75% | 73,1% | 27,4 t/s |

Además, el autor declara paridad verificada entre Q8_0 y UD-Q4_K_M en llama-server con ROCm (n=80 en visión y 480 elementos de UX multilingüe): visión 76,3% frente a 79,7% (diferencia de +3,32 puntos, acuerdo del 95,0%) e idioma de respuesta 100,0% en ambos casos.

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 3,8 GiB (UD-IQ3_XXS) hasta 12,7 GiB (BF16) para la rama de texto, más 550 MiB (mmproj-Q8_0) o 806 MiB (mmproj-BF16/F16) para el proyector visual.
- GPUs recomendadas: AMD Radeon RX 9070 de 16 GB es el hardware de referencia del autor; por tamaño de pesos, cualquier GPU con 8 GB o más puede ejecutar CUDA-Q4_K_M o superior, y las variantes de 3-4 bits caben en GPUs de 6-8 GB.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB (UD-Q4_K_M, UD-IQ4_NL, UD-Q5_K_S) y presumiblemente en 6 GB con variantes de 3 bits, siempre que se sume la VRAM del proyector mmproj.
- Opciones de despliegue: llama.cpp mediante el fork OVHai-LLM/llama.cpp con el parche olala-vl-llama-cpp.patch incluido (necesario para visión); llama-server con ROCm; vLLM, TGI y Ollama no están declarados en la información disponible.
- Latencia y throughput estimados: entre 27,4 y 49,4 tokens por segundo en RX 9070 con ROCm según la tabla del autor (por ejemplo, 33,0 t/s en UD-Q4_K_M y 37,9 t/s en Q8_0).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La ficha no incluye benchmarks frente a otros VLMs abiertos de tamaño similar (como Qwen2-VL, InternVL o Llama-3.2-Vision) ni comparativas de licencia o disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olala-VL-GGUF (v4) | 6,78B totales / ~1B activos | No disponible | 77,7% overall en BF16 (evaluación propia del autor) | Apache 2.0 | GGUF en Hugging Face, requiere fork de llama.cpp para visión |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; no hay evaluación de sesgos demográficos, de género ni culturales.
- Riesgo de alucinación: el modelo es un VLM generativo y puede producir descripciones o respuestas incorrectas sobre imágenes; las evaluaciones del autor usan muestras pequeñas (n=20 a n=50 por tarea), por lo que los porcentajes tienen alta incertidumbre estadística.
- Evaluaciones reducidas: los benchmarks declarados (ARC-C n=50, GSM8K n=25, RePOPE n=30, CountBenchQA n=20) no son comparables con evaluaciones completas de referencia.
- Limitación de integración: la visión solo funciona compilando el fork de llama.cpp con el parche olala-vl-llama-cpp.patch; sin él, el modelo queda restringido a texto o falla con visión. No hay soporte declarado en vLLM, Ollama ni TGI.
- Idiomas: los ocho idiomas nativos están declarados, pero la evaluación de UX multilingüe se limita a 480 elementos; la generalización zero-shot del 99,2% en nl, ko, ar y pl procede solo del autor y no está verificada de forma independiente.
- Cuantizaciones extremas: en 2 y 3 bits agresivos la fidelidad cae (86,6% de fidelidad en IQ3_XXS, 86,8% en Q2_K_XL), con riesgo de degradación en tareas de visión y matemáticas.
- Tamaño del repositorio: 371,1 GB en total, lo que implica un coste de almacenamiento y descarga elevado si se quiere acceder a todas las variantes.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del codificador SigLIP2 (Google) y del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B antes de producción.
- Contexto: la longitud de contexto no está publicada, por lo que no se puede garantizar el rendimiento en documentos largos o conversaciones extensas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base: https://huggingface.co/MyEcoria/olala-VL
- Modelo base OVHaiLLM: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Codificador visual SigLIP2: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Parche llama.cpp: olala-vl-llama-cpp.patch (incluido en el repositorio)
- Matriz imatrix: olala-vl.imatrix (incluida en el repositorio)
