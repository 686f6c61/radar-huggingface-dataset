# cody-li/gemma4-12b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`cody-li/gemma4-12b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-12b-it`, publicado por el usuario cody-li en Hugging Face. El modelo tiene 11.959.730.224 parámetros (aproximadamente 12B) y se distribuye en formato safetensors de 16 bits, con un tamaño de repositorio de 24,0 GB. La arquitectura declarada en los metadatos es `gemma4_unified`, y el pipeline es `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto).

El ajuste se ha realizado con Unsloth y la librería TRL de Hugging Face, según declara la model card, lo que sugiere un proceso de entrenamiento optimizado para reducir el consumo de memoria y acelerar el fine-tuning. El modelo está orientado a conversación y etiquetado como compatible con text-generation-inference y endpoints. Su relevancia radica en ser un ejemplo de adaptación de un modelo Gemma 4 multimodal de 12B mediante fine-tuning ligero, con licencia Apache 2.0, lo que facilita su uso comercial.

La información pública disponible es muy escasa: no se especifican el dataset de entrenamiento, la tarea concreta del fine-tuning (el sufijo "atc" no se aclara), ni resultados de evaluación. La ficha se completa con los datos disponibles y se marcan explícitamente como "no disponible" los apartados sin información.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, según metadatos) |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/gemma-4-12b-it |
| Tamaño del repositorio | 24,0 GB |
| Librería | transformers |
| Fecha de creación | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it`, un modelo de la familia Gemma 4 con arquitectura `gemma4_unified` y capacidad multimodal (image-text-to-text). El ajuste fino se realizó con Unsloth y TRL, según la model card, lo que implica técnicas de entrenamiento eficiente en memoria (como LoRA/QLoRA o kernels optimizados) y una fusión posterior de los adaptadores en un checkpoint de 16 bits (el sufijo "merged-16bit" del nombre lo confirma).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del fine-tuning. Tampoco se detalla qué significa "atc" en el nombre del modelo ni el propósito exacto del ajuste. La model card únicamente indica que el entrenamiento fue "2x faster" con Unsloth y TRL.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base Gemma 4.
- Razonamiento y generación de código: capacidades esperables del modelo base Gemma 4, aunque no se documentan específicamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imágenes junto con texto y mantener conversaciones multi-turno, adecuado para aplicaciones de atención al cliente que requieran interpretar capturas, documentos o fotos.
- Descripción y análisis de imágenes en flujos de trabajo: integración en pipelines que necesiten generar descripciones o extraer información de imágenes acompañadas de instrucciones textuales.
- Prototipado de aplicaciones de visión-lenguaje: al ser un checkpoint de 12B en 16 bits con licencia Apache 2.0, sirve para experimentar con tareas image-text-to-text en entornos de investigación.
- Fine-tuning adicional: al estar publicado en safetensors y ser compatible con transformers, puede usarse como punto de partida para nuevos ajustes con Unsloth/TRL.
- Despliegue mediante text-generation-inference: la etiqueta `text-generation-inference` y `endpoints_compatible` facilitan su servicio en infraestructura de Hugging Face o propia.
- Evaluación comparativa de fine-tunings: útil como referencia para comparar el efecto de ajustes ligeros sobre el modelo base Gemma 4 12B en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 24 GB solo para pesos (12B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 32-40 GB para contexto moderado.
- GPU recomendadas: A100 40GB/80GB, H100, L40S; en consumer GPU, una RTX 4090 (24 GB) queda justa en 16 bits y requeriría cuantización.
- Cuantización a 8 bits: ~12-14 GB de VRAM, viable en RTX 4090 y GPUs de 16 GB con contexto limitado.
- Cuantización a 4 bits: ~7-8 GB de VRAM, viable en GPUs consumer de 12-16 GB (RTX 3060 12GB, RTX 4070, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si el modelo base lo soporta), llama.cpp/Ollama mediante conversión a GGUF (no se proporciona GGUF oficial).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cody-li/gemma4-12b-atc-finetune-32-64-v4-merged-16bit | ~12B | no disponible | Apache 2.0 | Fine-tuning multimodal de Gemma 4 12B |
| unsloth/gemma-4-12b-it (modelo base) | ~12B | no disponible | Apache 2.0 | Modelo base oficial sin ajuste |
| Gemma 4 12B (familia) | ~12B | no disponible | Apache 2.0 | Arquitectura gemma4_unified multimodal |

La comparativa se limita al modelo base y a la familia Gemma 4, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Información muy escasa: no hay dataset, hiperparámetros ni evaluación publicados, por lo que el comportamiento real del fine-tuning es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje de 12B; sin benchmarks no se puede cuantificar.
- Soporte de idiomas limitado al inglés según los metadatos; el rendimiento en castellano no está garantizado.
- El sufijo "atc" no está documentado; se desconoce la tarea específica para la que se ajustó.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 (la model card declara apache-2.0 para este checkpoint).
- Sin cuantizaciones GGUF oficiales publicadas; el despliegue en consumer GPU requiere conversión manual.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-12b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
