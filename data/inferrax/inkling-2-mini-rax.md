# Inferrax/Inkling-2-Mini-rax

## Resumen

Inkling-2-Mini-rax es un checkpoint empaquetado en formato `.rax` v1 del modelo Inkling-2-Mini, publicado por Inferrax y distribuido a traves de Hugging Face. Se trata de un modelo de generacion de texto con arquitectura MoE de tipo "looped" (24 capas fisicas recorridas 3 veces hasta completar 48 visitas), con un tamano de capa oculta de 2304 y un vocabulario de 201.024 tokens. El checkpoint se distribuye en precision mixta nativa (NVFP4 para los expertos MoE con agrupacion g16, MXFP8 y Affine4) y ocupa 17,64 GiB repartidos en cinco shards `.rax`.

Su relevancia principal reside en el motor de inferencia para Apple Silicon (Inferrax, implementado en Rust sobre Metal) y en el empaquetado conjunto de dos "drafters" de decodificacion especulativa: DFlash2 (5 capas, `block_size=8`, adjuntado automaticamente) y DSpark MTP (3 capas, RNN Markov oculto, `block_size=8`, arranque en frio de 0,43 s). Segun la model card, esto permite alcanzar hasta 207,0 tok/s en decodificacion corta y 150,0 tok/s a 16K de contexto en un Apple M5 Max, con un pico de 17,0-19,0 GiB de RAM, y ejecutar el modelo en Macs de 16 GiB con `--expert-cap 8g` a 24,4-25,5 tok/s con 9,4-10,0 GiB de pico.

El modelo se publica bajo licencia Apache 2.0, con la libreria `inferrax` como nombre de libreria y pipeline `text-generation`. No se dispone de informacion sobre idiomas soportados ni sobre datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` / `inkling2_loop_text`: MoE con 24 capas fisicas recorridas 3 veces (48 visitas), `hidden_size=2304` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131k configurable en inferencia (`--max-model-len 131k`); 32k en modo de 16 GiB |
| Tipos de cuantizacion | NVFP4 (expertos MoE, g16), MXFP8, Affine4; KV cache en int8 o FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rax` v1 (256-byte aligned, SHA-256 por shard), safetensors para MTP (`mtp.safetensors`) |
| Vocabulario | 201.024 tokens |
| Precisión nativa | Mixta NVFP4 + MXFP8 + Affine4 |
| Checkpoint | 5 shards (`model-00001-of-00005.rax` a `model-00005-of-00005.rax`) + `manifest.rax.json`; 1.627 tensores (1.172 BF16, 133 F32, 250 U32, 72 U8) |
| Tamano del repositorio | 18,9 GB (17,64 GiB segun la model card) |
| Drafters incluidos | DFlash2 (`draft/`, `block_size=8`, 5 capas sobre visitas [5, 23, 41, 48]) y DSpark MTP (`mtp.safetensors`, 3 capas Markov RNN-hidden, `block_size=8`) |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` es un transformer MoE con reutilizacion de bloques: solo existen 24 capas fisicas, pero el modelo las recorre tres veces hasta completar 48 "visitas", lo que reduce el numero de parametros fisicos frente a un diseño no looped de 48 capas. La capa oculta es de 2304 dimensiones y el vocabulario de 201.024 tokens. Los expertos MoE se almacenan en NVFP4 con agrupacion de 16 (`g16`), combinado con MXFP8 y Affine4 en el resto de tensores, lo que permite un checkpoint de 16,11 GiB en cinco shards.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO en la informacion proporcionada. Lo que si se documenta es el ecosistema de decodificacion especulativa integrado en el propio repositorio: DFlash2 (drafter de 5 capas que observa las visitas 5, 23, 41 y 48, con `block_size=8` y soporte de arboles de ramificacion) y DSpark MTP (Multi-Token Prediction con 3 capas y estado RNN Markov, arranque en frio de 0,43 s). Ambos se pueden alternar con un flag del motor Inferrax. La model card tambien reporta una fidelidad cruzada entre motores de 0,00235 Mean KLD en FP16 y 0,00548 en INT8 frente a `mlx_vlm 0.8.3` sobre 64 pasos de vocabulario completo, con 100,0 % de coincidencia Top-1 y 30/30 de paridad bit-exact en modos ordinario, DSpark y DFlash2 en arbol.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (los idiomas no estan documentados; los ejemplos de la model card estan en ingles).
- Modo de razonamiento con presupuesto configurable (`--thinking high` en el CLI de chat).
- Decodificacion especulativa con dos drafters intercambiables (DFlash2 y DSpark MTP), con soporte de decodificacion en arbol ramificado.
- Longitud de contexto configurable hasta 131k tokens.
- Cache de prefijos persistente en SSD (`--prefix-cache-disk-size 32g`), util para agentes que reenvian el mismo system prompt.
- Integracion con CLIs de agentes mediante los lanzadores de Inferrax: Claude, OpenCode, Codex, Xerxes y Hermes.
- Servidor con API compatible con `/v1/chat/completions`, lo que permite conectarlo a clientes existentes del ecosistema OpenAI.
- Capacidad de tool calling / function calling: no documentada explicitamente en la informacion disponible.

## Casos de uso

- Asistente local en Apple Silicon: el modelo corre en Macs de 16 GiB con `--expert-cap 8g` y `--kv-cache int8` a 24,4-25,5 tok/s con 9,4-10,0 GiB de pico, suficiente para un asistente de chat en portatil sin swap.
- Agente de programacion en terminal: los lanzadores `inferrax launch claude|opencode|codex` conectan el modelo a CLIs de agentes con 131k de contexto y cache de prefijos en disco, lo que reduce el coste de reenviar prompts de sistema largos en sesiones multi-turno.
- Generacion de codigo en pipelines locales: el servidor expone `/v1/chat/completions`, por lo que puede integrarse en scripts de autocompletado, revision de diffs o generacion de tests en maquinas de desarrollo sin GPU NVIDIA.
- Chat interactivo con razonamiento controlado: `inferrax chat --thinking high` permite forzar un presupuesto de razonamiento mayor en tareas de matematicas o analisis, y desactivarlo en tareas simples para maximizar tok/s.
- Resumen y analisis de documentos largos: con 16K de contexto y TTFT de 5,12-5,55 s en M5 Max, el modelo procesa documentos extensos en una sola pasada con un pico de 17,0-19,0 GiB.
- Servidor de inferencia privado: al ser Apache 2.0 y de despliegue local en macOS, sirve para entornos con requisitos de privacidad donde no se puede enviar texto a APIs externas.
- Evaluacion de tecnica de especulacion: el repositorio incluye dos drafters (DFlash2 y DSpark) con paridad bit-exact documentada, lo que lo convierte en una base para comparar estrategias de speculative decoding en Metal.

## Benchmarks y rendimiento

Datos de la model card, medidos en Apple M5 Max (GPU de 40 nucleos, CPU de 18 nucleos, 64 GiB de memoria unificada, macOS 27.3, Metal 4.1 NAX), build release, decodificacion greedy, memoria pico `phys_footprint` de Mach y 0 B de swap.

| Metrica | Inkling-2-Mini-rax (Inferrax) | Apple MLX | LM Studio |
|---|---|---|---|
| Decodificacion corta (128 / 512 tok) | 207,0 tok/s (DFlash2) / 148,1 tok/s (DSpark MTP a 512 tok) | no disponible en el fragmento | no disponible en el fragmento |
| Decodificacion a 16K | 150,0 tok/s | no disponible en el fragmento | no disponible en el fragmento |
| TTFT a 16K | 5,12-5,55 s | 11,51 s | 21,16 s |
| RAM pico a 16K | 17,0-19,0 GiB | 46,0 GiB | no disponible en el fragmento |
| Arranque en frio (DSpark MTP) | 0,43 s | no disponible en el fragmento | no disponible en el fragmento |
| Modo 16 GiB (`--expert-cap 8g`) | 24,4-25,5 tok/s, 9,4-10,0 GiB pico, 0 B swap | no disponible en el fragmento | no disponible en el fragmento |

Relativos destacados por el autor: 4,76x frente a Apple MLX y 3,58x frente a LM Studio en decodificacion corta; 4,0x mas rapido en prefill a 16K y 2,6x menos memoria que Apple MLX a 16K.

Fidelidad cruzada frente a `mlx_vlm 0.8.3` sobre 64 pasos de vocabulario completo:

| Metrica | FP16 | INT8 |
|---|---|---|
| Mean KLD | 0,00235 | 0,00548 |
| Top-1 match | 100,0 % | 100,0 % |
| Paridad bit-exact (ordinary / DSpark / arbol DFlash2) | 30/30 | 30/30 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Plataforma soportada: Apple Silicon (Metal). El motor Inferrax se compila con `cargo build --release --locked` en macOS.
- Mac de 16 GiB (M1-M5): flags `--expert-cap 8g --no-draft --kv-cache int8 --cc 1`, pico de 9,4-10,0 GiB, 24,4-25,5 tok/s, 0 B de swap.
- Mac de 24-36 GiB (Pro / Max): flags `--expert-cap 16g --kv-cache int8 --max-model-len 131k` con DFlash2 o DSpark, pico de 16,0-18,0 GiB.
- Mac de 48-128 GiB (Max / Ultra): flags `--expert-cap 16g --draft-format mxfp8 --max-model-len 131k` con KV en FP16, pico de 17,0-19,0 GiB y 207 tok/s.
- Referencia de rendimiento: Apple M5 Max, 40-core GPU, 18-core CPU, 64 GiB.
- Opciones de despliegue: `inferrax serve` (servidor local con API `/v1/chat/completions`, cache de prefijos en SSD) e `inferrax chat` (chat interactivo en terminal). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- VRAM estimada en GPU NVIDIA: no disponible (el checkpoint esta empaquetado en `.rax` y el motor documentado es Metal; el tag `nvfp4`/`mxfp8` indica precision, no soporte de despliegue en CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / formato | Rendimiento documentado |
|---|---|---|---|---|---|
| Inkling-2-Mini-rax (Inferrax) | no disponible (24 capas fisicas looped 3x, hidden 2304, vocab 201.024) | 131k configurable | Apache 2.0 | Inferrax `.rax` v1 en Metal | 207 tok/s corto, 150 tok/s a 16K en M5 Max |
| Apple MLX (`mlx_vlm 0.8.3`, mismo checkpoint) | no disponible | no disponible | no disponible | MLX | 11,51 s TTFT a 16K, 46,0 GiB RAM a 16K |
| LM Studio (mismo checkpoint) | no disponible | no disponible | no disponible | LM Studio | 21,16 s TTFT a 16K |

No se dispone de informacion sobre modelos alternativos de la misma categoria (mismo tamano o arquitectura MoE looped) en la informacion proporcionada, por lo que la comparativa se limita a los motores de inferencia evaluados por el propio autor sobre el mismo checkpoint.

## Limitaciones y advertencias

- No se han publicado datos sobre idiomas soportados, sesgos o composicion del dataset de entrenamiento.
- El riesgo de alucinacion es el habitual en modelos de generacion de texto de este tipo, pero no hay evaluaciones publicadas en la informacion disponible.
- El repositorio esta disenado para Apple Silicon y el motor Inferrax sobre Metal; no se documenta soporte para CUDA, ROCm u otras plataformas. En GPU NVIDIA no se puede desplegar con el stack documentado.
- La libreria `inferrax` es necesaria para cargar el formato `.rax` v1; el checkpoint no esta en safetensors salvo el MTP (`mtp.safetensors`), lo que limita el uso con vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan obligaciones adicionales ni restricciones especificas de uso en la model card.
- Existe riesgo de que el proyecto reclame el repositorio como privado (se menciona en la guia `export HF_TOKEN`), lo que requeriria autenticacion para descargar.
- No se han publicado benchmarks academicos ni evaluaciones de calidad de generacion, solo rendimiento de inferencia y fidelidad numerica frente a MLX.
- El modo `--expert-cap 8g` en Macs de 16 GiB reduce el contexto maximo recomendado a 32k y desactiva el drafter, con throughput de 24,4-25,5 tok/s.

## Enlaces

- Hugging Face: https://huggingface.co/Inferrax/Inkling-2-Mini-rax
- Repositorio de inferencia: https://github.com/erfanzar/inferrax
- Logo: https://huggingface.co/Inferrax/Inkling-2-Mini-rax/resolve/main/assets/logo-dark.png
- GIF de benchmarks: https://huggingface.co/Inferrax/Inkling-2-Mini-rax/resolve/main/assets/bench-inkling2.gif
- Grafica de benchmarks: https://huggingface.co/Inferrax/Inkling-2-Mini-rax/resolve/main/assets/bench-inkling2-dark.png
