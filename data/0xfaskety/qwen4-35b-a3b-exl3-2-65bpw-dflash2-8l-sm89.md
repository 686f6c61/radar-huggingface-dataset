# 0xfaskety/Qwen4-35B-A3B-EXL3-2.65bpw-DFlash2-8L-sm89

## Resumen

Qwen4-35B-A3B-EXL3-2.65bpw-DFlash2-8L-sm89 es una distribución de pesos cuantizados y operadores CUDA/PTX personalizados del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario 0xfaskety. No se trata de un modelo entrenado desde cero, sino de un paquete de despliegue completo que combina cuantización EXL3 asimétrica de precisión mixta, un modelo borrador de decodificación especulativa destilado (DFlash2 de 8 capas) y kernels escritos a mano para la arquitectura Ada Lovelace `sm_89`.

El objetivo declarado es ejecutar un MoE híbrido de 35B parámetros con contexto nativo de 256K en una única GPU de 24 GB, concretamente la NVIDIA L4 de Google Colab (22,49 GiB utilizables, 300 GB/s de ancho de banda). Según la model card, el stack completo cabe en 15,75 GiB de VRAM sin offload de expertos a CPU y alcanza 133,0 tok/s en verificación estricta y hasta 165,0 tok/s con el perfil de calidad `nuc_94_0`, frente a los 18,11 tok/s de una baseline GGUF Q4_K_M.

El modelo base es bilingüe inglés-chino, con licencia Apache 2.0, y esta distribución preserva la alineación oficial de Qwen (no es una versión sin censura ni abliterada). Es relevante para quien necesite inferencia de contexto largo en hardware de consumo o cloud de gama media sin renunciar a la precisión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (modelo base Qwen4-35B-A3B) con capas de atención dispersa QSA; distribución EXL3 con decodificación especulativa DFlash2 |
| Parametros totales | 35B (modelo base, no confirmado explícitamente en la información disponible) |
| Parametros activos | A3B: aproximadamente 3B activos por token; k = 8 expertos enrutados por token |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | EXL3 2,65 bpw base con overlays asimétricos de precisión mixta (`dense4_noqsa`, `gdn3`, `lmhead3`); capas QSA a 6 bpw |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

La distribución parte del Qwen4-35B-A3B, un Mixture-of-Experts con enrutamiento de 8 expertos activos por token y capas de atención dispersa QSA (10 capas preservadas a 6 bpw en esta cuantización). Sobre esa base, el autor aplica cuantización EXL3 a 2,65 bits por peso con overlays de precisión mixta calibrados en datos bilingües, manteniendo exactamente k = 8 expertos activos para no degradar el razonamiento (la poda a k = 6 reduce la precisión Top-200 al 86,4%, según la model card).

El componente de aceleración es DFlash2, un modelo borrador de decodificación especulativa de bloques de tamaño 8, destilado on-policy en modo bilingüe y expandido de 5 a 8 capas mediante depth-upscaling con inicialización a cero estilo Llama-Pro (val_L0 = 3,786; val_250k = 3,771). Se acompaña de verificación especulativa con compuerta por entropía y guardas anti-bucle multicapa. El paquete incluye kernels CUDA/PTX y FP8 Tensor Core escritos a mano para `sm_89` (`moe_fused_ptx_sm89.py`, `gr_fp8_tc_v6_sm89.py`, `dflash2_cudagraph_v10.py`, entre otros). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto bilingüe inglés-chino con contexto de hasta 256K tokens.
- Razonamiento multi-paso y matemáticas (evaluado con DeepIQ-50 y un suite de matemáticas, código y QA).
- Generación de código (incluido en el Top-200 Suite junto a matemáticas y QA).
- Recuperación en contexto largo: supera el test needle-in-a-haystack a 250K con resultado PASS (100%).
- Decodificación especulativa con modelo borrador DFlash2 y verificación exacta (lossless) o con perfiles de calidad ajustables (`he_82_05`, `nuc_94_0`).
- Servidor compatible con la API de OpenAI incluido en el repositorio (FastAPI) para despliegue turnkey.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o visión/audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos: análisis y resumen de contratos, informes o expedientes de hasta 250K tokens en una sola pasada, aprovechando el contexto nativo de 262.144 tokens y el needle-in-a-haystack validado al 100% a 250K.
- Asistencia de código en local o cloud de gama media: generación y revisión de código en inglés o chino sobre una GPU L4 de 24 GB, con un throughput de 133-165 tok/s que hace viable la interacción en tiempo real.
- Despliegue en Google Colab para prototipado: el paquete está específicamente co-diseñado para la L4 de Colab (15,75 GiB de VRAM, 6,74 GiB de margen), lo que permite probar un MoE de 35B con contexto largo sin infraestructura dedicada.
- Razonamiento matemático y QA bilingüe: uso del perfil de calidad `he_82_05` (22/22 en Top-200) para tareas donde prima la precisión sobre la velocidad máxima.
- Servicio de inferencia compatible con OpenAI: el servidor FastAPI incluido permite sustituir endpoints de API externos en aplicaciones existentes sin cambiar el cliente.
- Investigación en cuantización y decodificación especulativa: los overlays, el modelo borrador y los kernels ablacionados permiten reproducir y extender los experimentos de la model card en GPUs Ada `sm_89` (L4, L40S, RTX 4090).
- Atención al cliente o asistentes multi-turno en inglés y chino: el contexto de 256K permite mantener historiales de conversación muy largos sin truncamiento.

## Benchmarks y rendimiento

Datos extraídos de la model card (comparación frente a llama.cpp Q4_K_M como baseline):

| Metrica | Q4_K_M (baseline) | Strict Exact | Quality (`he_82_05`) | Nucleus-94 (`nuc_94_0`) |
|---|---|---|---|---|
| VRAM a 262.144 de contexto | 25,91 GiB (OOM, `-ncmoe 6`) | 15,75 GiB | 15,75 GiB | 15,75 GiB |
| Margen libre en L4 (22,49 GiB) | −3,42 GiB | 6,74 GiB | 6,74 GiB | 6,74 GiB |
| Velocidad media 8 cargas (C=1) | 18,11 tok/s (1,00x) | 132,95 tok/s (7,34x) | 151,68 tok/s (8,38x) | 165,00 tok/s (9,11x) |
| Pico decode mono-stream | 36,7 tok/s | 235,0 tok/s (13,0x) | 254,8 tok/s (14,1x) | 240,0 tok/s (13,3x) |
| Expertos MoE activos | k = 8 | k = 8 exacto | k = 8 exacto | k = 8 exacto |
| DeepIQ-50 | — | 39/50 (78,0%) | 40/50 (80,0%) | 41/50 (82,0%) |
| Top-200 (matemáticas + código + QA) | — | 20/22 (90,9%) | 22/22 (100,0%) | 21/22 (95,5%) |
| Needle-in-a-haystack 250K | — | PASS (100%) | PASS (100%) | PASS (100%) |
| Decode a 250K (matemáticas EN) | 18,11 tok/s | — | 153,0 tok/s (8,45x) | 153+ tok/s |

La model card menciona además que la cuantización uniforme Q2_K y la poda de expertos a k = 6 degradan la precisión Top-200 al 13,6% y 86,4% respectivamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,75 GiB para el stack completo a 262.144 tokens de contexto, con 6,74 GiB de margen sobre los 22,49 GiB utilizables de la L4.
- GPU objetivo: NVIDIA L4 (Ada Lovelace, `sm_89`, 24 GB, 300 GB/s HBM, 48 MB L2); compatible con otras GPUs Ada `sm_89` como L40S y RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB, `sm_89`); en GPUs con menos de 24 GB o arquitecturas distintas (Ampere, Hopper) no está garantizado por los kernels incluidos.
- RAM de host requerida: 52 GiB según la model card (entorno Colab).
- Despliegue: librería exllamav3, kernels CUDA/PTX incluidos y servidor FastAPI compatible con OpenAI; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta distribución.
- Rendimiento: 132,95 tok/s medios en verificación estricta, 151,68 tok/s en perfil de calidad y 165,00 tok/s en perfil nucleus-94; pico mono-stream de 235-254,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.65bpw-DFlash2-8L-sm89 | 35B (3B activos) | 262.144 | EXL3 2,65 bpw + overlays | Apache 2.0 | Optimizado para L4 `sm_89`; 133-165 tok/s |
| Qwen4-35B-A3B (base, BF16/FP16) | 35B (3B activos) | 256K (según base) | BF16/FP16 | Apache 2.0 | Precisión completa; requiere mucha más VRAM (no disponible el dato exacto) |
| Qwen4-35B-A3B GGUF Q4_K_M (llama.cpp) | 35B (3B activos) | 256K | Q4_K_M (~4 bits) | Apache 2.0 | 18,11 tok/s en L4 a 256K; 25,91 GiB, requiere offload de 6 capas |
| Qwen4-35B-A3B GGUF Q2_K | 35B (3B activos) | 256K | Q2_K (~2 bits) | Apache 2.0 | Precisión Top-200 degradada al 13,6% según la model card |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- Los kernels están escritos para `sm_89` (Ada Lovelace); en Ampere, Hopper u otras arquitecturas el rendimiento y la corrección no están garantizados.
- La cuantización a 2,65 bpw introduce pérdida de fidelidad respecto a BF16/FP16; la model card incluye una auditoría de fidelidad, pero los perfiles de calidad (`he_82_05`, `nuc_94_0`) implican verificación no estricta y pueden aumentar el riesgo de alucinación frente al modo Strict Exact.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- La decodificación especulativa depende de un modelo borrador destilado; su calidad (val_L0 = 3,786) puede no transferirse a dominios distintos de los usados en la destilación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- El despliegue turnkey está atado a exllamav3 y al servidor FastAPI incluido; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/0xfaskety/Qwen4-35B-A3B-EXL3-2.65bpw-DFlash2-8L-sm89
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
