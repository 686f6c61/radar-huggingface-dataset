# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen

gemma-4-E4B-it-i1-GGUF es una cuantizacion GGUF del modelo google/gemma-4-E4B-it, publicada por el usuario ggufvault. Se trata de una version comprimida en formato IQ4_NL (4 bits no lineal con proteccion de tensores de salida y embeddings en Q8_0) generada con llama.cpp e imatrix, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura Gemma4ForConditionalGeneration, con aproximadamente 7.518 millones de parametros segun los metadatos del Hub (la model card indica 8.00B de forma redondeada).

El interes de esta publicacion es practico: ofrece una unica variante IQ4_NL de 6,05 GB que, segun el autor, supera a Q4_K_S en calidad con un tamano similar, y que requiere unos 7,3 GB de RAM/VRAM minimos. Esto la hace apta para GPU de consumo con 8 GB o mas, o para inferencia hibrida CPU+GPU. El repositorio ocupa 12,0 GB en total.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original de Google. No se dispone de informacion sobre idiomas soportados, contexto nativo ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, any-to-any) |
| Parametros totales | 7.518.069.290 (~7,5B; la model card indica 8.00B redondeado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan -c 8192) |
| Tipos de cuantizacion | IQ4_NL (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma4ForConditionalGeneration, que los tags del repositorio identifican como multimodal con soporte image-text-to-text y any-to-any. Esto sugiere capacidad de procesar y generar contenido en multiples modalidades, aunque no se detalla en la informacion disponible la composicion exacta del codificador visual ni el mecanismo de fusion.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones mas alla de la denominacion "it" del modelo base. La cuantizacion se realizo con llama.cpp usando imatrix (importance matrix) y clustering no lineal, con proteccion de los tensores de salida y embedding en Q8_0 para preservar la precision en las capas mas sensibles. El resultado es un archivo de aproximadamente 4,50 bits por peso efectivos.

## Capacidades

- Generacion de texto conversacional en formato de turnos Gemma (start_of_turn / end_of_turn).
- Procesamiento de imagen y texto (image-text-to-text), segun los tags del repositorio.
- Soporte multimodal any-to-any declarado en los tags, aunque sin detalle de las modalidades exactas.
- Tool calling / function calling nativo mediante el formato developer con declaracion de herramientas, compatible con llama-server usando --jinja.
- Uso en pipelines de agentes y razonamiento multi-paso, segun la orientacion del modelo base instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con el formato de prompt Gemma, ejecutandose en Ollama o llama.cpp con 8 GB de VRAM, lo que lo hace adecuado para prototipos de chatbot en estaciones de trabajo sin GPU de datacenter.
- Integracion en aplicaciones de escritorio con LM Studio o Jan: al ser un GGUF IQ4_NL de 6,05 GB, encaja en equipos con 8 GB de VRAM y permite ofrecer asistencia IA offline sin enviar datos a la nube.
- Servidor OpenAI-compatible para desarrollo: mediante llama-server con --jinja se expone una API compatible con OpenAI, util para probar aplicaciones que consumen chat completions y tool calling sin coste de API.
- Automatizacion con function calling: el formato developer con declaracion de herramientas permite construir agentes que invocan funciones externas (APIs, bases de datos) en flujos controlados.
- Procesamiento de imagenes y texto en local: los tags image-text-to-text y any-to-any sugieren uso para tareas de descripcion de imagenes o respuesta a preguntas sobre contenido visual, aunque conviene validar el soporte real en la practica.
- Entornos con restricciones de privacidad: al ejecutarse totalmente en local con licencia Apache 2.0, es apto para escenarios donde no se permite enviar datos a servicios externos.
- Educacion e investigacion: permite experimentar con cuantizacion IQ4_NL frente a Q4_K_S y medir el impacto en calidad en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag eval-results, pero no se aportan tablas numericas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~7,3 GB para el archivo IQ4_NL de 6,05 GB (incluye margen para cache KV).
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100) para offload completo con -ngl 99.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien viable con offload hibrido CPU+GPU en equipos con menos VRAM.
- Opciones de despliegue: Ollama, llama.cpp (CLI y servidor), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda IQ4_NL sobre CPU pura solo con precaucion, ya que las I-Quants son algo mas lentas en CPU que las K-Quants.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-i1-GGUF | ~7,5B | no disponible | IQ4_NL (6,05 GB) | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | ~7,5B | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |
| Variantes Q4_K_S del mismo base | ~7,5B | no disponible | Q4_K_S | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; el autor afirma que IQ4_NL supera a Q4_K_S con tamano similar, pero no aporta mediciones.

## Limitaciones y advertencias

- Solo se publica una cuantizacion (IQ4_NL); no hay variantes de mayor o menor precision en este repositorio.
- Las I-Quants pueden ser mas lentas que las K-Quants en inferencia pura por CPU; el autor lo advierte explicitamente.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Se desconoce la longitud de contexto nativa; los ejemplos usan 8192 tokens, pero no se confirma el maximo soportado.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Aunque la licencia declarada es Apache 2.0, conviene revisar los terminos del modelo base google/gemma-4-E4B-it antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- El tag any-to-any y la arquitectura multimodal no estan detallados; el soporte real de vision debe validarse en el runtime elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E4B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
