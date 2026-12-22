# meltingfeet/Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

El modelo identificado como `meltingfeet/Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors` es un repositorio alojado en Hugging Face que actúa como copia de seguridad (backup) de un modelo derivado de la familia Qwen4, concretamente un fine-tune del checkpoint `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`. Por la nomenclatura del identificador (35B-A3B) y las etiquetas asociadas (`qwen4_moe`, `moe`, `mtp`), se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que sugiere una inferencia eficiente en términos de cómputo activo.

El modelo está orientado a tareas multimodales (pipeline `image-text-to-text`), con soporte declarado para visión, generación de código, agentes, razonamiento multi-paso y roleplay. La variante "Uncensored" indica que se ha aplicado un proceso de eliminación o reducción de rechazos (alignment removal), algo habitual en la comunidad de fine-tunes abiertos. El repositorio está restringido (gated) y no presenta descargas ni likes en el momento de la consulta, lo que sugiere que es un artefacto reciente o de uso privado.

La relevancia de esta ficha es limitada: la información pública disponible es escasa (solo metadatos del repositorio), por lo que muchos parámetros técnicos se marcarán como "no disponible". Se documenta lo que sí aparece explícitamente en las etiquetas y metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con Multi-Token Prediction (MTP) según etiquetas |
| Parametros totales | ~35B (según nomenclatura 35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (nativo); no se detallan otras cuantizaciones en el repo |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | apache-2.0-with-hauhaucs-attribution (licencia personalizada con atribución a HauhauCS) |
| Formato de pesos | safetensors (BF16) |
| Librería | transformers |
| Pipeline | image-text-to-text (multimodal) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas es `qwen4_moe`, lo que indica una variante MoE de la familia Qwen4. Con 35B parámetros totales y ~3B activos, el modelo sigue el patrón típico de los MoE modernos (similar a Qwen2.5-MoE o DeepSeek-MoE) donde solo una fracción de expertos se activa por token, reduciendo el coste computacional de inferencia frente a un modelo denso de 35B. La etiqueta `mtp` sugiere soporte de Multi-Token Prediction, técnica de decodificación especulativa que predice varios tokens por paso para acelerar la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. El sufijo "Uncensored" y "Aggressive" en el modelo base indica que se ha realizado un fine-tune orientado a eliminar restricciones de seguridad, pero no se documenta el procedimiento. El repositorio es una copia de seguridad de un checkpoint ya existente, sin información adicional sobre el proceso de entrenamiento. El tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos no están realmente subidos o el repositorio está vacío/incompleto.

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas `conversational`, `rp`, `roleplay`).
- Razonamiento multi-paso y modo agente (`agentic`, `multi-step reasoning` implícito en la etiqueta `agentic`).
- Generación de código (`coding`).
- Capacidades multimodales de visión: el pipeline `image-text-to-text` y la etiqueta `vision` indican soporte de entrada de imágenes junto con texto.
- Soporte multilingüe: inglés, chino y otros idiomas (`multilingual`).
- Modo "uncensored": reducción de rechazos en respuestas, orientado a roleplay y contenido sin filtros.
- Multi-Token Prediction (MTP) para decodificación acelerada.
- Compatibilidad con endpoints y vLLM (`endpoints_compatible`, `vllm`).
- No se documenta explícitamente soporte de tool calling / function calling, aunque la etiqueta `agentic` sugiere que podría estar presente. Se marca como no disponible.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo está etiquetado explícitamente como `rp` y `roleplay`, y la variante "Uncensored" lo hace adecuado para mantener personajes sin rechazos, con contexto multilingüe (en/zh).
- Generación de código asistida: la etiqueta `coding` y la arquitectura MoE con ~3B activos permiten integrarlo en asistentes de programación con coste de inferencia reducido frente a un denso de 35B.
- Agentes autónomos multi-paso: la etiqueta `agentic` y MTP sugieren uso en pipelines de agentes donde se requiere razonamiento encadenado y generación rápida.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` permite tareas de captioning, VQA o extracción de información de imágenes combinadas con texto.
- Despliegue en producción con vLLM: la etiqueta `vllm` y `endpoints_compatible` indican que el modelo puede servirse mediante vLLM para endpoints compatibles con OpenAI, aprovechando la eficiencia MoE.
- Fine-tuning posterior: al estar en BF16 y safetensors, es adecuado como base para nuevos fine-tunes (por ejemplo, dominios específicos en inglés o chino) sin necesidad de reconstruir pesos.
- Investigación sobre alineación y modelos "uncensored": útil para estudiar el efecto de eliminar rechazos en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~70 GB para los 35B parámetros totales (2 bytes por parámetro), más overhead de activaciones y KV cache. No cabe en GPUs consumer de 24 GB en BF16.
- En cuantización de 8 bits: ~35 GB, requiere A100 40GB/80GB, H100 o similar.
- En cuantización de 4 bits: ~18-20 GB, podría caber en RTX 4090 (24 GB) con margen ajustado, aunque no se documentan cuantizaciones GGUF/AWQ en el repo.
- GPU recomendadas: A100 80GB, H100, o múltiples RTX 4090 en tensor parallel. Para uso con ~3B activos, el throughput es mejor que un denso de 35B, pero la memoria total sigue siendo el cuello de botella.
- Opciones de despliegue: vLLM (etiqueta explícita), transformers, y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meltingfeet/Backup2026-12-22-...-35B-A3B-Uncensored-Genesis | ~35B totales / ~3B activos (MoE) | no disponible | apache-2.0-with-hauhaucs-attribution | Gated |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 (modelo base) | ~35B / ~3B activos (MoE) | no disponible | no disponible | Público (según base_model) |
| Qwen2.5-MoE (referencia de familia similar) | 14.3B totales / 2.7B activos | 32K-128K según variante | Apache 2.0 / Qwen license | Público |
| DeepSeek-V2-Lite (referencia MoE) | 15.7B totales / 2.4B activos | 32K | DeepSeek license | Público |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y las alternativas se incluyen como referencia de categoría (MoE de ~3B activos). El modelo evaluado es una copia de seguridad de un fine-tune "uncensored", por lo que su licencia personalizada con atribución es más restrictiva que Apache 2.0 puro.

## Limitaciones y advertencias

- El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- El tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o el repositorio está incompleto; verificar antes de usar.
- La licencia `apache-2.0-with-hauhaucs-attribution` es personalizada y exige atribución a HauhauCS; revisar términos para uso comercial.
- Al ser una variante "Uncensored", el modelo puede generar contenido sensible, ofensivo o no filtrado; no es adecuado para aplicaciones orientadas al público sin moderación adicional.
- No se documentan benchmarks, contexto máximo, ni detalles de entrenamiento; el rendimiento real es desconocido.
- El soporte de tool calling / function calling no está confirmado explícitamente.
- El modelo es una copia de seguridad de otro checkpoint; puede no recibir mantenimiento ni actualizaciones.
- Riesgo de alucinación inherente a modelos de lenguaje; sin datos de evaluación no se puede cuantificar.
- Idiomas: inglés y chino principalmente; el soporte de español no está garantizado aunque la etiqueta `multilingual` esté presente.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
