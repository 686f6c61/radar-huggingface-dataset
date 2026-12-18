# M31-Labs/Qwen4-35B-A3B-Eos-TQ3

## Resumen

Qwen4-35B-A3B-Eos-TQ3 es una cuantización TurboQuant (formato `tq3g128-v1`) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por M31-Labs. El paquete no incluye solo pesos cuantizados: incorpora también tablas PLE de n-gramas en formato `q4row` (10,73 GiB, 128 shards) y binarios estáticos del runtime `eos`, un servidor escrito en Go que expone una API compatible con OpenAI (`/v1/chat/completions`) sin dependencias de Python, `llama.cpp` ni servicios en la nube.

El modelo base es un decoder MoE de 40 capas, vocabulario de 248.320 tokens, 256 expertos con enrutamiento Top-8 y una ventana de contexto de 1.048.576 tokens. El paquete está pensado para despliegue 100 % offline en Apple Silicon (Metal 4), Linux x86-64 (CUDA `sm_120` y Vulkan 1.1) y WebGPU WGSL, e incluye decodificación especulativa DFlash2 nativa (implementación clean-room en Go + Metal 4 + CUDA), además de MTP y Prompt Lookup.

Su relevancia práctica está en el empaquetado: un único binario de ~29,6 GiB de huella total (incluyendo proyecciones densas y tokenizador) permite servir un MoE de 35B con contexto de 1M en un portátil con 48 GiB de RAM unificada, con velocidades medidas de 70-155 tok/s según carga y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos, Top-8 enrutados) |
| Parametros totales | 35B (denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | TurboQuant `tq3g128-v1` en bancos de expertos (12,19 GiB, 80 ficheros, 11,48 GiB en GPU con normas log-scale de 8 bits); PLE n-gramas en `q4row` (10,73 GiB, 128 shards); KV cache `q4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bancos de expertos TurboQuant `tq3g128-v1` + tablas PLE `q4row` + proyecciones densas descargadas del repositorio upstream Qwen/Qwen4-35B-A3B; runtime binario `eos` (Linux x86-64 y macOS Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos y enrutamiento Top-8, vocabulario de 248.320 tokens y contexto de 1.048.576 tokens. Esta release no reentrena el modelo: cuantiza los bancos de expertos a TurboQuant `tq3g128-v1` (con normas log-scale de 8 bits) y sustituye la tabla de n-gramas PLE en BF16 (38,15 GiB) por una versión compacta `q4row` de 10,73 GiB (reducción de 3,56×, con coseno medio de 0,9960), lo que permite ejecutar sin descargar la tabla completa ni sufrir límites de tasa de Hugging Face.

La innovación técnica destacable está en el runtime `eos`: decodificación especulativa DFlash2 nativa (block-diffusion, `blk=8` o `blk=6`, con taps en capas 19, 23, 27, 31 y 35 y drafter BF16 de 395M parámetros), MTP-1 de Qwen4, Prompt Lookup, KV cache `q4` con indexador disperso en GPU para contexto de 1M, caché de prefijos multi-turno, y Test-Time Compute con puerta de entropía adaptativa (`-auto`, `-think`, `-max`). El runtime es un binario Go estático (`CGO_ENABLED=0` vía `purego`) con PTX `sm_120` embebido, sin bibliotecas compartidas de `llama.cpp` ni Python. También se soportan LoRA "Needles" en formato `.eosn` v2 de 5,31 MiB.

## Capacidades

- Generación de texto autoregresiva con vocabulario de 248.320 tokens y contexto de hasta 1.048.576 tokens.
- Razonamiento con modos de Test-Time Compute: `auto` (fork D2D sin asignaciones cuando la entropía supera 1,15 nats), `think` (Best-of-4 con `majority_verify`) y `max` (búsqueda en árbol B=8 con poda `CopyFrom` D2D).
- Decodificación especulativa: DFlash2 nativo, MTP-1 de Qwen4 y Prompt Lookup, con tasas de aceptación medidas del 75,1 % en MTP-1 y longitud media aceptada de 5,91-7,06 en DFlash2.
- Generación de código y shaders: el autor documenta la generación de un shader WebGL2 completo en 34,4 s (40,2 s extremo a extremo) en un M4 Pro.
- Servidor compatible con OpenAI SSE (`/v1/chat/completions`), con perfiles `qwen4-35b-a3b`, `-auto`, `-think` y `-max`; compatible con Buckley, Cursor, Cline, OpenWebUI y Claude Code según la model card.
- Caché de prefijos multi-turno (4 GiB configurables) y caché de embeddings (512 MiB configurables).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión y audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Despliegue local en portátil Apple Silicon: con 48 GiB de RAM unificada y el binario `eos-darwin-arm64`, el modelo se sirve íntegramente offline con Metal 4 y DFlash2, alcanzando 70,7 tok/s en decodificación base B=1 y 129,5-155,1 tok/s con especulación en matemáticas y tareas estructuradas.
- Asistente de código integrado en IDE (Cursor, Cline, Claude Code): el servidor expone `/v1/chat/completions` compatible con OpenAI, de modo que basta apuntar el cliente al endpoint local `127.0.0.1:8080` sin claves de API ni conexión a la nube.
- Análisis de documentos largos con contexto de 1M: la KV cache `q4` (6,25 KiB/token) con indexador disperso en GPU permite pasar de 4K a 64K tokens con decodificación plana O(1) a 63,7-64,5 tok/s y prefill de 406-413 tok/s, con 100 % de acierto en la prueba NIAH documentada.
- Conversaciones multi-turno con prefijos largos: la caché de prefijos de 4 GiB reporta 3.448,6 tok/s efectivos en un prompt de 42,3K tokens (TTFT de 12,26 s y decodificación de 64,3 tok/s), adecuada para asistentes con system prompt extenso y recuperación aumentada.
- Generación de shaders y código gráfico: el modelo produjo un shader WebGL2 funcional en el primer intento en 34,4 s sobre M4 Pro, lo que lo hace útil en pipelines de prototipado gráfico offline.
- Razonamiento con cómputo de test-time en servidor: los perfiles `think` (Best-of-4) y `max` (árbol B=8) permiten aumentar la precisión en matemáticas y problemas estructurados a costa de throughput, con 279,8-335,5 tok/s agregados en B=8/B=16 con prefijo compartido.
- Servicio en Linux con CUDA `sm_120` o Vulkan 1.1: el binario `eos-linux-amd64` con PTX embebido permite servir el modelo en GPUs Blackwell o en equipos con Vulkan sin instalar Python ni compilar `llama.cpp`.
- Evaluación de técnicas de decodificación especulativa: el paquete incluye métricas en vivo de aceptación (AL=5,91 en matemáticas, 7,06 en estructurado, 2,77-2,97 en código) que sirven como banco de pruebas para investigar block-diffusion y MTP.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M4 Pro (48 GiB de RAM unificada, Metal 4 residente + DFlash2 nativo), 100 % offline:

| Carga de trabajo (Qwen4-35B-A3B, 40 capas) | Eos Metal 4 | Notas |
|---|---:|---|
| DFlash2 nativo, matemáticas (`blk=8`, BF16) | 129,5 tok/s | SSE en vivo, AL=5,91 (coincide con el 5,80 de RadixArk en GSM8K), greedy exacto |
| DFlash2 nativo, estructurado (`blk=8`, BF16) | 155,1 tok/s | SSE en vivo, AL=7,06, greedy exacto |
| DFlash2 nativo, GLSL / código (`blk=6`, BF16) | 69,9 – 74,4 tok/s | SSE en vivo, AL=2,77-2,97, shader WebGL2 al primer intento en 34,4 s |
| KV `q4` con contexto 1M (4K → 64K NIAH) | 63,7 – 64,5 tok/s | Decodificación plana O(1), prefill 406-413 tok/s, 100 % PASS, 6,25 KiB/token |
| Caché de prefijos multi-turno (32K → 36K) | 3.448,6 tok/s efectivos | TTFT de 12,26 s en prompt de 42,3K, decodificación 64,3 tok/s, 100 % PASS |
| MTP-1 de Qwen4 / Prompt Lookup | 73,9 – 79,1 tok/s | SSE en vivo, 75,1 % de aceptación en MTP-1, 79,1 tok/s a 32K |
| Decodificación base B=1 (vocab=248.320) | 70,7 tok/s | Pico de kernel 76,7-79,0 tok/s, arranque en frío 14,92 s, RSS de host 4,86 GiB |
| TTC con prefijo compartido B=8 / B=16 | 279,8 / 335,5 tok/s | 207,5 / 251,9 tok/s uniforme, 218,3 tok/s en vivo B=8 |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son mediciones de rendimiento del runtime, no de calidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: huella total offline de ~29,6 GiB incluyendo proyecciones densas y tokenizador. Los bancos de expertos TurboQuant ocupan 12,19 GiB en disco y 11,48 GiB en memoria de GPU; las tablas PLE `q4row` suman 10,73 GiB; las proyecciones densas restantes se descargan del upstream (~4,5 GiB). RSS de host medido en decodificación B=1: 4,86 GiB.
- GPU recomendadas: Apple Silicon con Metal 4 (medido en M4 Pro con 48 GiB de RAM unificada); Linux x86-64 con CUDA `sm_120` (Blackwell) o Vulkan 1.1; WebGPU WGSL como backend adicional.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 48 GiB de memoria unificada; en GPU discretas de consumo no hay datos publicados sobre el ajuste exacto en VRAM.
- Opciones de despliegue: binario `eos` estático (Linux x86-64 y macOS Apple Silicon) con servidor OpenAI SSE; drafter DFlash2 opcional (`RadixArk/Qwen4-35B-A3B-Dflash2`, 395M parámetros, Apache 2.0). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frío de 14,92 s; decodificación base de 70,7 tok/s; 129,5-155,1 tok/s con DFlash2 en matemáticas y tareas estructuradas; prefill de 406-413 tok/s en contexto largo; TTFT de 12,26 s en un prompt de 42,3K tokens con caché de prefijos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Eos-TQ3 (esta release) | 35B totales / 3B activos | 1.048.576 | 70,7 tok/s base, 129,5-155,1 tok/s con DFlash2 en M4 Pro | Apache 2.0 | Hugging Face, runtime `eos` offline |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | 395M | no disponible | AL=5,80 en GSM8K según la model card | Apache 2.0 | Hugging Face |

No se dispone de datos de comparación con otros modelos MoE de tamaño similar (por ejemplo, familias Mixtral o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de Qwen4-35B-A3B.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación para esta cuantización; la cuantización TurboQuant `tq3` introduce pérdida de precisión en los bancos de expertos (coseno medio de 0,9960 en las tablas PLE, sin métrica equivalente publicada para los expertos).
- Limitaciones de contexto o idioma: el contexto máximo es de 1.048.576 tokens, pero el rendimiento en contextos largos se ha medido solo con la prueba NIAH de 4K a 64K; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el runtime `eos` se distribuye como binario estático sin código fuente en el repositorio.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una release muy reciente o poco validada por la comunidad; el proceso de arranque requiere descargar proyecciones densas del upstream Qwen y verificar sumas SHA-256; la decodificación especulativa DFlash2 requiere descargar un drafter adicional de 395M parámetros; el soporte de CUDA se limita a `sm_120` (PTX embebido), por lo que GPUs anteriores pueden no funcionar sin recompilación; no hay soporte documentado de tool calling ni de visión.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
