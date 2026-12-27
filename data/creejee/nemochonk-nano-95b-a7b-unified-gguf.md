# CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Unified-GGUF es un repositorio de cuantizaciones GGUF unificadas del modelo NemoChonk-Nano-95B-A7B-Preview, un transformer MoE de tipo Mixtral derivado de la familia Mistral y publicado originalmente por mistralai. El autor del repositorio, CreeJee, consolida en un solo espacio Xet dos ramas de alineación (`Derisked/` y `Heretic-Uncensored/`) sobre una escalera de ocho niveles de cuantización (IQ2_XXS hasta UD-Q8_K_XL), orientada a ejecución local con llama.cpp.

El modelo sigue el patrón de mezcla de expertos con 95 000 millones de parámetros totales y aproximadamente 7 000 millones activos por token, lo que permite inferencia local en estaciones de trabajo con entre 36 GB y 128 GB de memoria. Incorpora soporte multimodal de visión mediante un proyector Pixtral y decodificación especulativa con un módulo de predicción de múltiples tokens (MTP) de profundidad 3.

La relevancia actual reside en que el repositorio ofrece artefactos listos para ejecución en llama.cpp, LM Studio y aplicaciones GUI, con plantilla de chat y valores de muestreo de Mistral ya embebidos, y con adaptadores LoRA separados para los modelos base sin modificar. Todo ello bajo la licencia de pesos abiertos del ecosistema Mistral 5.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyector de visión Pixtral y módulo MTP |
| Parametros totales | 95B (según denominación; recuento no verificado) |
| Parametros activos | ~7B (según denominación; recuento no verificado) |
| Longitud de contexto | Hasta 32 768 tokens en los ejemplos de ejecución; máxima no especificada por el autor |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q3_K_XL, MXFP4_MOE, UD-Q8_K_XL |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bloques de mezcla de expertos heredada de Mistral: 56 expertos enrutados en total, de los cuales ninguno fue modificado en las ediciones de destilado. El repositorio indica que las ediciones del tronco denso afectan a 312 proyecciones y se fusionan en una sola pasada en FP32/FP64, con el orden de filas `[R=3, H=24, D]` en `llama.cpp` para las proyecciones `attn_k`/`attn_v`.

La rama `Derisked/` mantiene la alineación de seguridad original de Mistral junto con una variante de razonamiento conciso (`Concise v2`, β*=1.00) que reduce entre un 45 % y un 54 % la longitud de los bucles de razonamiento (etiquetas think) y aumenta la tasa de finalización con presupuesto de 4K. La rama `Heretic-Uncensored/` aplica una edición de baja tasa de falsos rechazos sobre el tronco denso, manteniendo la misma condensación de razonamiento. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO específicos para esta variante.

## Capacidades

- Generación de texto conversacional con modo de razonamiento configurable mediante `reasoning_effort` (valores `low`, `medium`, `high`, `max`).
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el proyector de visión Pixtral (`mmproj`).
- Razonamiento paso a paso condensado, con reducción de bucles de pensamiento respecto al modelo base.
- Decodificación especulativa nativa mediante módulo MTP de profundidad 3 (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Soporte de `tool calling` y plantillas de chat Jinja (`--jinja`), según la configuración de llama-server documentada.
- Variante sin censura orientada a red-teaming y escritura creativa.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Ejecución local de asistente conversacional en estación de trabajo de 64 GB: descargando `IQ3_S` (~44,2 GB) con `llama-server --jinja -ngl 99 -fa on -c 32768`, el modelo opera con 32K de contexto en una única GPU o en CPU+GPU.
- Red-teaming y evaluación de seguridad: la rama `Heretic-Uncensored/` permite generar respuestas sin filtros para probar defensas y medir tasas de falsos rechazos en pipelines de auditoría.
- Análisis de documentos con imágenes: combinando `mmproj-*Q8_0.gguf` con el modelo principal se pueden procesar capturas, diagramas o páginas escaneadas dentro de un flujo conversacional.
- Generación de código asistida en entornos sin conexión: el modelo se ejecuta íntegramente en local con llama.cpp, sin dependencia de API externa, y admite `tool calling` mediante la plantilla Jinja embebida.
- Investigación de cuantizaciones de bajo bit: el repositorio publica comparativas KL y de top-1 entre niveles (por ejemplo, Mean KL 0.0179 para IQ3_S frente a 0.0537 para IQ2_S), útil para estudiar compromisos calidad/memoria.
- Despliegue en LM Studio o aplicaciones GUI: basta con descargar un único `.gguf` (o dos shards para `MXFP4_MOE`/`UD-Q8_K_XL`) y, opcionalmente, el `mmproj`, dado que los valores de muestreo de Mistral ya vienen embebidos.
- Aceleración de inferencia con decodificación especulativa: usando el borrador MTP de `shared/` se reduce la latencia de generación en configuraciones de 64 GB o más.

## Benchmarks y rendimiento

El autor publica métricas internas de cuantización en `verification/nemochonk_published_benchmarks.json`, pero no se han proporcionado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Métricas de cuantización declaradas por el autor:

| Nivel | Métrica declarada |
|---|---|
| IQ2_S (Xylolabs v3) | Mean KL 0.0537, Top-1 91.15 % |
| IQ3_S | Mean KL 0.0179 |
| MXFP4_MOE | Mean KL 0.0019 (idéntico a UD-Q4_K_XL) |

## Requisitos de hardware

- VRAM/RAM estimada según tier documentado por el autor: 36–40 GB para IQ2_XXS/IQ2_XS; 48 GB para IQ2_S; 64 GB para IQ3_XXS/IQ3_S/Q3_K_XL (punto óptimo recomendado); 80–96 GB para MXFP4_MOE; 96–128 GB para UD-Q8_K_XL.
- GPU recomendadas: no especificadas por el autor. Por los tamaños de cuantización, las configuraciones de 64 GB y superiores encajan en aceleradores como A100 80GB, H100 o configuraciones duales de gama alta; no disponible confirmación por parte del autor.
- ¿Cabe en GPU de consumo? El tier IQ2_XXS (29,94 GB) e IQ2_XS (32,86 GB) son los únicos que se acercan a GPUs de consumo con 32–48 GB; el resto requiere hardware profesional o descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y aplicaciones GUI compatibles con GGUF; el autor menciona una matriz de cuatro motores sin detallar en la información disponible.
- Latencia y throughput: no disponibles. Se menciona la decodificación especulativa MTP de profundidad 3 como mecanismo para reducir latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Unified-GGUF | 95B totales / ~7B activos | hasta 32K en ejemplos | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | licencia Mistral del modelo base | safetensors en Hugging Face |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | igual | no disponible | licencia del modelo base | GGUF en Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | igual | no disponible | licencia del modelo base | GGUF en Hugging Face |

No se dispone de comparativas frente a Mixtral 8x7B, Mixtral 8x22B u otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (95B/A7B) figura sin verificar según el aviso del autor, por lo que no debe inferirse VRAM a partir de esas cifras sin medir con los tamaños reales de cuantización.
- La rama `Heretic-Uncensored/` elimina mecanismos de rechazo de contenido sensible; su uso en producción con usuarios finales supone riesgo legal y reputacional, y está orientada a investigación y red-teaming.
- Riesgo de alucinación propio de modelos de razonamiento con modo de pensamiento: el autor menciona bucles de razonamiento que la variante `Concise v2` reduce, pero no elimina.
- No se detallan idiomas soportados ni resultados de benchmarks estándar; la evaluación debe hacerse en el dominio objetivo antes de adoptar el modelo.
- Los adaptadores LoRA de `lora/` son solo para los GGUF base sin modificar: aplicar `--lora` sobre los archivos de `Derisked/` o `Heretic-Uncensored/` duplicaría la edición, según el propio autor.
- El repositorio ocupa 709,2 GB: es imprescindible usar `--include` en `hf download` para no descargar todos los tiers y ramas.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": hay que revisar `LICENSE.md` para comprobar condiciones de uso comercial y redistribución.
- Los ficheros `MXFP4_MOE` y `UD-Q8_K_XL` son multivariante (dos shards); cargar solo un shard provoca error de carga.

## Enlaces

- Repositorio: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización base ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Cuantización base Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Cuantización base Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/blob/main/LICENSE.md
- Verificación de benchmarks del autor: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/blob/main/verification/nemochonk_published_benchmarks.json
