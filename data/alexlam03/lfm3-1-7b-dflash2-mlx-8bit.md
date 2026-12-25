# alexLam03/LFM3-1.7B-DFlash2-MLX-8bit

## Resumen

LFM3-1.7B-DFlash2-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo borrador (draft model) DFlash2 asociado a LiquidAI/LFM3-1.7B, publicada por el usuario alexLam03. No es un modelo independiente: es un drafter de decodificación especulativa pensado para acelerar la inferencia de LFM3-1.7B en chips Apple Silicon, proponiendo bloques de hasta 15 tokens en una sola pasada que luego el modelo objetivo verifica de forma paralela.

El repositorio pesa 0,4 GB y contiene el draft en 8 bits (360 MB), el mayor de las variantes publicadas y prácticamente equivalente al BF16 original en calidad. En las mediciones del autor sobre un Apple M4 Pro con 24 GB de memoria unificada, el drafter eleva el rendimiento de 121 a 277 tokens por segundo en razonamiento matemático con modo thinking activado (x2,3) y a 212 tokens por segundo con thinking desactivado (x1,8).

Su relevancia es práctica: demuestra cómo exprimir decodificación especulativa en hardware de consumo Apple sin cambiar las respuestas del modelo, y documenta de forma transparente tasas de aceptación, consumo de memoria y comparativas entre cuantizaciones de 4, 5, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (draft model DFlash2) sobre arquitectura liquid; destaca por etiqueta `qwen3` en los metadatos, sin detalle arquitectónico en la model card |
| Parametros totales | No disponibles (la card indica "el recuento de parámetros sin verificar" y no se debe inferir) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica además versiones de 4, 5 y 6 bits y la BF16 original |
| Idiomas soportados | No disponible |
| Licencia | `other` con nombre `lfm1.0` (Liquid Foundation Model License) |
| Formato de pesos | safetensors (librería MLX) |
| Tamano del draft | 360 MB |
| Modelo objetivo | LFM3-1.7B (p. ej. LiquidAI/LFM3-1.7B-MLX-8bit) |
| Tokens propuestos por pasada | Hasta 15 (configurable con `--draft-tokens`) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa: en lugar de generar tokens de forma autoregresiva, propone un bloque de hasta 15 tokens en una sola pasada. El modelo objetivo (LFM3-1.7B) verifica ese bloque completo de forma paralela; los tokens rechazados se descartan y el estado KV se revierte (cache rollback). De este modo, el drafter no altera el texto generado, solo la velocidad a la que se produce.

Los archivos siguen el layout `DFlash2DraftModel` de mlx-vlm (versión 0.8.6), lo que permite cargarlos con `load_drafter`. La cuantización a 8 bits se realizó sobre el borrador BF16 original (678 MB) de LiquidAI/LFM3-1.7B-DFlash2. Según el autor, la variante de 8 bits es la construcción más grande con calidad casi idéntica a BF16: la tasa de aceptación medida difiere en ±0,7 % respecto al original. No se describe en la información disponible el dataset de entrenamiento del drafter ni si hubo RLHF/DPO.

## Capacidades

- Decodificación especulativa: genera bloques de hasta 15 tokens en una pasada que verifica el modelo objetivo LFM3-1.7B.
- Aceleración de razonamiento matemático: hasta 2,3x velocidad en prompts de estilo GSM8K con modo thinking activado, y hasta 1,8x con thinking desactivado.
- Aplicación a instrucciones generales: ganancia modesta (~1,1x-1,2x) en prompt de estilo IFEval, con mejor resultado usando `--draft-tokens 5`.
- Longitud de bloque adaptativa: el número de tokens propuestos se reduce automáticamente si el objetivo rechaza continuamente las propuestas.
- Compatibilidad con muestreo estocástico: funciona con temperature, top-k y repetition penalty (probado con temperature 0,1, top-k 50, repetition penalty 1,1).
- Integración con MLX y mlx-swift-lm: incluye script `generate.py` para Python y layout compatible con mlx-vlm para apps nativas Swift en Apple Silicon.
- No es un modelo de uso general: no genera texto por sí solo ni incluye visión, audio o tool calling.

## Casos de uso

- **Acelerar un asistente local en Mac**: integrar el drafter con LFM3-1.7B-MLX-8bit en una app Swift sobre mlx-swift-lm para reducir la latencia percibida en CPU/GPU Apple Silicon; con sampling real se obtiene x2,1 en matemáticas y x1,2 en instrucciones cotidianas, con un coste de +0,35 GB de pico de memoria (2,44 GB frente a 2,09 GB).
- **Razonamiento matemático interactivo**: el caso de mayor ganancia (hasta 277 tok/s con greedy en M4 Pro); adecuado para asistentes que resuelven problemas paso a paso y se benefician de respuestas largas y predecibles.
- **Generación de código en entorno local con LFM3**: el texto predecible (código de estructura repetitiva) es donde la decodificación especulativa suele rendir mejor; el drafter reduce el tiempo total para archivos generados largos sin cambiar la salida.
- **Pruebas y benchmarking de decodificación especulativa**: el script `generate.py --compare` imprime velocidad con y sin drafter para un mismo prompt, útil para comparativas de builds MLX en un equipo concreto.
- **Evaluación de cuantizaciones**: los datos de aceptación y velocidad publicados permiten decidir entre builds de 4/5/6/8 bits según memoria disponible y chip; en M4 Pro, el 6 bits es igual de rápido y un 25 % más pequeño.
- **Aplicaciones offline en Apple Silicon**: reducir el tiempo por token en asistentes sin red en portátiles con 16-24 GB de memoria unificada, donde el modelo objetivo y el drafter (alrededor de 2,5 GB en total en 8 bits) caben holgadamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K como precisión) en la información disponible. Sí hay mediciones de velocidad y tasa de aceptación del drafter (Apple M4 Pro, 24 GB, objetivo LFM3-1.7B-MLX-8bit, greedy, 15 tokens borrador por pasada):

| Build | Tamano | Math (thinking on) tok/s | Math (thinking off) tok/s | Instrucciones cotidianas tok/s | Aceptacion GSM8K (on) | Aceptacion IFEval (off) |
|---|---:|---:|---:|---:|---:|---:|
| Sin drafter | — | 122 | 121 | 121 | — | — |
| BF16 original | 678 MB | 254 (x2,1) | 187 (x1,5) | 119 (x1,0) | 6,40 | 2,68 |
| **8-bit (este)** | 360 MB | 277 (x2,3) | 212 (x1,8) | 134 (x1,1) | 6,42 (+0,3 %) | 2,69 (+0,3 %) |
| 6-bit | 275 MB | 291 (x2,4) | 209 (x1,7) | 134 (x1,1) | 6,39 | 2,69 |
| 5-bit | 233 MB | 275 (x2,3) | 204 (x1,7) | 130 (x1,1) | — | — |
| 4-bit | 191 MB | 267 (x2,2) | 206 (x1,7) | 128 (x1,1) | — | — |

Con `--draft-tokens 5` el rendimiento en instrucciones cotidianas sube a 144-146 tok/s (x1,2) para todas las builds, bajando a 243-249 y 201-207 tok/s en matemáticas. En una app Swift nativa con sampling recomendado por Liquid AI (temperature 0,1, top-k 50, repetition penalty 1,1) y el mismo target de 8 bits:

| Build | Math (thinking on) | Math (thinking off) | Instrucciones cotidianas | Pico de memoria |
|---|---:|---:|---:|---:|
| Sin drafter | 117 | 117 | 117 | 2,09 GB |
| **8-bit (este)** | 242 (x2,1) | 206 (x1,8) | 144 (x1,2) | 2,44 GB |
| 6-bit | 244 (x2,1) | 216 (x1,8) | 145 (x1,2) | 2,36 GB |
| 4-bit | 237 (x2,0) | 216 (x1,8) | 143 (x1,2) | 2,27 GB |

Además, el primer token llega antes: unos 66 ms frente a 84 ms en prompts matemáticos.

## Requisitos de hardware

- **Hardware objetivo**: Apple Silicon; las mediciones publicadas son sobre Apple M4 Pro con 24 GB de memoria unificada.
- **Memoria**: el drafter de 8 bits ocupa 360 MB; el pico total con el target LFM3-1.7B-MLX-8bit es de 2,44 GB (frente a 2,09 GB sin drafter). Para la variante de 6 bits son 2,36 GB y para la de 4 bits, 2,27 GB.
- **Cabe en GPU de consumo**: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada recomendables; no está destinado a GPUs NVIDIA/AMD.
- **Recomendación por chip**: Liquid AI recomienda DFlash2 para chips más recientes; en M4 o anteriores, el autor sugiere empezar por DSpark (variante 6 bits), que fue más rápido en todas las columnas de su test en M4 Pro. DFlash2 no se ha medido en M5.
- **Despliegue**: `mlx-lm` desde git (LFM3 no está en la release 0.32.2), script `generate.py` incluido en el repo, `mlx-vlm` 0.8.6 con `load_drafter` (no puede usar LFM3 como objetivo aún), `mlx-swift-lm` para apps nativas Swift, y soporte en oMLX mediante un pull request abierto no probado por el autor.
- **Latencia y throughput**: 277 tok/s en matemáticas con greedy y thinking activado; 242 tok/s con sampling en app Swift; tiempo al primer token de ~66 ms en prompts matemáticos.
- **Requisito de inferencia**: ninguno de los runtimes MLX conocidos soporta LFM3 con este drafter de serie a día de la publicación; hace falta el script incluido o un port propio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Velocidad (math, M4 Pro) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| LFM3-1.7B-DFlash2-MLX-8bit (este) | Draft model DFlash2 | 360 MB | 8 bits | 277 tok/s (x2,3) | lfm1.0 | HF + script propio |
| LFM3-1.7B-DFlash2-MLX-6bit | Draft model DFlash2 | 275 MB | 6 bits | 291 tok/s (x2,4) | lfm1.0 | HF |
| LFM3-1.7B-DFlash2-MLX-4bit | Draft model DFlash2 | 191 MB | 4 bits | 267 tok/s (x2,2) | lfm1.0 | HF |
| LFM3-1.7B-DSpark-MLX-6bit | Draft model DSpark | 275 MB (no indicado en detalle) | 6 bits | Más rápido en todo M4 Pro según el autor; cifras concretas no disponibles | lfm1.0 | HF |
| LFM3-1.7B-MLX-8bit | Modelo objetivo | No disponible | 8 bits | 122 tok/s (base) | lfm1.0 | HF |

La diferencia clave frente a los otros builds DFlash2 es el equilibrio: el de 6 bits es igual de rápido y más pequeño, mientras que el de 8 bits conserva la calidad más cercana al BF16. Frente a una alternativa como EAGLE o un draft MTP genérico no hay comparación publicada en la información disponible.

## Limitaciones y advertencias

- No es un modelo independiente: requiere LFM3-1.7B como objetivo y un runtime que permita cache rollback y verificación de bloques; los runtimes MLX de serie no lo soportan todavía.
- En texto cotidiano la ganancia es pequeña (~1,1x-1,2x) y depende del prompt; en instrucciones impredecibles puede no compensar el coste de memoria adicional.
- La verificación greedy solo garantiza el texto exacto salvo empates: en dos ejecuciones greedy de ~4.000 tokens, algún token quedó a 0,375 logits del primero (empate técnico), efecto que también aparece, aunque menor (0,125), en decodificación plana.
- Las mediciones de rendimiento se limitan a un Apple M4 Pro con 24 GB y al target en 8 bits; no hay datos para M5, M3, M1 ni para otros targets.
- El soporte en oMLX depende de un PR abierto no verificado por el autor; el port Swift del drafter usado en las mediciones no está incluido en el repositorio.
- Licencia LFM 1.0: hay que revisar el archivo LICENSE antes de cualquier uso comercial; los tags indican `license: other`, no una licencia permisiva estándar.
- Idiomas soportados no declarados en la ficha del modelo.
- El reclamo de "mismas respuestas" está medido en greedy y con sampling a temperatura 0,1; a temperaturas altas no hay garantía formal, aunque el mecanismo de verificación rechaza propuestas incorrectas del drafter.
- No se documentan sesgos ni modo de entrenamiento del drafter; el riesgo de alucinación del texto depende únicamente del modelo objetivo LFM3-1.7B, no del drafter.

## Enlaces

- Repositorio HF: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Target MLX 8 bits: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Build 6 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Build 5 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Build 4 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Alternativa DSpark 6 bits para M4 o anteriores: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- mlx-lm (git): https://github.com/ml-explore/mlx-lm
- mlx-vlm (DFlash2DraftModel, load_drafter): https://github.com/Blaizzy/mlx-vlm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- PR de soporte en oMLX: https://github.com/jundot/omlx/pull/6872
- Licencia LFM 1.0: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit/blob/main/LICENSE
