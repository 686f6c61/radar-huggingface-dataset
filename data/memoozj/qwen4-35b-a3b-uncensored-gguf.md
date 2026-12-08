# Memoozj/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Memoozj y producida por AtomicChat. Se trata de una versión "abliterated" (sin rechazos) del modelo original: mediante una edición proyectada de los pesos a escala 1.8 se eliminan los comportamientos de negativa ante peticiones que el modelo base rechazaría, manteniendo el resto de capacidades. El resultado se distribuye en formato GGUF para su ejecución local con llama.cpp y Atomic Chat.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con entrada de imagen y texto, según indica el pipeline `image-text-to-text`. El repositorio declara 56.376.690.560 parámetros totales en safetensors (etiquetado comercialmente como "35B-A3B", con aproximadamente 3 mil millones de parámetros activos por token según la convención de nombres). La ficha no aporta datos sobre longitud de contexto nativa ni composición del dataset de entrenamiento.

La relevancia de esta publicación es doble: por un lado, ofrece una vía para ejecutar localmente un modelo multimodal MoE de gran tamaño en hardware de consumo mediante cuantizaciones que van de 23 GB (IQ2_XXS) a 60 GB (Q8_0); por otro, documenta con métricas de divergencia (KL, top-1) el coste de la abliteración respecto al BF16 original, algo poco habitual en este tipo de derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal (imagen-texto) |
| Parámetros totales | 56.376.690.560 (safetensors) |
| Parámetros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la ficha) |
| Longitud de contexto | No disponible (la model card menciona replays de 128k y 300k en pruebas internas) |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, FP8 y NVFP4 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (procesa imagen y texto), según el `pipeline_tag: image-text-to-text`. La nomenclatura "35B-A3B" indica un total de aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token, aunque el recuento real en safetensors asciende a 56,4 mil millones, probablemente por la inclusión de tensores de embedding y capas de visión. La ficha no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal de esta publicación es el proceso de abliteración: una edición proyectada de los pesos del modelo base a escala 1.8, que elimina la dirección de rechazo en el espacio de activaciones. Los GGUFs se generan con imatrix (importance matrix) para preservar calidad en cuantizaciones bajas, y se separa el tensor de lookup n-gram (`per_layer_token_embd.weight`) en un segundo shard para facilitar la gestión de descargas. La model card reporta métricas de fidelidad frente al BF16 original: top-1 de coincidencia entre el 76,8 % (IQ2_XXS) y el 89,7 % (Q6_K), y divergencia KL media entre 0,426 y 0,093 respectivamente.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Modo de razonamiento con esfuerzo configurable (`--reasoning-effort high`), con etiquetas think en la salida.
- Conversación multi-turno (tag `conversational`).
- Ejecución local mediante llama.cpp y Atomic Chat; compatible con endpoints (`endpoints_compatible`).
- Comportamiento sin rechazos (abliterated): no emite negativas ante peticiones que el modelo base rechazaría, según las pruebas del autor (0/20 rechazos en EN y XSTest).
- Soporte de contexto largo en pruebas internas (replays de 128k y 300k tokens).
- Capacidades de tool calling y agentes: no confirmadas en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo y comparar su distribución de salidas con el BF16 original usando las métricas de KL y top-1 publicadas.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización IQ4_XS (35,4 GB) permite ejecutar un MoE multimodal de 56B en GPUs con 24-48 GB de VRAM, útil para prototipos sin depender de APIs.
- Procesamiento de documentos con imagen y texto: al ser `image-text-to-text`, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o formularios en entornos con requisitos de privacidad (todo local).
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido que el modelo base rechazaría por políticas de contenido, con la advertencia legal correspondiente.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece una escalera completa (IQ2 a Q8) con métricas de fidelidad, lo que permite medir el impacto de la compresión en tareas concretas antes de elegir un build.
- Experimentación con contexto largo: los replays de 128k y 300k documentados permiten probar tareas de resumen o recuperación sobre documentos extensos en local.
- Integración en pipelines de llama.cpp: gracias a `endpoints_compatible`, puede servirse con `llama-server` y consumirse desde clientes compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas internas de fidelidad de las cuantizaciones frente al BF16 original:

| Cuantización | Tamaño (GB) | Top-1 vs. BF16 | KL media vs. BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706 % | 0,094990 | Pendiente | Pendiente |
| Q8_0 | 59,99 | 89,420 % | 0,092881 | Pendiente | Pendiente |

El autor indica además que el modelo base original rechazó 19 de 20 prompts dañinos en su prueba, mientras que AD-IQ4_XS no rechazó ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto. IQ2_XXS (~23 GB) requiere unos 24 GB; IQ4_XS (~35 GB) unos 36-40 GB; Q8_0 (~60 GB) unos 64 GB o más.
- GPU recomendadas: RTX 4090 (24 GB) para IQ2_XXS/IQ2_XS; A6000, RTX 6000 Ada o doble 4090 para IQ4_XS y Q4_K_M; A100 80 GB o H100 para Q6_K y Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con las cuantizaciones IQ2; en GPUs de 48 GB (RTX 6000 Ada, A6000) con IQ4_XS y Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Atomic Chat, y API alojada en aimlapi.com. También hay safetensors BF16/FP8/NVFP4 para vLLM u otros servidores, aunque la ficha no lo confirma.
- Latencia y throughput: no disponibles. El autor documenta un preset de sampling para contexto largo (`--temp 0.35 --top-k 20 --top-p 0.9 --min-p 0 --repeat-penalty 1 --reasoning-effort high -n 1024`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales / ~3B activos | No disponible (pruebas a 300k) | Sí (imagen-texto) | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | Sí (imagen-texto) | Apache 2.0 | Safetensors |
| Otras abliteraciones de la familia Qwen | No disponible | No disponible | Varía | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o éticamente problemático. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Las cuantizaciones bajas (IQ2_XXS, IQ2_XS) pierden fidelidad respecto al BF16 (top-1 del 76-80 %), lo que puede degradar el razonamiento y aumentar la incoherencia.
- El autor reconoce que la cuota de almacenamiento de la organización se agotó y se eliminaron builds anteriores (1.8) e intermedios; algunos archivos (Q6_K, Q8_0) tienen métricas de rechazo pendientes.
- Riesgo de alucinación: no cuantificado en la ficha; los modelos MoE multimodales suelen alucinar en tareas de OCR y razonamiento visual complejo.
- Idiomas soportados no declarados; el rendimiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.
- La separación del tensor n-gram en un segundo shard obliga a descargar todos los shards del quant elegido y abrir el primero en llama.cpp; un manejo incorrecto puede provocar errores de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Memoozj/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Safetensors BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
