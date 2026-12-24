# jdendres93/SphereLUT-Qwen3

## Resumen

SphereLUT-Qwen3 es un conjunto de checkpoints pre-cuantizados en formato `.slm` v1 derivados de Qwen3-14B y Qwen3-0.6B, publicados por el autor Jordan D. Endres (usuario de Hugging Face jdendres93). No es un modelo de nueva generacion, sino una compresion agresiva mediante cuantizacion de retícula Kerdock K(4) con tablas de consulta (LUT), ejecutada por un runtime propio en C++20 llamado SphereLUT v2.2.0, que no depende de Python ni de librerias externas.

El problema que aborda es el de ejecutar modelos de razonamiento de 14.000 millones de parametros en GPU de consumo con VRAM reducida manteniendo alta fidelidad funcional. El checkpoint principal ocupa 6,84 GiB en disco, con pesos residentes en GPU de 5,39 GiB y un pico de 6,26 GiB de VRAM activa con cache KV de 4K, lo que permite inferencia en tarjetas como RTX 4070 Ti SUPER. Incorpora decodificacion especulativa emparejada con un borrador de 0.6B, etiquetas think nativas, tool calling compatible con OpenAI y decodificacion restringida por esquema JSON.

Su relevancia actual deriva de que combina cuantizacion con entrenamiento consciente de cuantizacion (QAT) sobre Qwen3-14B, decodificacion especulativa y un runtime sin dependencias, con artefactos verificados por SHA-256 y demostraciones formales en Lean 4. Aun asi, se trata de un proyecto muy reciente (creado el 20 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha, y con un ecosistema de terceros practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B como modelo base) con decodificacion por tabla de consulta sobre retícula algebraica Kerdock K(4); QK-RMSNorm fusionado por cabeza, RoPE y embeddings atados |
| Parametros totales | No disponible en la model card para el checkpoint derivado; el modelo base Qwen/Qwen3-14B es de 14.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; las metricas de VRAM se reportan con cache KV de 4K tokens |
| Tipos de cuantizacion | Retícula K(4) con LUT sin multiplicaciones: `5x K(4)` QAT en el checkpoint de 14B (2,5625 bits por dimension, `Body bpd 2.5625`) y `8x K(4)` PTQ en el de 0.6B (4,0625 `bpd`, `mips10`, `q_dim=2048`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slm` v1 (formato propietario binario con cabecera de verificacion SHA-256); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint de 14B se obtuvo mediante cuantizacion consciente de cuantizacion (QAT) sobre Qwen/Qwen3-14B con cinco capas de retícula Kerdock K(4), codificacion algebraica sin multiplicaciones en la decodificacion y libros de codigos congelados que, segun el autor, presentan 0,0 de deriva y 0,0 de paridad en la capa 0. El checkpoint de 0.6B se genero con cuantizacion posterior al entrenamiento (PTQ) de ocho capas K(4) sobre Qwen/Qwen3-0.6B y se emplea como borrador en decodificacion especulativa. Ambos incorporan cabeceras de verificacion SHA-256 embebidas y `lm_head` en BF16 residente en GPU (1,45 GiB en el modelo de 14B), mientras que `embed_tokens` permanece en memoria host (0 GiB de VRAM).

El runtime SphereLUT v2.2.0 esta escrito en C++20 sin dependencias de Python, con implementaciones para CUDA en `sm_89`, AVX-512 de Zen 5 y un camino escalar portable. Incluye normalizacion QK-RMSNorm fusionada con RoPE por cabeza, soporte para `q_dim != H` desacoplado, embeddings atados, etiquetas think nativas con campo `reasoning_content` compatible con OpenAI, CRANE Jump-Forward, API `tools`/`tool_choice`/`parallel_tool_calls` y una cache de prefijo opcional sin consumo de VRAM (`--prefix-cache`). El proyecto acompaña el codigo con 32 teoremas auditados en Lean 4.36.0 y siete controles negativos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto densa en ingles con decodificacion greedy determinista (paridad exacta 128/128 frente a PyTorch en FP32 en CUDA `sm_89` y CPU AVX-512).
- Modo de razonamiento con etiquetas think nativas y campo `reasoning_content` compatible con la API de OpenAI.
- Razonamiento matematico y aritmetico: la model card reporta 91,2 % en GSM8K y 75,0 % en MATH-500 con `max_think_tokens=3072` y Jump-Forward.
- Llamada a herramientas: soporte de `tools`, `tool_choice` y `parallel_tool_calls` segun el esquema de OpenAI; en la comparativa interna alcanza 100,0 % de seleccion correcta de herramienta y 93,75 % de coincidencia exacta.
- Decodificacion restringida por esquema JSON (`json-schema`, `constrained-decoding`), con 100,0 % de validez en el conjunto JSON-50 reportado.
- Decodificacion especulativa con borrador de 0.6B (`--draft-k 2 --draft-head-mode mips10`), integer de aceptacion alfa del 100,0 % en tareas de herramientas y del 54,6 % en chat libre.
- Cache de prefijo opcional sin VRAM, que reduce el TTFT en conversaciones multi-turno (hasta 28,95 veces en una prueba de cuatro turnos con 2.771 tokens reutilizados).
- No se documentan capacidades de vision, audio, multilingueismo ni agentes autonomos de varios pasos mas alla de lo anterior.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con cache de prefijo sin consumo de VRAM, lo que reduce el tiempo hasta el primer token en reutilizaciones de contexto (en la prueba del autor, de 10.789,4 ms a 372,7 ms con 2.771 tokens reutilizados).
- Asistentes con razonamiento matematico o financiero en produccion: el modo think nativo y los resultados de 91,2 % en GSM8K y 75,0 % en MATH-500 con 3072 tokens de razonamiento lo hacen adecuado para calculo estructurado con traza auditable.
- Orquestacion de agentes con llamadas a herramientas: la compatibilidad con `tools`, `tool_choice` y `parallel_tool_calls` permite integrarlo en pipelines que requieran seleccion exacta de funcion (100,0 % de acierto de seleccion en la comparativa del autor) con velocidades de hasta 231,6 tokens por segundo en RTX 4070 Ti SUPER.
- Salida de datos estructurada con JSON Schema: la decodificacion restringida garantiza el cumplimiento del esquema sin retrabajo posterior, util para extraccion de campos y clasificaciones tipadas.
- Despliegue en GPU de consumo para prototipado: con 6,26 GiB de VRAM activa y 6,84 GiB de disco, corre en tarjetas de gama media-alta; ideal para investigadores que quieran evaluar modelos de 14B sin acceso a centros de datos.
- Inferencia en CPU de servidor con AVX-512 (Zen 5): el camino escalar y SIMD permite ejecucion fuera de GPU, util para despliegues en entornos sin acelerador.
- Sistemas de baja latencia en un solo hilo (B=1): el ratio de aceptacion del borrador 0.6B produce aceleraciones de 1,58 a 4,30 veces frente a llama.cpp en las categorias medidas por el autor.

## Benchmarks y rendimiento

Los datos proceden de la propia model card. La ejecucion se realizo en una RTX 4070 Ti SUPER con `T=0`, cache KV en FP16, `enable_thinking=false` en GSM8K, IFEval, herramientas y JSON-50, y `enable_thinking=true` con `max_tokens=4096` en CRANE-64 y MATH-500.

| Motor | GSM8K (1.319) | IFEval (541) | Herramientas (64) | JSON-50 (50) | CRANE-64 | MATH-500 | Velocidad B=1 Herramientas / JSON+CRANE / Chat |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-14B BF16 (referencia) | 94,84 % | 84,84 % | 92,2 % / 92,2 % | 100,0 % | 23,4 % a 43,8 % | 71,0 % | 2,9 / 2,3 / 2,9 tok/s |
| SphereLUT v2.2 (5x K(4) + 0.6B) | 91,21 % | 81,89 % | 100,0 % / 93,75 % | 100,0 % | 1,6 % a 78,1 % | 53,0 % (3072 JF: 75,00 %) | 231,6 / 149,9 / 123,5 tok/s |
| llama.cpp IQ2_XS (4,37 GiB) | 89,84 % | 79,85 % | 92,2 % / 90,6 % | 100,0 % | 3,1 % a 76,6 % | 56,40 % | 106,7 / 105,8 / 108,1 tok/s |
| llama.cpp Q2_K (5,36 GiB) | 92,65 % | 83,55 % | 92,2 % / 92,2 % | 100,0 % | 9,4 % a 39,1 % | 59,80 % | 94,9 / 93,2 / 94,9 tok/s |
| llama.cpp Q4_K_M (8,38 GiB) | 94,62 % | 84,47 % | 92,2 % / 92,2 % | 100,0 % | 21,9 % a 34,4 % | 63,60 % | 66,5 / 65,8 / 66,7 tok/s |

## Requisitos de hardware

- VRAM activa del checkpoint 14B: 6,26 GiB con cache KV de 4K tokens y 7,30 GiB cuando se empareja con el borrador de 0.6B (`--draft-k 2`).
- VRAM del borrador 0.6B: aproximadamente +1,04 GiB sobre el pico del modelo principal; el checkpoint ocupa 0,81 GiB en disco.
- VRAM de pesos residentes en GPU (sin cache KV): 5,39 GiB para el 14B y 0,50 GiB para el 0.6B.
- Almacenamiento: 7,65 GiB en disco para ambos archivos; el repositorio pesa 8,2 GiB.
- GPU de referencia del autor: RTX 4070 Ti SUPER (arquitectura Ada, `sm_89`). El runtime exige CUDA `sm_89` para el camino rapido o AVX-512 de Zen 5 (con alternativa escalar portable).
- Cabe en GPU de consumo con al menos 8 GiB de VRAM para la version 14B (incluyendo borrador y contexto de 4K). No ejecuta en tarjetas de 4-6 GiB para el 14B; el checkpoint 0.6B si cabe en ellas.
- Opciones de despliegue: solo el runtime propio SphereLUT v2.2.0 (C++20). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.slm` v1 es propietario.
- Rendimiento a B=1 en RTX 4070 Ti SUPER: 231,6 tok/s en generacion con herramientas, 149,9 tok/s en JSON+CRANE y 123,5 tok/s en chat libre, segun la model card.
- El autor no reporta latencias de carga ni throughput a lotes mayores (B>1).

## Comparativa con modelos similares

| Modelo | Parametros | Bitwidth/Formato | Contexto | GSM8K | Licencia | Runtime |
|---|---|---|---|---|---|---|
| SphereLUT-Qwen3 (14B) | 14.000 M (base) | K(4) 5 capas, 2,5625 bpd, `.slm` | no disponible | 91,21 % | Apache-2.0 | SphereLUT (propietario) |
| llama.cpp IQ2_XS (Qwen3-14B) | 14.000 M (base) | ~2,4 bits, GGUF | no disponible | 89,84 % | Apache-2.0 | llama.cpp, Ollama, etc. |
| llama.cpp Q2_K (Qwen3-14B) | 14.000 M (base) | ~2,6 bits, GGUF | no disponible | 92,65 % | Apache-2.0 | llama.cpp, Ollama, etc. |
| llama.cpp Q4_K_M (Qwen3-14B) | 14.000 M (base) | ~4,8 bits, GGUF | no disponible | 94,62 % | Apache-2.0 | llama.cpp, Ollama, etc. |

La ventaja del modelo es el throughput por vatios a B=1 (entre 1,5 y 4,3 veces frente a llama.cpp en RTX 4070 Ti SUPER con el mismo modelo base), junto con las tasas de exito en herramientas y JSON. La desventaja destaca en portabilidad: solo funciona con el runtime propio, mientras que los GGUF cuantizados de llama.cpp se ejecutan en una amplia variedad de frameworks, incluidos vLLM, Ollama y TGI. En calidad bruta de razonamiento, Q4_K_M sigue siendo superior en GSM8K, aunque ninguno de esos GGUF implementa decodificacion especulativa.

## Limitaciones y advertencias

- Modelo solo en ingles segun el campo `language` de la ficha; no hay garantia de rendimiento en castellano.
- La cuantizacion con 2,5625 bits por dimension implica perdida de calidad medible frente a BF16 (GSM8K 91,21 % frente a 94,84 % y MATH-500 75,00 % frente a 71,0 % en configuracion no truncada, aunque la evaluacion de MATH-500 tiene truncamiento en el modelo cuantizado).
- En CRANE-64, la puntuacion inicial del modelo cuantizado es notablemente menor (1,6 % frente a 23,4 % de la referencia) y solo se recupera tras el Jump-Forward; escenarios sin ese mecanismo pueden degradar mucho el razonamiento encadenado.
- Riesgo de alucinacion no cuantificado por el autor: no hay evaluaciones de verdad factual ni de calibracion.
- Licencia Apache-2.0: permite uso comercial, pero el runtime SphereLUT es MIT OR Apache-2.0; ambos permisivos.
- Dependencia total del runtime propietario: no existe soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita despliegues estandarizados.
- Repositorio extremadamente reciente (creado el 20 de diciembre de 2026), con 0 descargas y 0 likes: no hay validacion independiente de las metricas, que provienen unicamente del propio autor.
- Restriccion de hardware: el camino rapido CUDA exige `sm_89`; arquitecturas anteriores recurren al camino escalar, con degradacion de rendimiento no cuantificada.
- No se documenta el numero de tokens de entrenamiento, composicion del dataset ni informacion de alineacion (RLHF/DPO); el riesgo de sesgos derivados del base model es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen3
- Codigo y runtime SphereLUT v2.2.0: https://github.com/inSeas0n/SphereLUT
- Preprint tecnico: https://jordanendres.com/papers/spherelut.pdf
- DOI Zenodo v2.2.0: https://doi.org/10.5281/zenodo.25451108
- DOI Zenodo concepto: https://doi.org/10.5281/zenodo.25168960
- Explorador interactivo: https://jordanendres.com/spherelut
- Checkpoints Qwen2.5: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct y https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
- Referencia citada en las etiquetas (arXiv): https://arxiv.org/abs/2505.09388
