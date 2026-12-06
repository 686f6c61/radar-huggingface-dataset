# MistVVK/Qwen4-35B-A3B-DFly2

## Resumen

MistVVK/Qwen4-35B-A3B-DFly2 es un paquete de pesos en formato de ejecución `DFY2` v1 con cuantización `Q8_0` del drafter especulativo `shisuiki/Qwen4-35B-A3B-DFly2`, publicado por el usuario MistVVK para el motor de inferencia XeStrata. No es un modelo generativo autónomo, sino un componente de decodificación especulativa que acelera la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B (un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, según la nomenclatura A3B). El drafter emplea una arquitectura Zero-KV con alineación QSA: cuatro capas decodificadoras en bloque paralelo que se apoyan en las capas de atención completa del modelo objetivo en lugar de mantener su propia caché KV.

El paquete contiene 318,87 millones de parámetros distribuidos en 65 tensores y ocupa 338.964.736 bytes (un único fichero `.q8_0.pack`). Comparte los tensores congelados `embed_tokens` y `lm_head` del modelo objetivo y realiza atención cruzada directa sobre las capas QSA de atención completa [27, 31, 35, 39] del target, con un máximo de 2.051 entradas `(K, V)` seleccionadas post-RoPE por capa. Esto elimina la caché KV del drafter (0 bytes por token), lo que reduce la huella de VRAM y el coste de prefill asociado a la decodificación especulativa.

Su relevancia práctica radica en las ganancias de throughput medidas en una AMD Radeon RX 9060 XT (16 GiB): hasta un 80,5% más de velocidad en matemáticas y un 43,2% en código frente a la inferencia sin drafter, con un coste de VRAM de 329,4 MiB para los pesos del drafter. Es, por tanto, una pieza de infraestructura orientada a optimizar el despliegue de Qwen4-35B-A3B en hardware de consumo, no un modelo para usar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo Zero-KV alineado con QSA; 4 capas decodificadoras en bloque paralelo, `block_size = 8`, `gamma = 7`, Q4MTPFusion, corrección secuencial block-gated Q4HiddenStatesCorrection / Q4AttentiveCorrection |
| Parametros totales | 318,87 millones (65 tensores) |
| Parametros activos | no disponible (no es un MoE; es un drafter denso de 4 capas) |
| Longitud de contexto | no disponible de forma explícita; depende del modelo objetivo Qwen4-35B-A3B y del límite de 2.051 entradas KV seleccionadas por capa QSA |
| Tipos de cuantizacion | `Q8_0` (block-32 simétrico, escala FP16 por bloque); normas en `f32`; gates, biases y máscaras residuales en `f32`; `hidden_correction.attention.block_gate.weight` en `bf16` |
| Idiomas soportados | no disponible (heredados del modelo objetivo Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | `DFY2` v1 runtime pack (`.q8_0.pack`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El drafter `DFly2-KV` es un módulo de decodificación especulativa de tipo Zero-KV: en lugar de mantener su propia caché de claves y valores, realiza atención cruzada directa sobre las capas QSA de atención completa del modelo objetivo Qwen4-35B-A3B (capas 27, 31, 35, 39). Cada capa del drafter consume como máximo 2.051 entradas `(K, V)` post-RoPE seleccionadas por capa, lo que da como resultado una caché KV de 0 bytes por token en el drafter. La arquitectura consta de 4 capas decodificadoras en bloque paralelo con `block_size = 8` y `gamma = 7`, e incorpora Q4MTPFusion junto con mecanismos secuenciales block-gated de corrección de estados ocultos (Q4HiddenStatesCorrection) y corrección atencional (Q4AttentiveCorrection). Comparte los tensores congelados `embed_tokens` y `lm_head` del modelo objetivo.

El entrenamiento se realizó sobre el dataset de rollouts `shisuiki/Qwen4-35B-A3B-Rollouts` (Apache 2.0), generado a partir del propio modelo objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica principal es la eliminación de la caché KV del drafter mediante atención cruzada a las capas QSA del target, lo que reduce la huella de memoria y elimina el coste de prefill del drafter (0 ms de overhead de prefill del drafter medido en el escenario `ctx4k`). El empaquetado se realizó con `dfly2_pack.py` de MistVVK/llm-weight-tools (0BSD), plegando las 23 normas RMSNorm centradas en cero con `+1.0` y almacenándolas en `f32`, y cuantizando las 36 matrices lineales 2D grandes (99,97% de los parámetros) a `Q8_0` con un RMSE relativo máximo de 0,009486.

## Capacidades

- Aceleración de decodificación especulativa del modelo objetivo Qwen4-35B-A3B: propone tokens candidatos que el target verifica en bloque, con ventanas de verificación de tamaño `gamma = 7` y `block_size = 8`.
- Atención cruzada directa a las capas QSA de atención completa [27, 31, 35, 39] del target, sin caché KV propia (0 B/token).
- Corrección de estados ocultos y corrección atencional block-gated para alinear las predicciones del drafter con las del target.
- Compatibilidad con seis formatos de caché KV en el motor XeStrata: FP16, INT8, INT8+FWHT, Q4_0, K8V4 e I4R.
- No es un modelo generativo autónomo: no genera texto, código ni matemáticas por sí mismo; su función es exclusivamente especulativa dentro del motor XeStrata.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento propios.
- Las capacidades multilingües dependen enteramente del modelo objetivo Qwen4-35B-A3B; el drafter no aporta capacidades lingüísticas independientes.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en GPU de consumo: el drafter se integra en XeStrata con `--draft dfly2 --spec 8` y proporciona hasta un 80,5% más de throughput en matemáticas y un 43,2% en código frente a la inferencia sin drafter en una RX 9060 XT de 16 GiB. Es adecuado porque su huella de 329,4 MiB deja margen para el modelo objetivo cuantizado en la misma VRAM.
- Servicio de generación de código de baja latencia: en el escenario `code` (36 tokens de prompt) alcanza 82,9 tok/s con longitud media aceptada (AL) de 1,82 y 63,5% de precisión de aceptación, un 9,1% más que el drafter MTP nativo de 1 capa. Útil en asistentes de autocompletado donde la latencia por token es crítica.
- Razonamiento matemático interactivo: en el escenario `math` (57 tokens de prompt) logra 105,8 tok/s con AL 2,56 y 80,0% de aceptación, un 22,9% más que MTP y un 80,5% más que sin drafter. Adecuado para tutores o resolvedores paso a paso donde se generan cadenas largas de tokens.
- Despliegue en contextos largos: en el escenario `ctx4k` (4.813 tokens de prompt) mantiene 79,2 tok/s con prefill de 2.905 ms y cero overhead de prefill del drafter, frente a los 3.247 ms de prefill del MTP nativo. Apropiado para tareas de resumen o análisis de documentos extensos.
- Investigación en decodificación especulativa: el paquete incluye verificaciones de paridad numérica contra `reference_model.py` en PyTorch y datos de aceptación por escenario, lo que permite reproducir y comparar estrategias de drafting (Zero-KV frente a MTP nativo) en un entorno controlado.
- Optimización de pipelines de inferencia en producción con presupuesto de VRAM ajustado: al eliminar la caché KV del drafter y reducir 285 MiB frente al empaquetado BF16, permite habilitar decodificación especulativa en GPUs donde un drafter convencional no cabría junto al modelo objetivo.

## Benchmarks y rendimiento

Mediciones del autor en AMD Radeon RX 9060 XT (16 GiB VRAM), build `free`, `Qwen4-35B-A3B-UD-Q4_K_XL`, `--kv int8`, `--suffix-draft 0`, greedy 256 tokens generados.

| Escenario | Modo | tok/s | AL | Aceptación | vs MTP | vs sin drafter |
|---|---|---:|---:|---:|---:|---:|
| code (36 tok prompt) | DFly2 por defecto | 82,9 | 1,82 | 63,5% | +9,1% | +43,2% |
| code | MTP nativo `--spec 6` | 76,0 | no disponible | no disponible | — | — |
| code | sin drafter | 57,9 | — | — | — | — |
| math (57 tok prompt) | DFly2 por defecto | 105,8 | 2,56 | 80,0% | +22,9% | +80,5% |
| math | MTP nativo | 86,1 | no disponible | no disponible | — | — |
| math | sin drafter | 58,6 | — | — | — | — |
| ja (38 tok prompt) | DFly2 por defecto | 72,7 | 1,59 | 49,2% | +1,5% | +28,0% |
| ja | MTP nativo | 71,6 | no disponible | no disponible | — | — |
| ja | sin drafter | 56,8 | — | — | — | — |
| ctx4k (4.813 tok prompt) | DFly2 por defecto | 79,2 | no disponible | no disponible | -1,9% | +34,5% |
| ctx4k | MTP nativo | 80,7 | no disponible | no disponible | — | — |
| ctx4k | sin drafter | 58,9 | — | — | — | — |

Ventanas de verificación sin recorte (`XESTRATA_ADAPT_CUT=0`):

| Escenario | DFly2 tok/s | AL | MTP tok/s | Mejora vs MTP |
|---|---:|---:|---:|---:|
| code | 93,6 | 2,29 | 81,7 | +14,6% |
| math | 126,8 | 3,76 | 97,1 | +30,6% (2,16x vs sin drafter) |
| ja | 70,5–76,8 | no disponible | 76,7 | variable |
| ctx4k | 87,3 | 2,42 | 80,2 | +8,9% |

Paridad numérica (RX 9060 XT, pesos reales, `M = 128`, `anchor_pos = 12345`, 6 formatos de caché KV): el paquete `q8_0` publicado mantiene 7/7 coincidencia de tokens en modo INT8 (coseno 0,999490) y coseno por slot de 0,999396–0,999635 en FP16. El paquete BF16 de referencia logra 7/7 en los 6 modos con coseno FP16 de 1,000000 y error absoluto máximo de 0,00095.

## Requisitos de hardware

- VRAM del drafter: 329,4 MiB para los pesos; 537,7 MiB en total si se incluye la cabeza de borrador sketch de 106.299 tokens. Supone 285 MiB menos que el empaquetado BF16.
- VRAM total del sistema: debe sumarse a la del modelo objetivo Qwen4-35B-A3B; en la prueba del autor, el conjunto cabe en una GPU de 16 GiB con el target en `Q4_K_XL`.
- GPU probada: AMD Radeon RX 9060 XT (16 GiB VRAM). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en la RX 9060 XT de 16 GiB documentada; no hay datos para GPUs de 8 o 12 GiB.
- Motor de despliegue: exclusivamente XeStrata (LGPL-3.0-or-later), con los flags `--pack`, `--native`, `--ple-gguf`, `--draft dfly2 --draft-model ... --spec 8`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `DFY2` es específico de XeStrata.
- Throughput: 72,7–126,8 tok/s según escenario y configuración de recorte de ventana de verificación; prefill de 2.905 ms en contexto de 4.813 tokens sin overhead del drafter.
- Latencia: no se publican mediciones de latencia por token (ms/token) más allá del throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput (math, RX 9060 XT) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| MistVVK/Qwen4-35B-A3B-DFly2 | Drafter Zero-KV QSA, 4 capas | 318,87 M | limitado por target y 2.051 entradas KV/capa | 105,8 tok/s (AL 2,56) | Apache 2.0 | Hugging Face, formato `DFY2` |
| MTP nativo de Qwen4-35B-A3B | Drafter multi-token prediction, 1 capa | no disponible | no disponible | 86,1 tok/s | Apache 2.0 (heredada del target) | Integrado en el motor XeStrata |
| shisuiki/Qwen4-35B-A3B-DFly2 | Drafter Zero-KV QSA en BF16 | 318,87 M | igual | no disponible (referencia de paridad) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Inferencia sin drafter | — | — | — | 58,6 tok/s | — | — |

El drafter MTP nativo de una capa es la alternativa directa incluida en el motor; DFly2 lo supera en código (+9,1%), matemáticas (+22,9%) y contexto largo con ventana sin recortar (+8,9%), pero queda ligeramente por debajo en el escenario `ctx4k` con recorte adaptativo (-1,9%) y prácticamente empatado en japonés (+1,5%). El paquete BF16 de shisuiki sirve como referencia de paridad numérica, pero ocupa 285 MiB más.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede generar texto, responder preguntas ni ejecutar tareas sin el modelo objetivo Qwen4-35B-A3B y el motor XeStrata. Usarlo fuera de ese ecosistema no tiene sentido.
- Dependencia de motor propietario de formato: el paquete `DFY2` v1 solo lo carga XeStrata; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni en el ecosistema transformers estándar.
- Sin datos de sesgo ni alucinación propios: al no generar contenido de forma independiente, los sesgos y alucinaciones son los del modelo objetivo; no se han publicado evaluaciones al respecto para este drafter.
- Cobertura lingüística desigual: la aceptación cae al 49,2% en japonés frente al 80,0% en matemáticas y 63,5% en código, lo que reduce la ganancia de velocidad en idiomas distintos del inglés o en textos no técnicos.
- Sin datos de rendimiento en GPUs NVIDIA: todas las mediciones son en AMD RX 9060 XT; el comportamiento en A100, H100 o RTX 4090 es desconocido.
- Sin información sobre el dataset de entrenamiento: se desconoce el número de tokens, la composición y si hubo fases de alineación, lo que limita la evaluación de su robustez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el motor XeStrata es LGPL-3.0-or-later y el script de empaquetado es 0BSD; conviene revisar la compatibilidad de licencias en un despliegue comercial combinado.
- El escenario `ctx4k` con recorte adaptativo muestra un rendimiento ligeramente inferior al MTP nativo (-1,9%), por lo que la elección de drafter debe validarse por caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-DFly2
- Modelo base (target): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter upstream en BF16: https://huggingface.co/shisuiki/Qwen4-35B-A3B-DFly2
- Dataset de rollouts de entrenamiento: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Rollouts
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de empaquetado `dfly2_pack.py`: https://github.com/MistVVK/llm-weight-tools
