# kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF

## Resumen

OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo OrionLLM/OxCoder-9B, publicada por el usuario kingjones777. Se trata de una build de 4 bits calibrada con matriz de importancia (imatrix) y optimizada para ROCmFP4, pensada para ejecutarse en GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S) mediante el motor de inferencia Super Roc, un fork de llama.cpp orientado a este hardware.

El modelo base es un transformer denso híbrido de 32 capas basado en Qwen3.5, con 9.409.813.744 parámetros, 24 capas de atención lineal Gated DeltaNet y 8 capas de atención completa (una de cada cuatro), ventana de contexto de 262.144 tokens y soporte multimodal de texto e imagen. La cuantización añade un cabezal MTP (multi-token prediction) injertado para decodificación especulativa y un proyector de visión, lo que permite acelerar la generación y procesar imágenes en el mismo paquete.

Su relevancia radica en que ofrece un modelo de código de 9B con contexto de 256K en un formato de 4 bits que cabe en memoria unificada de equipos con Ryzen AI Max+ 395, con velocidades medidas de 1.862 tok/s en prompt processing y 62-99 tok/s en generación. La calibración imatrix reduce la divergencia KL frente a BF16 en un 30,6 % respecto a la build estándar, sin cambiar el tamaño ni el coste computacional por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Qwen3.5: 32 capas (24 Gated DeltaNet de atención lineal + 8 de atención completa, una de cada cuatro), hidden 4096, FFN 12288, 16 cabezas de atención y 4 KV heads |
| Parámetros totales | 9.409.813.744 (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); 131.072 tokens cargados en la medición de referencia |
| Tipos de cuantización | ROCmFP4 en tres niveles: STRIX_LEAN (5,03 GiB), COHERENT (5,34 GiB) y un tercer nivel no detallado en la información disponible; proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Super Roc), con fichero mmproj separado para visión |

## Arquitectura y entrenamiento

El modelo base OrionLLM/OxCoder-9B emplea una arquitectura híbrida de atención: 24 de sus 32 capas usan Gated DeltaNet (atención lineal con estado recurrente), mientras que las 8 restantes usan atención completa, intercaladas cada cuatro capas. Esta combinación reduce el coste de atención en contextos largos manteniendo capacidad de recuperación exacta en las capas de atención completa. El modelo tiene 4096 dimensiones ocultas, FFN de 12288 y 16 cabezas de atención con 4 KV heads, y soporta entrada de texto e imagen.

La cuantización publicada no modifica la arquitectura, pero sí añade dos componentes: un cabezal MTP (multi-token prediction) injertado en el bloque `blk.32.*` para decodificación especulativa, y un proyector de visión en BF16 (`mmproj-OxCoder-9B-BF16.gguf`). La calibración imatrix se calculó sobre el GGUF en BF16 con 129 chunks de 512 tokens en CPU, usando el conjunto `calibration_datav3.txt` de bartowski, y cargó 248 entradas de importancia. Quedan sin datos de importancia la proyección de salida `output.weight`, el embedding `token_embd.weight` y los 8 tensores del bloque MTP injertado. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 262.144 tokens.
- Generación y asistencia de código, con medición específica de velocidad en prompts de código (99,4 tok/s).
- Capacidad multimodal de visión: entrada de imagen junto con texto mediante el proyector mmproj en BF16 (verificado como "pass" en las mediciones del autor).
- Soporte de tool calling / function calling: 7 de 8 llamadas requeridas y 7 de 8 automáticas en las pruebas del autor.
- Modo de razonamiento (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`, con etiquetas think; desactivado por defecto en el comando de ejemplo.
- Decodificación especulativa mediante cabezal MTP injertado, con profundidad de borrador configurable (`-d 3`).
- Caché de prompt persistente entre turnos: 6.961 de 6.986 tokens reutilizados en el segundo turno en la medición de referencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en estaciones de trabajo con Ryzen AI Max+ 395: el modelo puede atender peticiones de autocompletado y generación de código a 99,4 tok/s con contexto de 131K tokens cargado, suficiente para incluir varios ficheros del repositorio en la ventana sin truncar.
- Revisión de código en repositorios grandes: con 262.144 tokens de contexto teórico y caché de prompt entre turnos (6.961 de 6.986 tokens reutilizados), es viable mantener un fichero o módulo completo en contexto y hacer preguntas sucesivas sin reprocesar el prefijo.
- Agentes de automatización con tool calling: el soporte de function calling (7/8 en llamadas requeridas y automáticas) permite integrar el modelo en flujos de agente que invocan herramientas externas, como consultas a APIs o ejecución de comandos.
- Análisis de capturas de pantalla y diagramas: el proyector de visión en BF16 permite pasar imágenes junto con texto, útil para explicar interfaces, extraer texto de capturas o interpretar diagramas de arquitectura.
- Generación de documentación técnica a partir de código e imágenes: combinando visión y contexto largo, el modelo puede producir documentación que referencie tanto el código fuente como diagramas o capturas del sistema.
- Inferencia local sin GPU dedicada de gran VRAM: al ocupar 5,03-5,34 GiB en 4 bits y ejecutarse sobre memoria unificada de Strix Halo, permite desplegar un modelo de 9B con contexto de 128K en equipos compactos con 128 GB de memoria compartida.
- Despliegue en servidor de desarrollo con Super Roc: el comando `superroc serve` expone una API compatible con OpenAI en `127.0.0.1:8080`, adecuada para entornos de desarrollo interno con un solo usuario o baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad de cuantización frente a BF16 sobre wikitext-2 test (40 chunks de 1.023 tokens puntuados, 40.920 tokens en total) y métricas de velocidad en hardware concreto:

| Tier | Build | Tamaño | KLD vs BF16 | Same top-1 | PPL (× BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| STRIX_LEAN | estándar | 5,03 GiB | 0,0879 ± 0,0034 | 89,29 % | 6,7713 ± 0,0829 (×1,0185) | 0,5442 |
| STRIX_LEAN | imatrix | 5,03 GiB | 0,0610 ± 0,0027 | 90,76 % | 6,7525 ± 0,0822 (×1,0157) | 0,3689 |
| COHERENT | estándar | 5,34 GiB | 0,0857 ± 0,0033 | 89,31 % | 6,6389 ± 0,0802 (×0,9986) | 0,5211 |

La mejora de imatrix en STRIX_LEAN es de -30,6 % en KLD (6,2σ), +1,46 puntos porcentuales en coincidencia top-1 y -32,2 % en KLD del percentil 99. Los datos de COHERENT en modo imatrix no están completos en la información disponible.

Mediciones de velocidad en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1.862,1 |
| Prompt tok/s (p8k) | 1.960,7 |
| Generación tok/s (p1k) | 62,35 |
| Generación tok/s (p8k) | 97,21 |
| Generación de código tok/s | 99,4 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt) | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Borrador | mtp |

## Requisitos de hardware

- VRAM/memoria estimada: 5,03 GiB para STRIX_LEAN y 5,34 GiB para COHERENT, más el proyector de visión BF16 y la caché KV para el contexto cargado; con 131.072 tokens de contexto el consumo total no está detallado en la información disponible.
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 con Radeon 8060S y 128 GB de memoria unificada, donde están medidas las velocidades publicadas.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1, sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (`superroc serve`), integración con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`), y llama.cpp/ggml como base del motor.
- Latencia y throughput: 1.862,1 tok/s de prompt processing a 1K y 1.960,7 tok/s a 8K; generación de 62,35 tok/s a 1K y 97,21 tok/s a 8K; generación de código de 99,4 tok/s; tiempo de carga de 7 s.
- No hay datos publicados sobre ejecución en GPU NVIDIA ni en GPUs de consumo de otros fabricantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / notas |
|---|---:|---:|---|---|
| OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF (esta ficha) | 9,41B | 262.144 | Apache 2.0 | GGUF para Super Roc / llama.cpp en AMD Strix Halo |
| OxCoder-9B-MTP-ROCmFP4-GGUF (build estándar) | 9,41B | 262.144 | Apache 2.0 | Mismos tres niveles 4 bits, mismo MTP y visión; sin calibración imatrix (KLD 0,0879 frente a 0,0610) |
| OrionLLM/OxCoder-9B (modelo base) | 9,41B | 262.144 | Apache 2.0 | Pesos originales del modelo, sin cuantizar; referencia BF16 para las métricas de calidad |
| Otros modelos de código de ~9B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible frente a BF16: KLD de 0,0610 en STRIX_LEAN imatrix y coincidencia top-1 del 90,76 %, lo que implica un porcentaje no despreciable de tokens con distribución distinta a la del modelo completo.
- La calibración imatrix no cubre la proyección de salida `output.weight`, el embedding `token_embd.weight` ni los 8 tensores del bloque MTP `blk.32.*`, por lo que esas partes mantienen la selección de escalas estándar.
- Las velocidades publicadas corresponden a un único hardware (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0) con una sola petición a la vez; no hay datos de concurrencia ni de otros chips.
- Para GPUs AMD distintas de gfx1151 solo existe una build en vista previa sin velocidades publicadas; el autor pide informar de fallos en el issue #4 del repositorio.
- El modelo está orientado a código y a hardware AMD Strix Halo; no se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben verificarse contra las condiciones del repositorio de OrionLLM/OxCoder-9B.
- El modo thinking está desactivado por defecto en el comando de ejemplo y debe activarse por petición con `chat_template_kwargs.enable_thinking`.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Build estándar: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
