# jucee/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo de lenguaje de gran escala desarrollado por Tencent, publicado bajo la licencia Tencent Hy License 1.0. Con 222.679.844.717 parámetros totales según los pesos en safetensors, se posiciona en la categoría de modelos densos de gran tamaño orientados a conversación, visión y despliegue en hardware de altas prestaciones. La ficha que nos ocupa, `jucee/Hy4-flash-GGUF`, es una cuantización comunitaria en formato GGUF publicada por el usuario jucee, pensada específicamente para ejecutarse en Apple Silicon mediante la aplicación Jucee (motor Metal para macOS), con soporte de decodificación especulativa sin pérdida mediante un drafter DFly2.

El repositorio ofrece dos niveles de cuantización: Q8_0 (213,14 GiB en dos shards, 154,13 GiB residentes en memoria) y Q4_K_M (156,79 GiB en dos shards, 97,78 GiB residentes), más un codificador de visión en bf16 de 0,97 GiB. La particularidad técnica es que aproximadamente 59 GiB de cada cuantización corresponden a tablas Engram que el motor lee desde disco en lugar de mantenerlas en RAM, lo que permite que la variante Q4_K_M quepa en un MacBook Pro de 128 GB.

La relevancia actual del modelo radica en su combinación de tamaño masivo con un ecosistema de despliegue local en Apple Silicon, algo poco habitual en modelos de más de 200.000 millones de parámetros. La integración con Jucee incluye prefill cooperativo entre varias máquinas, verificación por SHA-256 de cada archivo y uniones de shards automáticas, lo que lo convierte en una opción realista para investigación y prototipado en estaciones de trabajo Mac de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer presumiblemente; la model card no detalla la arquitectura interna) |
| Parámetros totales | 222.679.844.717 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; los benchmarks se miden a 4K, 16K y 32K tokens |
| Tipos de cuantización | Q8_0, Q4_K_M (GGUF); codificador de visión en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Tencent Hy License, Version 1.0 (tencent-hy-license) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base (`tencent/Hy4-flash`), por lo que no se dispone de información confirmada sobre si se trata de un transformer denso, un MoE o una arquitectura híbrida. Los 222.679.844.717 parámetros totales y la ausencia de mención a parámetros activos apuntan, en principio, a un modelo denso, aunque este dato no puede confirmarse con la información proporcionada. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable en esta ficha no reside en el entrenamiento sino en el despliegue: el motor Jucee incorpora decodificación especulativa sin pérdida mediante el drafter DFly2 (un GGUF de 0,84 GiB construido a partir del drafter que se incluye en el último shard de `tencent/Hy4-flash`), y utiliza tablas Engram de aproximadamente 59 GiB que se transmiten desde SSD en lugar de residir en memoria. Además, permite prefill cooperativo entre dos máquinas (Mac Studio + MacBook Pro) con salida bit a bit idéntica y un incremento de prefill del 24 % respecto a una sola máquina.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de visión: el repositorio incluye un codificador de visión (`mmproj-Hy4-flash-bf16.gguf`) que se carga junto a cualquiera de las dos cuantizaciones, lo que habilita entrada de imágenes.
- Decodificación especulativa sin pérdida con el drafter DFly2, que acelera la generación manteniendo la distribución de salida.
- Ejecución distribuida entre varios Macs (Tensor o Pipeline) para los niveles de cuantización que no caben en una sola máquina.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con APIs de inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en inferencia local de gran escala: el modelo permite experimentar con un modelo de más de 220.000 millones de parámetros en un Mac Studio de 256 GB o en una pareja de Macs de 128 GB, sin depender de clústeres GPU en la nube. Es adecuado para estudiar el comportamiento de modelos masivos en hardware de consumo profesional.
- Procesamiento de documentos con imágenes: gracias al codificador de visión incluido, se pueden construir pipelines de extracción de información de PDFs escaneados, capturas o diagramas, combinando entrada visual y generación de texto en una sola pasada.
- Asistentes conversacionales de contexto largo: los benchmarks a 32K tokens y la ventana de contexto observada en las pruebas permiten mantener conversaciones prolongadas con historial extenso, útil en atención al cliente o tutoría interactiva.
- Generación de código asistida en local: aunque no se confirma soporte explícito de tool calling, el modelo puede emplearse para autocompletado y revisión de código en entornos donde la privacidad impide enviar datos a APIs externas, ejecutándose íntegramente en la máquina del desarrollador.
- Prototipado de aplicaciones con decodificación especulativa: el drafter DFly2 y el motor Jucee permiten medir el impacto de la decodificación especulativa sin pérdida en latencia y throughput, un caso de uso relevante para ingenieros que optimizan serving.
- Despliegue distribuido en laboratorio: la modalidad de prefill cooperativo entre dos Macs permite repartir la carga de un modelo que no cabe en una sola máquina, útil para equipos que ya disponen de varios equipos Apple Silicon y quieren maximizar su utilización.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de velocidad de inferencia con Jucee v0.1.0 sobre Q4_K_M + DFly2, con caché KV en frío y 128 tokens de salida. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Modo / Prompt | Decode (tok/s) | Prefill (tok/s) | Notas |
|---|---|---|---|
| Studio + MBP co-prefill, 32K | 75,1 | 2.605 | +24 % prefill frente a 1× Studio, salida bit a bit idéntica |
| 1× Mac Studio (256 GB), 4K / 16K / 32K | 76,2 / 87,8 / 73,3 | 2.190 / 2.127 / 2.101 | 98 GiB residentes (59 GiB de Engram en streaming desde disco) |
| 1× MacBook Pro (128 GB), 4K / 16K / 32K | 43,0 / 47,6 / 39,5 | 787 / 796 / 776 | Cabe en RAM en un MacBook Pro de 128 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q8_0 requiere 154,13 GiB residentes (256 GB recomendados, o dos Macs de 128 GB); Q4_K_M requiere 97,78 GiB residentes (128 GB recomendados, verificando que modelo y cachés quepan). El codificador de visión añade 0,97 GiB.
- GPU recomendadas: la ficha está orientada a Apple Silicon con Metal; los benchmarks se midieron en Mac Studio M5 Ultra (256 GB) y MacBook Pro M5 Max (128 GB). No se proporcionan datos para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No en el sentido habitual: el nivel Q4_K_M necesita cerca de 98 GiB residentes, por encima de cualquier GPU de consumo actual. Cabe en un MacBook Pro de 128 GB y en un Mac Studio de 256 GB.
- Opciones de despliegue: aplicación Jucee (macOS 15 o superior), con descarga, verificación SHA-256, unión de shards y lanzamiento automáticos; también es posible usar el script `download_model.sh` desde un checkout del código fuente y el unidor `ds4-gguf-join`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: decode de 39,5 a 87,8 tok/s según máquina y longitud de contexto; prefill de 776 a 2.605 tok/s. El prefill cooperativo entre dos máquinas alcanza 2.605 tok/s a 32K.
- Espacio en disco: la descarga de Q8_0 ocupa 213,14 GiB y la de Q4_K_M 156,79 GiB; durante la unión de shards se necesita espacio libre adicional de 155 GiB (Q8_0) o 98 GiB (Q4_K_M).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A continuación se indican los aspectos que sí pueden compararse a nivel de formato y despliegue:

| Aspecto | Hy4-flash (jucee, GGUF) | Alternativas de la misma categoría |
|---|---|---|
| Parámetros totales | 222.679.844.717 | no disponible |
| Contexto | al menos 32K (probado) | no disponible |
| Cuantizaciones | Q8_0, Q4_K_M | no disponible |
| Licencia | Tencent Hy License 1.0 | no disponible |
| Plataforma objetivo | Apple Silicon (Metal, Jucee) | no disponible |
| Decodificación especulativa | DFly2 sin pérdida | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al no haber benchmarks de calidad publicados, no es posible evaluar su comportamiento en tareas sensibles.
- Riesgo de alucinación: inherente a los modelos generativos de gran escala; no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- Restricciones de licencia: el modelo base se distribuye bajo la Tencent Hy License 1.0, que no es una licencia de código abierto estándar; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial. La cuantización Q4_K_M y el codificador de visión son copias idénticas (mismo SHA-256) de los archivos de `AngelSlim/Hy4-flash-GGUF`.
- Dependencia de hardware específico: el flujo de despliegue documentado asume macOS 15 o superior y Apple Silicon; no se ofrecen instrucciones para otras plataformas.
- Requisitos de disco y memoria elevados: la unión de shards necesita espacio libre adicional significativo y la ejecución en Q8_0 exige 256 GB de memoria o dos máquinas de 128 GB.
- El rendimiento medido corresponde a Jucee v0.1.0 con Q4_K_M + DFly2; otras configuraciones (Q8_0, sin drafter) no tienen cifras publicadas en la información disponible.
- El modelo no está soportado en exo ni en el DwarfStar original según la model card, lo que limita las alternativas de motor de inferencia.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/jucee/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Drafter DFly2: https://huggingface.co/jucee/Hy4-flash-DFly2
- Cuantizaciones de referencia: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Aplicación Jucee: https://jucee.ai
- Repositorio de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Script del drafter DFly2: https://github.com/bitnautlabs/jucee/blob/main/recipes/hy4-dfly2/hy4-dfly2.sh
