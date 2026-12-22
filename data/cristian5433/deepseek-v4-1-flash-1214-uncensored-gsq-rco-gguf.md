# cristian5433/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF en formato de shards del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario cristian5433 y derivada del trabajo de cuantización de AtomicChat. Se trata de una variante "uncensored" en la que se ha aplicado una edición de dirección de rechazo (abliteration) mediante la fusión de un adaptador de rango uno sobre los pesos GSQ-RCO originales, con el objetivo de reducir los rechazos en dominios considerados sensibles.

El repositorio ofrece seis builds GGUF distintas, cada una repartida en siete shards, con tamaños que van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast). La arquitectura subyacente es la del modelo base DeepSeek V4.1 Flash 1214, de la familia DeepSeek, con proyecciones de expertos enrutados y una tabla Engram; no se dispone de detalles adicionales sobre parámetros totales, activos o longitud de contexto en la información proporcionada.

Su relevancia es limitada y experimental: el propio autor documenta que solo una de las seis builds (IQ2_XXS) ha sido sometida a una prueba de generación, con resultados parcialmente insatisfactorios (respuesta correcta a "París" pero cambio de idioma y repetición), y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados y tabla Engram (según el repositorio); detalles completos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K; tablas Engram en IQ4_NL, Q2_K y Q3_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) |
| Tamano del repositorio | 902,1 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Cuantizado por | AtomicChat |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es DeepSeek-V4.1-Flash-1214, con una arquitectura que incluye proyecciones de expertos enrutados (`ffn_down_shexp`, 40 tensores de expertos enrutados) y proyecciones `engram_kv`, además de proyecciones de atención (`attn_output_b`). El proceso de edición consistió en fusionar un adaptador de rango uno (denominado "Uncensored-LoRA") sobre los pesos GSQ-RCO de AtomicChat con una escala de 2.0, aplicando 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo.

La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son idénticos a los del modelo base y los shards 4 a 7 contienen las modificaciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp y con Atomic Engine.
- Soporte de visión mediante un proyector opcional (los tamaños publicados excluyen el proyector de visión y el modelo borrador DSpark).
- Edición de dirección de rechazo (abliteration) orientada a reducir rechazos en dominios sensibles.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, capacidades multilingües específicas ni otras capacidades especiales.

## Casos de uso

- Evaluación experimental de técnicas de abliteration: el repositorio permite comparar el comportamiento del modelo editado frente al base en tareas de rechazo y seguridad, aunque solo una build ha sido probada.
- Investigación sobre cuantización extrema: las builds IQ1_M e IQ2_XXS permiten estudiar la degradación de calidad en cuantizaciones de 1-2 bits sobre modelos de gran tamaño.
- Pruebas de despliegue en un solo nodo con offload a CPU: el propio autor ejecutó IQ2_XXS en una A100 de 80 GB con offload de CPU y librerías de compatibilidad CUDA 13.
- Experimentación con tablas Engram en distintos niveles de cuantización (IQ4_NL, Q2_K, Q3_K) para medir su impacto en la calidad de generación.
- Integración en pipelines de llama.cpp mediante `llama-server` con plantilla Jinja (`--jinja`) y ventana de 8192 tokens para pruebas de generación de texto.
- Reproducción de experimentos de fusión de adaptadores LoRA de rango uno sobre modelos cuantizados, verificando checksums SHA-256 y disposición de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; los pesos van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), excluyendo el proyector de visión y el modelo borrador DSpark.
- GPU recomendadas: el autor documenta una prueba en una A100 de 80 GB con offload de CPU; el tamaño de los pesos exige múltiples GPU o offload intensivo a CPU y disco.
- No cabe en GPU de consumo (RTX 4090, 24 GB) sin offload masivo a CPU/RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Atomic Chat y Atomic Engine (versión atomic-v0.1.66-r7, Linux CUDA 13, Maya DS4 1.2.16). Maya DS4 en esa versión solo soporta tablas Engram IQ4_NL; para las builds con tablas Q2_K o Q3_K se indica usar llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | No disponible | No disponible | Sin benchmarks; una sola build probada con resultados parciales | MIT | Hugging Face, 0 descargas |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | MIT (según base) | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | MIT (según base) | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo la build IQ2_XXS ha sido sometida a una prueba de generación en esta revisión; las otras cinco builds no tienen prueba de generación documentada.
- En la prueba de IQ2_XXS, el modelo identificó correctamente "París" pero respondió en inglés a un prompt inicial en ruso y mostró repetición, lo que indica degradación de calidad.
- La edición de abliteration puede degradar la coherencia, el cumplimiento de instrucciones y la calidad general del modelo; no hay evaluación sistemática de estos efectos.
- El tamaño del repositorio (902,1 GB) y de cada build (222-304 GB) hace inviable su uso en hardware de consumo sin offload masivo.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El repositorio presenta 0 descargas y 0 likes, y no hay evidencia de validación por parte de la comunidad.
- No se han publicado resultados de benchmarks, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cristian5433/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- API no censurada de AIMLAPI: https://aimlapi.com/uncensored-ai-api
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
