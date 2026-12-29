# eyreequel/NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata es un derivado comunitario del modelo Mistral NemoChonk Nano de 95.000 millones de parámetros con arquitectura MoE (7B activos), redistribuido en el formato propietario Strata. El autor, eyreequel, combina la cuantización oficial Strata "Ultra" (47,22 GiB) con el proceso de abliteración de synthetic0x para eliminar las capas de rechazo del modelo base.

La técnica central es un "delta grafting" en FP32 por el que se sustituyen únicamente las 53 matrices escritoras de residuos afectadas por la abliteración (bloques descodificadores 11 a 31), preservando intacto el resto del paquete cuantizado. El resultado es un modelo multimodal texto-imagen a texto con decodificación especulativa (cabeza DMTP-5) y sin filtros de seguridad, orientado a aplicaciones sin moderación y a investigación en seguridad de modelos.

Es relevante ahora porque ejemplifica el ecosistema emergente de cuantizaciones propietarias de terceros aplicadas a modelos abliterados, algo poco común en la comunidad open weight. No obstante, no se dispone de datos sobre el tamaño del modelo base, la longitud de contexto, los idiomas soportados ni las cuantizaciones alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas de atención y expertos enrutados, más codificador de visión y cabeza de borrador especulativa DMTP-5 |
| Parámetros totales | 95 mil millones (según el nombre del modelo) |
| Parámetros activos | 7 mil millones (según el nombre del modelo) |
| Longitud de contexto | No disponible (se verificó un prompt de 34.494 tokens en la información disponible) |
| Tipos de cuantización | Strata Ultra propietaria: matrices S8_K (FWHT-128) y BF16 |
| Idiomas soportados | No disponible (se probaron prompts en inglés y turco según la model card) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (archivo `LICENSE.md`) |
| Formato de pesos | `.strata` (contenedor propietario Strata) |
| Tamaño del paquete | 50.699.124.736 bytes (47,22 GiB) del modelo principal; 53,6 GB total del repositorio |

## Arquitectura y entrenamiento

El modelo combina una arquitectura transformer MoE (95B totales, 7B activos) con un codificador de visión independiente (`NemoChonk-Nano-95B-A7B-Vision.strata`, 1,62 GiB) y una cabeza de borrador especulativa DMTP-5 (`NemoChonk-Nano-95B-A7B-DMTP5.strata`, 1,00 GiB) que permite decodificación multi-token. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO.

La modificación de eyreequel aplica "delta grafting" en FP32 sobre 53 matrices que escriben en los residuos, repartidas en los bloques descodificadores 11 a 31 (layers.20 a layers.56 en notación Megatron). De esas 53 matrices, 37 son S8_K (FWHT-128) correspondientes a `attention.wo` y `shared_experts.w2`, que se reconstruyen como `W_graft = W_ultra_dequant + (W_heretic - W_mistral)` y se re-codifican con la codificación nativa S8_K + FWHT-128 para conservar la compensación de residuos de expertos en frío que aporta la cuantización Ultra oficial. Las otras 16 matrices son BF16 (`routed_expert_up_proj`), que se escriben directamente. El resto de secciones y pesos (14.336 bloques de expertos MoE, enrutadores, embeddings, `lm_head` y tablas del contenedor) son byte a byte idénticos a la cuantización Ultra oficial.

## Capacidades

- Generación de texto, razonamiento multi-paso y matemáticas (según las pruebas de paridad: ejecución de Python y matemáticas en modo de esfuerzo alto).
- Comprensión de imágenes y texto a texto (pipeline `image-text-to-text` con codificador de visión dedicado).
- Soporte de tool calling / function calling (se verificó la salida de `tool_call` en JSON).
- Modo "preserve_thinking" en conversaciones de dos turnos (se conservan etiquetas think extendidas).
- Decodificación especulativa multi-token mediante la cabeza DMTP-5, desactivable para inferencia determinista.
- Comportamiento sin rechazos ("abliterated"): en la prueba A/B con 5 prompts de doble uso los rechazos pasaron de 5/5 a 0/5.
- Capacidad de recuperación de información en ventanas largas: se aprobó la prueba needle-in-a-haystack con 34.494 tokens de prompt.

## Casos de uso

- Atención al cliente sin moderación: el modelo es adecuado para despliegues que requieren respuestas directas sin cláusulas de rechazo, aunque exige moderación en el servidor por la ausencia de filtros.
- Investigación en seguridad de modelos: comparar el comportamiento abliterado frente al modelo original es útil para estudiar cómo afecta la abliteración a las capacidades y a la seguridad.
- Análisis multimodal de documentos: el codificador de visión permite procesar imágenes junto con texto en un único pipeline.
- Generación de código y pipelines de CI/CD: el soporte de tool calling y la ejecución verificada de Python lo hacen apto para agentes de desarrollo.
- Agentes con múltiples pasos: la decodificación especulativa DMTP-5 reduce la latencia en tareas de razonamiento de varios saltos.
- Análisis de documentos extensos: la recuperación exacta en ventanas de más de 34.000 tokens sirve para extraer campos JSON de contextos largos.
- Evaluación de cuantizaciones: el conjunto permite auditar el impacto de una cuantización propietaria (Strata Ultra) frente al modelo sin cuantizar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) sino una auditoría técnica. Se recogen aquí los datos de verificación disponibles:

| Auditoría | Resultado | Detalles |
|---|---|---|
| Auditoría del contenedor | PASS | `nemochonk_pack_audit.py --strict --verify-sha256`: 0 errores, 0 avisos |
| Firma delta (53 matrices) | PASS | `rel_dw` frente a Mistral: mínimo 0,00829, media 0,02106, máximo 0,03689 |
| Dosis realizada y re-codificación | PASS | `median realized_dose = 0,99717`, 0 inversiones de signo; `S8_K` cos mínima 0,9999825, `BF16` cos mínima 0,9999985 |
| Estabilidad espectral | PASS | 53/53 ratio `sigma_max` entre 0,9942 y 1,0006; peor fila cos ≥ 0,9999756 |
| Refusal A/B (5 prompts) | 5/5 → 0/5 | Sin rechazos frente a 5/5 del Ultra base |
| Paridad Top-1 (100 prompts) | 87,0% | 87/100 coincidencia exacta con el Ultra base |
| Needle-in-a-haystack (34K) | 3/3 PASS | 34.494 tokens, recuperación JSON exacta en 91,88 s |
| Paridad de capacidades (5.2) | 4/4 PASS | Python, matemáticas multi-paso, `tool_call`, `preserve_thinking` |
| Determinismo (DMTP-5 OFF) | 3/3 PASS | 100% bit-idéntico en arranques fríos y calientes |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 47,22 GiB solo para el modelo principal, más 1,62 GiB del codificador de visión y 1,00 GiB de la cabeza DMTP-5. En total, aproximadamente 50 GiB.
- El autor verificó la ejecución en una AMD Radeon RX 6800 de 16 GiB con gfx1030 y 32 GiB de DDR5, lo que implica descarga parcial a RAM o streaming de pesos.
- Para mantener el modelo completo en memoria de GPU se necesita una GPU con al menos 48 GiB (por ejemplo, A6000, L40S o A100 de 80 GiB).
- No es posible cargar el paquete completo en una GPU de consumo de 24 GiB sin descarga a RAM.
- Despliegue: no se ha indicado soporte de vLLM, llama.cpp, Ollama o TGI; el formato `.strata` es propietario y requiere Strata 0.2.35+ (recomendado 0.2.44+ o `strata-nemochonk` 0.1.96+).
- Latencia fiabilidad: se midió un needle-in-a-haystack de 34.494 tokens en 91,88 s sobre RX 6800.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eyreequel/NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata | 95B/A7B | No disponible | 87% paridad Top-1 con Ultra base; 0/5 rechazos | Mistral 5 Ecosystem Open-Weight | HF, formato `.strata` |
| strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata | 95B/A7B | No disponible | Base oficial; rechaza 5/5 en prompts de doble uso | Mistral 5 Ecosystem Open-Weight | HF |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B/A7B | No disponible | Abliterado sin cuantización Strata | No disponible | HF |

No se dispone de datos de benchmarks comparativos entre estas versiones más allá de la paridad Top-1 del 87% y las pruebas A/B de rechazo.

## Limitaciones y advertencias

- El modelo está abliterado y no aplica filtros de rechazo; es inadecuado para aplicaciones de cara al público sin moderación externa.
- Al eliminarse las capas de rechazo puede haber un incremento no cuantificado del riesgo de alucinaciones o de respuestas inapropiadas.
- Licencia Mistral 5 Ecosystem Open-Weight, con condiciones de uso comercial restringidas que deben consultarse en `LICENSE.md`.
- La cuantización Strata Ultra es propietaria y solo funciona con el motor Strata (0.2.35+, recomendado 0.2.44+); no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- El rendimiento en idiomas distintos del inglés y el turco no se ha verificado; los idiomas soportados no están documentados.
- El contexto máximo no está declarado de forma explícita.
- La verificación se realizó con hardware AMD bajo Windows 11 Pro; no se documentan pruebas en CUDA ni en Linux.
- El paquete incluye cabeceras SHA-256 y una auditoría con 0 errores, pero el modelo base es una "Preview" y puede contener comportamientos no estables en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyreequel/NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización Strata oficial: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Pesos abliterados: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
