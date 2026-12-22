# clownz/NemoChonk-Nano-95B-A7B-ROCmFPX

## Resumen

NemoChonk-Nano-95B-A7B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, publicado en su version Preview y empaquetado por el usuario clownz como cuantizacion nativa pre-swizzled `rocmfpx_v1` orientada a GPUs AMD RDNA4 (gfx1201) bajo ROCm. El modelo original cuenta con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, con una longitud de contexto nativa de 1 millon de tokens y soporte para 11 idiomas.

El paquete aqui descrito no es un modelo nuevo, sino un repack y cuantizacion del modelo base para el motor ROCmFPX-Engine: los expertos enrutados se repackean de forma bit-exacta desde el formato nativo OCP MXFP4 (E2M1 + E8M0), mientras que el tronco y las proyecciones compartidas se cuantizan a Q8_0. El resultado ocupa 51,40 GiB y esta dividido en dos shards de menos de 28 GB, pensados para ejecutarse con residencia 100% en VRAM sobre 2x AMD Radeon AI PRO R9700 (64 GiB totales, TP=2).

Su relevancia radica en que demuestra la viabilidad de servir un MoE de ~95B con contexto de 128K en hardware AMD de consumo profesional, con decodificacion especulativa (MTP integrado de 3 pasos y drafter externo DFlash2) y throughput competitivo con Apple M5 Ultra en Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (32x Gated Delta Product H=3, 8x DSA Sparse MQA top-2048, 4x Dense ClampedReLU², 28x Latent Shortcut 512E/10A MoE, MTP integrado) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M nativo (verificado hasta 131.072 tokens en servidor OpenAI) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exacto) + Q8_0 (tronco y proyecciones compartidas) + F32 (normas, routers, gates, conv1D) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | Mistral 5 Ecosystem Open-Weight License (Attribution notice: 2026 - Mistral) |
| Formato de pesos | safetensors pre-swizzled `rocmfpx_v1` (AMD_TILE16_SWIZ), 2 shards < 28 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 40 bloques que combina 32 capas Gated Delta Product (H=3), 8 capas DSA Sparse MQA con seleccion top-2048, 4 capas densas con activacion ClampedReLU² y 28 capas MoE con Latent Shortcut (512 expertos, 10 activos). Incluye una capa MTP (multi-token prediction) de 3 pasos integrada que permite decodificacion especulativa sin drafter externo, y un tokenizador Tekken v15 con vocabulario de 262.144 tokens que incorpora etiquetas think y de tool calling.

El paquete de clownz no reentrena el modelo: aplica un repack bit-exacto (0 ULP) de los expertos enrutados desde MXFP4 nativo a AMD_TILE16_SWIZ, cuantiza el tronco a Q8_0 y mantiene en F32 las capas sensibles (normas, routers, gates, conv1D y los parametros decay/beta de GDP). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en 11 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar).
- Razonamiento con modo thinking mediante etiquetas think, con salida separada en `reasoning_content` y control de esfuerzo (`reasoning_effort`).
- Generacion de codigo y matematicas, con soporte de tool calling paralelo (formato `[TOOL_CALLS]name[ARGS]{...}`).
- Contexto largo: ventana nativa de 1M tokens con atencion dispersa top-2048 en las capas DSA.
- Decodificacion especulativa integrada (MTP de 3 pasos) y compatible con drafter externo DFlash2.
- Capacidades agenticas multi-paso gracias al tool calling estructurado y al modo thinking.
- Sin soporte de vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, con TTFT de 23,5 ms en cache caliente.
- Generacion de codigo en produccion: soporta tool calling paralelo (267 tok/s con 2 herramientas en modo greedy) y puede integrarse en pipelines de CI/CD para generar, revisar y parchear codigo con salida JSON estructurada.
- Analisis de SQL y datos: genera consultas con window functions a 166 tok/s (no-think), adecuado para asistentes de BI que traducen lenguaje natural a SQL.
- Razonamiento matematico asistido: el modo thinking con esfuerzo bajo produce cadenas de razonamiento separadas de la respuesta final, util para tutores o validadores.
- Agentes autonomos multi-paso: el tool calling estructurado y el contexto de 128K permiten orquestar agentes con memoria de trabajo amplia sobre 2x R9700.
- Procesamiento de documentos largos multilingues: con 11 idiomas y contexto de 128K verificados, sirve para resumen y extraccion sobre contratos o informes extensos.
- Servidor OpenAI local en estacion de trabajo AMD: el motor ROCmFPX expone `/v1/chat/completions` con cache de prefijos y decodificacion especulativa, apto para desarrollo offline.

## Benchmarks y rendimiento

Datos medidos en 2x AMD Radeon AI PRO R9700 (64 GiB, TP=2, 100% VRAM, 0 RAM/SSD offload):

| Modo / Configuracion | Throughput | Detalles |
|---|---:|---|
| Decode plano (pp=64, sin spec) | 98,5 tok/s | 10,15 ms/tok |
| Decode plano a 4K contexto | 83,0 tok/s | sparse top-2048 |
| Prefill frio (pp=64 / pp=4096) | 1.175 / 1.638 tok/s | TTFT 54,5 ms / 2,50 s |
| MTP integrado (3 pasos) | 154,1 / 162,0 tok/s | mean_len 2,63-2,88 tok/rd |
| DFlash2 externo (B=8) | 180,9 tok/s | mean_len 3,56 tok/rd |
| Cache de prefijos multi-turno | 10,3x TTFT | 23,5 ms caliente vs 241,7 ms frio |

Servidor OpenAI HTTP (128K ctx, DFlash2 B=8, max_tokens=256):

| Carga | Greedy (T=0) | Mistral 5 Live | Notas |
|---|---:|---:|---|
| Tool calling paralelo (2 tools) | 267,1 tok/s | 261,2 tok/s | JSON estructurado |
| SQL window functions (no-think) | 166,6 tok/s | 154,0 tok/s | TTFT 31,0 ms |
| Razonamiento matematico (low) | 164,9 tok/s | 161,3 tok/s | thinking separado |
| Python LRU cache (low) | 140,3 tok/s | 119,2 tok/s | OrderedDict thread-safe |
| Prosa (no-think) | 83,8 tok/s | 82,8 tok/s | TTFT 27,7 ms |
| Media 5 dominios | 164,6 tok/s | 155,7 tok/s | supera M5 Ultra DFlash2 (150,2) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 51,40 GiB de pesos; en modo `--ctx 8192` + MTP ocupa 28,48 GiB en GPU[0] y 28,56 GiB en GPU[1]; en `--ctx 131072` + DFlash2 ocupa 30,18 GiB y 29,10 GiB respectivamente.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (32 GiB cada una, TP=2) o una GPU unica con 64 GiB+ de VRAM o memoria unificada.
- No cabe en una unica R9700 de 32 GiB en modo VRAM pura; tampoco en GPUs consumer de 24 GiB (RTX 4090) sin offload a RAM/SSD.
- Opciones de despliegue: ROCmFPX-Engine (MIT), con CLI y servidor OpenAI compatible; requiere ROCm y gfx1201 (RDNA4). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia: TTFT de 54,5 ms con prompt de 64 tokens y 2,50 s con 4096 tokens en prefill frio; 27,7-31,0 ms en cache caliente.
- Tiempo de carga: ~10,3 s (ctx 8192 + MTP) y ~11,0 s (ctx 131072 + DFlash2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este paquete) | 95,2B total / 6,7B activos | 1M nativo | Mistral 5 Ecosystem Open-Weight | safetensors rocmfpx_v1, solo AMD RDNA4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | 1M nativo | Mistral 5 Ecosystem Open-Weight | safetensors originales, multiplataforma |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | drafter externo | n/a | no disponible | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Aviso explicito del autor: software en estado ALPHA, verificado solo en 2x R9700 (gfx1201) con ROCm; no hay garantia de funcionamiento en otras configuraciones.
- El paquete esta ligado al formato propietario `rocmfpx_v1` (AMD_TILE16_SWIZ) y al motor ROCmFPX-Engine; no es portable a vLLM, llama.cpp ni Ollama.
- Requiere 2x 32 GiB de VRAM o 64 GiB+ en una sola GPU; no cabe en una R9700 individual ni en GPUs consumer de 24 GiB.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es una Preview sin benchmarks academicos publicados.
- La licencia Mistral 5 Ecosystem Open-Weight exige atribucion ("2026 - Mistral") y puede imponer restricciones adicionales para uso comercial; revisar LICENSE.md antes de desplegar en produccion.
- El modo thinking y el tool calling dependen del tokenizador Tekken v15 embebido; clientes que no lo respeten pueden romper el formato de salida.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El rendimiento reportado (hasta 267 tok/s en tool calling) se ha medido con DFlash2 B=8 y cache desactivada; en cargas reales con cache activa y prompts largos el throughput puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/clownz/NemoChonk-Nano-95B-A7B-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter externo DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Motor de inferencia ROCmFPX-Engine: https://github.com/charlie12345/ROCmFPX-Engine
- Licencia: LICENSE.md en el repositorio de Hugging Face
