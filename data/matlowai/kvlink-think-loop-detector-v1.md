# MATLOWAI/kvlink-think-loop-detector-v1

## Resumen
KVDeck Think-Loop Micro-Detector v1 es un micomodelo de 1.345 parámetros desarrollado por MATLOWAI que detecta espirales de razonamiento ("think-loops") en modelos de razonamiento durante la decodificación. No es un generador de texto: es un sensor externo que observa los IDs de token y los top-20 logprobs de la corriente de pensamiento y decide cuándo cerrar la etiqueta think para evitar cadenas improductivas que agotan la ventana de contexto.

El problema que resuelve es específico: los modelos de razonamiento modernos rara vez repiten literalmente, sino que caen en "espirales de duda" de alta diversidad léxica que consumen más de 65.000 tokens y terminan en respuestas vacías o timeouts. El detector consume 5,25 KiB en disco, requiere 0 FLOPs de GPU y opera a 4,15 microsegundos por token, integrándose con cualquier motor de inferencia compatible con la API de OpenAI.

Su relevancia actual está vinculada al ecosistema KVDeck (antes denominado KVLink), un conjunto de optimizaciones de decodificación para Qwen4-35B-A3B sin fine-tuning de los pesos base. Esta versión v1 es una investigación en fase alpha publicada bajo Apache-2.0, con una variante opcional `v1.1-preview` especializada en Python.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas (24 → 32 → 16 → 1) con guard determinista de verbatim como fallback |
| Parámetros totales | 1.345 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica al detector; observa ventanas de 24 tokens y bloques de 256 tokens |
| Tipos de cuantización | No disponible (el peso es de 5,25 KiB en punto flotante empaquetado en safetensors) |
| Idiomas soportados | No disponible (opera sobre IDs enteros y logprobs, es agnóstico al idioma) |
| Licencia | Apache-2.0 (el proyecto KVDeck declara Apache-2.0 / MIT) |
| Formato de pesos | safetensors (6.628 B) y JSON EMN; implementación de referencia en Python stdlib y Rust sin crates externos |

## Arquitectura y entrenamiento
El detector combina dos mecanismos. Por un lado, un guard determinista de verbatim que actúa como fallback cuando no hay logprobs disponibles o el token actual es igual o posterior a 24.576, detectando repeticiones exactas. Por otro, una red MLP de tres capas (24 → 32 → 16 → 1) que consume 24 características de rolling hash sobre los IDs de token y los top-20 logprobs, y decide mediante una regla de 12 activaciones consecutivas (streak de 12) si se confirma la espiral.

La innovación técnica clave es la señal de inversión que el autor reporta tras analizar más de 140 trayectorias de Qwen4-35B-A3B: en los espirales reales la diversidad léxica superficial aumenta, pero la entropía de logits colapsa (H_top20 baja hacia 0,03 y la probabilidad top-1 se ancla cerca de 0,99, con Jaccard por bloques de 256 tokens en aumento). El MLP explota esa combinación de 24 características para separar espirales reales de cadenas productivas. El autor no detalla el dataset de entrenamiento, la composición ni si se empleó RLHF o DPO.

## Capacidades
- Detección de espirales de razonamiento no verbatim en corrientes de tokens de modelos con etiquetas think.
- Observación pasiva de IDs de token y top-20 logprobs; no modifica pesos ni KV cache (el autor reporta Base-KV KL = 0,000000).
- Cierre controlado de la etiqueta think mediante el modo `nudge_close_think` cuando se confirma la espiral.
- Fallback determinista por verbatim cuando no hay logprobs o tras superar 24.576 tokens.
- Integración mediante proxy Python contra servidores compatibles con OpenAI (vLLM, SGLang, llama-server, Flare).
- Implementación en Python stdlib (0 dependencias) y Rust sin crates externos.
- Variante opcional `v1.1-preview` con una cabeza Python más específica.

## Casos de uso
- Guardia de decodificación en despliegues de Qwen4-35B-A3B: el proxy se coloca delante de vLLM o SGLang y observa el stream; cuando confirma espiral cierra la etiqueta think y evita el timeout con respuesta vacía, algo especialmente relevante en configuraciones con presupuestos altos de 64k o 256k tokens.
- Atención al cliente con razonamiento largo: agentes que razonan durante miles de tokens antes de responder pueden quedar atrapados; el detector corta solo si detecta la espiral, manteniendo intactas las cadenas productivas (el autor reporta 145/145 y 171/171 aciertos en trayectorias correctas).
- Pipeline de CI/CD para evaluación de modelos: el detector actúa como instrumento de telemetría (registra triggered, trigger_source, trigger_token y peak_prob) para medir la tasa de espirales por versión de modelo o por prompt, sin coste de GPU adicional.
- Inferencia en entornos sin GPU: la ruta "zero-dep" del detector puede ejecutarse en CPU contra cualquier endpoint compatible con OpenAI, útil en gateways o routers.
- Ahorro de coste en proveedores de API: al residir como proxy delante del endpoint, permite abortar cadenas improductivas antes de facturar el resto de tokens (el autor reporta reducciones de entre 27,6k y 40,0k tokens desperdiciados en los casos rescatados).
- Investigación sobre comportamiento de razonamiento: al exponer features y probabilidad por token permite analizar la dinámica de logits de un modelo de razonamiento de forma externa y sin tocar sus pesos.
- Integración nativa en Flare/Helios: el repositorio incluye una referencia en Rust que puede embeberse en motores propios con un coste declarado de 4,15 microsegundos por token.

## Benchmarks y rendimiento
Los datos reportados por el autor en la model card son los siguientes (no hay comparativas frente a otros detectores):

| Métrica | Resultado reportado |
|---|---|
| Falsos positivos en trayectorias correctas (Flare) | 0 sobre 145/145 |
| Falsos positivos en Flare + llama.cpp zero-shot | 0 sobre 171/171 (incluye trazas correctas de 58,4k tokens) |
| Tasa de timeouts vacíos en 64k OOD (antes → después) | 4/28 → 0/28 |
| Ahorro en espirales rescatadas | 2,50×–2,57× más rápido, con −27,6k a −40,0k tokens |
| Coste por token del detector | 4,15 µs/token |
| Colapso verbatim de 24-gramas en 140+ trayectorias | 0 % |
| Deriva de KV cache (`Base-KV KL`) | 0,000000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; este modelo no es evaluable con esas métricas porque no genera texto.

## Requisitos de hardware
- VRAM para inferencia: 0 bytes de GPU (el detector tiene 1.345 parámetros y 5,25 KiB en disco; se ejecuta en CPU).
- GPU recomendadas para el modelo vigilado: RTX PRO 6000 96 GiB o RTX 5090 32 GiB en SM120 Blackwell (ruta verificada por el autor con `jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202` o `nvidia/Qwen4-35B-A3B-NVFP4`); H100 80 GiB o H200 141 GiB con `Qwen/Qwen4-35B-A3B-FP8`; GGUF de 4 bits en 4090, 3090, L40S o T4 mediante llama.cpp.
- Cabe en cualquier GPU consumer para el propio detector, ya que no ejecuta cómputo en GPU.
- Opciones de despliegue: proxy Python contra endpoints OpenAI-compatible (vLLM, SGLang, llama-server, Flare), biblioteca embebida en Rust sin crates externos, ejecución standalone vía `verify_package.py`, y un espacio ZeroGPU (Olmicro Playground).
- Latencia y throughput: 4,15 microsegundos por token añadidos por el detector; el rendimiento del modelo vigilado no se modifica (el autor reporta KL = 0,000000 sobre KV cache).

## Comparativa con modelos similares

| Aspecto | KVDeck Think-Loop v1 | Guards basados en n-gramas | Detección por heurísticas de logprobs |
|---|---|---|---|
| Parámetros | 1.345 | No aplica | No aplica |
| Coste por token | 4,15 µs/token, 0 FLOPs GPU | Muy bajo | Bajo |
| Detección de espirales no verbatim | Sí (según autor, 0 % verbatim en 140+ trazas) | No (el colapso verbatim fue 0 %) | Parcial |
| Falsos positivos declarados | 0/145 y 0/171 en trayectorias correctas | No disponible | No disponible |
| Formato y licencia | safetensors, Apache-2.0 | Variable | Variable |

No se ha identificado un detector comparable publicado en la información disponible más allá de las heurísticas descritas por el propio autor.

## Limitaciones y advertencias
- Estado "alpha / research preview": el propio autor lo etiqueta como borrador de investigación, no como componente listo para producción.
- Verificación de hardware limitada: el autor confirma pruebas únicamente en SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB); el resto de GPUs (Hopper, Ada, Ampere, T4) se marca como "community-testable / unverified".
- Uso de FP8 desaconsejado en GPUs de 24 GB (4090) y 48 GB (L40S) por el tamaño del modelo vigilado, según la propia model card.
- El detector depende de top-20 logprobs del motor de inferencia; si estos no están disponibles, cae al fallback determinista de verbatim, que puede ser menos sensible a espirales no verbatim.
- Las métricas declaradas (0 falsos positivos, 0/28 timeouts, ahorros de 27,6k–40,0k tokens) proceden exclusivamente del autor y no se han contrastado con evaluaciones independientes.
- Especialización por familia de checkpoints: probado sobre Qwen4-35B-A3B y variantes; su comportamiento en otros modelos de razonamiento no está documentado.
- Sin datos sobre sesgos, idiomas ni dataset de entrenamiento; el detector es agnóstico al texto pero su calibración se ha hecho sobre trazas de una familia concreta.
- El nombre original KVLink se renombró a KVDeck para evitar colisión con Yang et al. (NeurIPS 2025, arXiv:2502.16002); verifica la versión vigente antes de integrar.
- Licencia Apache-2.0 en el repo y Apache-2.0 / MIT en el proyecto KVDeck: confirma la compatibilidad antes de redistribuir en productos comerciales.

## Enlaces
- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Paper referenciado en los tags: https://arxiv.org/abs/2502.16002
- Checkpoint FLARE base citado: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Checkpoint NVFP4 citado: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Checkpoint FP8 citado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF citado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Demo: https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Vídeo demo: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b/resolve/main/assets/kvlink_archmage_launch_1080p.mp4
