# eyreequel/NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata es un paquete de pesos en formato Strata derivado de NemoChonk-Nano-95B-A7B-Preview, un modelo Mistral de arquitectura MoE con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos. Lo publica el usuario eyreequel y combina el build oficial Ultra de strata-engine con los pesos de abliteración de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic. Su pipeline es image-text-to-text, por lo que incluye un codificador de visión.

La innovación principal es la técnica de injerto de delta: en lugar de sobrescribir los pesos originales, aplica la diferencia Heretic sobre los pesos Ultra en FP32 (W_ultra + (W_heretic - W_mistral)) antes de recodificar, conservando así el ajuste de cuantización del paquete oficial. Solo se modifican 53 matrices de los bloques decodificadores 11 a 31. El paquete ocupa 53,6 GB e incluye una cabeza especulativa de borrador multi-token (DMTP-5) de 1,00 GiB y el codificador de visión de 1,62 GiB.

Es relevante porque permite ejecutar un MoE de 95B con un presupuesto de VRAM reducido (sección activa de 7B) en GPU de consumo como la RX 6800 de 16 GiB, y porque documenta de forma verificable el proceso de abliteración (eliminación de rechazos) con checksums, auditorías y pruebas de paridad numérica frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de visión y cabeza especulativa DMTP-5 (formato Strata) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 34.494 tokens verificados en prueba needle-in-a-haystack; longitud nominal no disponible |
| Tipos de cuantizacion | S8_K (FWHT-128) y BF16 en las matrices del paquete; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Strata (`.strata`: Ultra, DMTP5, Vision) + tokenizer Tekken |

## Arquitectura y entrenamiento

Modelo MoE de 95B de parámetros totales con 7B activos por token, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. El paquete Strata organiza los pesos en seis secciones: las secciones 0, 2, 3, 4 y 5 contienen los 14.336 expertos MoE, pesos de router e indexador, embeddings y lm_head, idénticos byte a byte al build oficial Ultra. La sección 1 aloja las 53 matrices afectadas por la abliteración, de las cuales 37 son S8_K (attention.wo, shared_experts.w2) y 16 son BF16 (routed_expert_up_proj, con routed_expert_norm plegada).

El procedimiento de entrenamiento o ajuste de este derivado es un injerto aritmético de delta en FP32 sobre los pesos dequantizados de Ultra: W_ultra + (W_heretic - W_mistral), reeondificado a S8_K o BF16. Los datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) no están disponibles. Innovaciones técnicas documentadas: cuantización S8_K con transformada FWHT-128, decodificación especulativa multi-token DMTP-5 y etiquetas think con control de esfuerzo de razonamiento (reasoning_effort, preserve_thinking).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (esfuerzo none, low, high) y preservación de etiquetas think entre turnos.
- Capacidades de visión mediante el codificador Vision (pipeline image-text-to-text).
- Ejecución de código Python y matemáticas multi-paso verificadas en las pruebas de paridad.
- Tool calling / function calling en formato JSON (verificado con JSON tool_call).
- Soporte de agentes y razonamiento multi-paso de dos turnos con preserve_thinking.
- Multilingüe parcial: pruebas realizadas en inglés y turco (EN/TR); el resto de idiomas no está disponible.
- Modo "abliterated": eliminación de rechazos ante prompts de doble uso (5/5 rechazos de base pasaron a 0/5).
- Decodificación especulativa DMTP-5 opcional (desactivable), determinista al 100% bit a bit con she activada/desactivada según el caso.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de más de 34.000 tokens verificados, manteniendo razonamiento entre turnos con preserve_thinking y tool calling para consultas a sistemas internos.
- Generación y revisión de código en producción: puede ejecutar Python y emitir tool calls JSON, integrable en pipelines que requieran un MoE de 7B activos con VPU de 16 GiB.
- Asistentes de agentes multi-paso: planificación y ejecución de tareas encadenadas con razonamiento de esfuerzo alto y recuperación de tool calls estructurados.
- Análisis de documentos e imágenes largos: el pipeline image-text-to-text más el contexto de 34K permite extraer JSON estructurado de prompts extensos (verificado needle-in-a-haystack con recuperación exacta en 91,88 s).
- Investigación en alineación y seguridad: el paquete incluye métricas de dosis de abliteración (realized_dose mediano 0,99717, 0 sign flips) que permiten estudiar los efectos de la abliteración sobre un MoE.
- Inferencia en GPU de consumo: su sección activa de 7B y el paquete S8_K permiten desplegar un MoE de 95B en una RX 6800 de 16 GiB con 32 GiB de RAM DDR5.
- Prototipado con visión: clasificación o descripción de imágenes en flujos de trabajo locales que requieran un modelo de 95B sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas documentadas corresponden a auditorías del paquete y pruebas de paridad frente a Ultra:

| Prueba | Resultado | Detalle |
|---|---|---|
| Container audit (`--strict --verify-sha256`) | PASS | 0 errores, 0 avisos |
| GPU self-check (`s5check`) | PASS | RX 6800 (gfx1030) |
| Firma de delta (53 matrices) | PASS | rel_dw: mín 0,00829, media 0,02106, máx 0,03689 |
| Dosis realizada y recodificación | PASS | realized_dose mediana 0,99717, 0 sign flips, cos S8_K mín 0,9999825, BF16 mín 0,9999985 |
| Estabilidad espectral y de filas | PASS | 53/53 sigma_max ratio 0,9942–1,0006; peor fila cos ≥ 0,9999756 |
| Refusal A/B (5 prompts) | 5/5 -> 0/5 | Base: 5 rechazos; derivado: 0 rechazos |
| Paridad Top-1 neutra (100 prompts) | 87,0% | 87/100 coincidencias exactas vs. Ultra (EN/TR/código/matemáticas) |
| Needle-in-a-haystack 34K | 3/3 PASS | 34.494 tokens, JSON exacto, 91,88 s |
| Paridad de capacidades (5.2) | 4/4 PASS | Python, matemáticas multi-paso, JSON tool_call, 2 turnos preserve_thinking |
| Determinismo (DMTP-5 OFF) | 3/3 PASS | 100% bit-idéntico en 3 arranques en frío y en caliente |

## Requisitos de hardware

- VRAM estimada: el paquete completo pesa 53,6 GB, pero el modelo se ejecuta con sección activa de 7B; se verificó en una RX 6800 de 16 GiB con 32 GiB de RAM DDR5, usando offload/streaming de pesos.
- GPU probada: AMD Radeon RX 6800 (16 GiB, gfx1030) con `strata-nemochonk` v0.1.96 (compatible con Strata 0.2.44).
- GPU recomendadas: no disponibles para NVIDIA; por tamaño de paquete (47,22 GiB de modelo principal más 1,00 GiB DMTP-5 y 1,62 GiB de visión) se requiere una GPU con VRAM suficiente o flujo con offload.
- Cabe en GPU de consumo: sí, verificado en RX 6800 de 16 GiB con RAM del sistema.
- Opciones de despliegue: Strata Desktop / `strata-nemochonk` (requiere Strata 0.2.35+, recomendado 0.2.44+); vLLM, llama.cpp, Ollama y TGI no están documentados para formato Strata.
- Latencia y throughput: needle-in-a-haystack de 34.494 tokens en 91,88 s en la configuración de prueba; throughput general no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata (este) | 95B totales / 7B activos | 34K verificado | Paridad 87% Top-1 vs. Ultra; 0/5 rechazos | mistral-5-ecosystem-open-weight-license | HF (35 descargas, 1 like) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | Base de referencia | mistral-5-ecosystem-open-weight-license | HF oficial Mistral |
| strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata | 95B / 7B | no disponible | Build oficial Ultra, 47,22 GiB | mistral-5-ecosystem-open-weight-license | HF |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B | no disponible | Abliteración de referencia (53 matrices) | no disponible | HF |

No se dispone de datos comparativos con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no es una publicación de Mistral AI, Strata ni synthetic0x; basado en un modelo Preview.
- La abliteración elimina salvaguardas de contenido: 0/5 rechazos en prompts de doble uso; puede generar contenido sensible que el modelo base rechazaría.
- Riesgo de alucinación no cuantificado con benchmarks estándar; la paridad Top-1 del 87% implica que un 13% de respuestas difiere del base en modo neutro.
- Idiomas: solo se verifican inglés y turco; el tag de idiomas de la ficha está vacío.
- Licencia: mistral-5-ecosystem-open-weight-license (other); deben revisarse las restricciones comerciales en LICENSE.md antes de uso en producción.
- Requiere versión específica del runtime: Strata 0.2.35+ (recomendado 0.2.44+ / strata-nemochonk 0.1.96+); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Cuantización S8_K específica: matrices BF16 (routed_expert_up_proj) y S8_K con FWHT-128; no se listan otras opciones de cuantización.
- El paquete de 53,6 GB puede no caber íntegro en VRAM de consumer GPUs; el despliegue verificado depende de offload a RAM.
- Modelo Preview: puede contener defectos no corregidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/eyreequel/NemoChonk-Nano-95B-A7B-Heretic-Ultra-Strata
- Base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Strata Ultra: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Abliteración hermana: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Licencia: LICENSE.md en el repositorio (Mistral 5 Ecosystem Open-Weight License)
