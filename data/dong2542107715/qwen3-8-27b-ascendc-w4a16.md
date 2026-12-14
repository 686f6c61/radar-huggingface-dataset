# dong2542107715/Qwen3.8-27B-AscendC-W4A16

## Resumen

Qwen3.8-27B-AscendC-W4A16 es un paquete de pesos cuantizados en 4 bits del modelo Qwen3.8-27B (arquitectura Qwen3.5 híbrida Gated DeltaNet, 27,78 B parámetros), reempaquetado por el usuario dong2542107715 para su uso exclusivo con un motor de inferencia experimental propio sobre Ascend 310B (OrangePi AI Pro 20T). No es un formato estándar: ni AWQ, ni GPTQ, ni GGUF, ni bitsandbytes; la disposición de los pesos está ligada a los kernels AscendC del repositorio del autor.

El modelo base combina 48 capas de Gated DeltaNet (atención lineal) con 16 capas de atención completa, hidden size 5120, FFN 17408 y vocabulario de 248320 tokens. Los pesos ocupan aproximadamente 16,9 GB tras la cuantización W4A16 con group_size 32 asimétrica, y el repositorio de Hugging Face suma 17,7 GB repartidos en 1670 ficheros binarios.

Su relevancia es acotada: demuestra que un modelo de 27,8 B puede ejecutarse en un SoC Ascend 310B con 20 TOPS y un solo AI Core, a costa de una velocidad muy baja (0,069 tok/s en la versión inicial, hasta 0,28 tok/s con la optimización Axpy-N). Es un artefacto de investigación de nicho, no un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa; hidden 5120, FFN 17408, vocab 248320 |
| Parámetros totales | 27,78 B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16, group_size 32 asimétrica (int4 pesos + fp16 scale y scale·zero_point); pesos no lineales en fp16 |
| Idiomas soportados | zh, en (texto; sin torres de visión ni audio) |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud en los pesos upstream) |
| Formato de pesos | Binario propietario `.w4.bin` / `.s.bin` / `.sz.bin` / `.f16.bin`, con índice `meta.txt`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida Qwen3.5 con Gated DeltaNet: 48 capas de atención lineal (GDN) intercaladas con 16 capas de atención completa. Cada capa GDN incluye `in_proj_qkv` (10240×5120), `in_proj_z` (6144×5120), `in_proj_a` y `in_proj_b`, `conv1d` de kernel 4, parámetros `A_log` y `dt_bias`, una RMSNormGated y `out_proj`. Las capas de atención completa usan `q_proj` (12288×5120, con q y gate intercalados por cabeza), `k_proj` y `v_proj` (1024×5120) y `o_proj` (5120×6144). El MLP es estándar SwiGLU con `gate_proj`, `up_proj` y `down_proj`.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO: la model card solo describe el proceso de reempaquetado y cuantización. La innovación técnica destacable de este repositorio es el formato de pesos "phase-interleaved": cada palabra de 16 bits almacena cuatro nibbles correspondientes a posiciones separadas K/4, lo que permite al kernel Axpy-N vectorizar a lo largo de N sin árbol de reducción. Además, las capas `Qwen3_5RMSNorm` se almacenan como peso efectivo `1 + w` (corrección 1-centered aplicada en la conversión), mientras que `RMSNormGated` mantiene el valor original.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y conversación multi-turno (capacidad heredada del modelo base; no verificada en este paquete).
- Capacidad de código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a zh y en según los metadatos.
- Sin torres de visión ni audio; sin módulo MTP (multi-token prediction).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre inferencia de LLM en SoC Ascend: el paquete permite reproducir los experimentos de cuantización W4A16 y kernels AscendC del autor sobre OrangePi AI Pro 20T, con resultados medibles de prefill y decode.
- Validación de kernels GEMV vectorizados: la disposición "phase-interleaved" y el layout AX sirven como banco de pruebas para desarrollar kernels Axpy-N sin árbol de reducción en Ascend 310B.
- Demostración educativa de cuantización asimétrica group-32: el repositorio documenta de forma explícita la fórmula de desquantización y la corrección 1-centered de RMSNorm, útil para formación técnica.
- Benchmark de latencia en dispositivos de borde: permite medir el suelo físico de memoria (15,73 GB/token a 10,2 GB/s) y comparar estrategias de prefill por lotes de 32 tokens.
- Prototipado offline de prompts en chino e inglés: con 0,069–0,28 tok/s, es viable para generar respuestas cortas en escenarios no interactivos (por ejemplo, generación nocturna de resúmenes).
- Verificación de correcciones numéricas: el script `fix_norm_centering.py` y las pruebas de consistencia bit a bit permiten auditar el impacto de la corrección 1-centered en la salida del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de latencia y consistencia en Ascend 310B (OrangePi AI Pro 20T, CANN 8.0.0, un AI Core):

| Escenario | Antes | Después | Aceleración | Consistencia |
|---|---|---|---|---|
| Prefill (17 tokens) | 212,8 s (12,52 s/token) | 37,1 s (2,18 s/token) | 5,7x | tokens idénticos a la línea base |
| Decode (gen2 por defecto) | 14,28 s/token | 12,6 s/token | 1,1x | bit a bit |
| Decode (layout AX, `ENG27_LAYOUT=axpy`) | 14,28 s/token | 3,60 s/token | 4,0x | tokens idénticos a la línea base |

Otros datos medidos: carga de pesos en ~84 s para 16,9 GB; decode inicial de 0,069 tok/s (14,5 s/token); suelo físico de 1,54 s/token (0,65 tok/s) limitado por ancho de banda de 10,2 GB/s. La corrección semántica se verificó con dos prompts: "The capital of France is" → "Paris" y "你好，请用一句话介绍你自己" → "你好，我是通义千问…".

## Requisitos de hardware

- VRAM/RAM estimada: ~16,9 GB de pesos en el formato W4A16; se requiere memoria contigua suficiente para cargar los 1670 ficheros y los buffers de activación en fp16.
- GPU recomendadas: no aplica; el paquete está diseñado exclusivamente para Ascend 310B (OrangePi AI Pro 20T, 20 TOPS, CANN 8.0.0).
- GPU de consumo: no es ejecutable en GPUs NVIDIA/AMD con frameworks estándar, al no ser un formato compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Opciones de despliegue: únicamente el motor `qwen38-ascendc` del autor (repositorio GitHub), con `ENG27_GEN=8 ./src/out/bin/qwen38_ops_test engine_27b` en placa.
- Latencia y throughput: decode de 3,60 s/token con layout AX (≈0,28 tok/s) y 12,6 s/token con el layout por defecto; prefill de 2,18 s/token; carga inicial de ~84 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-AscendC-W4A16 (este) | 27,78 B | no disponible | Apache-2.0 | Hugging Face (repo del autor) | Binario propietario AscendC |
| Qwen3.8-27B original (AWQ INT4) | 27,78 B | no disponible | Apache-2.0 | Hugging Face (upstream) | compressed-tensors `pack-quantized` |
| Qwen3.5-27B (arquitectura base) | ~27 B | no disponible | Apache-2.0 | Hugging Face | safetensors / AWQ / GGUF (según distribución) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Formato no portable: los pesos solo son cargables por el motor AscendC del autor; cualquier otro framework fallará al interpretar los ficheros `.w4.bin`.
- Throughput muy bajo: 0,069 tok/s en la configuración inicial y 0,28 tok/s con layout AX; inviable para interacción en tiempo real.
- Sin MTP ni torres multimodales: no hay visión, audio ni decodificación especulativa.
- Precisión numérica: activaciones en fp16 frente a entrenamiento en bf16; los logits coinciden con una referencia fp32 independiente hasta 1e-2.
- Re-cuantización de `embed_tokens` y `lm_head` a 4 bits con error declarado de 0,0000–0,0002.
- Riesgo de salida corrupta si no se aplica la corrección 1-centered de RMSNorm (el autor advierte que la salida sería "乱码").
- Sesgos y alucinaciones: no documentados en la información disponible; deben asumirse los del modelo base Qwen3.8-27B.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige incluir el aviso de copyright, la copia de la licencia y declarar los cambios realizados; el repositorio declara cumplir estas obligaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dong2542107715/Qwen3.8-27B-AscendC-W4A16
- Motor y código de conversión: https://github.com/dong-12345/qwen38-27B-ascendc
- Documentación de reproducción: `docs/优化总结与复现.md` dentro del repositorio anterior
- Model card de referencia: `docs/MODEL_CARD_HF.md` dentro del repositorio anterior
