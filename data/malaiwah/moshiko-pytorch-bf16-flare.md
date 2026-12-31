# malaiwah/moshiko-pytorch-bf16-FLARE

## Resumen

`malaiwah/moshiko-pytorch-bf16-FLARE` es un paquete de núcleos de ejecución (runtime cores) del framework Hyperflare (`flare`) preparados a partir del modelo de diálogo de voz en tiempo real Kyutai Moshi 7B (`kyutai/moshiko-pytorch-bf16`). Lo publica el usuario `malaiwah` y su propósito no es reentrenar Moshi, sino exportar sus pesos y grafos de cómputo a un formato estático (CUDA graphs y `CoreStorage`) para servir conversaciones de voz dúplex a trompicones de 80 ms.

El modelo subyacente combina el códec neural Mimi a 24 kHz, un Transformer temporal de 32 capas y 4.096 dimensiones y un `DepFormer` de 6 capas y 1.024 dimensiones que se desenrolla en 8 pasos por frame, con un anillo de retardo acústico de 17 flujos. El paquete ofrece dos ramas: `gb202` en BF16 completo (15,00 GiB de pesos, 19,12 GiB de VRAM residente) y `gb202-compact` en MXFP8 con bloques escalados (8,70 GiB de pesos, 13,41 GiB de VRAM residente), dirigidas a GPU SM120 como la RTX 5090 o la RTX PRO 6000 Blackwell.

Su relevancia ahora mismo es práctica: permite ejecutar un modelo de voz dúplex real de 7B en GPU de consumo de 16 GB con una latencia medida de 22,05 ms por frame de 80 ms (3,6 veces tiempo real). Es la primera exportación de este tipo para Moshi publicada con firma Ed25519 y paridad numérica verificada frente a la implementación PyTorch original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer temporal de 32 capas / 4.096 dims + códec neural Mimi (SEANet 1D/transposed-1D causal con buffers de solapamiento, encoder/decoder de 8 capas y 512 dims, 8 codebooks SplitRVQ) + `DepFormer` de 6 capas y 1.024 dims con pesos por paso, desenrollado en 8 pasos |
| Parámetros totales | 7,7B (Kyutai Moshi 7B) |
| Parámetros activos | no disponible (no es MoE; el `DepFormer` activa pesos distintos por paso, pero no se publica el desglose) |
| Longitud de contexto | 3.008 frames = 240,6 s a 12,5 Hz (`--kv-cache-limit 3008`) |
| Tipos de cuantización | BF16 completo (rama `gb202`), MXFP8 blockscaled `b12x` solo en el Transformer temporal (rama `gb202-compact` / `gb202-mxfp8`); `DepFormer`, embeddings y Mimi se mantienen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | `model.safetensors`, `weights/misc.safetensors`, `deployments/gb202-tp1/rank-0/*`, `publisher.json` (firma Ed25519) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un sistema de diálogo hablado dúplex: el códec Mimi convierte audio a 24 kHz en tokens discretos (8 codebooks SplitRVQ, 12,5 Hz), el Transformer temporal de 32 capas y 4.096 dimensiones modela el flujo de texto de monólogo interno y audio, y el `DepFormer` predice secuencialmente los 8 pasos de codebooks por frame con pesos específicos de cada paso. Sobre eso, un anillo de retardo acústico de 17 flujos sincroniza la entrada del usuario y la salida del asistente.

El paquete de `malaiwah` no entrena nada nuevo: congela ese grafo en 7 CUDA graphs estáticos (`init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_64`, `decode_1`) a partir del snapshot BF16 fijado a la revisión `2bfc9ae6e89079a5cc7ed2a68436010d91a3d289`. Cada paso de decodificación emite 1.920 muestras PCM float32 a 24 kHz (80 ms). La innovación de la exportación es el empaquetado `CoreStorage` con verificación de firma Ed25519 y paridad numérica: en 6 frames consecutivos de 80 ms se reporta un 100 % de tokens Mimi RVQ idénticos bit a bit, similitud coseno superior a 0,99999 (máx. abs. 2,86e-4) en el PCM decodificado y un 100 % de tokens de texto y audio (greedy) idénticos al original. No se proporciona información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de audio hablado a audio (pipeline `audio-to-audio`) en flujo continuo dúplex a 24 kHz.
- Diálogo de voz bidireccional en tiempo real con interrupción del usuario (menciona 0,0 ms de fuga de audio tras barge-in en el gateway WebSocket).
- Monólogo interno de texto: el modelo emite tokens de texto internos junto al audio del asistente, con paridad bit a bit en decodificación greedy.
- Gestión de contexto conversacional de 240,6 s (3.008 frames a 12,5 Hz).
- Servicio mediante API HTTP compatible con rutas `/v1/audio/voices` y `/v1/audio/speech` (audio registrado en WAV hasta 15 s; respuesta en WAV o PCM por SSE en chunks de 80 ms).
- Gateway WebSocket `/api/chat` de Kyutai con Opus o PCM a 24 kHz.
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- No se declaran tool calling, agentes, visión ni matemáticas o código.

## Casos de uso

- Atención telefónica con agente de voz en tiempo real: el modelo gestiona el turno de palabra en dúplex con respuesta de 22,05 ms por frame a partir de una entrada de 15 s, y mantiene conversaciones de hasta 240,6 s de contexto sin reiniciar el anillo KV.
- Sustitución de TTS en IVR de voz: el flujo `/v1/audio/voices` registra la pregunta del usuario y `/v1/audio/speech` devuelve WAV de 24 kHz, lo que encaja en centralitas existentes que consumen audio mono.
- Prototipado de interfaces conversacionales en una solo GPU de 16 GB (RTX 5070 Ti o RTX 5080): la rama `gb202-compact` con MXFP8 ocupa 13,41 GiB y deja margen para el gateway y el sistema.
- Evaluación de modelos de voz dúplex en laboratorio: las 7 CUDA graphs y el límite de KV configurable permiten medir TTFT y RTF de forma reproducible; el autor reporta TTFT de 61,80 ms y RTF 0,2990 en RTX PRO 6000 Blackwell.
- Integración en aplicaciones WebSocket con barge-in: el gateway Opus/PCM a 24 kHz reporta 64,68 ms de TTFT en Opus y 0,0 ms de fuga de audio tras interrupción, apto para voz interactiva con corte del usuario.
- Investigación sobre codecs neurales y monólogos internos: el paquete conserva el `DepFormer` en BF16 y los 8 codebooks Mimi, de modo que se pueden inspeccionar los tokens RVQ y el texto de monólogo sin perder fidelidad numérica.
- Evaluación de cuantización MXFP8 en modelos de audio: la diferencia entre `gb202` y `gb202-compact` (15,00 frente a 8,70 GiB de pesos) permite comparar fidelidad y latencia de ambas ramas sobre el mismo grafo.

## Benchmarks y rendimiento

| Métrica (RTX PRO 6000 Blackwell, CUDA 13.2) | `gb202-compact` (MXFP8) | `gb202` (BF16) |
|---|---|---|
| VRAM residente | 13,41 GiB | 19,12 GiB |
| Pesos almacenados | 8,70 GiB | 15,00 GiB |
| Contexto con KV limit 3.008 | 240,6 s | 240,6 s |
| Registro de prompt en `/v1/audio/voices` | 7,48 ms | no disponible |
| TTFT de PCM SSE (chunk de 80 ms) | 61,80 ms | no disponible |
| Media por frame de 80 ms | 22,05 ms (p95 22,08 ms) | no disponible |
| Factor de tiempo real / RTF | 3,6x / 0,2990 | no disponible |
| TTFT del gateway WebSocket Opus / PCM16 | 64,68 ms / 61,99 ms | no disponible |
| Fuga de audio tras barge-in | 0,0 ms | no disponible |

Paridad numérica frente a la implementación PyTorch original en 6 frames consecutivos de 80 ms: 100 % de tokens Mimi RVQ idénticos bit a bit, similitud coseno superior a 0,99999 (máx. abs. 2,86e-4) en PCM float32 y 100 % de tokens de texto de monólogo interno y de audio del asistente idénticos en decodificación greedy.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: 19,12 GiB para la rama BF16 (`gb202`) y 13,41 GiB para la rama MXFP8 (`gb202-compact`), con `--kv-cache-limit 3008` (contexto de 240,6 s).
- GPU objetivo: SM120, es decir, RTX 5090 32 GB, RTX PRO 6000 Blackwell 96 GB, y en la rama compacta también RTX 5070 Ti 16 GB y RTX 5080 16 GB.
- Cabe en GPU de consumo a partir de 16 GB exclusivamente con `gb202-compact`; las GPU A100 y H100 no figura en los objetivos declarados (el paquete está firmado para `gb202-tp1`).
- Despliegue: framework `flare` de Hyperflare (`NVIDIA/hyperflare-inference`), con `flare download` y `flare run --filename model.safetensors --kv-cache-limit 3008`, y servidor HTTP con rutas `/v1/audio/voices` y `/v1/audio/speech`.
- Throughput y latencia: 22,05 ms por frame de 80 ms en MXFP8 (3,6 veces tiempo real, RTF 0,2990) y TTFT de 61,80 ms; los datos de la rama BF16 no se detallan en la información disponible (el texto aparece cortado).
- Lo que no se declara: soporte de llama.cpp, Ollama, vLLM o TGI, y consumo de VRAM con otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `malaiwah/moshiko-pytorch-bf16-FLARE` (`gb202-compact`) | 7,7B | 240,6 s (3.008 frames) | MXFP8 + BF16 parcial | cc-by-4.0 | HF, runtime `flare` SM120 |
| `malaiwah/moshiko-pytorch-bf16-FLARE` (`gb202`) | 7,7B | 240,6 s | BF16 | cc-by-4.0 | HF, runtime `flare` SM120 |
| `kyutai/moshiko-pytorch-bf16` (base) | 7,7B | 240,6 s | BF16 | no disponible en la información disponible | HF, PyTorch |
| `malaiwah/MiniCPM-o-5_5-FLARE` | no disponible | no disponible | no disponible | no disponible | HF, runtime `flare` |
| `minicpm5-15b-a2.5b` (receta MoE) | 15B / 2,5B activos (según el nombre) | no disponible | no disponible | no disponible | receta en repositorio con PR |

Los parámetros y contextos de las alternativas se han tomado solo de los enlaces citados en la model card; no se dispone de mediciones comparativas de ambos modelos en el mismo hardware más allá de la referencia al benchmark de 6 motores en el PR 922.

## Limitaciones y advertencias

- Requiere GPU SM120 (Blackwell); no se declara compatibilidad con A100, H100 ni GPU anteriores.
- El paquete está sujeto a firma Ed25519 y a la reivindicación del espacio de nombres `malaiwah` (huella de clave `a27fb5f0ad61e2016e0ff4d78c4952ceaae655a77a950c1f6cf7de50e257a2f1`), lo que añade un paso de confianza en el primer uso.
- Licencia cc-by-4.0: permite uso comercial con atribución; no se detallan términos adicionales de Kyutai ni de los pesos originales.
- El contexto máximo efectivo es de 240,6 s a 12,5 Hz; las conversaciones más largas requieren recorte o gestión externa de estado.
- No se declaran idiomas soportados, por lo que el comportamiento en castellano u otras lenguas no está verificado por el autor.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; no hay certificaciones de seguridad ni de sesgo.
- La paridad numérica publicada cubre solo 6 frames consecutivos de 80 ms y decodificación greedy; no se reporta evaluación en muestreo estocástico ni en sesiones largas.
- La model card está truncada en la sección de rendimiento BF16, de modo que las cifras de la rama `gb202` (latencia, TTFT) no están disponibles.
- La etiqueta de cuantización MXFP8 afecta solo al Transformer temporal; el resto del grafo y del códec permanece en BF16, lo que limita el ahorro de VRAM adicional.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/moshiko-pytorch-bf16-FLARE
- Modelo base: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Repositorio Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Receta de voz de 24 kHz (PR 3): https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/3
- Receta de clonación de voz MiniCPM-o (PR 2): https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/2
- Combos omni-modales en Blackwell (PR 922): https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/922
- Extensiones multimodales de Hyperflare (PR 1652, PR 1648): https://github.com/NVIDIA/hyperflare-inference/pull/1652 y https://github.com/NVIDIA/hyperflare-inference/pull/1648
- Núcleo compañero: https://huggingface.co/malaiwah/MiniCPM-o-5_5-FLARE
