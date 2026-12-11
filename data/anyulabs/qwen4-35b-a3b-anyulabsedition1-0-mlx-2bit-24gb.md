# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB es una cuantización de 2 bits del modelo Qwen4-35B-A3B afinado por AnyuLabs, empaquetada específicamente para ejecutarse en sistemas Apple Silicon con 24 GB de memoria unificada. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen, con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional.

La aportación de AnyuLabs es doble: por un lado, un post-entrenamiento bilingüe inglés-chino sobre el modelo base; por otro, una cuantización selectiva denominada MLX-KLC (sensitivity-tiered) que preserva en 8 bits las capas críticas (control, atención, routing y frontera) y comprime a 2 bits los expertos MoE enrutados y las capas PLE. El resultado ocupa 21,59 GiB en disco (3,33 bits por peso) y un pico de 23,93 GiB con contexto de 18.300 tokens, justo por debajo del umbral de 24 GB.

El modelo es relevante porque demuestra que un MoE de 35B puede caber y funcionar en un Mac de 24 GB con calidad utilizable (70% en una suite dura de 30 ítems), frente al colapso total (0/30) de una cuantización uniforme de 2 bits. Está pensado para generación de texto, código y tool use en local, no para visión (para multimodal hay que recurrir a las variantes BF16 o GGUF con mmproj).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas PLE |
| Parametros totales | 55.518.000.128 (según safetensors); nominal 35B-A3B |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Al menos 18.300 tokens verificados en el perfil de memoria; máximo nativo no disponible |
| Tipos de cuantizacion | MLX 2-bit selectivo (3,33 bpw efectivos): capas críticas en 8-bit, expertos y PLE en 2-bit; existen variantes MLX-4bit, MLX-3bit, GGUF y NVFP4 en la familia |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para mlx-lm (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incluye capas PLE (probablemente relacionadas con embeddings posicionales o de prompt, según la nomenclatura del autor) que en esta cuantización se comprimen a 2 bits. El post-entrenamiento de AnyuLabs se orienta a conversación bilingüe inglés-chino, código y tool use, aunque la model card no detalla el volumen de tokens, la composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica principal es la cuantización MLX-KLC con asignación de bits por sensibilidad: se preservan en 8 bits las capas de control, atención, routing y frontera, mientras que los expertos MoE enrutados y las PLE se llevan a 2 bits. El autor reporta que una cuantización uniforme de 2 bits (19,47 GiB, 3,01 bpw) colapsa a 0/30 en la suite de evaluación, mientras que añadir 2,12 GiB (+0,33 bpw) recupera 21/30 (70%). El paquete está calibrado para Apple GPU Family 9/10 mediante Metal y MLX, y requiere una versión de mlx-lm con soporte para la arquitectura qwen4_moe.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking y modo no-thinking, con parámetros de muestreo recomendados distintos para cada uno.
- Generación de código: 5/10 en la categoría Code de la suite dura de 30 ítems.
- Matemáticas: 6/8 en la categoría Math de la misma suite.
- Recuperación en contexto largo: 6/6 en retrieval a 18K tokens.
- Salida estructurada JSON: 4/6 en la categoría JSON.
- Tool use / function calling, según los tags del modelo.
- Soporte de agentes y razonamiento multi-paso (implícito en tool-use y thinking mode).
- Sin capacidades de visión en esta variante MLX; para imagen hay que usar BF16 o GGUF con mmproj.

## Casos de uso

- Asistente de código local en Mac: con 5/10 en la suite de código y soporte de tool calling, puede integrarse en editores o terminales para autocompletado, explicación y refactorización sin salir del equipo, aprovechando los 24 GB de memoria unificada.
- Chat bilingüe inglés-chino en local: útil para equipos que trabajan con documentación en ambos idiomas y necesitan privacidad, ya que el modelo corre íntegramente en el dispositivo.
- Análisis de documentos largos: los 18K tokens de contexto verificados permiten resumir contratos, informes o hilos de correo sin truncar, con 6/6 en retrieval a esa longitud.
- Extracción de datos estructurados: la categoría JSON (4/6) lo hace apto para convertir texto libre en esquemas JSON en pipelines de ingestión, aunque con validación posterior recomendada.
- Razonamiento matemático asistido: 6/8 en Math lo sitúa como apoyo para cálculos, explicación de pasos y verificación de resultados en entornos educativos o de análisis.
- Agente local con tool use: puede orquestar llamadas a APIs o scripts en un flujo multi-paso sobre mlx_lm.server con interfaz compatible con OpenAI, sin depender de la nube.
- Prototipado y evaluación de cuantizaciones: sirve como banco de pruebas para estudiar el impacto de cuantizaciones agresivas en MoE sobre hardware de consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Suite dura de 30 ítems (global) | 21/30 (70,0%) |
| Code | 5/10 |
| Math | 6/8 |
| Retrieval 18K | 6/6 |
| JSON | 4/6 |
| Uniform 2-bit (control) | 0/30 (0,0%) |
| Decode | 59,06 tok/s |
| Prefill | 457,71 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 23,41 GiB de pico a 256 tokens y 23,93 GiB a 18,3K de contexto; requiere un sistema con 24 GB.
- Hardware objetivo: Apple Silicon con GPU Family 9/10 (Metal), es decir, chips M-series recientes.
- No cabe en GPUs consumer NVIDIA de 24 GB mediante este formato, ya que los pesos son MLX; para CUDA hay que usar las variantes GGUF o NVFP4 de la familia.
- Despliegue: mlx-lm (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI); requiere una versión de mlx-lm con soporte qwen4_moe.
- Rendimiento medido: 59,06 tok/s en decode y 457,71 tok/s en prefill.
- Instalación: `pip install -U mlx mlx-lm`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB | 35B nominales / ~3B activos | ≥18,3K verificado | MLX 2-bit selectivo (3,33 bpw) | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 35B nominales / ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35B nominales / ~3B activos | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 35B nominales / ~3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, CUDA |

No se dispone de datos de benchmarks de las variantes alternativas en la información proporcionada, por lo que la comparación de rendimiento entre ellas no está disponible.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada capacidades: 70% en la suite dura implica un 30% de fallos, con especial incidencia en código (5/10) y JSON (4/6).
- Una cuantización uniforme de 2 bits colapsa por completo (0/30); el margen de memoria es muy ajustado (23,93 GiB de 24 GB), por lo que procesos concurrentes pueden provocar OOM.
- Solo soporta inglés y chino; no hay cobertura documentada de castellano.
- No incluye visión en esta variante; para imagen hay que usar BF16 o GGUF con mmproj.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado por la compresión agresiva de pesos.
- El contexto máximo nativo no está documentado; el rendimiento solo está verificado hasta 18,3K tokens.
- Licencia Apache 2.0 sin restricciones comerciales adicionales, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B para usos concretos.
- Requiere hardware Apple Silicon específico; no es portable a CUDA sin cambiar de formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- BF16 Master: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
