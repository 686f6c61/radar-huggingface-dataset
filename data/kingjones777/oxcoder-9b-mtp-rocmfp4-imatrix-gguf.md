# kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF

## Resumen

OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo OrionLLM/OxCoder-9B, publicada por el usuario kingjones777. No es un modelo nuevo, sino una versión cuantizada a 4 bits con calibración mediante matriz de importancia (imatrix) y optimizada para la arquitectura AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395 con GPU integrada Radeon 8060S. Incluye además una cabeza MTP (multi-token prediction) injertada para decodificación especulativa y un proyector de visión, lo que habilita el pipeline image-text-to-text.

El modelo base es un transformer denso de 32 capas con arquitectura híbrida Qwen3.5: 24 capas de atención lineal Gated DeltaNet y 8 capas de atención completa (una de cada cuatro), con 9.409.813.744 parámetros totales, dimensión oculta 4096, FFN de 12288, 16 cabezas de atención y 4 cabezas KV, y una ventana de contexto de 262.144 tokens. La cuantización ROCmFP4 reduce el peso a unos 4,85-5,34 GiB según el nivel, permitiendo ejecutar un modelo de casi 9,4 mil millones de parámetros con visión y contexto largo en hardware de consumo integrado AMD.

Su relevancia radica en que demuestra que es posible servir un modelo de código y visión de 9B con contexto de 131.072 tokens en un SoC AMD, con velocidades medidas de 62-97 tok/s de generación y más de 1800 tok/s de procesamiento de prompt, usando un motor de inferencia específico (Super Roc) sobre llama.cpp/ggml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Qwen3.5: 32 capas (24 Gated DeltaNet de atención lineal + 8 de atención completa, una cada 4) |
| Parametros totales | 9.409.813.744 (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 131.072 tokens cargados en la medición de referencia |
| Tipos de cuantizacion | ROCmFP4 (4 bits) con imatrix, en tres niveles: STRIX_LEAN (5,03 GiB), COHERENT (5,34 GiB), FAST (4,85 GiB); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base OrionLLM/OxCoder-9B emplea una arquitectura híbrida de 32 capas que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa, intercaladas de forma que cada cuarta capa es de atención completa. La dimensión oculta es 4096, la FFN de 12288, con 16 cabezas de atención y 4 cabezas KV. El contexto nativo alcanza 262.144 tokens y el modelo es multimodal (texto e imagen).

Esta publicación concreta no entrena el modelo, sino que lo cuantiza. La cuantización ROCmFP4 dispone de una ruta de cuantización ponderada por importancia: con `--imatrix`, la escala de cada bloque se elige mediante una búsqueda exhaustiva que minimiza el error ponderado por la intensidad con que las activaciones de calibración usan cada peso. La calibración se realizó sobre BF16 GGUF con el conjunto `bartowski calibration_datav3.txt`, 129 fragmentos de 512 tokens en CPU, cargando 248 entradas. Quedan sin datos de importancia tres grupos de tensores: la proyección de salida `output.weight`, la tabla de embeddings `token_embd.weight` y los 8 tensores del bloque MTP injertado `blk.32.*`. El fichero de imatrix es `OxCoder-9B.imatrix` (sha256 `4d99e1dda542f1692ce310c4e05f710100d6ac8eb138ff0739541c4b9affb17a`).

Además, se injerta una cabeza MTP (multi-token prediction) para decodificación especulativa, un proyector de visión compatible con el pipeline image-text-to-text y un parche de caché de prompt. La diferencia respecto a la build estándar (kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF) reside únicamente en cómo se eligen las escalas de cada bloque de 4 bits, no en el tamaño ni en el cómputo por token.

## Capacidades

- Generación de texto y razonamiento en un modelo de 9,4B parámetros con arquitectura híbrida de atención lineal y completa.
- Generación de código: el modelo se etiqueta como `code` y `coding`, y el autor reporta 99,4 tok/s en generación de código.
- Capacidades multimodales de visión: pipeline image-text-to-text con proyector de visión BF16; la prueba de visión figura como "pass" en las mediciones.
- Modo de razonamiento ("thinking") controlable por petición mediante `chat_template_kwargs.enable_thinking`; por defecto desactivado en el comando de ejemplo.
- Soporte de tool calling / function calling: el autor reporta 7/8 en modo required y 7/8 en modo auto.
- Decodificación especulativa mediante cabeza MTP injertada (`--speculative mtp -d 3`).
- Caché de prompt: en el segundo turno se reutilizaron 6961 de 6986 tokens de prompt.
- Contexto largo: 131.072 tokens cargados en la medición de referencia, sobre un máximo nativo de 262.144.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código local en un Ryzen AI Max+ 395: el modelo puede ejecutarse íntegramente en la GPU integrada Radeon 8060S con 128 GB de memoria unificada, ofreciendo generación de código a ~99 tok/s y soporte de tool calling para integrarse en flujos de edición de código.
- Atención al cliente automatizada con contexto largo: la ventana de 131.072 tokens cargados permite gestionar conversaciones multi-turno con historiales extensos y reutilización de caché de prompt (6961/6986 tokens en el segundo turno).
- Análisis de documentos e imágenes: al ser multimodal (image-text-to-text) con proyector de visión BF16, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Agentes de múltiples pasos: el soporte de tool calling (7/8 en required y auto) y la decodificación especulativa MTP lo hacen adecuado para bucles de agente con llamadas a herramientas.
- Despliegue en portátiles o mini-PC AMD Strix Halo: con 4,85-5,34 GiB de pesos, cabe holgadamente en la memoria unificada de 128 GB y permite servir modelos locales sin GPU discreta.
- Evaluación de cuantizaciones: la publicación incluye métricas KLD frente a BF16 sobre wikitext-2 test, útil para quien quiera comparar el efecto de imatrix en sus propias cargas de trabajo.
- Integración con Lemonade: el autor documenta `lemonade pull OxCoder-9B-MTP-ROCmFP4-imatrix` y `lemonade chat` para uso interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de rendimiento de inferencia y de fidelidad de la cuantización.

Rendimiento medido en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 7 |
| Prompt tok/s (p1k) | 1862,1 |
| Prompt tok/s (p8k) | 1960,7 |
| Generacion tok/s (p1k) | 62,35 |
| Generacion tok/s (p8k) | 97,21 |
| Generacion de codigo tok/s | 99,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | mtp |

Fidelidad de la cuantización frente a BF16 GGUF (referencia en CPU), evaluada sobre wikitext-2 test con `-c 2048`, 40 fragmentos de 1023 tokens puntuados cada uno (40.920 tokens):

| Nivel | Build | Tamano | KLD vs BF16 | Same top-1 | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| STRIX_LEAN | standard | 5,03 GiB | 0,0879 ± 0,0034 | 89,29 % | 6,7713 ± 0,0829 (x1,0185) | 0,5442 |
| STRIX_LEAN | imatrix | 5,03 GiB | 0,0610 ± 0,0027 | 90,76 % | 6,7525 ± 0,0822 (x1,0157) | 0,3689 |
| COHERENT | standard | 5,34 GiB | 0,0857 ± 0,0033 | 89,31 % | 6,6389 ± 0,0802 (x0,9986) | 0,5211 |
| COHERENT | imatrix | 5,34 GiB | 0,0550 ± 0,0025 | 91,05 % | 6,6343 ± 0,0798 (x0,9979) | 0,3435 |
| FAST | standard | 4,85 GiB | 0,0890 ± 0,0033 | 88,94 % | 6,8166 ± 0,0835 (x1,0253) | 0,5682 |
| FAST | imatrix | 4,85 GiB | 0,0637 ± 0,0029 | 90,44 % | 6,7536 ± 0,0822 (x1,0159) | 0,3873 |

La mejora de imatrix reduce el KLD entre un 28,4 % y un 35,9 % según el nivel, con un incremento de same top-1 de 1,46 a 1,74 puntos porcentuales.

## Requisitos de hardware

- VRAM/memoria estimada: entre 4,85 GiB (FAST) y 5,34 GiB (COHERENT) para los pesos cuantizados, más el proyector de visión BF16 y la caché KV para el contexto elegido. En un Ryzen AI Max+ 395 con 128 GB de memoria unificada, el modelo completo con 131.072 tokens de contexto cabe sin problemas.
- GPU objetivo: AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395 con GPU Radeon 8060S. El autor lo etiqueta para `rocm`, `amd`, `rocmfp4`, `strix-halo`, `ryzen-ai-max-395`.
- No está diseñado para GPUs NVIDIA ni consumer de otra marca: la cuantización ROCmFP4 y el motor Super Roc apuntan específicamente a gfx1151.
- Opciones de despliegue: Super Roc (motor local del autor para Strix Halo, sobre llama.cpp/ggml), integración con Lemonade (`lemonade pull` / `lemonade chat`) y, en general, llama.cpp con soporte ROCmFP4.
- Latencia y throughput: 1862,1-1960,7 tok/s de prompt y 62,35-97,21 tok/s de generación según longitud de prompt; 99,4 tok/s en generación de código. Tiempo de carga de 7 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF (esta ficha) | 9,41B (base) | 262.144 (131.072 cargados en medicion) | Si (proyector BF16) | Apache-2.0 | GGUF, motor Super Roc / llama.cpp ROCmFP4 |
| OrionLLM/OxCoder-9B (base) | 9,41B | 262.144 | Si | Apache-2.0 | Pesos originales en Hugging Face |
| kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF (build estandar) | 9,41B (base) | 262.144 | Si | Apache-2.0 | GGUF, mismos tres niveles sin imatrix |

La comparativa se limita a las variantes del mismo modelo base presentes en la información disponible; no se han proporcionado datos de modelos de terceros con los que contrastar rendimiento.

## Limitaciones y advertencias

- Es una cuantización a 4 bits: aunque imatrix reduce el KLD un 28-36 %, persiste una divergencia medible frente a BF16 (KLD de 0,055-0,064 y same top-1 del 90,4-91,1 %), por lo que no es equivalente al modelo en precisión completa.
- Tres grupos de tensores carecen de datos de importancia (`output.weight`, `token_embd.weight` y `blk.32.*`), lo que puede afectar de forma desigual a la calidad respecto a una cuantización con imatrix completa.
- El modelo está optimizado para AMD Strix Halo (gfx1151) y el motor Super Roc; en otras plataformas el soporte de ROCmFP4 y de la cabeza MTP puede no estar disponible.
- Las mediciones de rendimiento son de una sola petición a la vez y de un único autor; no hay datos de concurrencia ni de cargas de producción.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe del modelo base.
- Riesgo de alucinación inherente a un modelo de 9,4B parámetros; no se han publicado evaluaciones de fiabilidad ni de sesgos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OrionLLM/OxCoder-9B y de las herramientas de terceros citadas (ROCmFPX, llama.cpp).
- El bloque MTP injertado no se ejecuta en el pase de calibración, por lo que su cuantización no está calibrada con imatrix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Build estándar companion: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
