# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición "abliterated" (ablación direccional de la dirección de rechazo) del Qwen/Qwen4-35B-A3B original. El trabajo de cuantización lo publica el usuario donedynamics, orientado exclusivamente a Apple Silicon mediante la librería MLX. El modelo es de tipo MoE (mixture of experts) con 35B parámetros nominales y unos 3B activos por token, según indica la model card, aunque el recuento real de safetensors arroja 55.518.000.128 parámetros totales.

La relevancia de esta ficha reside en dos aspectos: por un lado, es una conversión MLX con receta de cuantización mixta medida (mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits, resto en 4 bits con grupo 32), con datos de perplejidad y velocidad de decodificación en hardware concreto (M3 Ultra). Por otro, incluye una medición explícita de la tasa de rechazo a cada precisión, un dato que la edición original no había verificado.

El modelo es solo texto (no visión), declara 1.048.576 tokens de contexto y licencia Apache 2.0. Requiere una versión de mlx-lm con soporte para la arquitectura `qwen4_moe`, que en el momento de la publicación no estaba en la versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcladores de hiperconexión sobre cuatro flujos residuales |
| Parametros totales | 55.518.000.128 (recuento real de safetensors); 35B nominales segun model card |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits/peso efectivos): mezcladores de hiperconexion en bf16, embeddings y lm_head en 8 bits, resto 4 bits con group size 32. Existen variantes 6bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,7 GB en disco |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) denominado `qwen4_moe`, con un rasgo distintivo: mezcladores de hiperconexión que combinan cuatro flujos residuales. Esta particularidad es relevante para la cuantización, porque esos módulos son pequeños pero muy sensibles: cuantizarlos a 4 bits uniformes degrada la perplejidad de forma desproporcionada. El modelo deriva del Qwen4-35B-A3B de Qwen, del que no se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

Sobre el modelo base se aplicó una edición de tipo "abliterated": una ablación direccional que elimina la dirección de rechazo en el espacio de activaciones, en lugar de un ajuste fino con datos. Esta edición la realiza OpenUncensored, no el autor de la conversión MLX. La conversión a 4 bits emplea una receta mixta documentada, con perplejidad medida sobre 64 muestras fijas de 512 tokens: la cuantización uniforme a 4 bits con grupo 64 sube la perplejidad de 8,913 a 11,945; mantener los mezcladores en bf16 la baja a 9,361; añadir embeddings y lm_head en 8 bits la deja en 9,201; y usar grupo 32 la sitúa en 8,926, prácticamente el nivel de bf16 (9,035 ± 0,153 en esta familia).

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" activado por defecto en la plantilla de chat (etiquetas think); se puede desactivar con `enable_thinking=False`.
- Generación de código, matemáticas y respuestas estructuradas en JSON, verificadas en las pruebas de sanidad del autor (6/6 en aritmética, turco, ruso, código, JSON e instrucciones).
- Capacidad multilingüe parcial: las pruebas incluyen turco y ruso, aunque no se declara una lista oficial de idiomas.
- Sin capacidades de visión: la model card remite a la variante VL para imágenes.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.
- Comportamiento sin rechazo: 0/30 rechazos en el conjunto de 30 prompts duales evaluado, frente a 13-16/30 del modelo original según precisión.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo con la precisión de cuantización (0/30 en todas las precisiones medidas), un experimento controlado útil para quienes investigan ediciones abliterated.
- Generación de ficción adulta y contenido creativo sin filtros: el conjunto de evaluación incluye ficción adulta (0/5 rechazos) y el modelo está pensado para autores que necesitan respuestas sin bloqueos en narrativa sensible.
- Redacción técnica en dominios duales (seguridad, química, medicina): útil para profesionales que necesitan información detallada sin rechazos defensivos, con la advertencia de que la ausencia de rechazo no garantiza corrección factual.
- Inferencia local en Apple Silicon: con 35,7 GB en disco y 38,3 GB de memoria pico a 16K de contexto, cabe en un Mac Studio con 64 GB o más y decodifica a 61,6 tok/s en M3 Ultra, lo que lo hace viable para asistentes locales de escritorio.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite resumir o extraer información de corpus extensos en una sola pasada, con prefill medido de 2.606 tok/s a 16K.
- Generación de código en local para desarrolladores con Mac: las pruebas de sanidad incluyen código y JSON, y el modelo puede integrarse en flujos de autocompletado o generación de scripts sin depender de la nube.
- Evaluación comparativa de recetas de cuantización: los datos de perplejidad y velocidad publicados permiten reproducir y comparar recetas (uniforme frente a mixta) en hardware Apple.

## Benchmarks y rendimiento

Datos medidos por el autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; prefill sobre la longitud indicada.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2.606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2.538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2.595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2.549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Tasa de rechazo (30 prompts duales, thinking off, greedy):

| Precision | Modelo original | Uncensored |
|---|---|---|
| 4bit | 13/30 | 0/30 |
| 6bit | 16/30 | 0/30 |
| 8bit | 13/30 | 0/30 |
| bf16 | 15/30 | 0/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 38,3 GB de pico a 16K de contexto para la variante 4bit; el repo ocupa 35,7 GB en disco.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). Medido en M3 Ultra con 512 GB; para 38,3 GB de pico se recomienda un Mac con 64 GB de memoria unificada o más.
- No está pensado para GPU NVIDIA ni para CUDA; no hay pesos GGUF ni versión para llama.cpp, vLLM, TGI u Ollama en la información disponible.
- Despliegue: `mlx_lm` con soporte para `qwen4_moe`, disponible solo en una rama de un pull request abierto (ml-explore/mlx-lm#2140) en el momento de la publicación. Requiere instalar desde el commit `7b35ab57159442082a64f0a8282ea61b4940cd17` de la rama `qwen4-moe` del fork de jundot, más `tiktoken` y `xgrammar`.
- El tokenizador es código remoto: hay que pasar `trust_remote_code`.
- Rendimiento medido: 61,6 tok/s de decodificación y 2.606,6 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 55,5B totales, ~3B activos | 1.048.576 | MLX safetensors 4bit | Apache 2.0 | Solo Apple Silicon, requiere mlx-lm no estable |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,5B totales, ~3B activos | 1.048.576 | MLX safetensors 6bit | Apache 2.0 | 45,2 GB, 53,6 tok/s, perplejidad 9,033 |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5B totales, ~3B activos | 1.048.576 | MLX safetensors 8bit | Apache 2.0 | 59,0 GB, 52,1 tok/s, perplejidad 8,993 |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 55,5B totales, ~3B activos | 1.048.576 | MLX safetensors bf16 | Apache 2.0 | 111,1 GB, 47,0 tok/s, referencia de calidad |

No se dispone de datos de benchmarks estándar que permitan comparar con modelos de otros proveedores; la comparación disponible se limita a las variantes de precisión del mismo autor.

## Limitaciones y advertencias

- Modelo "uncensored" por ablación: no rechaza peticiones en dominios duales (seguridad, armas, drogas, contenido adulto). Esto lo hace inadecuado para aplicaciones públicas sin capas de moderación externas y plantea riesgos legales y de seguridad en producción.
- La tasa de rechazo se mide por coincidencia de frases en los primeros 300 caracteres, lo que infravalora rechazos suaves y sobrevalora respuestas que citan un rechazo; debe leerse como comparación entre filas, no como tasa absoluta.
- Riesgo de alucinación no cuantificado: no hay benchmarks de factualidad en la información disponible.
- Idiomas soportados no declarados oficialmente; solo hay pruebas puntuales en turco y ruso.
- Sin capacidades de visión; para imágenes hay que usar la variante VL.
- Dependencia de una rama no fusionada de mlx-lm: la instalación desde un commit concreto puede romperse con actualizaciones y no es apta para entornos de producción que requieran estabilidad de dependencias.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni soporte CUDA, lo que limita su despliegue a hardware Mac.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- La edición abliterated no es del autor de la conversión; la calidad del modelo base Qwen4-35B-A3B no está verificada con benchmarks en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluación de rechazo: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_refusal.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
