# 0xzknw/LFM2.5-1.2B-Thinking-EXL3-4bpw

## Resumen

LFM2.5-1.2B-Thinking es un modelo de lenguaje de LiquidAI disenado para generacion de texto y razonamiento en modo "thinking", con un tamano nominal de 1.200 millones de parametros. Esta ficha concreta es una cuantizacion EXL3 a 4 bits por peso (4 bpw) realizada por el usuario 0xzknw, publicada en formato MLX para su ejecucion en Apple Silicon. No es un modelo original, sino una conversion local del checkpoint oficial LiquidAI/LFM2.5-1.2B-Thinking (revision f313478934a7612d22991f752959d7a1a8756fec), orientada a reducir el espacio en disco y la memoria necesaria para inferencia en Macs.

La relevancia de esta publicacion es practica: permite ejecutar un modelo con capacidad de razonamiento en hardware de consumo Apple mediante la aplicacion MLXL3, un servidor compatible con la API de OpenAI y un cliente de chat/agente. El repo ocupa 0,8 GB y el safetensors declara 394.040.064 parametros reales, cifra muy inferior al "1.2B" del nombre, lo que sugiere que el checkpoint base emplea pesos atados o una arquitectura con menos parametros efectivos de los que sugiere la denominacion comercial. La model card no documenta la arquitectura interna del modelo base, por lo que los detalles estructurales quedan como no disponibles.

La cuantizacion conserva la plantilla de chat, el tokenizer y la configuracion de generacion originales, y mantiene en FP16 las proyecciones atadas, las normas y los kernels de convolucion. El autor reporta una degradacion de perplejidad del +2,44% frente al modelo en BF16 sobre WikiText-2, un dato util pero limitado: mide texto crudo, no calidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; la model card no detalla la estructura interna) |
| Parametros totales | 394.040.064 (segun safetensors); denominacion comercial 1.2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 K=4, codebook MCG, 4 bpw en proyecciones lineales; FP16 en embeddings atados, normas y kernels de convolucion |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), 0,8 GB en repo |

## Arquitectura y entrenamiento

Esta publicacion es una conversion, no un entrenamiento. El autor convirtio 92 de 92 proyecciones lineales del modelo base a EXL3 con K=4 y codebook MCG, manteniendo en FP16 los embeddings atados, las normas y los kernels de convolucion. La calibracion se realizo con 2.048 filas de activaciones y secuencias de 1.024 tokens, usando Metal LDLQ con buffers de 128 filas, feedback de 16 filas y sigma 0,025, sin QAT (quantization-aware training). La presencia de "convolution kernels" en la descripcion sugiere que el modelo base incorpora capas convolucionales ademas de atencion, pero la model card no especifica la arquitectura completa.

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal). El unico dato de evaluacion aportado es la perplejidad en WikiText-2: 265,253 en BF16 frente a 271,717 en EXL3, un incremento del 2,44% medido sobre 2.048 tokens puntuados en ventanas de 256 tokens. El propio autor advierte que esta evaluacion de texto crudo no constituye un benchmark general de calidad de razonamiento.

## Capacidades

- Generacion de texto conversacional y modo "thinking" (etiquetas think), heredado del modelo base LiquidAI/LFM2.5-1.2B-Thinking.
- Razonamiento multi-paso en el dominio del modelo base; no hay evaluacion publicada especifica para esta cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta conversion.
- Capacidades de agente: la aplicacion MLXL3 incluye un modo agente y un servidor compatible con la API de OpenAI, lo que permite integrar el modelo en flujos con herramientas.
- Multilingue: no disponible; la model card no declara idiomas.
- Vision y audio: no disponibles.
- Compatibilidad con la plantilla de chat y la configuracion de generacion originales, lo que preserva el comportamiento conversacional del modelo base.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con MLXL3 en un Apple Silicon para conversaciones privadas sin conexion, aprovechando el formato MLX y el bajo peso del repo (0,8 GB).
- Servidor compatible con OpenAI en local: desplegar el modelo con `mlxl3 run` y consumirlo desde aplicaciones que ya usan la API de OpenAI, sin cambiar el codigo cliente.
- Prototipado de agentes: usar el modo agente de MLXL3 para encadenar llamadas a herramientas en tareas de automatizacion personal o de desarrollo.
- Razonamiento asistido en entornos con recursos limitados: el checkpoint de 4 bpw permite inferencia en equipos con poca memoria unificada, donde un modelo en BF16 no cabria con comodidad.
- Educacion y experimentacion: comparar el comportamiento del modelo cuantizado frente al BF16 usando la misma plantilla de chat, con la metrica de perplejidad como referencia de degradacion.
- Filtrado y clasificacion de texto ligera: tareas de generacion corta y conversacional donde la latencia y el consumo de memoria importan mas que la precision absoluta.
- Integracion en pipelines de CI/CD para pruebas de humo de modelos: validar que el checkpoint carga, responde y mantiene el formato de chat antes de desplegar variantes mayores.

## Benchmarks y rendimiento

| Metrica | BF16 (base) | EXL3 4 bpw | Variacion |
|---|---|---|---|
| Perplejidad WikiText-2 (2.048 tokens, ventanas de 256) | 265,253 | 271,717 | +2,44% |

No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte explicitamente que la evaluacion de perplejidad no es un benchmark general de calidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 0,8 GB; la inferencia requiere ademas buffers de activaciones y KV cache, por lo que se recomienda al menos 2-3 GB de memoria unificada libre.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no es ejecutable de forma nativa en RTX 4090, A100 o H100 sin conversion a otro formato.
- Opciones de despliegue: MLXL3 (aplicacion de escritorio, CLI y servidor compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3/MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-EXL3-4bpw (esta ficha) | 394.040.064 reales (1.2B nominal) | no disponible | safetensors MLX (EXL3 4 bpw) | lfm1.0 | Hugging Face, 627 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.2B nominal | no disponible | safetensors BF16 | lfm1.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, MLX) | 1.2B nominal | no disponible | GGUF / MLX | lfm1.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la perplejidad reportada frente al BF16.

## Limitaciones y advertencias

- La licencia lfm1.0 (etiquetada como "other") impone condiciones que deben revisarse en el archivo LICENSE antes de cualquier uso comercial; no se detallan en la informacion disponible.
- La cuantizacion a 4 bpw introduce una degradacion medible de perplejidad (+2,44% en WikiText-2) que puede traducirse en mayor tasa de errores en tareas de razonamiento, aunque no se ha medido.
- Riesgo de alucinacion inherente a modelos de este tamano; no hay evaluacion de fidelidad publicada para esta conversion.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento aceptable fuera de los idiomas del modelo base.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta en produccion sin verificar la configuracion de generacion.
- Dependencia de MLXL3 y del ecosistema MLX: no es portable a CUDA sin reconversion.
- El checkpoint esta atado a una revision concreta del modelo base (f313478934a7612d22991f752959d7a1a8756fec); cambios posteriores en LiquidAI no se reflejan aqui.
- La cifra "1.2B" del nombre no coincide con los 394 millones de parametros del safetensors; conviene verificar el conteo efectivo antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/0xzknw/LFM2.5-1.2B-Thinking-EXL3-4bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- Apertura directa en MLXL3 Desktop: mlxl3://models/download?repo=0xzknw/LFM2.5-1.2B-Thinking-EXL3-4bpw
