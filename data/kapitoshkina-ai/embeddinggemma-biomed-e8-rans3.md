# kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS3

## Resumen

EmbeddingGemma-Biomed-E8-RANS3 es una version cuantizada del modelo de embeddings google/embeddinggemma-biomed, publicada por kapitoshkina-ai (bespoke ontology) en el hub de Hugging Face el 22 de diciembre de 2026. El modelo esta orientado a la extraccion de caracteristicas y embeddings para texto clinico y biomedico, con idioma declarado en ingles. Su pipeline tag es feature-extraction y el repositorio ocupa 1,1 GB.

La release se presenta como una cuantizacion "E8-RANS3" basada en codificacion entropica rANS sobre la lattice de Gosset E8, con codigo nativo en C++17 ("bespoke-dsv41-cpp17") en lugar de una libreria estandar de inferencia. La model card menciona cifras de almacenamiento y verificacion: 49/49 matrices PLE BF16 sin perdidas, 103,26 GiB para el almacen Engram-E8-HiFi8 y un sello criptografico NIST FIPS 205 SLH-DSA de 29.792 B. No se proporcionan parametros del modelo base, longitud de contexto original ni resultados de benchmarks.

La relevancia de esta ficha radica en su uso en recuperacion de informacion sobre textos clinicos (RAG, busqueda semantica, deduplicacion de registros), pero conviene advertir que la model card contiene muchas afirmaciones de cumplimiento normativo (ISO 13485, ISO 27001, ISO 42001, California AB-2013, SB-942) sin documentacion verificable en la informacion disponible, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings (Google EmbeddingGemma); la release se describe como cuantizacion E8-RANS con codificacion entropica rANS sobre lattice E8. No se detalla la arquitectura original en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | La model card menciona 1.048.576 tokens en su descripcion de "B=4..8 Box3D" y page leases, pero no especifica el contexto del encoder base |
| Tipos de cuantizacion | "E8-RANS3" (rANS sobre lattice E8); tambien se mencionan variantes "E8-RANS4" y "Engram-E8-HiFi8" en el ecosistema del autor. No se especifica un formato de cuantizacion estandar (int8, int4, etc.) |
| Idiomas soportados | Ingles (tag `en` en la model card); la metadata de HF indica "no disponibles" |
| Licencia | health-ai-developer-foundations (license_name: health-ai-developer-foundations; license: other) |
| Formato de pesos | Pesos nativos gestionados por la libreria `bespoke-dsv41-cpp17` (no se declara safetensors ni GGUF); el repo pesa 1,1 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que este repositorio es una release cuantizada (`base_model_relation: quantized`) del modelo base google/embeddinggemma-biomed. La arquitectura subyacente es la de un modelo de embeddings tipo encoder de texto de Google, orientado a consumo mediante `pipeline_tag: feature-extraction`. Sobre esa base, el autor aplica una cuantizacion propia denominada E8-RANS3, basada en codificacion entropica rANS sobre la lattice de Gosset E8, implementada en una libreria nativa en C++17 (`bespoke-dsv41-cpp17`) sin dependencias de Python.

La model card afirma que se preservan sin perdidas las 49 matrices PLE BF16 (49/49), que el almacen Engram-E8-HiFi8 ocupa 103,26 GiB con 280 bytes por fila y 396.026.528 filas, y que se usan superpaginas `.kvblk v3` de 8.192 bytes y comprobaciones "KDL EST". Tambien menciona "5/5" teoremas verificados en Lean 4 y nanoda, 48/48 mutantes, y un sello criptografico NIST FIPS 205 SLH-DSA-SHA2-256s de 29.792 bytes. No se describen los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO.

Las cifras anteriores describen el envoltorio de ingenieria de la release, no mejoras del modelo de embeddings en si. No se ha publicado informacion verificable sobre el procedimiento de cuantizacion en la informacion disponible.

## Capacidades

- Extraccion de embeddings de texto (feature-extraction) para textos en ingles, orientada al dominio biomedico y clinico.
- Generacion de vectores para busqueda semantica, recuperacion de informacion y similitud coseno.
- Soporte de RAG sobre corpus clinicos, con la advertencia de que no se documenta la ventana de contexto efectiva del encoder.
- Uso offline y "zero egress" segun la model card, mediante el runtime nativo C++17 del autor.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, tool calling, agentes, vision, audio ni modo de pensamiento ("thinking mode") en la informacion disponible.
- No se documenta soporte multilingue; el unico idioma declarado es ingles.

## Casos de uso

- Busqueda semantica en historiales clinicos: indexar notas de historia clinica en ingles y recuperar documentos relevantes por similitud coseno, aprovechando el ajuste biomedico del modelo base y el formato compacto de 1,1 GB.
- RAG en asistencia clinica documental: usar el modelo como embedder en un pipeline de recuperacion para responder preguntas sobre guias clinicas y protocolos medicos en ingles.
- Deduplicacion y normalizacion de vocabularios medicos: agrupar conceptos equivalentes (diagnosticos, medicamentos, procedimientos) por proximidad en el espacio de embeddings.
- Clasificacion de documentos sanitarios: entrenar clasificadores lineales sobre los embeddings para categorizar registros por especialidad o gravedad.
- Recomendacion de articulos cientificos biomedicos: calcular similitud entre abstracts y perfiles de investigacion para sugerir lecturas relacionadas.
- Deteccion de codificacion inconsistente en bases de datos: comparar embeddings de codigos CIE-10 o SNOMED con descripciones libres para detectar discrepancias.
- Despliegue en entornos aislados: ejecutar inferencia sin salida a red ('zero egress') en entornos con requisitos de privacidad, segun las afirmaciones del autor, aunque esto requiere validacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas del proceso de ingenieria (por ejemplo, 10/10 gates ISO, 48/48 mutantes, Clopper-Pearson 0.939497) pero no reporta numeros de evaluacion sobre tareas de embeddings como MTEB, retrieval biomedico tipo BEIR-BioASQ o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repo pesa 1,1 GB, por lo que la cuantizacion deberia caber en GPUs de consumo, pero no se especifica la huella en memoria de la descompresion rANS en tiempo de ejecucion.
- GPUs recomendadas por el autor: 5x AMD Instinct MI50 (gfx906, 300 CUs, 128 GiB HBM2), 3x Tenstorrent Blackhole P150A y AMD EPYC 7542 de 26 nucleos; tambien se referencian tracks CUDA 13.0 y TPU v6e en los repositorios hermanos.
- Cabida en GPU de consumo: probablemente si atendiendo al tamano de 1,1 GB, aunque no se publican requisitos minimos; las configuraciones descritas por el autor son de centro de datos.
- Opciones de despliegue: runtime nativo `bespoke-dsv41-cpp17` (C++17). No se anuncia soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|---|
| EmbeddingGemma-Biomed-E8-RANS3 (este) | no disponible | no disponible en el encoder base | Biomedico (heredado de google/embeddinggemma-biomed) | health-ai-developer-foundations | runtime propietario C++17 (E8-RANS) | HF, 0 descargas, 0 likes a fecha de la ficha |
| google/embeddinggemma-biomed | no disponible | no disponible | Biomedico | terminos HAI-DEF de Google | safetensors (formato original de EmbeddingGemma) | HF (modelo base referenciado) |
| EmbeddingGemma (Google) | no disponible en la informacion | no disponible | Generalista | Gemma terms | safetensors | HF |

La comparativa se limita al modelo base y su familia, ya que no se proporcionan datos de terceros en la informacion disponible. Las diferencias principales entre esta release y el modelo base son el runtime nativo y la cuantizacion E8-RANS3, no una mejora documentada de calidad.

## Limitaciones y advertencias

- Riesgo de alucinacion: en tareas de recuperacion no hay riesgo directo de invencion de texto, pero si de falsos positivos por similitud mal calibrada, especialmente si la cuantizacion introduce deriva numerica no documentada.
- No hay benchmarks publicados que validen que la cuantizacion E8-RANS3 preserve la calidad de recuperacion del modelo base; las afirmaciones de "lossless" se refieren a matrices BF16 PLE concretas y no a la calidad end-to-end.
- La model card contiene afirmaciones extensas de certificacion (ISO 13485, ISO 27001, ISO 42001, ISO 5725-2, California AB-2013 y SB-942, verificado con Lean 4, sello NIST FIPS 205) sin documentacion accesible en la informacion disponible; no deben asumirse cumplimientos regulatorios.
- Licencia: health-ai-developer-foundations, ligada a terminos de Google para IA sanitaria; las condiciones de uso comercial y clinico deben revisarse en el enlace oficial antes de cualquier despliegue.
- Idioma: solo ingles declarado; el uso con textos en castellano no esta respaldado por la documentacion.
- Dependencia de un runtime propietario en C++17 (bespoke-dsv41-cpp17) sin soporte claro de vLLM, llama.cpp u Ollama, lo que complica la integracion y mantenimiento en produccion.
- El repositorio presenta 0 descargas y 0 likes a la fecha de la ficha y su autoría se atribuye a un tercero no afiliado a Google; procede con precaucion y validacion propia antes de adoptarlo.
- No se especifican parametros del modelo, contexto efectivo del encoder ni requisitos minimos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS3
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Hermano E8-RANS4 en HF: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Repositorio GitHub Track 1 (bare-metal): https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans
- Repositorio GitHub Track 2 (TPU v6e): https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans-tpu
- Repositorio GitHub Track 3 (CUDA 13.0): https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans-cuda
- Ancla de flota: https://github.com/bespokeontology/dsv41-flash-1214-e8-rans
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio del autor: https://bespokeontology.com
