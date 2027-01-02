# hanzoai/zen-pro

## Resumen

Zen Pro es un checkpoint de 8B parámetros de la familia Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. La versión `hanzoai/zen-pro` es una edición empresarial derivada por ajuste fino del modelo canónico `zenlm/zen-pro`, distribuida para Hanzo Cloud, la API `api.hanzo.ai` y el motor `hanzo-engine`. El modelo está etiquetado como `qwen3` en el Hub, por lo que se apoya en la familia Qwen3 como arquitectura de referencia.

Su rasgo diferencial es la exposición de siete "presets" de dominio (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate) que comparten los mismos pesos y se seleccionan mediante *system prompt*, sin duplicar los 16,38 GB del repositorio. Es relevante para equipos que necesitan un único artefacto desplegable capaz de cubrir razonamiento general, análisis financiero, extracción de cláusulas legales, síntesis biomédica, generación de SQL y traducción, con licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3` en el Hub; detalles internos no disponibles) |
| Parámetros totales | 8.190.735.360 (~8,19B) |
| Parámetros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y multilingue (sin listado exhaustivo de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,38 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de ~8,19B parámetros, marcado en el Hub con la etiqueta `qwen3`, lo que indica que parte de la familia Qwen3. La variante `hanzoai/zen-pro` es un ajuste fino (`base_model_relation: finetune`) sobre el checkpoint canónico `zenlm/zen-pro`, orientado a la distribución empresarial y agéntica de Hanzo AI. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación operativa principal no es arquitectónica sino de empaquetado: un único repositorio de pesos sirve siete perfiles de dominio activados por system prompt (Pro, Finance, Legal, Medical, Multilingual, SQL y Translate), lo que evita mantener siete copias de los mismos pesos (el modelo card cifra el ahorro en 98,3 GB de pesos idénticos). El autor recomienda no usar estos presets como asesoramiento financiero, legal o médico formal.

## Capacidades

- Generación de texto general, razonamiento, redacción y análisis con el preset Pro.
- Análisis de terminología financiera, filings y documentos contables (preset Finance).
- Extracción de cláusulas, resumen de documentos legales y organización de notas de cumplimiento (preset Legal).
- Síntesis de literatura biomédica y terminología clínica (preset Medical).
- Comprensión y escritura multilingüe preservando matices (preset Multilingual).
- Razonamiento sobre esquemas relacionales y generación de SQL estándar de solo lectura (preset SQL).
- Traducción fiel e idiomática entre pares de idiomas (preset Translate).
- Plantilla de chat (`apply_chat_template`) con roles system/user/assistant, apta para integración con endpoints compatibles (`endpoints_compatible`, `text-generation-inference`).
- Soporte de tool calling, function calling y razonamiento multi-paso agéntico: no documentado en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno mediante la plantilla de chat y el preset Pro, con instrucciones de tono y brevedad en el system prompt. El contexto máximo no está publicado, por lo que conviene validar la ventana real antes de producción.
- Generación de SQL asistida: el preset SQL produce consultas estándar y de solo lectura a partir de un esquema aportado en el prompt, adecuado para asistentes de BI o herramientas de consulta interna.
- Análisis de documentos financieros: el preset Finance resume métricas y disclosures de filings; al compartir pesos con el preset Legal, un mismo despliegue puede alternar entre ambos perfiles.
- Revisión contractual y cumplimiento: el preset Legal extrae cláusulas y organiza notas de cumplimiento, útil como primer filtro en flujos de revisión documental supervisada.
- Síntesis de literatura biomédica: el preset Medical resume textos clínicos y publicaciones; encaja en herramientas de apoyo a la revisión bibliográfica, nunca en decisión clínica.
- Traducción técnica de pasajes: el preset Translate traslada documentación preservando tono y formato, con opción de combinarse con el preset Multilingual para interfaces multi-idioma.
- Migración y modernización de consultas: el preset SQL traduce esquemas legados a consultas nuevas y documenta el resultado, integrable en pipelines de BI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~16-17 GB para los 8,19B parámetros más overhead de activaciones y KV cache; en cuantización de 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas para fp16: NVIDIA A100 40/80 GB, H100, L40S; para cuantización 8/4 bits: RTX 4090 24 GB, RTX 4080 16 GB.
- Cabe en GPU de consumo con cuantización: RTX 4090 (fp16 ajustado y 8/4 bits), RTX 4080 16 GB (8/4 bits), GPUs de 24 GB en general.
- Opciones de despliegue documentadas: `transformers` (AutoModelForCausalLM con `device_map="auto"`), Text Generation Inference (`text-generation-inference`) y endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Presets/dominio | Disponibilidad |
|---|---|---|---|---|---|
| Zen Pro (hanzoai/zen-pro) | ~8,19B | no disponible | Apache-2.0 | 7 presets por system prompt | Hugging Face, transformadores e infraestructura Hanzo |
| Zen 6 (zenlm/zen6) | no disponible | no disponible | no disponible | no disponible | citado en la model card como modelo insignia |
| Zen 7 (zenlm/zen7-35b-a3b) | ~35B totales, ~3B activos (MoE, segun el nombre) | no disponible | no disponible | no disponible | citado en la model card como modelo insignia |

No hay datos de rendimiento comparativos publicados en la información disponible. Las alternativas más directas serían otros modelos de ~8B con licencia permisiva, pero no se aportan cifras para compararlos objetivamente.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; como todo modelo entrenado con datos masivos, es probable que herede sesgos de su corpus.
- Riesgo de alucinación no cuantificado: los presets Finance, Legal y Medical emiten contenido sensible; el propio modelo card advierte de que no debe usarse como asesoramiento financiero, legal o médico formal.
- La longitud de contexto no está publicada, lo que dificulta planificar flujos con documentos largos.
- Listado de idiomas incompleto: solo se declara "en" y "multilingual"; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si hay avisos adicionales.
- Es un ajuste fino de un checkpoint canónico: la calidad depende en gran medida de la redacción del system prompt de dominio.
- El modelo no tiene descargas ni valoraciones registradas en el Hub en la fecha de creación (2027-01-01), por lo que no hay evidencia externa de calidad en producción.
- No se ofrecen variantes cuantizadas ni GGUF en el repositorio; la cuantización sería responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-pro
- Modelo canónico base: https://huggingface.co/zenlm/zen-pro
- Colección Zen Pro 8B: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- API Hanzo: https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 6: https://huggingface.co/zenlm/zen6
