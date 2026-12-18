# mnski/Nanbeige-Ledger-128K-GGUF

## Resumen

Nanbeige-Ledger-128K-GGUF es un repositorio de adaptación para llama.cpp que permite ejecutar el modelo base Nanbeige4.3-3B con una ventana de contexto de 131.072 tokens en GPUs de consumo de 8 GB. No es un modelo nuevo ni un fine-tuning completo: es un parche del runtime de llama.cpp (rama `llama.cpp-nanbeige-ledger`) más un adaptador de decodificación en formato GGUF de 9 MB (`Nanbeige-Ledger-Decode-r8-F32.gguf`) que se carga como LoRA sobre el modelo base cuantizado.

El problema que resuelve es el coste de memoria de la caché KV a contexto largo. Con 131.072 tokens, la caché KV completa en F16 requiere 22,00 GiB, lo que impide ejecutar el modelo en tarjetas de 24 GB o menos con margen. La solución propone un esquema de caché compacta: 12 de las 44 capas lógicas mantienen el contexto completo y las 32 restantes usan un pool reducido que conserva el inicio, la cola reciente y la última aparición de cada token, más 16 posiciones posteriores a tokens raros.

Es relevante porque demuestra que un modelo de 3B puede sostener recuperación de información en prompts de ~129.000 tokens sobre una RTX 4060 Laptop (8 GB), con un consumo de 5.776 MiB de VRAM al arrancar el servidor y velocidades de decodificación de ~14 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; 22 capas físicas ejecutadas dos veces, 44 capas lógicas) |
| Parametros totales | 2.342.912 (según metadatos del Hub; corresponde al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | GGUF Q4_K_M (base oficial), Q4_0 para claves y valores de caché KV; caché F16, Q8_0 y Q4_0 soportadas por el parche |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA de decodificación en GGUF F32, rango 8, 9 MB) |

## Arquitectura y entrenamiento

El componente principal es el modelo base Nanbeige4.3-3B, un transformer de 3B parámetros con 22 capas físicas que se ejecutan dos veces para formar 44 capas lógicas. Sobre ese modelo, este repositorio no entrena pesos nuevos: aporta un adaptador LoRA de decodificación de rango 8 en F32 (9 MB) y un parche del runtime de llama.cpp que modifica la gestión de la caché KV.

La innovación técnica es el esquema de caché "Ledger". En lugar de asignar una caché KV de longitud completa a las 44 capas lógicas, el parche asigna el contexto completo a 12 capas y un pool compacto a las otras 32. Ese pool retiene el comienzo del contexto, la cola reciente y la última aparición de cada token; además, conserva 16 posiciones después de cada token raro, lo que permite recuperar identificadores numéricos o nombres poco frecuentes seguidos de dígitos comunes. El adaptador LoRA se desactiva durante el prefill multi-token y se activa durante la decodificación de un token. Con 131.072 tokens de contexto y un pool de 32.768 celdas, la caché KV pasa de 22,00 GiB (llama.cpp estándar, F16) a 10,00 GiB en F16, 5,31 GiB en Q8_0 y 2,81 GiB en Q4_0.

## Capacidades

- Generación de texto en chino e inglés con el modelo base Nanbeige4.3-3B.
- Recuperación de información en contextos muy largos (hasta 131.072 tokens) gracias al esquema de caché compacta.
- Ejecución en llama.cpp con soporte de `llama-server` y API compatible con OpenAI.
- Cuantización de caché KV a Q4_0 y Q8_0 para reducir el consumo de VRAM.
- Carga de adaptador LoRA en formato GGUF durante la decodificación.
- Soporte de plantillas de chat mediante `--jinja`.
- No dispone de visión, audio, tool calling ni modo de razonamiento explícito documentados en la información disponible.

## Casos de uso

- Recuperación de identificadores en documentos largos: el caso documentado por el autor consiste en localizar un ID de museo de seis dígitos enterrado a un tercio de un prompt de 129.012 tokens de registros de catálogo sintéticos en chino. Con el parche y 16 posiciones de vecindad, el modelo devuelve exactamente `568378`; sin ellas, no lo encuentra.
- Extracción de datos estructurados de corpus extensos: el segundo test del autor (club de lectura, 129.076 tokens) recupera organizador, hora y lugar de reunión, lo que muestra utilidad para extraer campos concretos de documentos largos y repetitivos.
- Procesamiento local de documentos confidenciales en portátil: al caber en una GPU de 8 GB (RTX 4060 Laptop) con 5.776 MiB de VRAM al arrancar, permite analizar contratos, informes o registros sin enviar datos a la nube.
- Servidor de inferencia local con API OpenAI: `llama-server` expone un endpoint HTTP en `127.0.0.1:8098` que se puede integrar en aplicaciones de escritorio o pipelines internos.
- Análisis de logs o registros técnicos largos: la combinación de contexto de 128K y pool compacto es adecuada para buscar eventos poco frecuentes en secuencias repetitivas, siempre que el documento no sature el pool.
- Prototipado de aplicaciones de contexto largo en entornos con VRAM limitada: sirve para validar ideas de RAG o análisis documental antes de escalar a hardware mayor, usando el notebook de Colab L4 incluido.
- Investigación sobre compresión de caché KV: el repositorio incluye el código fuente etiquetado (`v0.5.0-ledger`) y comparativas de buffers, útil para estudiar políticas de retención de tokens en atención de largo alcance.

## Benchmarks y rendimiento

El autor publica resultados de recuperación y tiempos en una RTX 4060 Laptop con el GGUF Q4_K_M comunitario "Uncensored", todas las capas en GPU, claves y valores Q4_0, pool de 16.384 celdas, adaptador de decodificación, temperatura 0, semilla 42 y límite de 32 tokens de respuesta:

| Entrada | Tokens tras token raro | Respuesta | Prefill | Decode |
|---|---:|---|---:|---:|
| ID de museo, 129.012 tokens | 0 | Sin ID en la respuesta | 190,2 s | 14,0 tok/s |
| Mismo ID, mismo prompt | 16 | Exactamente `568378` | 190,7 s | 13,8 tok/s |
| Club de lectura, 129.076 tokens | 16 | Organizador, hora y lugar presentes | 191,0 s | 14,1 tok/s |

Consumo de buffers KV a 131.072 tokens en Colab L4 con pool de 32.768 celdas:

| Runtime | Tipo KV | Buffer KV |
|---|---|---:|
| llama.cpp estándar | F16 | 22,00 GiB (no cabe en la L4) |
| Ledger | F16 | 10,00 GiB |
| Ledger | Q8_0 | 5,31 GiB |
| Ledger | Q4_0 | 2,81 GiB |

A la misma precisión F16, el pool reducido ahorra un 54,5 %. El 87,2 % compara llama.cpp estándar en F16 con Ledger más cuantización Q4_0 de KV. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5.776 MiB usados de 8.188 MiB al arrancar el servidor con contexto de 131.072 tokens en una RTX 4060 Laptop (lectura tras el arranque, no pico durante el prompt).
- GPU recomendadas: RTX 4060 Laptop (8 GB) validada por el autor; Colab L4 (24 GB) para el pool de 32.768 celdas y pruebas con caché F16/Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con Q4_K_M del modelo base, KV Q4_0, pool de 16.384 celdas y `-ngl 99`.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-nanbeige-ledger` (build b13141 Windows x64 CUDA más el ZIP "Ledger core", o código fuente etiquetado `v0.5.0-ledger`); `llama-server` con `--lora`, `-fa on`, `-c 131072`, `-ctk q4_0 -ctv q4_0`; notebook de Colab L4.
- Latencia y throughput: prefill de ~190 s para ~129.000 tokens y decodificación de ~14 tok/s en RTX 4060 Laptop con las condiciones descritas.
- Variables de entorno del runtime: `LLAMA_LEDGER=1`, `LLAMA_LEDGER_KV_SIZE=16384`, `LLAMA_LEDGER_NEIGHBOR=16`, `LLAMA_LEDGER_LORA_DECODE_ONLY=1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV a 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B + Ledger (este repo) | 3B | 131.072 | 2,81 GiB (Q4_0, pool 32K) | Apache 2.0 | GGUF + parche llama.cpp |
| Nanbeige4.3-3B estándar en llama.cpp | 3B | 131.072 | 22,00 GiB (F16) | Apache 2.0 | GGUF oficial |
| Nanbeige4.3-3B Uncensored GGUF | 3B | según runtime | según runtime | no disponible | GGUF comunitario |
| Alternativas de 3B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al propio modelo base y a sus variantes porque no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El mapa de capas del parche es específico de Nanbeige4.3-3B; no es portable a otros modelos sin reajuste.
- El pool compacto puede saturarse con documentos menos repetitivos que los prompts sintéticos de prueba; el autor recomienda 32.768 celdas si hay VRAM suficiente.
- Los resultados de recuperación publicados corresponden a respuestas cortas ante prompts deliberadamente repetitivos; no indican la tasa de acierto en documentos arbitrarios.
- La decodificación especulativa DFlash2 debe desactivarse en modo Ledger.
- El ZIP "Ledger core" no incluye `ggml-cuda.dll`; hay que superponerlo sobre un build oficial de llama.cpp con las DLL de CUDA correspondientes.
- El adaptador LoRA está pensado solo para decodificación de un token; su comportamiento en prefill multi-token está desactivado por diseño.
- Riesgo de alucinación inherente al modelo base de 3B, no evaluado en la información disponible.
- Idiomas limitados a chino e inglés; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben revisarse.
- Proyecto independiente no oficial, sin soporte del equipo Nanbeige.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial Q4_K_M: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B-Q4_K_M.gguf
- Adaptador de decodificación: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/resolve/main/weights/Nanbeige-Ledger-Decode-r8-F32.gguf
- Resultados y tiempos en RTX 4060: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/llama-cpp/win_bench_4060_results.json
- Desglose de buffers y switches: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/llama-cpp/README.md
- Notebook Colab L4 (llama.cpp): https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/llama-cpp/Colab-Ledger-LlamaCpp.ipynb
- Notebook Python/Triton anterior: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/Colab-128K.ipynb
- Parche llama.cpp-nanbeige-ledger (tag v0.5.0-ledger): https://github.com/fangzny1/llama.cpp-nanbeige-ledger/tree/v0.5.0-ledger
- Release Ledger core: https://github.com/fangzny1/llama.cpp-nanbeige-ledger/releases/tag/v0.5.0-ledger
- Build b13141 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b13141
- Commit de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/commit/0da2b846c5ab3a009f8ee022e065c95a3c4f4ac4
- Proyecto Ledger (regla de última aparición): https://github.com/Mr-Skeleton-Max/Ledger
- GGUF Uncensored comunitario: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Licencia: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/LICENSE
- Notice: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF/blob/main/NOTICE
