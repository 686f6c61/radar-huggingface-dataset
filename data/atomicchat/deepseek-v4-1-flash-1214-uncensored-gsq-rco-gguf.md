# AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 Uncensored · GSQ-RCO es una cuantización GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por AtomicChat (tercero, no DeepSeek) y distribuida en seis builds de cuantización de entre 222,88 GB y 303,70 GB. El problema que resuelve es triple: reduce el peso del modelo original para hacerlo desplegable de forma local, elimina las mecánicas de rechazo mediante fusión de un adaptador de ablación (abliteration por dirección de rechazo) y ofrece variantes con diferentes tablas de cuantización de la proyección Engram para compensar calidad frente a tamaño.

Es relevante ahora porque la versión 1214 del base introdujo pesos GSQ-RCO propios y componentes adicionales —un proyector de visión y un modelo draft DSpark para decodificación especulativa— que mención explícita la model card. La ficha técnica del original está ampliamente oculta: los datos de arquitectura, parámetros y contexto del formato GGUF se han de tratar con cautela y con las advertencias de la propia model card.

La edición se aplica fusionando un adaptador de rango uno (escala 2,0, 82 de 122 pares de tensores en los 40 bloques: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`) en aritmética FP32 y convirtiendo las filas editadas de vuelta a Q5_K. Los 40 tensores de expertos enrutados conservan los bytes cuantizados originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos GGUF describen bloques con atención, FFN con expertos enrutados y proyecciones Engram; el modelo base no se detalla) |
| Parámetros totales | no disponible (la model card indica que el recuento del Hub no está verificado y no debe inferirse de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantización | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K, Q2_K-Fast; tablas Engram en IQ4_NL, Q2_K y Q3_K |
| Idiomas soportados | no disponible (el único test de generación documentado respondió en inglés a un prompt en ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (seis builds de siete shards cada uno; adaptador LoRA GGUF opcional; adaptador ya fusionado en los pesos) |

Detalle de builds y tamaños de descarga (según la model card, excluyendo el proyector de visión y el draft DSpark):

| Build | Tabla Engram | Tamaño |
|---|---|---:|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 GB |
| IQ1_M | IQ4_NL | 231,47 GB |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 GB |
| IQ2_XXS | IQ4_NL | 248,99 GB |
| IQ2_XS | IQ4_NL | 292,17 GB |
| Q2_K-Fast | IQ4_NL | 303,70 GB |

## Arquitectura y entrenamiento

No hay información sobre preentrenamiento, corpus, número de tokens ni etapa de alineación (RLHF/DPO) en la documentación aportada. Lo que sí consta del proceso de esta publicación es la edición de pesos: se parte de los pesos GSQ-RCO de AtomicChat para `DeepSeek-V4.1-Flash-1214` y se fusiona un adaptador de rango uno con factor de escala 2,0, aplicado a 82 de los 122 pares de tensores del adaptador y repartido en los 40 bloques. La fusión se realizó en FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados mantienen su cuantización original intacta.

La model card añade detalle operativo relevante: los shards 1 a 3 son idénticos a los del modelo base y los shards 4 a 7 contienen las ediciones. Existe además un adaptador LoRA GGUF independiente que no debe volver a cargarse sobre estos pesos (cargar el adaptador completo sobre el modelo original afecta también a los tensores de expertos). Los componentes opcionales son un proyector de visión y un modelo draft DSpark empleado para decodificación especulativa, ninguno incluido en los tamaños de descarga listados.

## Capacidades

- Generación de texto autoregresiva en formato GGUF, con plantilla de chat aplicada mediante `--jinja` en llama-server.
- Soporte multimodal de entrada declarado vía proyector de visión opcional ("text and images" en la guía de ejecución); no detallado en la ficha.
- Decodificación especulativa mediante el modelo draft DSpark opcional.
- Eliminación de respuestas de rechazo mediante fusión de adaptador de ablación (tags `uncensored`, `abliteration`, `refusal-direction`).
- Proyección Engram con tabla cuantizada configurable por build, lo que permite ajustar el equilibrio tamaño/calidad.
- Tool calling, function calling, modo de razonamiento o razonamiento multi-paso: no disponible en la información proporcionada (las etiquetas think no se documentan).
- Capacidades multilingües: no verificadas; el único test documentado devolvió inglés ante prompt en ruso.

## Casos de uso

- Evaluación local de un modelo de frontera sin dependencia de API: con shards de más de 220 GB y soporte en llama.cpp, tiene sentido para laboratorios con un nodo de GPU de gran memoria que necesiten inferencia aislada de red.
- Investigación sobre alineación y rechazo: la fusión determinista de un adaptador de rango uno sobre pesos cuantizados en Q5_K y con expertos intactos permite comparar el comportamiento antes y después de la edición en condiciones controladas.
- Reducción de falsos rechazos en tareas de moderación o análisis de contenido sensible (forense, seguridad, corpus médicos) donde el filtrado previo del modelo base interrumpía flujos legítimos revisados por humanos.
- Experimentos de cuantización extrema: las seis combinaciones de build y tabla Engram sirven para medir la degradación de calidad de IQ1_M a Q2_K-Fast sobre la misma distribución de pesos editados.
- Decodificación especulativa en producción local: el draft DSpark opcional permite evaluar el trade-off de latencia frente a calidad en despliegues con llama.cpp y GPU de gran memoria.
- Reproducibilidad de despliegues: los checksums SHA-256 cubren pesos, adaptador y componentes opcionales, útil en pipelines de verificación de artefactos antes de cargar 200 GB de pesos.
- Ajuste posterior con LoRA: al estar el adaptador ya fusionado y documentado el mecanismo, se pueden entrenar nuevos adaptadores sobre esta base sin reaplicar la ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única medición de generación documentada es cualitativa: sobre el build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16, una A100 80 GB con offload a CPU), el modelo identificó correctamente París, pero respondió en inglés a un prompt inicial en ruso y se repitió. El resto de builds no tiene test de generación en esta revisión.

## Requisitos de hardware

- VRAM: no disponible como cifra oficial. Por volumen de pesos, los builds ocupan entre 222,88 GB y 303,70 GB en disco antes de proyector de visión y draft DSpark, lo que implica memoria agregada (GPU y CPU) del mismo orden.
- GPU: el único entorno validado en la model card es una A100 80 GB con offload a CPU y librerías de compatibilidad CUDA 13; no se documenta ejecución íntegra en H100, RTX 4090 ni otras.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requeriría offload masivo a RAM del sistema o un conjunto de GPUs.
- Despliegue: llama.cpp (`llama-server -m <shard 00001> -ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine. Maya DS4 1.2.16 solo admite tablas Engram IQ4_NL en esa versión; para los dos builds compactos con tabla Q2_K o Q3_K hay que usar llama.cpp.
- Latencia y throughput: no disponibles.
- Espacio en disco: descarga de siete shards por build (el directorio `Q2_K-Fast/` es un espejo de los siete ficheros del raíz). El repositorio completo ocupa unos 1.684,8 GB.

## Comparativa con modelos similares

| Modelo | Formato cuantizado | Licencia | Perfil | Tamaño |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Uncensored · GSQ-RCO (este) | GGUF, 6 builds | MIT | Base cuantizado con ablación fusionada | 222,88–303,70 GB |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO | GGUF (AtomicChat) | consultar repositorio oficial del autor | Base no ablacionada; sus pesos son el origen de esta edición | consultar repositorio oficial del autor |
| DeepSeek-V4.1-Flash-1214 Flash 1017 Uncensored GSQ-RCO | GGUF (AtomicChat) | consultar repositorio oficial del autor | Revisión anterior del mismo pipeline de ablación | consultar repositorio oficial del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | pesos originales del autor | MIT (según la model card, igual que el base) | Modelo base completo | no disponible |

Datos de parámetros, contexto y rendimiento de las alternativas: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización llega a IQ1_M e IQ2_XXS: la pérdida de calidad es esperable y no se ha medido en benchmarks.
- El único test de generación documentado mostró deriva de idioma (respuesta en inglés a prompt ruso) y repetición, sobre IQ2_XXS. No hay evidencia de calidad en los otros cinco builds.
- La ablación de la dirección de rechazo altera el comportamiento del modelo frente a instrucciones sensibles: no debe tratarse como un sustituto fiel del base en dominios donde los rechazos son salvaguardas reguladas.
- La fusión se aplica a 82 de 122 pares de tensores: el resultado no es idéntico a cargar el adaptador completo, y cargar el LoRA de nuevo sobre estos pesos es explícitamente desaconsejado.
- La license es MIT "como el base", pero los modelos derivados de un base deben atenerse también a los términos del componente original; conviene revisar la licencia del base en su repositorio.
- AtomicChat es un tercero: redistribuye y edita, no entrena. Ni el modelo base ni este cuantizado validan el uso comercial/aplicado más allá de la licencia declarada.
- El recuento de parámetros del Hub no está verificado y la model card pide no inferir tamaño de pesos ni VRAM a partir de él; los tamaños listados son de descarga, no de memoria en ejecución.
- Requiere infraestructura muy por encima de un equipo doméstico: más de 220 GB de disco y memoria agregada del mismo orden.
- Soporte de motor limitado: Maya DS4 en la versión probada solo acepta tablas Engram IQ4_NL; los builds con tabla Q2_K/Q3_K dependen de llama.cpp.
- Riesgo de alucinación no cuantificado; la edición de pesos puede cambiar la calibración y el tono sin datos públicos que lo midan.
- Multimodalidad declarada con proyector de visión opcional, pero sin detalles de resolución, idiomas o rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Base GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Revisión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Atomic Engine (release citada): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- X: https://x.com/atomic_chat_hq
- API alternativa: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
