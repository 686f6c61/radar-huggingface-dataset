# AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF en construccion publicado por AtomicChat sobre el checkpoint original deepseek-ai/DeepSeek-V4.1-Flash-1214, desarrollado por DeepSeek. El objetivo es ofrecer versiones de precision mixta (GSQ/RCO) del modelo DeepSeek V4.1 Flash 1214 para su ejecucion local con llama.cpp y runtimes compatibles, reduciendo el peso del checkpoint original a formatos de 1 a 5 bits.

El repositorio se encuentra en estado de compilacion activa: en el momento de la consulta solo estan disponibles el modelo borrador DSpark (8,51 GB) para decodificacion especulativa y el proyector de vision BF16 (0,97 GB), ninguno de los cuales puede ejecutar el modelo principal por si solo. Los pesos principales del modelo cuantizado aun no se han publicado, aunque se anuncian builds Q2_K-Fast, IQ2_XS, IQ2_XXS e IQ1_M.

La relevancia de este repositorio radica en que permitira ejecutar localmente un modelo de aproximadamente 14.225 millones de parametros con capacidades multimodales (vision) y decodificacion especulativa, bajo licencia MIT, en hardware de consumo. No obstante, al tratarse de un trabajo en curso sin pesos principales publicados, no es apto todavia para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek V4.1 Flash 1214; cuantizacion GGUF de precision mixta GSQ/RCO) |
| Parametros totales | 14.225.362.146 (segun metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta: Q2_K-Fast, IQ2_XS, IQ2_XXS, IQ1_M (anunciadas, aun no publicadas); tabla Engram IQ4_NL; capa de salida Q5_K con GSQ; referencia MXFP4/BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); componentes auxiliares DSpark (GGUF) y proyector de vision BF16 (GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214. Lo que si se documenta es el proceso de cuantizacion de AtomicChat: se construyen GGUFs de precision mixta a partir del checkpoint del 14 de diciembre, aplicando asignaciones de tensores RCO adaptadas de una publicacion anterior de ISTA-DASLab (DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF). Se aplica GSQ a la capa de salida Q5_K y se utiliza una tabla Engram compartida cuantizada a IQ4_NL, de la que se re-codificaron 4.096 filas muestreadas con coincidencia byte a byte.

El repositorio incluye un modelo borrador DSpark para decodificacion especulativa, lo que sugiere que el runtime objetivo soporta esta tecnica para acelerar la generacion. La verificacion de calidad se realiza comparando la generacion de texto con la referencia mixta MXFP4/BF16 en texto multilingue y codigo mediante llama.cpp, aunque las mediciones de calidad estan pendientes.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en metadatos).
- Capacidad multimodal de entrada de imagen mediante el proyector de vision BF16, que requiere el modelo principal correspondiente.
- Decodificacion especulativa con el modelo borrador DSpark para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de codigo y multilingues inferidas del proceso de evaluacion anunciado, aunque no confirmadas por documentacion del modelo base.
- No se documentan tool calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Ejecucion local de un modelo de 14.225 millones de parametros en equipos de consumo: las cuantizaciones IQ2/IQ1 permitirian cargar el modelo en GPUs con 8-16 GB de VRAM una vez publicados los pesos, algo inviable con el checkpoint original.
- Inferencia multimodal en local: el proyector de vision BF16 permitira procesar imagenes junto al modelo principal para tareas de descripcion de imagenes o preguntas sobre contenido visual, sin depender de APIs externas.
- Aceleracion de generacion mediante decodificacion especulativa: el borrador DSpark (8,51 GB) puede emparejarse con el modelo principal en runtimes compatibles para reducir la latencia por token en aplicaciones interactivas.
- Despliegue en pipelines de llama.cpp: la compatibilidad con llama.cpp y el formato GGUF facilitan la integracion en herramientas locales como Ollama o servidores ligeros una vez completados los builds.
- Evaluacion comparativa de cuantizaciones: los checksums SHA-256 y la verificacion byte a byte de la tabla Engram permiten reproducir y auditar las cuantizaciones en entornos de investigacion.
- Prototipado de asistentes conversacionales offline: el tag `conversational` y la licencia MIT permiten experimentar con asistentes de texto en entornos sin conexion, sujeto a la disponibilidad futura de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de calidad estan pendientes y que la verificacion se limitara a comparar la generacion de texto con la referencia MXFP4/BF16 en texto multilingue y codigo mediante llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo principal, ya que los pesos cuantizados aun no se han publicado. Como referencia, el checkpoint completo tiene 14.225 millones de parametros; las cuantizaciones anunciadas (IQ1_M a Q2_K) reducirian el peso a un rango aproximado de 3 a 6 GB, aunque no se confirma.
- Componentes publicados: DSpark requiere 8,51 GB y el proyector de vision 0,97 GB; ninguno ejecuta el modelo por si solo.
- GPU recomendadas: no disponible. Por el tamano de los componentes y las cuantizaciones previstas, seria plausible su ejecucion en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: llama.cpp (referenciado en la model card) y runtimes compatibles con GGUF; el repositorio se etiqueta como `llama-cpp` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (este) | 14.225 M (pesos completos) | no disponible | MIT | En construccion; solo DSpark y proyector publicados |
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | no disponible | no disponible | Publicacion anterior con asignaciones RCO |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 14.225 M | no disponible | no disponible | Checkpoint original MXFP4/BF16 |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta en construccion: los pesos principales del modelo cuantizado no estan publicados y no es posible ejecutar el modelo con los archivos disponibles.
- Las cuantizaciones IQ1_M e IQ2_XXS implican perdidas de calidad potencialmente significativas; no hay mediciones publicadas que las cuantifiquen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion proporcionada.
- La licencia MIT del repositorio de cuantizacion no necesariamente cubre las condiciones del checkpoint original de DeepSeek; conviene verificar la licencia del modelo base antes de uso comercial.
- La verificacion realizada se limita a hashes SHA-256 y a la re-codificacion de 4.096 filas de la tabla Engram; no hay evaluacion de calidad publicada.
- El nombre "Fast" en Q2_K-Fast se refiere unicamente al proceso de compilacion, no al rendimiento de inferencia.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint original (revision): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Publicacion anterior de asignaciones RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Archivos del repositorio: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
