# alonewolf001/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF publicada por el usuario alonewolf001 a partir de los pesos GSQ-RCO de AtomicChat, que a su vez derivan del modelo base DeepSeek-V4.1-Flash-1214. Se trata de una variante "uncensored" obtenida mediante una edición de dirección de rechazo (refusal-direction) fusionada en los pesos, orientada a desarrolladores que necesitan ejecutar el modelo en local sin las restricciones de rechazo del modelo original.

El repositorio ofrece seis compilaciones GGUF (IQ1_M, IQ2_XXS, IQ2_XS, variantes con tabla Engram reducida y Q2_K-Fast), cada una repartida en siete shards, con tamaños que van de 222,88 GB a 303,70 GB. El repositorio completo ocupa 902,1 GB e incluye además un adaptador LoRA, un proyector de visión opcional, un modelo borrador DSpark y sumas de comprobación SHA-256. La licencia declarada es MIT, igual que la del modelo base.

Su relevancia es limitada pero específica: permite desplegar una variante sin censura de un modelo de gran tamaño en hardware modesto mediante cuantización agresiva (hasta IQ1_M), aunque el tamaño de los ficheros sigue exigiendo infraestructura de servidor o un gran número de GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer con tablas Engram y proyecciones `attn_output_b`, `ffn_down_shexp`, `engram_kv`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K, Q2_K-Fast (tablas Engram en Q2_K, Q3_K o IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por compilación) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La model card únicamente describe la operación de edición aplicada sobre los pesos cuantizados.

El proceso de edición consistió en fusionar un adaptador de rango uno (rank-one adapter) sobre los pesos GSQ-RCO de AtomicChat con un factor de escala de 2,0. Se aplicaron 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo: 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son idénticos a los del modelo base; los shards 4 a 7 contienen las modificaciones.

El autor advierte de que cargar el adaptador LoRA completo sobre el modelo original también modifica los tensores de expertos, por lo que no debe volver a aplicarse tras la fusión. La cuantización incorpora tablas Engram en distintos formatos (Q2_K, Q3_K, IQ4_NL) según la compilación, lo que afecta a la compatibilidad con motores de inferencia.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`).
- Edición orientada a eliminar direcciones de rechazo (abliteration / refusal-direction), lo que reduce las negativas a responder ciertas peticiones.
- Soporte de visión mediante un proyector opcional incluido en el repositorio (no incluido en los tamaños de descarga indicados).
- Decodificación especulativa mediante el modelo borrador DSpark opcional.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada (en la única prueba registrada, el modelo respondió en inglés a un prompt inicial en ruso).
- Tool calling, agentes, razonamiento multi-paso y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y direcciones de rechazo: el modelo permite estudiar el efecto de fusionar adaptadores de rango uno sobre proyecciones concretas (`attn_output_b`, `ffn_down_shexp`) comparando el comportamiento frente al modelo base.
- Evaluación de cuantizaciones extremas: las seis compilaciones (desde IQ1_M de 231,47 GB hasta Q2_K-Fast de 303,70 GB) permiten medir la degradación de calidad según el nivel de cuantización y el formato de la tabla Engram.
- Generación de texto en local sin filtros de contenido: útil en entornos de investigación donde las negativas del modelo original interfieren con la tarea, siempre que se cumpla el marco legal aplicable.
- Despliegue con llama.cpp o llama-server: el repositorio incluye un comando de ejemplo (`llama-server -m ... -ngl 99 --jinja -c 8192`) que permite levantar un servidor compatible con la API de chat en un solo paso.
- Procesamiento multimodal experimental: con el proyector de visión opcional se pueden combinar texto e imágenes en local, aunque el autor no documenta resultados de calidad para esta compilación.
- Aceleración por decodificación especulativa: el modelo borrador DSpark incluido permite experimentar con técnicas de generación especulativa para reducir la latencia en inferencia de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación documentada es una prueba de generación de texto sobre la compilación IQ2_XXS ejecutada con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16) sobre una única A100 de 80 GB con descarga a CPU: el modelo identificó correctamente París, pero respondió en inglés a un prompt inicial en ruso y mostró repeticiones. El autor indica que las otras cinco compilaciones no se han probado en generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: no disponible como dato verificado. Como referencia, los ficheros GGUF ocupados en disco oscilan entre 222,88 GB y 303,70 GB según la compilación, por lo que la inferencia completa requiere memoria al menos equivalente a un shard cargado más el estado del modelo; no se han publicado cifras de VRAM ni de RAM consumida.
- GPU recomendadas: el único entorno de prueba documentado es una NVIDIA A100 de 80 GB con descarga a CPU y bibliotecas de compatibilidad CUDA 13. No hay pruebas publicadas en H100, RTX 4090 u otras GPUs.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de gama alta de forma holgada, dado que el fichero más pequeño supera con holgura los 48 GB. Se requeriría descarga a CPU masiva, que el autor menciona pero no cuantifica.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado), Atomic Chat y Atomic Engine (probado en IQ2_XXS con tabla Engram IQ4_NL). El autor indica que las dos compilaciones compactas con tablas Engram en Q2_K o Q3_K (IQ2_XXS-Engram-Q3_K e IQ2_XS-Engram-Q2_K) requieren llama.cpp, porque Maya DS4 en esta revisión solo admite tablas Engram IQ4_NL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF en Hugging Face (6 compilaciones, 7 shards cada una) |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat, sin edición) | no disponible | no disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF (versión anterior de AtomicChat) | no disponible | no disponible | MIT | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La edición "uncensored" elimina direcciones de rechazo del modelo original; esto reduce las salvaguardas de seguridad y puede facilitar usos indebidos. El despliegue debe ajustarse a la legislación aplicable y a las políticas de la organización.
- La única prueba de generación documentada (IQ2_XXS) mostró respuestas en inglés a prompts en ruso y repeticiones, lo que indica degradación de comportamiento en cuantizaciones muy agresivas. Las otras cinco compilaciones no se han probado.
- La compatibilidad de motores está restringida: Maya DS4 en esta revisión solo admite tablas Engram IQ4_NL, por lo que las compilaciones con tablas Q2_K o Q3_K requieren llama.cpp.
- No se han publicado benchmarks, longitudes de contexto, tamaños de parámetros ni idiomas soportados; toda evaluación de calidad debe hacerse de forma independiente.
- La licencia MIT se declara "igual que el modelo base", pero no se proporciona el texto de licencia del base model en esta ficha; conviene verificarlo antes de uso comercial.
- El repositorio pesa 902,1 GB y cada compilación exige descargar siete shards completos; hay que abrir únicamente el primer shard para cargar el modelo y no aplicar el LoRA incluido tras la fusión.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni historial de incidencias.
- El autor no detalla sesgos conocidos ni tasas de alucinación; los sesgos del modelo base son no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alonewolf001/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Release de Atomic Engine (atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API de prueba (AIMLAPI): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored?utm_campaign=deepseek-v4-1-flash-1214-uncensored&utm_medium=referral&utm_source=huggingface&utm_content=deepseek-v4.1-flash-1214-uncensored-gsq-rco-gguf_btn
- Checksums SHA-256: ./SHA256SUMS
- Detalles de fusión: ./cards/merge.json
