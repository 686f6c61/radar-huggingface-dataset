# kindlingai/embeddinggemma-2-exlr8-mixed-k

## Resumen

EmbeddingGemma 2 (exlr8) es una versión cuantizada del modelo de embeddings `google/embeddinggemma-2` publicada por kindlingai. Se trata de un modelo multimodal de extracción de características (feature-extraction) que cubre cuatro torres (texto, visión, audio y global) y que ha sido comprimido mediante el esquema de cuantización propietario `exlr8` (versión `exlr8-v4`), que combina matrices trellis de baja precisión con embeddings de vocabulario escalados por fila en FP8.

El modelo ofrece tres anchos de bits seleccionables mediante manifiestos (`bit400`, `bit300` y `bit200`), con tamaños de descarga que van de 500,7 MB a 648,1 MB. La propuesta es relevante porque permite desplegar un modelo de embeddings multimodal de alta calidad en entornos con restricciones de memoria, manteniendo una similitud coseno frente a BF16 de 0,9946 en el modo por defecto (`bit400`) y un delta medio de recuperación de +0,0015.

La publicación está orientada al servidor `Tessera` de kindlingai, que descarga únicamente el vocabulario compartido y el directorio `dense/kN/` seleccionado por el manifiesto, reduciendo el ancho de banda y el almacenamiento necesarios en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal derivado de google/embeddinggemma-2; torres de texto, visión, audio y global) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8-v4: matrices trellis en k4, k3 y k2 (`pmul1x-f16`) más embeddings de vocabulario en FP8 con escalado por fila |
| Idiomas soportados | no disponible (los benchmarks cubren árabe, chino, hindi, alemán e inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`dense/exlr8-vocab.safetensors` y shards `dense/k4/`, `dense/k3/`, `dense/k2/`) |

## Arquitectura y entrenamiento

El modelo base es `google/embeddinggemma-2` (revisión `f9972ac22e696a105c482202646979e33e4b5a1e`), un modelo de embeddings multimodal con cuatro torres: texto, visión, audio y global. La versión publicada por kindlingai no modifica la arquitectura sino la representación de los pesos: se reemplazan las matrices densas por matrices trellis cuantizadas (`pmul1x-f16`) en tres anchos de bits (k4, k3 y k2) y se mantienen los embeddings de vocabulario en FP8 con escalado por fila.

El proceso de cuantización se realizó con el codificador `exlr8enc` v0.1.36 usando el perfil `embedding_gemma2`, códec `pmul1x-f16`, refinamiento `64,32,96`, damping 0.025 y `gss-width` 3. La calibración empleó 60 conjuntos de datos multimodales con 3,70M de tokens de texto, 4,00M de parches de visión y 321k fotogramas de audio, verificando 323 de 323 sitios de Hessian. Se comprobaron las 467 matrices con checksums `xxhash64` por bloque y paridad de decodificación con el cargador de `exlr8`, además de checksums SHA-256 por archivo en `hashes/`.

## Capacidades

- Extracción de embeddings multimodales: cubre texto, visión y audio a través de las cuatro torres del modelo base.
- Generación de representaciones de 768 dimensiones (los benchmarks de similitud coseno se reportan en 768-d).
- Recuperación de información (retrieval) multilingüe: los benchmarks cubren árabe, chino, hindi y alemán además de inglés.
- Búsqueda semántica en código: evaluado en CSN para Python, Java y Go.
- Similitud semántica de frases: evaluado en STS-B con correlación de Spearman.
- Soporte de selección de ancho de bits en tiempo de carga mediante manifiestos (`bit400`, `bit300`, `bit200`).
- No se documentan capacidades de generación de texto, tool calling, agentes ni modo de razonamiento; el pipeline declarado es `feature-extraction`.

## Casos de uso

- Búsqueda semántica multilingüe en producción: el modelo genera embeddings comparables entre consultas y documentos en árabe, chino, hindi, alemán e inglés, con un delta medio de recuperación de +0,0015 en `bit400` frente a BF16, lo que permite desplegarlo sin pérdida apreciable de calidad.
- Recuperación de código en repositorios: los resultados en CSN (Python 0,9539, Java 0,9167, Go 0,9674 en `bit400`) lo hacen adecuado para indexar código y localizar fragmentos relevantes en herramientas de desarrollo.
- Sistemas de recomendación y deduplicación de contenido multimodal: al cubrir texto, visión y audio, permite calcular similitud entre elementos de distinta modalidad en un mismo espacio vectorial.
- Indexación en dispositivos con memoria limitada: el modo `bit200` ocupa 500,7 MB de descarga, lo que facilita el despliegue en entornos con restricciones de almacenamiento o ancho de banda, a costa de un delta medio de recuperación de -0,0383.
- Clasificación y agrupamiento de documentos: los embeddings de 768 dimensiones sirven como entrada para clustering, clasificación zero-shot o detección de temas sin necesidad de un modelo generativo.
- Filtrado y moderación de contenido: la similitud coseno frente a prototipos permite marcar contenido cercano a categorías definidas, con la ventaja de un modelo compacto y de bajo coste de inferencia.
- Servido gestionado con Tessera: el comando `tesserax serve kindlingai/embeddinggemma-2-exlr8-mixed-k --task embed --manifest bit300` descarga solo el vocabulario compartido y el directorio `dense/kN/` seleccionado, simplificando el despliegue en producción.

## Benchmarks y rendimiento

| Tarea | BF16 | bit400 (K4) | Delta | bit300 (K3) | Delta | bit200 (K2) | Delta |
|---|---:|---:|---:|---:|---:|---:|---:|
| SciFact | 0,8514 | 0,8544 | +0,0030 | 0,8489 | -0,0025 | 0,7460 | -0,1054 |
| NFCorpus | 0,3691 | 0,3639 | -0,0052 | 0,3653 | -0,0038 | 0,3272 | -0,0419 |
| ArguAna | 0,5887 | 0,5949 | +0,0063 | 0,6010 | +0,0123 | 0,5957 | +0,0070 |
| XPQA Arabic | 0,4657 | 0,4719 | +0,0062 | 0,4611 | -0,0046 | 0,3841 | -0,0816 |
| XPQA Chinese | 0,6307 | 0,6387 | +0,0081 | 0,6399 | +0,0093 | 0,5993 | -0,0314 |
| XPQA Hindi | 0,7437 | 0,7460 | +0,0023 | 0,7467 | +0,0030 | 0,7200 | -0,0237 |
| XPQA German | 0,7526 | 0,7497 | -0,0029 | 0,7411 | -0,0116 | 0,6779 | -0,0748 |
| CSN Python | 0,9550 | 0,9539 | -0,0011 | 0,9541 | -0,0010 | 0,9398 | -0,0153 |
| CSN Java | 0,9163 | 0,9167 | +0,0004 | 0,9146 | -0,0017 | 0,8971 | -0,0191 |
| CSN Go | 0,9667 | 0,9674 | +0,0007 | 0,9651 | -0,0015 | 0,9504 | -0,0163 |
| STS-B (Spearman) | 0,8750 | 0,8740 | -0,0009 | 0,8705 | -0,0044 | 0,8563 | -0,0186 |
| Delta medio | — | — | +0,0015 | — | -0,0006 | — | -0,0383 |

| Metrica adicional | bit400 | bit300 | bit200 |
|---|---:|---:|---:|
| Solapamiento Top-10 con BF16 (media de retrieval) | 89,7% | 81,3% | 62,7% |
| Coseno multimodal en held-out (1.188 filas, 768-d) | 0,9946 | 0,9801 | 0,9302 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de descarga del vocabulario más el directorio denso es de 648,1 MB (`bit400`), 579,2 MB (`bit300`) y 500,7 MB (`bit200`), lo que sugiere una huella en memoria del orden de 1-2 GB incluyendo buffers de activaciones y runtime.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: el tamaño reducido de los pesos sugiere que cabe en GPUs de consumo con al menos 2-4 GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: servidor `Tessera` de kindlingai (`tesserax serve ... --task embed --manifest bit300`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 2,7 GB, aunque Tessera descarga solo el vocabulario compartido (135,5 MB) y el directorio `dense/kN/` seleccionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kindlingai/embeddinggemma-2-exlr8-mixed-k | no disponible | no disponible | no disponible | safetensors (exlr8) | Cuantización exlr8 en k4/k3/k2; multimodal (texto, visión, audio); 500-648 MB |
| google/embeddinggemma-2 (BF16) | no disponible | no disponible | no disponible | safetensors | Modelo base sin cuantizar; referencia de calidad en los benchmarks |
| Otras cuantizaciones de embeddinggemma-2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible datos de benchmarks frente a modelos de embeddings alternativos (por ejemplo, de la familia E5, BGE o GTE); la única comparación documentada es frente al modelo base en BF16.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; antes de un uso comercial es necesario consultar la licencia del modelo base `google/embeddinggemma-2` y confirmar la del repositorio publicado.
- El modo `bit200` degrada de forma notable la calidad en SciFact (-0,1054), XPQA Arabic (-0,0816) y XPQA German (-0,0748), con un solapamiento Top-10 con BF16 del 62,7%; no es recomendable para tareas de recuperación sensibles a la precisión.
- El modo `bit300` mantiene un delta medio de -0,0006, pero pierde hasta -0,0116 en XPQA German y reduce el solapamiento Top-10 al 81,3%.
- El modelo está orientado exclusivamente a extracción de características; no genera texto ni soporta tool calling o razonamiento multi-paso.
- La longitud de contexto no está documentada, lo que impide planificar el truncado de documentos largos sin consultar la model card del modelo base.
- El despliegue está documentado únicamente con el servidor Tessera de kindlingai; no se garantiza compatibilidad con otros runtimes de inferencia.
- El proceso de cuantización depende de un esquema propietario (`exlr8-v4`) y de un cargador específico, lo que puede dificultar la portabilidad a otros ecosistemas.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de embeddings, el riesgo principal es la pérdida de calidad en recuperación, no la generación de texto.
- Los idiomas soportados no están listados explícitamente; los benchmarks cubren árabe, chino, hindi, alemán e inglés, pero no se garantiza cobertura de otros idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kindlingai/embeddinggemma-2-exlr8-mixed-k
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del codificador exlr8: https://github.com/kindlingai/exlr8
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, demos o repositorios del servidor Tessera.
