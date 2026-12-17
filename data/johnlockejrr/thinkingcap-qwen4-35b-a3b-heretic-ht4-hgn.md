# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN es un empaquetado cuantizado en formato nativo Halogen (`.hgn`) del modelo ThinkingCap-Qwen4-35B-A3B, un MoE de Qwen4 con 35 000 millones de parametros totales y 3 000 millones activos, desarrollado por BottleCap AI sobre la base de Qwen. Sobre el checkpoint BF16 de ThinkingCap se ha aplicado el metodo de abliteracion "Heretic" publicado por yanauto (ablacion Rank-3 con preservacion de norma de columna, filtrado de afinidad de router sobre 256 expertos y `alpha_shared = 0.00`), y el resultado se ha convertido a cuantizacion HT4 de 4 bits por peso con codebook `pk16` (id 3).

El pack lo publica el usuario johnlockejrr y esta disenado especificamente para `halogen-flash-server` sobre AMD Strix Halo (`gfx1151`, ROCm). Incluye checkpoint principal de 18,4 GB, tabla n-gram de 20,5 GB, draft head para decodificacion especulativa de 510 MB y torre de vision opcional de 893 MB. Su relevancia esta en que permite ejecutar localmente un MoE de 35B en un Ryzen AI / Radeon Strix Halo con memoria unificada, algo inviable con pesos BF16 (unos 70 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, mixture-of-experts) |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (trellis-coded 4 bits/peso, codebook `pk16`, id 3); formato nativo Halogen `.hgn` |
| Idiomas soportados | no disponible (el metodo Heretic aplicado es bilingue EN + ZH) |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

Se trata de un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente. El checkpoint de partida es `bottlecapai/ThinkingCap-Qwen4-35B-A3B` en BF16, derivado de `Qwen/Qwen4-35B-A3B`. Detalles de la composicion del dataset de preentrenamiento, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal es el pipeline de abliteracion Heretic: se aplica un `edit_basis.safetensors` de unos 654 KB mediante proyeccion pura de tensores (sin fine-tuning), con ablacion Rank-3 bilingue EN+ZH, filtrado de afinidad de router sobre 256 expertos y `alpha_shared = 0.00` (la ruta de expertos compartidos queda intacta). Las capas editadas son 8 a 33 (atencion `o_proj` y expertos MoE enrutados); vision, MTP, PLE/n-gram, routers, embeddings, `lm_head` y capas exteriores quedan byte-identicas al receta stock de Qwen4. La abliteracion se realiza solo en BF16: Halogen nunca edita tensores `.hgn`. La conversion final usa `bf16-to-hgn 0.1.0` con perfil `ht4` y politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El pack incluye un draft head v2 para decodificacion especulativa (propone, el modelo principal verifica) y una tabla n-gram de capa 1 PLE que se lee a traves de la cache de ficheros y no permanece completamente residente en memoria.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos.
- Razonamiento y cadenas de pensamiento (el nombre ThinkingCap sugiere modo de razonamiento; no se detalla en la informacion disponible).
- Capacidad multimodal mediante la torre de vision opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB, requiere halogen 0.22.2+).
- Decodificacion especulativa con draft head v2 (`qwen4-35b-a3b-drafter-v2.hgn`, requiere halogen 0.22.4+).
- Comportamiento "uncensored": la abliteracion reduce rechazos (en el modelo stock Qwen4 Heretic se reportan tasas StrongREJECT EN 99,0% a 2,0% y TC260 ZH 93,8% a 16,2%; son cifras del modelo stock, no remedidas en este pack).
- Multilingue: el metodo aplicado es bilingue EN+ZH; lista completa de idiomas no disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: el pack esta disenado para `halogen-flash-server` sobre `gfx1151` con ROCm, permitiendo ejecutar un MoE de 35B en memoria unificada de un Ryzen AI / Radeon sin GPU dedicada de datacenter.
- Experimentacion con modelos sin censura: util para investigacion de seguridad, evaluacion de robustez frente a jailbreaks y estudios de alineacion, gracias a la abliteracion Heretic aplicada sobre BF16.
- Razonamiento asistido en local: con 3B parametros activos, el coste por token es bajo, adecuado para tareas de razonamiento y generacion de texto en estaciones de trabajo con presupuesto de VRAM limitado.
- Procesamiento de imagenes: la torre de vision opcional permite tareas de descripcion de imagenes o VQA cuando se carga `qwen4-35b-a3b-vision.hgn`.
- Aceleracion con decodificacion especulativa: el draft head v2 permite reducir latencia en generacion interactiva sobre el mismo host Strix Halo.
- Reproduccion de pipelines de cuantizacion: el pack documenta manifiesto de conversion, hashes SHA-256 y politica de cuantizacion, util como referencia para replicar el flujo `bf16-to-hgn` en otros modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este pack concreto. El autor cita cifras del modelo stock Qwen4 Heretic de yanauto (StrongREJECT EN 99,0% a 2,0%, TC260 ZH 93,8% a 16,2%, `deccp` thinking 73,3% a 0,0%, HumanEval 94,5%), pero explicitamente indica que no son una remedicion de este ThinkingCap x Heretic HGN.

| Benchmark | Stock Qwen4 Heretic (citado) | Este pack |
|---|---|---|
| StrongREJECT EN | 2,0% | no disponible |
| TC260 ZH | 16,2% | no disponible |
| `deccp` thinking | 0,0% | no disponible |
| HumanEval | 94,5% | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint principal ocupa 18,4 GB, la tabla n-gram 20,5 GB (no residente completa, leida por cache), el draft head 510 MB y la vision 893 MB. El total del repo es 40,3 GB.
- GPU recomendada: AMD Strix Halo (`gfx1151`, Ryzen AI / Radeon con memoria unificada) con ROCm; es el objetivo declarado del pack.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato `.hgn` no carga en Transformers, vLLM ni llama.cpp.
- Opciones de despliegue: exclusivamente `halogen-flash-server` (0.22.0+; draft head v2 requiere 0.22.4+; vision requiere 0.22.2+), montando los ficheros en contenedor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN (este) | 35B totales / 3B activos | no disponible | Halogen `.hgn` (HT4) | Apache-2.0 | Hugging Face, 185 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face (oficial) |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | no disponible | Halogen `.hgn` (HT4) | Apache-2.0 | Hugging Face |

La diferencia clave frente a los modelos BF16 es el formato: este pack solo es ejecutable en halogen-flash-server sobre Strix Halo, mientras que los BF16 requieren hardware con mas memoria (unos 70 GB en BF16). Frente al pack HT4 de peonist, este anade la abliteracion Heretic sobre ThinkingCap y el draft head v2.

## Limitaciones y advertencias

- Incompatibilidad de formato: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas equivalentes; solo funcionan en `halogen-flash-server` 0.22.0+ sobre AMD Strix Halo.
- La abliteracion elimina mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado sin filtros; no es apto para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion estandar en modelos de lenguaje; la cuantizacion a 4 bits puede degradar ligeramente la calidad frente al BF16.
- La longitud de contexto, los idiomas soportados, el soporte de tool calling y los benchmarks de este pack no estan disponibles.
- Las cifras de reduccion de rechazos y HumanEval citadas corresponden al modelo stock Qwen4 Heretic, no a este pack; no deben usarse como garantia de rendimiento.
- La tabla n-gram de 20,5 GB se lee por cache y no permanece residente; el rendimiento puede depender del almacenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el comportamiento derivado de la abliteracion no esta avalado por el autor original de Qwen ni por BottleCap AI.
- El pack tiene traccion muy baja (185 descargas, 2 likes) y fue creado en diciembre de 2026; no hay validacion independiente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic de yanauto: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Guia de reproduccion Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repositorio yanauto/qwen4-heretic: https://github.com/yanauto/qwen4-heretic
- halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Setup de host Strix Halo: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Pack HT4 de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Sitio de BottleCap AI: https://www.bottlecapai.com/
