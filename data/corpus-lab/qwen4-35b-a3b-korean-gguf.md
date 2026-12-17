# Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF

## Resumen

Qwen4-35B-A3B-Korean-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen, ajustado al coreano por Corpus-Lab y empaquetado para su ejecucion local en Apple Silicon y GPUs de consumo mediante llama.cpp, LM Studio u Ollama. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales en pesos completos y una designacion "35B-A3B" que indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce drasticamente el coste computacional por inferencia frente a un modelo denso equivalente.

El ajuste se centra en mejorar el coreano en tareas de lectura, generacion de prosa y supresion de mezcla de caracteres extranjeros (hanja, kana, cirilico), un problema frecuente en modelos multilingues. Segun la model card, el GGUF reduce la aparicion de caracteres no coreanos fuera de parentesis de 6.120 a 990 caracteres (-84%) en un conjunto de 130 textos largos de alto riesgo, y mejora Belebele en +11,14 puntos porcentuales y KMMLU en +5,5 puntos porcentuales respecto al modelo base.

El repositorio incluye un harness opcional (`korean_guard_client.py`) que actua como proxy local compatible con OpenAI para filtrar caracteres extranjeros en tiempo de respuesta, aunque requiere desactivar el streaming. El modelo se publica bajo licencia Apache 2.0 y esta orientado a despliegues locales en coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con atencion lineal fusionada, hiperconexiones y MTP (multi-token prediction) segun la model card |
| Parametros totales | 55.518.065.792 (pesos completos en metadatos del Hub); la nomenclatura del modelo indica ~35B totales |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (distribucion principal), Q8_0 para los 190 modulos ajustados; tablas PLE en IQ4_NL |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (882 tensores; repo de 128,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y de su variante FP8 ajustada por Corpus-Lab (`Corpus-Lab/Qwen4-35B-A3B-Korean-FP8`). La arquitectura es Mixture-of-Experts con atencion lineal fusionada, hiperconexiones y un sidecar MTP (multi-token prediction) fechado el 12/07, segun los detalles tecnicos de la model card. El ajuste coreano afecta a 190 modulos de proyeccion lineal clave, con 650.117.120 elementos, que se han reempaquetado en Q8_0 sobre los tensores BF16 del GGUF oficial de ggml-org para evitar la doble cuantizacion.

Los expertos de enrutamiento no entrenados (`ffn_*_exps`), la tabla PLE de n-gramas de 10,73 GiB (cuantizada en IQ4_NL) y las capas de atencion e hiperconexion se han tomado directamente del GGUF oficial en BF16. El proceso de cuantizacion usa imatrix y garantiza ausencia de valores NaN e Inf en los 882 tensores resultantes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en coreano e ingles, con enfasis en prosa coreana de calidad y supresion de caracteres extranjeros (hanja, kana, cirilico).
- Comprension lectora en coreano: la model card reporta mejoras en KorQuAD, Belebele y KMMLU respecto al modelo base.
- Procesamiento de imagenes y texto: el pipeline declarado es image-text-to-text, aunque la ejecucion con `--no-mmproj` en llama-server sugiere que el soporte multimodal puede requerir el proyector mmproj adicional.
- Razonamiento multietapa y modo de razonamiento configurable (la model card menciona la opcion `--reasoning off`).
- Soporte de conversacion multiturno y uso como asistente conversacional.
- Extraccion y citacion de documentos para tareas RAG, segun la guia de la model card que recomienda la version "temporada 2" para esos casos.
- Integracion mediante API compatible con OpenAI a traves de llama-server, LM Studio u Ollama.

## Casos de uso

- Generacion de prosa y ensayos en coreano: el modelo esta ajustado para prosa coreana de calidad y reduccion de caracteres extranjeros, lo que lo hace adecuado para redaccion de articulos, resumenes y textos largos en coreano sin necesidad de postprocesado.
- Comprension lectora y respuesta a preguntas sobre documentos: las mejoras en KorQuAD, Belebele y KMMLU permiten usar el modelo para responder preguntas sobre textos coreanos en aplicaciones de lectura asistida.
- Asistente conversacional local en coreano: con un modelo MoE de ~3B parametros activos, cabe en GPUs de consumo y Macs con Apple Silicon, lo que permite desplegar un chatbot en local con baja latencia.
- Resumen y reescritura de textos largos: la supresion de mezcla de caracteres extranjeros y la mejora en prosa lo hacen util para resumir documentos extensos en coreano.
- Traduccion asistida ingles-coreano: el soporte bilingue permite tareas de traduccion y adaptacion de contenido entre ambos idiomas.
- Extraccion de informacion estructurada en flujos RAG: la model card indica que la version "temporada 2" del modelo es preferible para citas JSON y extraccion de clausulas, pero la version actual sigue siendo valida para tareas generales de extraccion.
- Prototipado de agentes locales: la compatibilidad con API OpenAI y el harness incluido permiten integrar el modelo en pipelines de agentes que requieran ejecucion local sin dependencia de la nube.

## Benchmarks y rendimiento

Los datos disponibles en la model card son parciales y no constituyen una tabla completa de benchmarks. Se reportan las siguientes cifras:

| Metrica | Resultado | Referencia |
|---|---|---|
| KorQuAD 1.0 dev (muestra de 255 preguntas) | EM 72,16% / F1 90,24 | FP8 base: EM 68,63% (+3,53 pp) |
| Belebele | +11,14 pp | Respecto al modelo base |
| KMMLU | +5,5 pp | Respecto al modelo base |
| Caracteres extranjeros fuera de parentesis (130 textos) | 6.120 -> 990 (-84%) | Respecto al modelo base |
| Axis 7 (supresion de caracteres extranjeros) | 47,5% vs 62,5% | Temporada 1 vs temporada 2 |
| LongSum pure_ko | 97,22% vs 80,56% | Temporada 1 vs temporada 2 |

No se han publicado resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 128,3 GB, pero la cuantizacion Q4_K_M reduce el peso en disco a una fraccion de ese tamano; el modelo activa ~3B parametros por token, lo que reduce la VRAM necesaria en inferencia respecto a un modelo denso de 35B.
- GPU recomendadas: el modelo esta disenado para Apple Silicon Mac y GPUs de consumo; la model card menciona LM Studio, Ollama y llama.cpp, y referencia variantes para NVIDIA Blackwell (DGX Spark, RTX 5090) en otros repositorios de la misma familia.
- Cabe en GPU de consumo: si, segun la model card, en configuraciones de Apple Silicon y GPUs de consumo con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, Unsloth Desktop y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-GGUF | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Korean-FP8 | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (FP8) |
| Qwen4-35B-A3B-Korean-v2-GGUF | ~35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (GGUF) |

La comparativa se limita a variantes de la misma familia Qwen4-35B-A3B, ya que no se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La supresion de caracteres extranjeros no es completa con los pesos solos: la model card indica que se requiere el harness `korean_guard_client.py` para acercarse a cero incidencias en tareas de alto riesgo.
- El harness requiere desactivar el streaming (`stream: false`) para funcionar; con streaming activado, el proxy pasa el texto sin corregir.
- LM Studio no permite insertar el proxy en su interfaz de chat; es necesario usar LM Studio como servidor y conectar un cliente OpenAI compatible al proxy.
- El modelo esta optimizado para coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- La model card advierte de que la version "temporada 2" es preferible para tareas de RAG, citas JSON y extraccion de clausulas; la version actual (temporada 1) es mas adecuada para prosa y conversacion general.
- El soporte multimodal (image-text-to-text) puede requerir el proyector mmproj, que la model card desactiva explicitamente con `--no-mmproj` en el ejemplo de llama-server.

## Enlaces

- Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Modelo base FP8: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Variante temporada 2 GGUF: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante temporada 2 Basalt (Blackwell): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante temporada 2 Splash 8-bit (MLX): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante temporada 2 Splash 4-bit (MLX): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Harness: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF/resolve/main/harness/korean_guard_client.py
- Perfil del autor en X: https://x.com/wowhit55
