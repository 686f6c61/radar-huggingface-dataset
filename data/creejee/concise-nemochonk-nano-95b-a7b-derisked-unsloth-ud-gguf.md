# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF

## Resumen
Concise-NemoChonk-Nano-95B-A7B-Derisked (Unsloth Dynamic UD GGUF + LoRA-r64 + MTP) es una reedición cuantizada y "derisked" del modelo multimodal NemoChonk-Nano-95B-A7B-Preview de Mistral AI, publicada por el usuario CreeJee sobre el esqueleto de archivos GGUF de Unsloth. Se trata de un modelo de arquitectura híbrida con mezcla de expertos (MoE), cuya nomenclatura indica 95B de parámetros totales y unos 7B activos por token, a los que se añade un adaptador LoRA de rango 64, una torre de visión tipo Pixtral y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Incluye además una rama GDP (recurrencia con puertas de decaimiento) y 28 bloques MoE con expertos enrutados en formato MXFP4.

El interés de esta publicación radica en que aplica una síntesis quirúrgica de pesos ("single-pass FP64 orthogonal subspace surgery") que combina al 100 % tres recetas: la destilación "Concise v2" de detectivevoke (respuestas más breves con razonamiento), la variante "arm2 balanced derisk" de Blackfrost-Research (mitigación de riesgos y rechazos) y la ortogonalización frozen-GDP. Solo se modifican 312 matrices densas del tronco en BF16; los 57.344 expertos enrutados en MXFP4, las puertas de la recurrencia GDP, los indexadores DSA, los embeddings, el `lm_head`, la cabeza MTP de profundidad 3 y la torre de visión quedan byte a byte idénticos al modelo original.

Es relevante ahora porque permite desplegar un modelo multimodal MoE de ~95B con expertos en 4 bits en hardware de consumo e industrial mediante llama.cpp, con seis niveles de cuantización dinámica de Unsloth (desde UD-IQ2_XXS de 26 GiB hasta UD-Q8_K_XL de ~103 GiB en dos shards), a partir de un repositorio de 287,1 GiB y con 25.159 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE (expertos enrutados en MXFP4), recurrencia GDP con puertas (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), indexadores DSA, `wide_residual` y torre de visión tipo Pixtral |
| Parametros totales | 95B (según nomenclatura del modelo; el recuento de parámetros de la tarjeta no está verificado) |
| Parametros activos | 7B (según nomenclatura; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL (Unsloth Dynamic v3.1); tronco Q8_0/BF16; adaptador LoRA-r64 en GGUF; proyector multimodal mmproj-F16/BF16; MTP en Q8_0 y BF16 |
| Idiomas soportados | No disponibles (tag `korean` en la tarjeta; incluye bases multilingües protegidas en la ortogonalización) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en los metadatos) |
| Formato de pesos | GGUF (llama.cpp), con shards para los niveles de mayor tamaño |

## Arquitectura y entrenamiento
El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `9cd610c3`), un transformer multimodal con mezcla de expertos de 95B totales y 7B activos, que combina atención estándar con componentes de recurrencia lineal GDP, indexado DSA y una cabeza MTP de profundidad 3. Los expertos enrutados se almacenan en MXFP4 (57.344 matrices), lo que reduce el coste de memoria respecto a un tronco denso equivalente. La torre de visión es de tipo Pixtral y está emparejada con el proyector `mmproj` para tareas image-text-to-text.

Esta reedición no reentrena el modelo: aplica una fusión matemática en FP64 sobre 312 proyecciones densas del tronco (32×5 GDP, 8×4 DSA, 4×2 FFN densos y 28×4 proyecciones latentes/compartidas MoE). Para cada matriz se calcula el delta de "Concise round-1 + round-2" con beta* = 1.00, se le resta la proyección de derisking de Blackfrost (`arm2_option_b_balanced_derisk`) sobre 68 matrices escritoras de los bloques 12 a 37, y se proyecta ortogonalmente fuera el subespacio de riesgo con re-ortogonalización en dos pasadas. La verificación reportada incluye un `max_orth_leak_ratio` de 1,115e-17, un `prot_max_lang_cos` de 2,168e-17 y la reproducción exacta del recibo de Blackfrost en las 68 matrices (error máximo 4,977e-05). El resultado se codifica una sola vez desde FP64 a cada formato de motor: `mlx gs=64` 8 bits, `GGUF Q8_0/BF16`, `Strata S8_K+FWHT128/BF16` y `Basalt MXFP8/BF16`. No se mencionan datos de entrenamiento adicionales, número de tokens, composición del dataset ni fases de RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto y razonamiento conciso: la receta Concise v2 reduce la verbosidad del modo de razonamiento, manteniendo las etiquetas think cuando la plantilla de chat las solicita.
- Razonamiento multimodal image-text-to-text: la torre de visión Pixtral y el proyector `mmproj-BF16.gguf`/`mmproj-F16.gguf` permiten describir imágenes, responder preguntas sobre diagramas o extraer texto de capturas.
- Decodificación especulativa mediante cabeza MTP de profundidad 3 (`mtp-...-Q8_0.gguf` de 3,29 GiB o `-BF16.gguf` de 4,76 GiB), que acelera la generación en llama.cpp cuando el motor soporta MTP.
- Ajuste ligero con LoRA de rango 64 (`NemoChonk-Nano-95B-A7B-Derisked-LoRA-r64.gguf`, 0,49 GiB), pensado para especialización posterior o como delta de dominio sobre el tronco.
- Despliegue en llama.cpp (`llama-server`, `llama-cli`) desde la versión b13665, con soporte de la ordenación de filas `[R=3, H=24, D]` en las proyecciones `attn_k`/`attn_v` de los 32 módulos GDP.
- Mitigación integrada de riesgos ("derisk"): se proyectan fuera subespacios asociados a comportamientos no deseados, lo que afecta a controles de seguridad y rechazo.
- Capacidad multilingüe: la ortogonalización protege bases multilingües; la tarjeta incluye el tag `korean`, pero no detalla el conjunto exacto de idiomas.
- Capacidad de agentes y tool calling: no disponible como afirmación explícita en la tarjeta; depende de la plantilla de chat y del soporte de llama.cpp para herramientas.

## Casos de uso
- Asistente multimodal en local para soporte técnico: el modelo describe errores en capturas de pantalla y los combina con documentación en texto, usando el proyector `mmproj` en el mismo proceso de llama.cpp. Es adecuado porque el peso activo (7B) permite latencia interactiva en una GPU de 24-48 GiB a cuantización K_XL.
- Generación de código en flujos de trabajo controlados: la reducción de verbosidad de la receta Concise reduce tokens de salida en tareas de autocompletado y revisión, abaratando el coste por petición en servidores compartidos.
- Extracción estructurada de documentos escaneados: clasificación y resumen de facturas o formularios en un entorno sin salida a internet, aprovechando el pipeline image-text-to-text y la licencia open-weight que permite despliegue interno.
- Especialización por dominio sobre el modelo base: entrenar un LoRA adicional sobre el adaptador `LoRA-r64.gguf` para un dominio concreto (legal, médico o industrial) sin retocar los 57.344 expertos enrutados, que permanecen idénticos al modelo original.
- Despliegue en servidores sin GPU de gama alta: con el nivel `UD-IQ2_XXS` (26,14 GiB) el modelo cabe en 32-40 GiB de VRAM o de memoria unificada de un Apple Mac con 32 GB, aunque con pérdida de calidad frente a Q4.
- Aceleración de inferencia con MTP: en pipelines de summarización por lotes, activar la cabeza MTP de profundidad 3 reduce el número de pasos de decodificación por token generado, con un sobrecoste de memoria de 3,29 GiB.
- Evaluación comparativa de técnicas de ortogonalización: investigadores que estudien "model merging" pueden usar la receta documentada y los hashes SHA-256 como referencia reproducible de fusión quirúrgica en FP64.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta solo incluye métricas de verificación matemática de la fusión (por ejemplo `max_dist_pct_err` de 4,977e-05 y `max_orth_leak_ratio` de 1,115e-17), no evaluaciones de MMLU, HumanEval, GSM8K ni visión.

## Requisitos de hardware
- VRAM estimada (solo pesos del modelo, sin caché KV ni proyector): 26,14 GiB con `UD-IQ2_XXS`; 36,48 GiB con `UD-Q2_K_XL`; 39,22 GiB con `UD-IQ3_XXS`; 47,00 GiB con `UD-Q3_K_XL`; ~49,7 GiB con `UD-Q4_K_XL` (dos shards de 46,12 y 3,59 GiB); ~54,0 GiB con `UD-Q8_K_XL` (dos shards de 46,53 y 7,51 GiB).
- Componentes adicionales: `mmproj-F16.gguf` (3,11 GiB) o `mmproj-BF16.gguf` (3,14 GiB) si se usa visión; `mtp-...-Q8_0.gguf` (3,29 GiB) o `-BF16.gguf` (4,76 GiB) si se activa decodificación especulativa; LoRA-r64 (0,49 GiB) si se carga el adaptador.
- Huella total mínima funcional con visión y MTP: alrededor de 32,5 GiB para IQ2_XXS; alrededor de 57 GiB para Q8_K_XL.
- GPU recomendadas: niveles IQ2/Q2 caben en una RTX 4090 de 24 GB solo con offload parcial a RAM; una A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB pueden alojar Q3_K_XL y Q4_K_XL completos; Q8_K_XL necesita dos GPU de 48-80 GB o un nodo con 100+ GB de memoria unificada.
- Consumo: Apple Silicon con 64 GB o 128 GB de memoria unificada puede cargar Q4_K_XL y Q8_K_XL mediante Metal; los niveles IQ2 caben en Mac de 32-40 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte de MTP y del orden `[R=3, H=24, D]` a partir de b13665; también se pueden usar otros motores citados en la receta (MLX 8-bit gs=64, Strata S8_K+FWHT128, Basalt MXFP8) aunque los archivos publicados son GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 7B activos y expertos MXFP4 se espera un throughput ligado al ancho de banda de memoria, pero no hay mediciones publicadas.
- Nota de reparación: los GGUF previos al 24-12-2026 con las proyecciones `attn_k`/`attn_v` en orden `[H,R,D]` pueden corregirse sin re-descargar con `scripts/fix_gguf_attn_kv_order.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked (este) | 95B totales / 7B activos (sin verificar) | No disponible | Sin benchmarks publicados; verificación matemática de fusión | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, 25.159 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B | No disponible | Base sin receta Concise ni derisk | Licencia upstream (de referencia) | Hugging Face (upstream) |
| `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` | 95B / 7B | No disponible | Sin benchmarks en esta información | Licencia de la familia | Hugging Face |
| `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` | 95B / 7B | No disponible | Sin benchmarks en esta información | La del modelo base | GGUF en Hugging Face |

Los cuatro modelos comparten tronco y tamaño; las diferencias están en la receta de fusión (Concise + derisk + ortogonalización frozen-GDP) y en la disponibilidad de GGUF verificados con SHA-256 y LoRA/MTP separados.

## Limitaciones y advertencias
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluación multimodal, por lo que no se puede garantizar la calidad tras la fusión de tres recetas.
- Las etiquetas de parámetros (95B/7B) no están verificadas por el recuento de la plataforma; el tamaño real de peso por cuantización debe tomarse de los archivos y no del nombre.
- La fusión solo modifica 312 matrices densas, pero cualquier error en el orden de filas de `attn_k`/`attn_v` produce incoherencias; los archivos anteriores al 24-12-2026 requieren reparación explícita.
- El modo "concise" puede degradar el razonamiento en problemas largos al acortar las trazas intermedias; conviene contrastar con el modelo base en tareas complejas.
- El componente "derisk" proyecta subespacios de riesgo de forma empírica: puede provocar rechazos excesivos o, al contrario, dejar huecos no cubiertos; no se documenta el conjunto de evaluación de seguridad.
- Multilingüismo no verificado: la tarjeta solo menciona el tag `korean` y bases multilingües protegidas; no hay lista oficial de idiomas.
- Licencia `mistral-5-ecosystem-open-weight-license`: hay que revisar `LICENSE.md` para condiciones de uso comercial, cláusulas de atribución y restricciones de redistribución antes de producción.
- Repositorio de 287,1 GiB: la descarga de todos los niveles no es práctica en redes domésticas; conviene bajar solo un nivel y su `mmproj`.
- Contexto y plantilla de chat no documentados: el truncado de contexto depende del motor (llama.cpp) y de la plantilla; sin ella, el tool calling y el formato de las etiquetas think puede fallar.
- La publicación es de terceros (CreeJee) y no cuenta con aval del autor original, de Unsloth ni de Mistral AI; la cadena de custodia depende de los hashes SHA-256 declarados.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF
- Modelo upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (commit `9cd610c3`)
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Derivado Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto GGUF: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Script de reparación (en el repo): `scripts/fix_gguf_attn_kv_order.py`
- Verificación matemática (en el repo): `verification/step1_dwm_and_concise_audit.json`
- Licencia (en el repo): `LICENSE.md`
