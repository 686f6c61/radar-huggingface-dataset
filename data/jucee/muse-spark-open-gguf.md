# jucee/Muse-Spark-Open-GGUF

## Resumen

Muse Spark Open 816B-A42B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por meta-models, con 819.991.575.808 parámetros totales y 42B parámetros activos por token (según se deduce de la nomenclatura A42B). Esta ficha documenta la cuantización GGUF publicada por el usuario jucee, optimizada específicamente para su ejecución en Apple Silicon mediante la aplicación Jucee, una herramienta de código abierto que permite ejecutar modelos de gran tamaño en uno o varios Macs.

La relevancia de esta publicación radica en que hace accesible un modelo de casi 820B parámetros en hardware de consumo Apple Silicon mediante cuantización agresiva UD-IQ2_XXS (210 GiB) y decodificación especulativa sin pérdida con el drafter DFlash 2. El repositorio incluye además el codificador visual Perception Encoder en formato Q8_0, lo que habilita capacidades multimodales de lectura de imágenes.

El modelo está pensado para despliegues locales en Mac Studio y MacBook Pro con chip M5, con soporte de reparto tensorial asimétrico sobre Thunderbolt 5 RDMA entre varias máquinas. La licencia es la muse-model-license, de tipo "other", lo que exige revisión específica antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 819.991.575.808 (aproximadamente 820B) |
| Parámetros activos | 42B (deducido de la nomenclatura A42B) |
| Longitud de contexto | Evaluado hasta 32K tokens en los benchmarks publicados; máximo oficial no disponible |
| Tipos de cuantización | UD-IQ2_XXS (210,08 GiB, 6 shards); codificador visual en Q8_0 (2,03 GiB); drafter DFlash 2 en Q8_0 (4,43 GiB) |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (tipo "other") |
| Formato de pesos | GGUF (sharded, 6 archivos) + mmproj GGUF para visión + GGUF del drafter |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo MoE con aproximadamente 820B parámetros totales y 42B activos, lo que sitúa la ratio de activación en torno al 5 % del total. No se dispone de detalles sobre el número de expertos, el número de capas, el mecanismo de atención ni la composición del dataset de entrenamiento en la información proporcionada. Tampoco se especifica si hubo fases de RLHF, DPO u otro tipo de alineamiento.

La innovación técnica destacable en esta publicación es la integración de decodificación especulativa sin pérdida mediante DFlash 2, un drafter de 4,43 GiB convertido desde nvidia/Muse-Spark-Open-816B-A42B-DFlash2 bajo el NVIDIA Open Model Agreement. Según los datos del autor, esta técnica permite alcanzar velocidades de decodificación de 31,6 a 35,7 tok/s en un Mac Studio M5 Ultra de 256 GB, con prefill de 807 a 884 tok/s según la longitud de contexto. El modelo incorpora además un codificador visual Perception Encoder que habilita la lectura de imágenes a partir de la versión 0.2.1 de la aplicación Jucee.

## Capacidades

- Generación de texto conversacional en modo multi-turno, según la etiqueta "conversational" del repositorio.
- Razonamiento y generación de código: capacidades inferidas por la categoría del modelo, aunque no se detallan en la información disponible.
- Visión: lectura y comprensión de imágenes mediante el codificador Perception Encoder (mmproj-Q8_0.gguf), disponible desde Jucee v0.2.1.
- Decodificación especulativa sin pérdida con DFlash 2, que acelera la generación sin alterar la distribución de salida.
- Ejecución distribuida: soporte de reparto tensorial asimétrico sobre Thunderbolt 5 RDMA entre varios Macs.
- Streaming desde SSD: posibilidad de ejecutar el modelo en un Mac de 128 GB con streaming de expertos desde disco.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con APIs compatibles, aunque no se detalla el mecanismo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac Studio: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, aprovechando los 31-35 tok/s de decodificación para respuestas fluidas sin depender de la nube.
- Análisis de documentos e imágenes en local: gracias al codificador visual Perception Encoder, se pueden procesar capturas, diagramas o documentos escaneados junto con texto en un flujo multimodal completamente offline.
- Desarrollo de código asistido en estación de trabajo: la ventana de contexto de 32K permite incluir archivos completos y fragmentos de repositorio en el prompt, adecuado para tareas de refactorización o generación de tests en local.
- Despliegue distribuido en clúster de Macs: mediante el reparto tensorial TB5 RDMA entre un Mac Studio y un MacBook Pro, se puede servir el modelo en un entorno de oficina con hardware Apple existente, sin GPUs dedicadas.
- Investigación en privacidad de datos: al ejecutarse íntegramente en hardware local, el modelo es adecuado para experimentos con datos sensibles que no pueden enviarse a APIs externas.
- Prototipado de agentes autónomos: la combinación de contexto largo y decodificación especulativa permite iteraciones rápidas en bucles de razonamiento multi-paso, aunque la ausencia de datos sobre tool calling limita la integración con herramientas externas.
- Evaluación comparativa de cuantizaciones extremas: el formato UD-IQ2_XXS a 210 GiB permite estudiar la degradación de calidad frente a pesos completos en un modelo de 820B, útil para líneas de investigación sobre compresión.

## Benchmarks y rendimiento

Los únicos datos publicados son los de velocidad de inferencia medidos por el autor con Jucee v0.1.0 sobre Mac Studio M5 Ultra (256 GB) y MacBook Pro M5 Max (128 GB), con cuantización UD-IQ2_XXS + DFlash 2, KV cache en frío y 128 tokens de salida:

| Modo / Prompt | Decode (tok/s) | Prefill (tok/s) | Notas |
|---|---|---|---|
| 1× Mac Studio (256 GB) · 4K | 31,6 | 884 | Un solo Mac Studio de 256 GB |
| 1× Mac Studio (256 GB) · 16K | 33,1 | 847 | También ejecutable con streaming desde SSD en un Mac de 128 GB |
| 1× Mac Studio (256 GB) · 32K | 35,7 | 807 | Decodificación especulativa DFlash 2 sin pérdida |
| Studio + MBP TB5 Tensor · 16K | 31,4 | 591 | Reparto tensorial asimétrico TB5 RDMA entre Studio y MBP de 128 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 210 GiB solo para los pesos en UD-IQ2_XXS; el contexto y la KV cache se suman aparte.
- Memoria recomendada: 256 GB para ejecución completa en memoria; 128 GB con streaming de expertos desde SSD; o dos Macs de 128 GB en modo Pipeline.
- Codificador visual: 2,03 GiB adicionales en memoria.
- Drafter DFlash 2: 4,43 GiB adicionales si se usa decodificación especulativa.
- Espacio en disco: 210,08 GiB para los 6 shards, más 47 GiB libres adicionales durante el proceso de unión en un único GGUF.
- Hardware validado: Mac Studio M5 Ultra con 256 GB y MacBook Pro M5 Max con 128 GB; macOS 15 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato; la publicación está orientada exclusivamente a Apple Silicon con Metal.
- Opciones de despliegue: aplicación Jucee (Mac), script `download_model.sh` desde el repositorio fuente, y binario `ds4-gguf-join` para unir shards. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 31,6-35,7 tok/s de decodificación y 591-884 tok/s de prefill según configuración.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La referencia más cercana es el modelo base meta-models/Muse-Spark-Open-816B-A42B, del que esta publicación es una cuantización GGUF, pero no se detallan sus especificaciones completas ni las de posibles alternativas MoE de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Spark Open 816B-A42B (GGUF, esta ficha) | 820B totales / 42B activos | hasta 32K evaluado | muse-model-license | Hugging Face (jucee) |
| meta-models/Muse-Spark-Open-816B-A42B | 820B totales / 42B activos | no disponible | muse-model-license | Hugging Face (meta-models) |
| nvidia/Muse-Spark-Open-816B-A42B-DFlash2 | drafter (tamaño no disponible) | no aplica | NVIDIA Open Model Agreement | Hugging Face (nvidia) |

## Limitaciones y advertencias

- La cuantización UD-IQ2_XXS es extremadamente agresiva (aproximadamente 2 bits por peso); es esperable una degradación de calidad respecto a los pesos originales, aunque no se han publicado métricas de calidad que la cuantifiquen.
- El modelo solo está validado en hardware Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU convencional.
- El requisito de memoria (210 GiB de pesos) lo excluye de cualquier GPU de consumo actual y de la mayoría de estaciones de trabajo con GPUs dedicadas.
- El streaming desde SSD introduce latencia adicional y requiere almacenamiento NVMe rápido; el rendimiento en ese modo no se detalla.
- La licencia muse-model-license es de tipo "other" y no se especifican en la información disponible las restricciones de uso comercial; es imprescindible revisar el archivo LICENSE.md antes de cualquier despliegue en producción.
- El drafter DFlash 2 está sujeto al NVIDIA Open Model Agreement, con condiciones potencialmente distintas a las del modelo principal.
- No hay datos publicados sobre sesgos, tasas de alucinación ni comportamiento multilingüe.
- La ausencia de información sobre tool calling limita la construcción de agentes que dependan de funciones externas.
- El contexto máximo oficial no está confirmado; los benchmarks solo cubren hasta 32K tokens.
- El repositorio tiene un único "like" y 2520 descargas en la fecha de actualización, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Muse-Spark-Open-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Drafter DFlash 2 (jucee): https://huggingface.co/jucee/Muse-Spark-Open-DFlash2
- Drafter DFlash 2 (NVIDIA): https://huggingface.co/nvidia/Muse-Spark-Open-816B-A42B-DFlash2
- Aplicación Jucee: https://jucee.ai
- Repositorio fuente de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
