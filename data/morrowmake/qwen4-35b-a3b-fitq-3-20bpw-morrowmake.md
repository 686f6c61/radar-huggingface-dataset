# Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Morrowmake mediante el formato propietario FITQ (trellis encoding con decodificacion directa a INT8). El modelo base es un MoE hibrido multimodal de 40 capas que combina 30 capas de Gated DeltaNet (atencion recurrente) con 10 capas de atencion completa, 256 expertos enrutados por capa con top-8 activo, un experto compartido, mezcladores de hiperconexion de 4 flujos, una tabla n-gram PLE de 20.48B parametros en RAM de host y una torre de vision de 27 capas.

La relevancia de esta ficha concreta reside en su perfil de despliegue: con 13.93 GiB de pesos de texto en GPU, cabe en una unica GPU de 24 GB (RTX 3090 o 4090) dejando espacio para una cache KV completa de 256K en int8 (~3.38 GiB) y el drafter DFlash2 de 455.7 MB. El archivo total ocupa 36.23 GB porque ~20.5 GB corresponden a la tabla n-gram PLE que se transmite desde RAM de host y no consume VRAM.

La cuantizacion se realizo sin fine-tuning posterior, con asignacion de bits por experto guiada por sensibilidad KL medida y calibracion Hessiana secuencial sobre 640 ejemplos de seis dominios. El resultado preserva con alta fidelidad salidas estructuradas, tool calling, matematicas y codigo, degradando mas en prosa de chat y multilingue de alta entropia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal: 40 capas (30 Gated DeltaNet + 10 atencion completa), 256 expertos enrutados por capa con top-8 activo, experto compartido, mezcladores de hiperconexion de 4 flujos, torre de vision de 27 capas |
| Parametros totales | 35B (nominal del modelo base); tabla n-gram PLE de 20.48B parametros incluida en el archivo |
| Parametros activos | top-8 de 256 expertos por capa (modelo base tipo A3B) |
| Longitud de contexto | 256K tokens (cache KV int8 completa cabe en 24 GB) |
| Tipos de cuantizacion | FITQ mixto: expertos enrutados 2-6 bpw (trellis empaquetado), atencion/DeltaNet/mixers/lm_head en plain8 (8 bpw), expertos compartidos/normas/routers exactos, embeddings y tabla n-gram en int8row (8 bpw por fila) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.fitq` (un unico archivo de 36,226,186,624 bytes, 32,357 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que sustituye la mayoria de capas de atencion por Gated DeltaNet, un mecanismo de atencion recurrente con estado, manteniendo solo 10 capas de atencion completa sobre las 40 totales. La capa MoE usa 256 expertos enrutados por capa con activacion top-8, complementados por un experto compartido siempre activo y routers exactos (no cuantizados). Los mezcladores de hiperconexion de 4 flujos conectan las corrientes residuales entre capas. La torre de vision consta de 27 capas con pesos 2D en int8row y normas/sesgos 1D exactos. Adicionalmente incluye una tabla n-gram PLE de 20.48B parametros (128 shards, int8row) que reside en RAM de host y actua como memoria n-gram auxiliar.

El proceso de cuantizacion FITQ (del autor Morrowmake) asigna anchos de bits por capa y por experto enrutado segun sensibilidad KL medida sobre seis dominios balanceados, bajo un objetivo global de 3.20 bpw. La calibracion Hessiana se recogio secuencialmente sobre 640 ejemplos de 2,048 tokens generados por el modelo BF16 en chat, codigo, matematicas, multilingue, salida estructurada y uso de herramientas, sin solapamiento con los conjuntos de evaluacion. No se aplico fine-tuning de pesos, escalas ni normas. El decodificador FITQ convierte directamente a INT8 para ejecucion nativa en tensor cores INT8 sin tablas de busqueda. Las capas MTP integradas del modelo base se omiten en este checkpoint.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imagenes y texto.
- Razonamiento multi-paso y cadenas de pensamiento.
- Generacion de codigo y matematicas con alta fidelidad segun la evaluacion del autor (94-97% top-1 en estos dominios).
- Tool calling / function calling y salida estructurada (JSON, formatos estrictos).
- Capacidades de agente y razonamiento multi-paso.
- Comprension de imagenes mediante torre de vision de 27 capas.
- Memoria n-gram PLE de 20.48B parametros en RAM de host para recuperacion de patrones.
- Decodificacion especulativa mediante drafter DFlash2 opcional (455.7 MB o 522.6 MB).
- Capacidades multilingues: no disponible en detalle.

## Casos de uso

- Despliegue en una unica RTX 3090 o 4090: el perfil de 13.93 GiB de pesos de texto permite servir el modelo completo con cache KV de 256K int8 en una GPU consumer de 24 GB, ideal para laboratorios con hardware limitado.
- Atencion al cliente automatizada: la ventana de 256K tokens con cache KV completa permite conversaciones multi-turno muy largas y documentos de referencia extensos sin truncamiento.
- Generacion de codigo en produccion: el modelo mantiene 94-97% top-1 en codigo segun el autor y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD y asistentes de IDE.
- Procesamiento de documentos con imagenes: la torre de vision de 27 capas y el pipeline image-text-to-text permiten extraccion de datos de facturas, formularios o capturas, combinada con salida estructurada fiable.
- Razonamiento matematico y analisis: util para tutoria automatica, verificacion de calculos y generacion de explicaciones paso a paso con alta fidelidad en este dominio.
- Agentes autonomos con uso de herramientas: soporte de function calling y razonamiento multi-paso para orquestar APIs, busquedas y operaciones de sistema.
- Serving con paralelismo de tensores: compatible con TP=1 y TP=2 (--tp-safe 2), permitiendo repartir ~7.1 GiB por tarjeta en configuraciones de dos GPUs de 24 GB.
- Decodificacion especulativa de baja latencia: el drafter DFlash2 opcional acelera la generacion en entornos interactivos.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). La evaluacion se centra en fidelidad respecto al modelo BF16 mediante divergencia KL y tasas de coincidencia top-1/top-5.

| Metrica | Valor reportado |
|---|---|
| Top-1 en salida estructurada, tool calling, matematicas y codigo | 94%-97% |
| Top-5 en esos mismos dominios | 99.8%-99.97% |
| Ruido propio del BF16 (batch 1 vs 16) | KL 0.0151-0.0225 media; 0.0595-0.0984 p95; 0.1735-0.3212 p99 |
| Degradacion global de la cuantizacion | 5.2x-6.3x el ruido BF16; 5.5x-6.9x en la cola |
| Degradacion en dominios criticos | 1.5x-4.1x el ruido BF16 |
| Huella de pesos de texto en GPU | 13.93 GiB |
| Cache KV 256K int8 | ~3.38 GiB (10 capas de atencion completa) |

## Requisitos de hardware

- VRAM estimada: 13.93 GiB de pesos de texto en GPU; ~20.5 GB de tabla PLE en RAM de host (no ocupa VRAM); cache KV 256K int8 ~3.38 GiB; drafter DFlash2 455.7 MB (o 522.6 MB para la variante 8.00 bpw).
- GPU recomendadas: 1x RTX 3090 o RTX 4090 (24 GB) para el perfil completo; 2x 24 GB con --tp 2 (~7.1 GiB por tarjeta).
- Cabe en GPU consumer: si, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: receta Dockerizada TensorFold 1.3.10 para RTX 3090; formato .fitq con decodificador C99 de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se dispone de decodificacion especulativa DFlash2 para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.20bpw (este) | 35B (MoE top-8) | 256K | 13.93 GiB texto | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-5.00bpw | 35B (MoE top-8) | 256K | 21.35 GiB texto | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 35B (MoE top-8) | 256K | no disponible (BF16 completo) | apache-2.0 | Hugging Face |

La variante 5.00 bpw ofrece fidelidad casi sin perdida (1.7x el ruido BF16) pero requiere mas VRAM; la 3.20 bpw prioriza caber en 24 GB con cache KV completa y drafter. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Degradacion concentrada en prosa de chat y multilingue de alta entropia (5.2x-6.9x el ruido BF16), por lo que la calidad en conversacion libre y lenguas no mayoritarias es menor que en codigo, matematicas y salida estructurada.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo corrige y puede amplificarlo en dominios de alta entropia.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Las capas MTP integradas se omiten, por lo que la decodificacion especulativa depende del drafter DFlash2 externo.
- Requiere el formato .fitq y el motor TensorFold; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- La tabla PLE de 20.48B parametros necesita RAM de host suficiente (~20.5 GB) ademas de la VRAM.
- Licencia apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Cuantizacion sin fine-tuning: no hay ajuste posterior que compense errores de cuantizacion.
- El autor reporta solo metricas de fidelidad, no benchmarks estandar, lo que limita la comparacion objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 5.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Drafter DFlash2 6.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Drafter DFlash2 8.00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Especificacion del formato FITQ, conversor y decodificador C99: https://github.com/Morrowmake/fitq
- Receta de serving Dockerizada para RTX 3090 (TensorFold 1.3.10): https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
