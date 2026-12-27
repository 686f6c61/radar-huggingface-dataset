# abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw es un modelo borrador (*drafter*) de decodificación especulativa, no un modelo de chat. Lo publica abliter8-ai como cuantización EXL3 de 8 bits por peso del modelo original TensorFold/NemoChonk-Nano-95B-A7B-DFlash2, desarrollado por TensorFold para Mistral NemoChonk Nano 95B A7B Preview. Su función es proponer varios tokens en un solo paso (difusión por bloques, `block_size=16`) que luego verifica el modelo objetivo de 95B.

La arquitectura es un transformer de difusión por bloques de 5 capas, 3072 de dimensión oculta y 921,7 millones de parámetros totales, entrenado con 46,28 millones de tokens on-policy. La cuantización reduce el repositorio de 1,843 GB en BF16 a 1,057 GB en EXL3 8 bpw (42,6 % menos) y rebaja la VRAM residente en 762 MiB, manteniendo la distribución exacta del modelo objetivo y una aceptación de borrador ligeramente superior al BF16 (1,83 frente a 1,78 tokens por ronda en el Nivel 1).

Es relevante ahora porque permite ejecutar decodificación especulativa con el drafter DFlash2 en ExLlamaV3 sin apenas impacto de VRAM, algo clave cuando el modelo objetivo de 95B ya consume cerca de 28-38 GiB y cada meinbio libre cuenta para extender el contexto KV. Su uso está restringido a usuarios de ExLlamaV3 v1.5.5 o superior con checkpoints EXL3 de NemoChonk Nano 95B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques (drafter especulativo DFlash2), 5 capas, hidden 3072, block_size=16 |
| Parametros totales | 921,7 M (modelo de origen); 528.901.376 parámetros de pesos presentes en este repo cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 8 bits por peso (`-cb mul1`, formato ExLlamaV3) |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (EXL3 ExLlamaV3); 0,99 GiB, 1 archivo grande de 1.057.825.552 bytes en 13 ficheros totales |

## Arquitectura y entrenamiento

El drafter emplea una arquitectura de difusión por bloques (*block-diffusion*) denominada DFlash2, con 5 capas, 3072 de dimensión oculta y un tamano de bloque de 16 tokens. Lee cinco puntos intermedios del modelo objetivo (`target_layer_ids: [0, 10, 19, 29, 39]`, `tap_mode: block_readout`) y conserva la proyección `lm_head` no atada de Mistral. Se entrenó con 46,28 millones de tokens on-policy, en contraste con el cabezal MTP estándar de 3 tokens que incluye el checkpoint original de Mistral. El modelo de origen es `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2`, con 921,7 millones de parámetros según la model card.

La conversión de este repositorio comprime las capas lineales de BF16 (16 bits, 1.843.449.008 bytes) a EXL3 de 8,0 bpw (1.057.825.552 bytes, 1.008,8 MiB). Al ser un modelo borrador, la verificación siempre se hace contra la distribución exacta del objetivo de 95B, lo que mantiene la calidad de salida al 100 % sin pérdida tanto con muestreo greedy (`T=0`) como con rejection sampling de Mistral 5 (`T=1.0`, `min_p=0.005`). La aceptación media del borrador en ExLlamaV3 v1.5.5 es de 1,83 tokens por ronda en el Nivel 1 y 1,72 en el Nivel 2, con 3,00–3,16 tokens por ronda en tareas de herramientas.

## Capacidades

- No es un modelo de chat ni de generación directa; solo actúa como borrador para decodificación especulativa.
- Difusión por bloques con `block_size=16`: propone bloques de tokens que el modelo objetivo verifica en cada paso.
- Compatible con decodificación especulativa con muestreo greedy y con rejection sampling (`min_p`).
- Aceptación documentada en razonamiento, código, multilingüe y tool calling estructurado.
- Lee cinco capas intermedias del objetivo (`[0, 10, 19, 29, 39]`) mediante lectura de bloques (*block readout*).
- Funciona como carga directa en ExLlamaV3 v1.5.5 o superior vía `--drafter` o `--draft_model_dir`.
- Multilingüe según los idiomas declarados (en, fr, de, zh).

## Casos de uso

- Decodificación especulativa en ExLlamaV3: se carga este drafter junto a cualquier checkpoint EXL3 de NemoChonk-Nano-95B-A7B-Preview, tanto uniforme como de anchura mixta, para acelerar la generación con bloques de 16 tokens verificados.
- Ahorro de VRAM en despliegues de 95B: al ocupar 1.008,8 MiB en lugar de los 1.843 GB del BF16, libera 762 MiB que pueden dedicarse a extender el contexto KV del modelo objetivo, útil en GPUs de 32-48 GiB.
- Inferencia con checkpoints uniformes sin cabezal MTP embebido: los repos uniformes (por ejemplo `turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3`) no traen cabezal MTP, por lo que este borrador aporta ganancia de aceleración sin coste de calidad.
- Servicio de tool calling de baja latencia: el drafter mantiene 3,00–3,16 tokens por ronda en ejecuciones de herramientas, relevante en agentes que generan llamadas estructuradas en bucle.
- Procesamiento multilingüe en producción (en, fr, de, zh): la aceptación de borrador medida es equivalente a la del BF16 en estas tareas, sin degradar la calidad del objetivo.
- Entornos de I+D con ExLlamaV3 v1.5.5+: permite experimentar con difusión por bloques frente al cabezal MTP estándar de 3 tokens y comparar el rendimiento en GPUs Blackwell (RTX PRO 6000) o GB10.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks clásicos (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento disponibles son de aceptación del borrador y de VRAM en ExLlamaV3 v1.5.5:

| Metrica | Valor |
|---|---|
| Aceptación media Nivel 1 | 1,83 tok/ronda (BF16: 1,78) |
| Aceptación media Nivel 2 | 1,72 tok/ronda (BF16: 1,69) |
| Aceptación en tareas de herramientas | 3,00–3,16 tok/ronda |
| VRAM residente drafter (EXL3 8bpw) | 1.008,8 MiB (BF16: 1.843 GB, -762 MiB) |
| VRAM objetivo + drafter Nivel 1 | 38,15 → 37,40 GiB |
| VRAM objetivo + drafter Nivel 2 | 28,73 → 27,99 GiB |
| Tamaño en disco | 1,057.825.552 bytes (-42,6 % frente a BF16) |
| Configuración | 6 ejecuciones registradas en 3 combinaciones de dispositivo y motor |

## Requisitos de hardware

- VRAM del drafter: 1.008,8 MiB de EXL3 en disco; la VRAM total debe añadir el modelo objetivo de 95B (28,73 GiB en Nivel 2 y 38,15 GiB en Nivel 1 con drafter BF16).
- GPUs validadas: NVIDIA RTX PRO 6000 Blackwell Workstation Edition (Linux x86_64) y NVIDIA GB10 Grace Blackwell Superchip con DGX OS 7 (Ubuntu 24.04.4 LTS aarch64).
- GPU de consumo: no disponible; con 28-38 GiB de VRAM total el despliegue queda fuera de tarjetas consumer de 24 GiB (RTX 4090).
- Motor de despliegue: exclusivamente ExLlamaV3 v1.5.5 o superior, junto a TensorFold CUDA cuando aplique. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles directamente; la model card indica que el cabezal MTP `s125` embebido en los repos de 3,02 bpw y 2,18 bpw ofrece 2,0x–2,4x más rendimiento de decodificación en CUDA que DFlash2 con `B=16`.
- Si ya se usan los repos de 3,02 bpw o 2,18 bpw en TensorFold CUDA con `--mtp-depth 2`, este drafter es redundante porque esos checkpoints ya incluyen el cabezal BF16 `s125`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 921,7 M (drafter) | No disponible | 1,83/1,72 tok/ronda; 3,00–3,16 en herramientas | mistral-5-ecosystem-open-weight-license | EXL3, ExLlamaV3 |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 (BF16) | 921,7 M | No disponible | 1,78/1,69 tok/ronda | Licencia Mistral 5 | BF16, 1.843 GB |
| Cabezal MTP `s125` embebido (repos 3,02/2,18 bpw) | 5 tokens MTP | No disponible | 2,0x–2,4x mayor decodificación CUDA que DFlash2 B=16 | Licencia Mistral 5 | Incluido en TensorFold CUDA |

## Limitaciones y advertencias

- No es un modelo de chat: no genera respuestas por sí mismo; solo propone tokens para verificación del modelo objetivo.
- Uso restringido a ExLlamaV3 v1.5.5 o superior; otros motores (vLLM, llama.cpp, Ollama, TGI) no están soportados según la model card.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other"): hay que revisar `LICENSE.md` antes de uso comercial, ya que puede imponer condiciones específicas del ecosistema Mistral.
- El proceso de cuantización reduce el tamaño, pero no hay garantía de que otros motores fuera de ExLlamaV3 reproduzcan la misma aceptación de borrador.
- La aceptación de borrador depende del par con el objetivo; en repos de 3,02 bpw y 2,18 bpw con cabezal MTP el uso de este drafter es redundante.
- No hay documentación de sesgos, idiomas más allá de en/fr/de/zh ni comportamiento en dominios especializados (medicina, derecho, etc.).
- Los datos de rendimiento provienen de 6 ejecuciones en 3 combinaciones de dispositivo/motor; la extrapolación fuera de esas GPUs no está validada.
- La longitud de contexto del drafter no se indica en la información disponible; está ligada al modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Modelo base: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Checkpoint objetivo de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint EXL3 uniforme de referencia: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Repo cuantizado 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Repo cuantizado 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Pesos del modelo: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/bfeee667670dcf87bb6f81378e13b145f3438e74/model.safetensors
- Ficheros de la revisión: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/tree/bfeee667670dcf87bb6f81378e13b145f3438e74
- Documento de referencia del autor: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/main/AGENTS.md
- Metadatos: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/main/card.json
- Licencia: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw/blob/main/LICENSE.md
- Paper citado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Imagen de portada: https://abliter8-ai.b-cdn.net/a8-github/AE657BCC-C186-45DF-A981-98EF121167AB.png
