# Daniel-AI-Lover/qwen4-10gb-mac

## Resumen

`qwen4-10gb-mac` es un runtime de inferencia en Python, publicado por el usuario Daniel-AI-Lover, que permite ejecutar el modelo `mlx-community/Qwen4-35B-A3B-4bit-text` (un MoE de 35.000 millones de parametros con 3.000 millones activos, cuantizado a 4 bits, de 31,26 GB en disco) en aproximadamente 10 GiB de RAM activa sobre Apple Silicon. El repositorio no redistribuye pesos: contiene unicamente codigo de servidor compatible con la API de OpenAI, con streaming y tool calling XML, mas una lista de expertos calientes de 18 KB.

El problema que resuelve es el consumo de memoria: el checkpoint original necesita 29,11 GiB de RAM para residir completo en Metal, lo que lo excluye de Macs con 16 o 24 GiB de memoria unificada. La tecnica empleada mantiene residentes el nucleo del modelo (1,51 GiB) y 128 de los 256 expertos MoE por capa (8,44 GiB), y refresca dinamicamente los expertos calientes desde los shards safetensors sin modificar en disco mediante `os.pread` con `F_NOCACHE` en 16 hilos, ademas de leer la tabla PLE de n-gramas de capa 1 (11,52 GB) directamente desde SSD.

Es relevante como ejemplo de trade-off explicito entre memoria y calidad: el autor documenta una caida de GSM8K de 187/200 (93,5 %) a 162/200 (81,0 %) con `k_keep=6` en una evaluacion emparejada de 200 items, y compara con alternativas de poda estatica que bajan al 60-64 %. Su valor practico es acotado pero claro: un servidor local compatible con OpenCode en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con tabla PLE (n-gramas) en capa 1; runtime sobre MLX/Metal |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); checkpoint cuantizado a 4 bits de 31,26 GB / 29,11 GiB en disco |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el autor menciona prompts de 18k tokens en pruebas, no como limite declarado) |
| Tipos de cuantizacion | 4 bits en el checkpoint oficial (`Qwen4-35B-A3B-4bit-text`); el runtime no recuantiza |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y fichero de calibracion); pesos upstream Apache-2.0 |
| Formato de pesos | safetensors (shards sin modificar, leidos con mmap/pread); libreria `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen4 con 35B parametros totales y 3B activos por token, distribuidos en capas con 256 expertos cada una. Incluye ademas una tabla PLE (probablemente *positional language embedding* o similar, segun la nomenclatura del README) de 11,52 GB en la capa 1 que funciona como tabla de n-gramas. El checkpoint usado es la version cuantizada a 4 bits y solo texto (`-text`) publicada por `mlx-community`, derivada de `Qwen/Qwen4-35B-A3B`. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime. Sobre los pesos originales sin modificar, aplica un esquema de *expert swapping* en tiempo de ejecucion: mantiene residentes el nucleo y la mitad de los expertos por capa, y cada 16 tokens de decodificacion refresca hasta 2 expertos por capa desde disco (`min_refresh_hits=2`, `max_swaps_per_layer=2`) usando `k_keep=6` de rerouting enmascarado. La lectura se hace con `os.pread` y `fcntl.F_NOCACHE` en un `ThreadPoolExecutor(16)` para evitar cachear en page cache y competir por memoria. La tabla PLE se lee igualmente desde SSD en cada token (1.152 B/token) con 16 cabezas paralelas, sin blobs auxiliares en disco.

## Capacidades

- Generacion de texto en un servidor local compatible con la API de OpenAI (`/v1`, streaming SSE, endpoint `/health`).
- Tool calling en formato XML, orientado a clientes como OpenCode.
- Modo de razonamiento (`enable_thinking=True/False`), usado en las pruebas de GSM8K con `enable_thinking=False`.
- Ejecucion de modelos MoE de gran tamano en memoria reducida (~10 GiB activa) mediante intercambio dinamico de expertos.
- Carga directa de pesos safetensors sin `trust_remote_code` y sin redistribucion de pesos.
- Solo texto (el checkpoint es `-text`; no hay vision ni audio).
- Capacidades multilingues: no disponibles.
- Una prueba unittest incluida para el servidor, ejecutable en CPU.

## Casos de uso

- Asistente de codigo local en OpenCode: el servidor expone `http://127.0.0.1:8080/v1` con streaming y tool calling XML, de modo que clientes como OpenCode pueden consumirlo con la configuracion de proveedor `openai-compatible` incluida en el README. Es adecuado porque evita enviar codigo a la nube y cabe en Macs de 16-24 GiB.
- Experimentacion con modelos MoE de 35B en un portatil Apple Silicon: permite comparar el comportamiento del Qwen4-35B-A3B-4bit original sin disponer de 29 GiB libres, a cambio de una caida documentada de calidad en tareas de razonamiento matematico.
- Evaluacion de politicas de intercambio de expertos: el repositorio expone los hiperparametros (`k_keep`, `min_refresh_hits`, `max_swaps_per_layer`, tamano de lote `M=16`) utiles para investigacion sobre gate inversion y rerouting en MoE, con el repo complementario `gate-inversion-paper`.
- Prototipado de agentes multi-paso en local: al soportar tool calling y prompts de 18k tokens (medidos en prefill a 466-469 tok/s en M3 Max), sirve para iterar sobre flujos de agente antes de pasar a un despliegue en servidor.
- Demostraciones offline de modelos Qwen4 en ferias o entornos sin conectividad, siempre que la maquina sea Apple Silicon con macOS y el checkpoint ya descargado (~29 GiB en disco).
- Benchmarking de cuantizacion y compresion: el README compara el runtime contra poda estatica de 256 a 128 expertos (60-64 % en GSM8K) y cuantizacion RTN de 2/3 bits (0-32 %), util como punto de partida reproducible con N=200 emparejados.

## Benchmarks y rendimiento

Todos los datos provienen del README y estan medidos en Apple M3 Max con 36 GiB de memoria unificada. GSM8K con `enable_thinking=False` y `max_tokens=384`.

| Configuracion | RAM activa / pico | Decodificacion (prompt corto) | Prefill 18k tokens OpenCode | GSM8K |
|---|---|---|---|---|
| Baseline (mmap-PLE, 256 expertos completos en RAM) | 18,39 GiB | 34,12 tok/s | no disponible | 187/200 (93,5 %) · 470/500 (94,0 %) |
| Este runner (`M=16_h2_s2_pread16_plepread16`, `k_keep=6`) | 9,95 GiB / pico 10,11-10,18 GiB | 41,09 tok/s (SSE HTTP real: 35,1 tok/s) | 466-469 tok/s (decodificacion 29-44 tok/s) | 162/200 (81,0 %) |

Datos adicionales de calidad reportados:

- Evaluacion emparejada N=200, mismo rango `idx 0..199`: `both=158`, `base_only=29`, `run_only=4`, `neither=9`; 14 de 38 fallos alcanzaron el limite de 384 tokens. McNemar `p=1,09e-5`; primera tanda Q1-25: 22/25 (88,0 %), -12,5 puntos porcentuales.
- Decodificacion sostenida media sobre los 200 items: 29,12 tok/s.
- Comparaciones del autor: poda estatica 256 a 128 expertos -> 15-16/25 (60-64 %) en GSM8K; RTN 2-bit / 3bit_g128 -> 0-32 %; sustitucion de la tabla PLE (11,52 GB) por un vector medio de 4 KB duplica la perplejidad en ingles (10,03 -> 22,63) y baja GSM8K de 470/500 a 440/500, sin reducir la RAM activa (18,39 GiB).

## Requisitos de hardware

- VRAM/RAM: ~9,95 GiB activos y pico de 10,11-10,18 GiB con prompts cortos; 10,45-10,85 GiB de pico con prompts de 18k tokens.
- Disco: 31,26 GB (29,11 GiB) para el checkpoint oficial sin modificar, mas ~18 KB del fichero de calibracion. La tabla PLE (11,52 GB) se lee desde SSD, por lo que se recomienda almacenamiento NVMe.
- Plataforma: exclusivamente macOS sobre Apple Silicon (requiere `os.pread`, `fcntl.F_NOCACHE` y MLX Metal). No funciona en Linux ni en GPU NVIDIA/AMD.
- GPU/equipo recomendado: Apple M3 Max con 36 GiB de RAM unificada (equipo de referencia de las mediciones). No se han publicado mediciones en M1, M2, M3 base, M4 ni Mac Studio.
- Cabe en Macs de 16 GiB (con margen limitado, dado un pico de ~10,85 GiB) y de 24 GiB; en equipos de 8 GiB es arriesgado y no esta documentado.
- Despliegue: servidor propio `qwen4_opencode_server.py` lanzado con `uvx --from git+https://github.com/virusxd521/qwen4-10gb-mac qwen4-10gb-mac` o desde clone con `requirements.txt`. Requiere el commit fijado de `mlx-lm` del PR `#2140` (`7b35ab57159442082a64f0a8282ea61b4940cd17`), porque `mlx-lm 0.32.2` de PyPI carece de `qwen4_moe`. No soporta vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 41,09 tok/s de media (41,83 mediana) en decodificacion corta, 35,1 tok/s via SSE HTTP, 29,12 tok/s sostenidos en GSM8K y 466-469 tok/s de prefill con 18k tokens, siempre en M3 Max.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento GSM8K reportado | Licencia | Plataforma |
|---|---|---|---|---|---|
| `qwen4-10gb-mac` (este runner + Qwen4-35B-A3B-4bit) | 35B totales / 3B activos | no disponible | 162/200 (81,0 %); pico RAM ~10,1-10,9 GiB | Apache-2.0 | macOS Apple Silicon (MLX) |
| `mlx-community/Qwen4-35B-A3B-4bit-text` (baseline) | 35B / 3B activos | no disponible | 187/200 (93,5 %); pico RAM 18,39 GiB | Apache-2.0 | macOS Apple Silicon (MLX) |
| Poda estatica 256 -> 128 expertos (experimento del autor) | 35B reducido | no disponible | 15-16/25 (60-64 %) | Apache-2.0 (pesos derivados) | macOS Apple Silicon |
| RTN 2-bit / 3bit_g128 sobre MoE (experimento del autor) | 35B | no disponible | 0-32 % | Apache-2.0 (pesos derivados) | macOS Apple Silicon |

No se dispone de comparaciones con otras alternativas de la misma categoria (por ejemplo, modelos MoE similares en llama.cpp u Ollama) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere macOS en Apple Silicon: depende de `os.pread`, `fcntl.F_NOCACHE` y MLX Metal; no hay soporte para Linux, CUDA ni ROCm.
- Requiere el commit fijado de `mlx-lm` del PR `#2140`; con `mlx-lm 0.32.2` de PyPI el modelo no carga (`qwen4_moe` no existe).
- Trade-off de calidad real y medido: 81,0 % frente a 93,5 % en GSM8K emparejado (N=200, `p=1,09e-5`); 14 de 38 fallos se debieron al limite de 384 tokens, por lo que la magnitud exacta del error depende de la configuracion de generacion.
- El repositorio no incluye pesos: obliga a descargar ~29,1 GiB del checkpoint oficial por separado antes de ejecutar.
- El pico de memoria crece con el prompt (hasta 10,45-10,85 GiB en 18k tokens), por lo que en Macs de 16 GiB el margen simultaneo con el sistema operativo y otros procesos es limitado.
- La lectura continua de la tabla PLE (1.152 B por token, 11,52 GB) desde SSD implica trafico de disco sostenido y rendimiento dependiente de la velocidad del NVMe.
- Rendimiento dependiente de la plataforma: todas las cifras son de M3 Max de 36 GiB; no hay datos para GPU integradas de menor ancho de banda.
- La model card no declara idiomas soportados ni longitud de contexto oficial; no se han publicado datos de sesgo, robustez ni evaluaciones de seguridad.
- Riesgo de alucinacion no evaluado en la informacion disponible, aunque es esperable en un modelo cuantizado a 4 bits con rerouting enmascarado (`k_keep=6`).
- La licencia Apache-2.0 del codigo y de los pesos aplica, pero el uso comercial del runtime no ha sido validado por terceros; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin revision de la comunidad.
- Las etiquetas de razonamiento (`enable_thinking`) afectan al comportamiento: con `enable_thinking=False` el modelo puede agotar el presupuesto de tokens antes de cerrar la respuesta, como muestra el 14/38 de fallos por tope.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniel-AI-Lover/qwen4-10gb-mac
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Modelo original: `Qwen/Qwen4-35B-A3B` (referenciado en la model card, sin URL directa)
- Repositorio de codigo: https://github.com/virusxd521/qwen4-10gb-mac
- Repositorio complementario sobre gate inversion: https://github.com/virusxd521/gate-inversion-paper
- PR de mlx-lm con soporte `qwen4_moe`: PR `#2140`, commit `7b35ab57159442082a64f0a8282ea61b4940cd17` (referencia sin URL directa)
- Cliente OpenCode: configuracion en `~/.config/opencode/opencode.json` con `@ai-sdk/openai-compatible` (referencia sin URL directa)
