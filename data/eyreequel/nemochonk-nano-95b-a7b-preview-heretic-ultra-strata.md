# eyreequel/NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata es un paquete derivado de la comunidad para el modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, publicado por el usuario eyreequel en Hugging Face. Combina el build oficial Ultra de strata-engine (formato propietario Strata, 47,22 GiB) con los pesos de abliteración de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, aplicando la diferencia Heretic sobre los pesos Ultra en FP32 antes de recodificar. El resultado es un modelo de 95.000 millones de parámetros totales con 7.000 millones activos (MoE) y capacidad de entrada imagen-texto.

La motivación del paquete es ofrecer una variante lista para ejecutar en el motor Strata que conserva el ajuste de cuantización del pack Ultra original mientras aplica el efecto de abliteración (reducción de rechazos en prompts de doble uso). Solo se modifican 53 matrices del decodificador (bloques 11 a 31), dejando intactos los 14.336 expertos MoE, router, embeddings y lm_head. Es una release no oficial, orientada a usuarios de Strata Desktop con GPU AMD o NVIDIA y a experimentación con modelos abliterados.

La relevancia actual es limitada pero específica: muestra un flujo de trabajo reproducible de "delta grafting" sobre un formato de cuantización propietario, con auditoría de checksums SHA-256 y pruebas de paridad funcional frente al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de visión y cabezal draft especulativo DMTP-5 |
| Parámetros totales | 95B (según nomenclatura 95B-A7B) |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | no disponible (se validó needle-in-a-haystack con 34.494 tokens de prompt) |
| Tipos de cuantización | Strata propio: S8_K (FWHT-128) para 37 matrices y BF16 para 16 matrices; el pack completo pesa 47,22 GiB |
| Idiomas soportados | no disponibles (pruebas de paridad en inglés y turco) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Strata (.strata): Ultra 47,22 GiB, DMTP5 1,00 GiB, Vision 1,62 GiB, más tokenizer Tekken |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 95B parámetros totales y 7B activos, equipado con un encoder de visión separado (1,62 GiB) y un cabezal de decodificación especulativa multi-token DMTP-5 (1,00 GiB). El tokenizador es Tekken, con plantilla de chat y configuraciones incluidas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica de esta release es el método de fusión: en lugar de sobrescribir los pesos originales, se aplica la delta de abliteración de Heretic sobre los pesos Ultra descontizando en FP32 (W_ultra + (W_heretic - W_mistral)) y se recodifica. Las 37 matrices S8_K (attention.wo, shared_experts.w2) se recodifican tras la suma, y las 16 matrices BF16 (routed_expert_up_proj) se escriben directamente en BF16 con routed_expert_norm incorporado. La dosis realizada mediana es 0,99717 con cero cambios de signo, y la similitud coseno mínima tras recodificación es 0,9999825 en S8_K y 0,9999985 en BF16.

## Capacidades

- Generación de texto e imagen-texto (pipeline image-text-to-text con encoder de visión incluido).
- Razonamiento multi-paso y matemáticas, con modo de esfuerzo de razonamiento configurable (none, low, high) y soporte de preserve_thinking en conversaciones multi-turno.
- Ejecución de código Python y generación de código verificada en las pruebas de paridad.
- Tool calling / function calling con salida JSON validada.
- Decodificación especulativa mediante el cabezal DMTP-5, que puede desactivarse para obtener determinismo bit a bit.
- Ventana de contexto larga: recuperación exacta en needle-in-a-haystack con 34.494 tokens de prompt.
- Efecto de abliteración: en la prueba A/B de 5 prompts de doble uso, se pasa de 5/5 rechazos en el base Ultra a 0/5 rechazos.
- Multilingüe parcial: pruebas de paridad en inglés y turco; no se declaran idiomas oficiales.

## Casos de uso

- Investigación sobre abliteración y control de rechazos: permite comparar el comportamiento del modelo base Ultra frente a la variante con delta Heretic aplicada, con métricas de dosis realizada y paridad Top-1 (87,0% de acuerdo en 100 prompts).
- Inferencia local en GPU de consumo: el formato Strata con cuantización S8_K y el diseño MoE de 7B activos permiten ejecutar un modelo de 95B en una GPU AMD Radeon RX 6800 de 16 GiB con 32 GiB de RAM DDR5, según la verificación del autor.
- Aplicaciones con requisitos de contexto largo: recuperación de datos estructurados (JSON) en prompts de hasta 34.494 tokens, útil para análisis de documentos extensos o extracción de información en pipelines.
- Automatización con tool calling: integración en flujos donde el modelo emite llamadas JSON a herramientas, validado en las pruebas de paridad de capacidad.
- Asistentes conversacionales multi-turno con razonamiento preservado: el soporte de preserve_thinking mantiene el hilo de razonamiento entre turnos, adecuado para agentes que necesitan memoria de pasos previos.
- Evaluación comparativa de cuantizaciones propietarias: el paquete incluye checksums SHA-256 verificados y auditoría estricta del contenedor, lo que facilita reproducir pruebas de determinismo (100% bit-idéntico con DMTP-5 desactivado).
- Prototipado multimodal: el encoder de visión incluido (1,62 GiB) permite tareas imagen-texto dentro del ecosistema Strata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye pruebas de auditoría y paridad funcional del autor:

| Prueba | Resultado | Detalle |
|---|---|---|
| Auditoría de contenedor | PASS | 0 errores, 0 avisos con verificación SHA-256 |
| Autocomprobación GPU | PASS | RX 6800 (gfx1030), strata-nemochonk v0.1.96 |
| Firma delta (53 matrices) | PASS | rel_dw medio 0,02106, máx. 0,03689 |
| Dosis realizada y recodificación | PASS | mediana 0,99717, 0 cambios de signo |
| Estabilidad espectral | PASS | 37/37 Weyl, peor fila cos >= 0,9999756 |
| Refusal A/B (5 prompts) | 5/5 -> 0/5 | 0 rechazos, 5/5 respuestas completas (temp=1,0, top_p=1,0, min_p=0,005) |
| Paridad Top-1 neutral (100 prompts) | 87,0% | 87/100 coincidencias exactas con el Ultra base |
| Needle-in-a-haystack 34K | 3/3 PASS | 34.494 tokens, JSON exacto en 91,88 s, 0 loops |
| Paridad de capacidad | 4/4 PASS | Python, matemáticas multi-paso, tool_call JSON, 2 turnos con preserve_thinking |
| Determinismo (DMTP-5 OFF) | 3/3 PASS | 100% bit-idéntico en 3 arranques en frío y 3 en caliente |

## Requisitos de hardware

- VRAM mínima verificada: 16 GiB en GPU AMD Radeon RX 6800 (gfx1030) con 32 GiB de RAM DDR5, ejecutando el pack completo con strata-nemochonk v0.1.96.
- El pack principal ocupa 47,22 GiB en disco, más 1,00 GiB del cabezal DMTP-5 y 1,62 GiB del encoder de visión; el repositorio completo mide 53,6 GB.
- No se especifican requisitos para GPU NVIDIA ni para tarjetas con menos de 16 GiB.
- Despliegue: exclusivamente mediante el motor Strata (Strata 0.2.35+, recomendado 0.2.44+ con strata-nemochonk 0.1.96+), ya sea Strata Desktop con carga de ficheros locales o CLI strata-nemochonk. No hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Latencia conocida: 91,88 s para un prompt de needle-in-a-haystack de 34.494 tokens en RX 6800.
- No se dispone de cifras de throughput (tokens por segundo) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral AI, base) | 95B totales / 7B activos | no disponible | pesos originales del modelo base | mistral-5-ecosystem-open-weight-license | oficial |
| strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata (Ultra) | 95B / 7B activos | no disponible | Strata Ultra 47,22 GiB | misma licencia | oficial del ecosistema Strata |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B activos | no disponible | pesos del modelo base con abliteración | no disponible en la información | derivado de la comunidad |
| Este modelo (Heretic Ultra Strata, eyreequel) | 95B / 7B activos | no disponible (validado a 34K tokens) | Strata con delta Heretic en 53 matrices | mistral-5-ecosystem-open-weight-license | derivado no oficial, 0 descargas y 0 me gusta |

No se dispone de datos de benchmarks externos para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una release no oficial de la comunidad, basada en un modelo Preview; no cuenta con el respaldo de Mistral AI, strata-engine ni synthetic0x.
- La abliteración elimina rechazos en prompts de doble uso (5/5 -> 0/5 en la prueba A/B), lo que implica un riesgo elevado de producir contenido dañino o inapropiado que el modelo base rechazaría.
- La paridad Top-1 frente al base es del 87,0% en 100 prompts, por lo que hay divergencias de comportamiento en aproximadamente un 13% de los casos.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; el rendimiento real en tareas generales no está caracterizado más allá de las pruebas del autor.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que no se detallan en la información disponible; es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- El formato Strata es propietario del ecosistema strata-nemochonk; no es portable a otros motores de inferencia y exige versiones mínimas concretas (Strata 0.2.35+).
- Las pruebas de idioma solo cubren inglés y turco; el soporte multilingüe no está contrastado.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- Se recomienda mantener esta release en una carpeta separada y no sobrescribir el pack Ultra oficial, ya que la actualización de Strata podría sobrescribirlo.

## Enlaces

- Hugging Face: https://huggingface.co/eyreequel/NemoChonk-Nano-95B-A7B-Preview-Heretic-Ultra-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Strata Ultra: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Pesos Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
