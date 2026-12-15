# kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF

## Resumen
OxCoder-9B-MTP-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo OrionLLM/OxCoder-9B, un modelo denso de 9.409.813.744 parámetros orientado a programación y con capacidades de visión, publicado por el usuario kingjones777. La arquitectura es un transformer híbrido Qwen3.5 de 32 capas que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa (una de cada cuatro), con dimensión oculta de 4096, FFN de 12288, 16 cabezas de atención y 4 cabezas KV, y una ventana de contexto de 262.144 tokens.

La particularidad principal de esta distribución es que cada archivo GGUF incluye una cabeza MTP (multi-token prediction) injertada en el propio archivo para habilitar decodificación especulativa, además de un proyector de visión incluido. Las cuantizaciones ROCmFP4 están optimizadas y medidas específicamente para AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), con tres niveles de calidad (STRIX_LEAN, COHERENT y FAST) que ocupan entre 4,85 y 5,34 GiB.

El modelo resulta relevante para desarrolladores que trabajan en hardware AMD Strix Halo, donde las opciones de cuantización de baja precisión con soporte de decodificación especulativa son escasas. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (24 capas Gated DeltaNet de atención lineal + 8 capas de atención completa, 32 capas totales) |
| Parametros totales | 9.409.813.744 (checkpoint BF16, incluye 456.010.480 del vision tower); 9.197.093.888 en los GGUF cuantizados (8.953.803.264 texto + 243.290.624 MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (declarado); 131.072 tokens cargados en las mediciones |
| Tipos de cuantizacion | ROCmFP4 en tres variantes: STRIX_LEAN (4,69 BPW), COHERENT (4,97 BPW), FAST (4,52 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 106, 102 y 103 según variante) |

## Arquitectura y entrenamiento
El modelo base OrionLLM/OxCoder-9B es un transformer denso de 32 capas con una arquitectura híbrida Qwen3.5: 24 capas emplean atención lineal Gated DeltaNet y 8 capas emplean atención completa, con una capa de atención completa cada cuatro capas. La dimensión oculta es 4096, el FFN es de 12288, cuenta con 16 cabezas de atención y 4 cabezas KV, y soporta 262.144 tokens de contexto. El checkpoint original no incluye tensores `mtp.*` pero declara `mtp_num_hidden_layers: 1`; los archivos de esta distribución injertan una cabeza MTP en el propio archivo GGUF.

La cuantización se realizó con el formato ROCmFP4/ROCmFPX, desarrollado por el equipo ROCmFPX y adaptado para gfx1151. Las mediciones de calidad se hicieron frente a una referencia BF16 (17,14 GiB, 16 BPW) usando KL-divergence y perplejidad sobre un prompt de código de 7.094-7.102 tokens. La variante STRIX_LEAN obtiene KLD 0,0879 ± 0,0034 con 89,29 % de coincidencia top-1; COHERENT obtiene KLD 0,0857 ± 0,0033 con 89,31 %; FAST obtiene KLD 0,0890 ± 0,0033 con 88,94 %. Las ratios de perplejidad frente a BF16 son 1,0185, 0,9986 y 1,0253 respectivamente.

La innovación técnica destacable es la cabeza MTP injertada, que permite decodificación especulativa con draft acceptance de 0,743 y un incremento medido de 1,67× en velocidad de generación (64,36 tok/s frente a 38,50 tok/s sin la cabeza, medido en ROCm0 con n-max 3). También se incluye un proyector de visión (mmproj-OxCoder-9B-BF16.gguf) para capacidades multimodales.

## Capacidades
- Generación de texto y código en dominios de programación, con énfasis en tareas de coding.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Modo de razonamiento configurable: desactivado por defecto en el comando de ejemplo (`--think off`), activable por petición con `chat_template_kwargs.enable_thinking` (etiquetas think).
- Soporte de tool calling / function calling: medido en 7/8 en modo required y 7/8 en modo auto.
- Decodificación especulativa mediante cabeza MTP injertada, con draft acceptance de 0,743 y n-max 3.
- Prompt caching: 6.961 de 6.986 tokens cacheados en el segundo turno, aunque requiere un parche de servidor incluido en `recipe/patches/` para funcionar con MTP cargado.
- Contexto largo: 131.072 tokens cargados en las mediciones, con ventana declarada de 262.144 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Asistente de programación local en equipos AMD Strix Halo: el modelo se ejecuta con Super Roc o llama.cpp sobre Ryzen AI Max+ 395, ofreciendo generación de código a 94 tok/s con decodificación especulativa MTP y contexto de 131.072 tokens, adecuado para autocompletado y refactorización en IDE sin depender de la nube.
- Análisis de capturas de pantalla y diagramas de código: gracias al proyector de visión incluido, el modelo puede recibir imágenes (p. ej. capturas de errores de compilación o diagramas de arquitectura) y generar explicaciones o parches de código, integrándose en flujos de depuración.
- Agentes de código multi-paso: el soporte de tool calling (7/8 medido) y la ventana de contexto larga permiten construir agentes que encadenan llamadas a herramientas (ejecución de tests, lectura de archivos, aplicación de parches) en tareas de ingeniería de software.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse como servicio local vía `llama-server` o Super Roc para generar tests, revisar diffs o sugerir correcciones en pull requests, con la ventaja de que los datos no salen de la máquina.
- Chat técnico con contexto de repositorio: con 131.072 tokens cargados y prompt caching (6.961/6.986 tokens cacheados en el segundo turno), es viable mantener conversaciones multi-turno sobre bases de código extensas sin reenviar todo el contexto en cada turno.
- Evaluación de cuantizaciones en hardware AMD: los tres niveles (STRIX_LEAN, COHERENT, FAST) permiten a desarrolladores medir el compromiso entre tamaño (4,85-5,34 GiB), calidad (KLD 0,0857-0,0890) y velocidad (57,40-65,80 tok/s) en su propio equipo para elegir la variante óptima.
- Prototipado de razonamiento con modo think: el modelo permite activar el modo de razonamiento por petición, útil para tareas de depuración complejas donde se requiere cadena de pensamiento antes de la respuesta final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se proporcionan métricas de cuantización y rendimiento medido en Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4, Super Roc 0.20.0):

| Metrica | Valor |
|---|---|
| Load time | 2 s |
| Prompt tok/s (p1k) | 1844,0 |
| Prompt tok/s (p8k) | 1951,3 |
| Generation tok/s (p1k) | 58,68 |
| Generation tok/s (p8k) | 99,51 |
| Code generation tok/s | 94,0 (media de 2 prompts de código) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turn 2 | 6961 / 6986 tokens |
| Context loaded | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

Calidad de cuantización frente a BF16 (KLD, top-1, PPL ratio):

| Variante | BPW | Tamano | KLD vs BF16 | Same top-1 | PPL (× BF16) | TG MTP ROCm0 | PP ROCm0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| STRIX_LEAN | 4,69 | 5,03 GiB | 0,0879 ± 0,0034 | 89,29 % | 1,0185 | 65,80 tok/s | 898 tok/s |
| COHERENT | 4,97 | 5,34 GiB | 0,0857 ± 0,0033 | 89,31 % | 0,9986 | 57,40 tok/s | 803 tok/s |
| FAST | 4,52 | 4,85 GiB | 0,0890 ± 0,0033 | 88,94 % | 1,0253 | 64,81 tok/s | 899 tok/s |

La cabeza MTP aporta 64,36 tok/s frente a 38,50 tok/s sin ella (1,67×), con draft acceptance de 0,743.

## Requisitos de hardware
- VRAM estimada: entre 4,85 y 5,34 GiB para los pesos cuantizados según variante, más el proyector de visión BF16 y la caché KV para el contexto configurado (hasta 131.072 tokens cargados en las mediciones).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, que es el hardware de referencia donde se midió todo el rendimiento. No se proporcionan mediciones para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en el APU Ryzen AI Max+ 395 (memoria unificada de 128 GB). No hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo, con `superroc serve`), llama.cpp / `llama-server` con parche de servidor incluido en `recipe/patches/` para prompt caching con MTP, y Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`).
- Latencia y throughput estimados: prompt processing 1844,0 tok/s (p1k) y 1951,3 tok/s (p8k); generación 58,68 tok/s (p1k) y 99,51 tok/s (p8k); generación de código 94,0 tok/s; carga del modelo en 2 s. Medido con una petición a la vez (`--parallel 1`), greedy (`temp 0`, `top_k 1`), contexto de 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OxCoder-9B-MTP-ROCmFP4-GGUF | 9,41 B (9,20 B en GGUF) | 262.144 | Apache 2.0 | GGUF ROCmFP4 | Hugging Face, 686 descargas |
| OrionLLM/OxCoder-9B (base) | 9,41 B | 262.144 | No disponible | BF16 | Hugging Face |
| OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF | 9,20 B en GGUF | 262.144 | Apache 2.0 | GGUF ROCmFP4 imatrix | Hugging Face |

La alternativa más directa es el modelo base OrionLLM/OxCoder-9B en BF16 (17,14 GiB), que ofrece la máxima fidelidad (KLD 0, top-1 100 %) pero requiere el triple de espacio y no incluye la cabeza MTP injertada ni el formato ROCmFP4 optimizado para gfx1151. La variante imatrix del mismo autor aplica matrices de importancia para mejorar la cuantización, pero no se dispone de sus métricas en la información proporcionada. No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; como modelo de código, debe validarse la corrección del código generado antes de usarlo en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto declarado es de 262.144 tokens, pero las mediciones se realizaron con 131.072 tokens cargados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Prompt caching con MTP requiere el parche de servidor incluido en `recipe/patches/`; sin él, un build de esta línea ROCmFPX no reutiliza caché mientras la cabeza MTP está cargada.
- Las cuantizaciones ROCmFP4 están optimizadas y medidas para AMD gfx1151 (Ryzen AI Max+ 395); el rendimiento en otras GPUs (NVIDIA, AMD de escritorio) no está documentado.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las mediciones de rendimiento se realizaron con una petición a la vez, greedy y `ignore_eos`; el throughput en cargas concurrentes no está documentado.
- El modelo base es un checkpoint de código; la variante COHERENT muestra la mejor calidad (KLD 0,0857, PPL ratio 0,9986) pero menor velocidad de generación (57,40 tok/s frente a 65,80 de STRIX_LEAN).

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Variante imatrix: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
