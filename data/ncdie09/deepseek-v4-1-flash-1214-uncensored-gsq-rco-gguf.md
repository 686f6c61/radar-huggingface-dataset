# ncdie09/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF publicada por el usuario ncdie09 (con el trabajo de cuantización atribuido a AtomicChat) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se trata de una variante "uncensored" obtenida mediante una dirección de rechazo (refusal-direction) y un adaptador de rango uno fusionado en los pesos, orientada a eliminar comportamientos de rechazo del modelo original.

El repositorio ofrece seis builds GGUF distintas, cada una dividida en siete shards, con tamaños que van de 222,88 GB a 303,70 GB, lo que sitúa el modelo en la categoría de pesos masivos que requieren hardware de centro de datos. El autor documenta el proceso de fusión del adaptador (escala 2.0, 82 de 122 pares de tensores, aritmética FP32) y una verificación de generación de texto únicamente sobre la build IQ2_XXS con un A100 de 80 GB y offload a CPU.

La relevancia actual es doble: por un lado, muestra el estado del arte de las técnicas de abliteración (fusión de adaptadores de dirección de rechazo en modelos cuantizados); por otro, evidencia las limitaciones prácticas de estas variantes, ya que la única prueba de generación documentada reportó respuestas en el idioma equivocado y repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-V4.1-Flash-1214; detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XS-Engram-Q2_K, IQ2_XXS-Engram-Q3_K, Q2_K-Fast; tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (shards de 7 partes; safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer del que la información proporcionada no detalla número de capas, dimensión oculta, número de expertos ni datos de entrenamiento. El proceso de cuantización y edición sí está documentado: se fusionó un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat con escala 2.0, aplicando 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo (40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`). La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales.

Los shards 1 a 3 son idénticos a los del modelo base; los shards 4 a 7 contienen las ediciones. El autor advierte explícitamente de que no se debe volver a cargar el adaptador LoRA suelto sobre estas builds, porque cambiaría también los tensores de expertos. La técnica de "uncensored" se basa en una dirección de rechazo (refusal-direction) y abliteración, no en un reentrenamiento completo. El repositorio incluye componentes opcionales no contabilizados en los tamaños: un proyector de visión y un modelo borrador DSpark (decodificación especulativa).

## Capacidades

- Generación de texto en el modelo base; la model card menciona ejecución "con texto e imágenes", lo que sugiere soporte multimodal mediante el proyector de visión opcional.
- Razonamiento y código: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, sin detalle específico en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la única prueba documentada mostró que el modelo respondió en inglés a un prompt inicial en ruso.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Decodificación especulativa: sí, mediante el modelo borrador DSpark opcional.
- Eliminación de rechazos: es la característica diferencial de esta variante (abliteration con dirección de rechazo).

## Casos de uso

- Investigación sobre alineación y safety: el modelo sirve como banco de pruebas para estudiar cómo la fusión de adaptadores de dirección de rechazo afecta al comportamiento del modelo y a su calidad general, comparando las seis builds disponibles.
- Evaluación de cuantizaciones extremas: las builds IQ1_M e IQ2_XXS permiten medir la degradación de calidad al comprimir un modelo masivo por debajo de 2 bits por peso, útil para investigación en cuantización.
- Despliegue local en hardware de centro de datos: con un A100 de 80 GB y offload a CPU se puede ejecutar la build IQ2_XXS, según la única prueba documentada, para experimentos de inferencia privada sin dependencia de API.
- Generación de texto sin filtros en entornos controlados: para aplicaciones de escritura creativa o investigación donde se requiera ausencia de rechazos, siempre que el operador asuma la responsabilidad del contenido generado.
- Integración en pipelines con llama.cpp: el ejemplo oficial (`llama-server` con `--jinja`) permite servir el modelo como endpoint compatible con la API de chat para pruebas de integración.
- Benchmarking de modelos abliterados: comparar el rendimiento de esta variante frente al modelo base y frente a la versión anterior (Flash 1017 Uncensored) en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única verificación documentada es cualitativa: sobre la build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16), un A100 80 GB con offload a CPU, el modelo identificó correctamente París pero respondió en inglés a un prompt inicial en ruso y se repitió. Las otras cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: los archivos GGUF pesan entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast); se requiere esa cantidad de memoria total (VRAM más RAM con offload) más overhead de contexto KV.
- GPU recomendadas: la única configuración probada es un A100 de 80 GB con offload a CPU y librerías de compatibilidad CUDA 13. Para ejecución sin offload harían falta múltiples A100/H100 de 80 GB.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 de 24 GB, etc.); ni siquiera con offload agresivo es práctico.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 --jinja -c 8192`), Atomic Chat / Atomic Engine. Maya DS4 en la versión probada solo soporta tablas Engram IQ4_NL; para las builds con tablas Q2_K o Q3_K hay que usar llama.cpp.
- Latencia y throughput: no disponibles. El autor menciona que la prueba con offload a CPU produjo repeticiones, lo que sugiere rendimiento degradado en esa configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | No disponible | No disponible | MIT | Hugging Face (0 descargas, 0 likes) | 6 builds GGUF de 222-304 GB; abliterado |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible | No disponible | MIT (según base) | Hugging Face | Versión base sin edición uncensored, descarga más pequeña según la card |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | No disponible | MIT (según base) | Hugging Face | Versión anterior de la variante uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible en la información | Hugging Face | Modelo base original |

## Limitaciones y advertencias

- La única prueba de generación documentada (IQ2_XXS) mostró respuestas en el idioma equivocado y repeticiones; las otras cinco builds no tienen verificación de generación en esta revisión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-22): no hay evidencia comunitaria de funcionamiento.
- La cuantización a 1-2 bits (IQ1_M, IQ2_XXS, IQ2_XS) implica degradación sustancial de calidad; el propio autor recomienda llama.cpp para las builds con tablas Engram Q2_K/Q3_K por falta de soporte en Maya DS4.
- No se deben cargar los shards mezclados entre builds: cada build requiere sus siete shards correspondientes, y el adaptador LoRA suelto no debe volver a aplicarse.
- El proceso de abliteración elimina rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; el operador asume la responsabilidad legal y ética del uso.
- Licencia MIT heredada del base: permite uso comercial, pero no exime de las obligaciones legales sobre el contenido generado.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información proporcionada, pero esperables en un modelo abliterado y cuantizado agresivamente.
- Idiomas soportados no declarados; el fallo de idioma observado en la prueba sugiere comportamiento multilingüe poco fiable.
- El tamaño del repo (902,1 GB) incluye todas las builds, el adaptador y componentes opcionales; el espacio en disco necesario es considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ncdie09/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Versión GSQ-RCO sin edición uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior Flash 1017 Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API uncensored de AIML: https://aimlapi.com/uncensored-ai-api
- Motor Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
