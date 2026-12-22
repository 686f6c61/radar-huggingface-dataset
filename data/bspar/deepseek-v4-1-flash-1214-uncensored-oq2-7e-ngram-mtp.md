# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp es una cuantizacion en formato MLX del modelo DeepSeek-V4.1-Flash-1214, en su variante "abliterated" (sin comportamiento de rechazo) publicada por OpenUncensored. El autor de esta ficha, bspar, aplica una cuantizacion mixta de precision (oQ nivel 2.7 enhanced) orientada a ejecucion en Apple Silicon mediante oMLX, manteniendo las tablas Engram (n-gram) en su precision FP8 original.

Se trata de un transformer MoE (mixture of experts) de gran escala con 265.013.275.858 parametros totales, arquitectura de expertos enrutados (40 capas x 384 expertos), tablas Engram para n-gramas, cabeza MTP (multi-token prediction) opcional y torre de vision. El repositorio ocupa 433,9 GB en disco y esta pensado para equipos Apple con memoria unificada muy grande (Mac Studio de 512 GB, con posibilidad de desbordar las tablas Engram a SSD).

Su relevancia radica en que permite ejecutar un modelo de mas de 265.000 millones de parametros en hardware Apple Silicon mediante cuantizacion agresiva (2-3 bits en expertos enrutados) y offload selectivo a SSD, algo inviable con los pesos originales. Es, sin embargo, un build experimental sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tablas Engram (n-gram), cabeza MTP y torre de vision |
| Parametros totales | 265.013.275.858 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: expertos enrutados en 2 y 3 bits afines (grupo 64), lineales de atencion y expertos compartidos en 8 bits afines (grupo 64), `wo_a` en BF16, Engram `wkv` en MXFP8, tablas Engram en FP8 (e4m3) sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria `mlx`, runtime `omlx`) |
| Tamano del repositorio | 433,9 GB |
| Bits por peso (excluyendo Engram) | 3,264 |
| Bits por peso (checkpoint completo) | 4,548 |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
| Modelo original | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de DeepSeek con expertos enrutados distribuidos en 40 capas de 384 expertos cada una. Ademas incorpora tablas Engram (n-gram) de 188,8 GiB en FP8, una cabeza MTP de 3 bloques para prediccion multi-token (opcional, activada con `mtp_enabled`), y una torre de vision con aligner en BF16 (0,9 GiB). El edit de "uncensoring" (abliteration) proviene de OpenUncensored y elimina el comportamiento de rechazo; no se incluyen los tensores laterales `basis.*` y `strength.*` del upstream.

El proceso de cuantizacion (oQ 2.7 enhanced, oMLX 0.8.6rc2) usa una matriz de importancia obtenida de 512 muestras de 512 tokens, asignando anchos de bits por capa segun sensibilidad medida. Los expertos enrutados pasan de MXFP4 (268,9 GiB) a 2-3 bits afines (196,2 GiB, 2,6 bits por peso o 3,1 con escalas y sesgos). Dieciseis capas tienen las tres proyecciones a 3 bits (5-7, 11-19, 21, 26, 36, 39); las otras 24 tienen `w2` a 3 bits y `w1`/`w3` a 2 bits. La refinacion de codigo de oQ reporta una reduccion del 16,2 % en error ponderado por Hessiano sobre los 120 tensores de expertos enrutados. La calibracion cubrio 46.077 de los 46.080 expertos enrutados; los tres restantes (experto 197 de la capa 18) se cuantizaron con importancia uniforme.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento opcional (etiquetas think, controlado con `chat_template_kwargs.enable_thinking`).
- Razonamiento multi-paso y respuesta a prompts de matematicas y logica (verificado solo en smoke test con aritmetica).
- Generacion de codigo (no evaluada con benchmarks).
- Capacidades de vision mediante torre de vision y aligner en BF16.
- Prediccion multi-token (MTP) opcional para acelerar decodificacion.
- Tablas Engram (n-gram) para modelado de secuencias largas y memorizacion de patrones.
- Comportamiento sin rechazo (abliterated/uncensored): no filtra salidas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo permite estudiar como el edit de OpenUncensored afecta al comportamiento de rechazo, comparando respuestas frente al DeepSeek-V4.1-Flash-1214 original en prompts sensibles.
- Experimentacion con cuantizacion extrema en Apple Silicon: sirve para medir la degradacion de calidad al pasar expertos de 4 bits a 2-3 bits, usando el build oQ4e como referencia de precision original.
- Prototipado local de asistentes sin filtros en Mac Studio de 512 GB: con offload de Engram a SSD, el proceso ocupa unos 217 GB y permite decodificacion a 66 tokens/s, adecuado para demos internas.
- Evaluacion de arquitecturas MoE con Engram y MTP: permite estudiar el impacto de las tablas n-gram y de la cabeza MTP en tareas de modelado de lenguaje largo.
- Procesamiento de prompts largos en local: con 1.900 tokens/s de prefill en un prompt de 33.000 tokens, es viable para resumen y analisis de documentos extensos en hardware Apple.
- Base para fine-tuning o destilacion sobre un modelo sin censura: al estar bajo licencia MIT, se puede adaptar a dominios especificos (juridico, seguridad ofensiva autorizada, redaccion creativa sin restricciones).
- Referencia para pipelines de inferencia MLX/oMLX: util para desarrolladores que integran modelos cuantizados en aplicaciones macOS con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que "quality is not measured" y que solo se han realizado smoke tests (aritmetica, una explicacion de 970 tokens, un prompt de razonamiento y una peticion que el modelo original rechaza).

Rendimiento medido en Mac Studio de 512 GB con offload de Engram a SSD (oMLX 0.8.6rc2):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 29 s |
| Memoria del proceso oMLX | ~217 GB |
| Decodificacion (thinking off, respuesta de 968 tokens) | 66,0 tokens/s |
| Prefill (prompt de 33.000 tokens) | 1.900 tokens/s |
| KV cache | ~1,9 kB por token (61 MB a 32.768 tokens) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~217 GB con offload de tablas Engram a SSD; ~406 GB si las tablas Engram se cargan en RAM (189 GiB adicionales).
- Hardware recomendado: Mac Studio de 512 GB (medido). El autor indica que deberia caber en un Mac de 256 GB con offload a SSD, aunque no se ha probado en ese equipo.
- GPU NVIDIA/AMD: no aplica; el formato es MLX (Apple Silicon). No hay versiones GGUF, AWQ ni GPTQ en este repositorio.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (unico runtime soportado segun la model card). Requiere activar `deepseek_v41_engram_ssd_offload` antes de la primera carga.
- Latencia y throughput: 66 tokens/s de decodificacion y 1.900 tokens/s de prefill en Mac Studio de 512 GB (ver tabla anterior).
- Almacenamiento: 433,9 GB para el repositorio completo en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp (este) | 265.013.275.858 | no disponible | oQ 2.7e (2-3 bits expertos, FP8 Engram) | MIT | MLX / oMLX |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | no disponible | no disponible | oQ4e (precision original en todos los pesos) | MIT | MLX / oMLX |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp | no disponible | no disponible | oQ 2.7e con Engram en 4 bits | MIT | MLX / oMLX |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp | no disponible | no disponible | oQ 2.7e (sin abliteration) | no disponible | MLX / oMLX |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | pesos originales (abliterated) | MIT | safetensors |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | pesos originales | no disponible | safetensors |

El autor recomienda el build oQ4e (precision original) si el hardware lo permite, ya que el paso de 4 bits a 2-3 bits en expertos supone una perdida real de precision.

## Limitaciones y advertencias

- Calidad no medida: no hay benchmarks publicados; solo se han hecho smoke tests. La cuantizacion a 2-3 bits en expertos enrutados implica una perdida de precision significativa frente a los pesos originales.
- Comportamiento sin filtros: el edit de abliteration elimina el rechazo; las salidas no estan filtradas y el usuario es responsable de su uso. Riesgo elevado de generar contenido danino o inapropiado.
- Riesgo de alucinacion: no cuantificado; los modelos cuantizados agresivamente tienden a aumentar la tasa de alucinacion, especialmente en tareas de razonamiento y codigo.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible; el KV cache medido (~1,9 kB/token) sugiere que contextos muy largos consumen memoria adicional significativa.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y el edit de abliteration pueden tener condiciones adicionales no detalladas en esta ficha.
- Requisitos de runtime: solo funciona con oMLX 0.8.6rc2 o superior; no hay versiones para vLLM, llama.cpp, Ollama ni TGI.
- Offload de Engram a SSD: debe activarse `deepseek_v41_engram_ssd_offload` antes de la primera carga; de lo contrario se consumen 189 GiB adicionales de RAM.
- Tres expertos enrutados (experto 197 de la capa 18) se cuantizaron con importancia uniforme por falta de tokens de calibracion.
- No se incluyen los tensores laterales `basis.*` y `strength.*` del upstream, lo que puede afectar a la reproducibilidad del edit de abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-ngram-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build oQ4e (precision original): https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- Build oQ2.7e-mtp (Engram en 4 bits): https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ2.7e-mtp
- Build sin abliteration (mlx-community): https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
