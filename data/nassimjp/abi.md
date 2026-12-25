# nassimjp/ABI

## Resumen

ABI es un modelo multimodal image-text-to-text publicado por el usuario nassimjp en Hugging Face. Se trata de un ajuste fino (fine-tuning) en precisión de 16 bits (FP16) del modelo Eas00000n/RepressedMouse, etiquetado con la arquitectura gemma4_unified dentro de la familia Gemma 4. El modelo resuelve tareas de generación de texto a partir de entradas combinadas de imagen y texto, y está orientado a uso conversacional en inglés.

El modelo cuenta con 11.959.730.224 parámetros según los metadatos del Hub y un repositorio de 24,0 GB, coherente con pesos en FP16 y con el formato safetensors. Se ha entrenado con Unsloth y la librería TRL, lo que según la model card permitió un entrenamiento 2x más rápido. Su licencia es Apache 2.0, lo que facilita el uso comercial y la redistribución.

Es relevante ahora porque combina una arquitectura multimodal reciente (gemma4_unified) con un pipeline image-text-to-text listo para transformers y text-generation-inference, aunque el modelo es muy reciente (publicado el 25 de diciembre de 2026) y no cuenta aún con descargas ni likes, por lo que su validación comunitaria es nula.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, según tags) |
| Parámetros totales | 11.959.730.224 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en FP16 16-bit) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a gemma4_unified, un modelo de la familia Gemma 4 con capacidades multimodales de entrada imagen y texto (pipeline image-text-to-text). Los pesos se distribuyen en formato safetensors con 11.959.730.224 parámetros totales. No se dispone de información detallada sobre el número de capas, dimensiones de atención, mecanismo de atención visual o tamaño de vocabulario en la documentación proporcionada.

El entrenamiento se realizó mediante ajuste fino desde el modelo base Eas00000n/RepressedMouse, partiendo de pesos en FP16 (16-bit). El autor indica que el entrenamiento se hizo 2x más rápido con Unsloth y la librería TRL de Hugging Face. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni si se aplicaron etapas de alineación adicionales; todos esos datos quedan como no disponibles.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas multimodales imagen-texto (image-text-to-text): generación de respuestas a partir de descripciones visuales y texto combinado.
- Compatibilidad con el pipeline de transformers y con text-generation-inference para despliegue en servidor.
- Modelo etiquetado como conversacional, adecuado para diálogo de tipo chat.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento agéntico y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal conversacional: el modelo puede recibir una imagen y una pregunta de texto y generar una respuesta descriptiva, útil como base para prototipos de asistentes visuales en inglés.
- Descripción automática de escenas en inglés: generación de descripciones de imágenes para aplicaciones de accesibilidad, con la salvedad de que es una carga base sobre la que se realizó un ajuste fino.
- Moderación de contenido visual asistida por texto: uso del pipeline image-text-to-text para generar etiquetas o resúmenes de imágenes que luego alimenten un sistema de clasificación.
- Extracción de información estructurada a partir de imágenes: preguntas concretas sobre el contenido de una captura de pantalla o documento escaneado, con salida en texto.
- Prototipado rápido con transformers y text-generation-inference: el modelo incluye tag tgi y endpoint compatible, lo que permite probar un servicio multimodal sin construir un pipeline desde cero.
- Evaluación de modelos base de Gemma 4 para fine-tuning posterior: ABI está publicado en FP16 con safetensors, lo que facilita continuar ajustes finos o aplicar cuantizaciones posteriores con herramientas compatibles con diferenciales estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 24 GB solo para pesos (11.959.730.224 parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: en torno a 12 GB para pesos; con 4 bits, aproximadamente 6-7 GB, sin datos de precisión exactos publicados.
- GPU recomendadas: GPUs con al menos 24 GB de VRAM como RTX 4090 o A5000 en FP16; A100 40/80 GB y H100 para despliegues en servidor con mayor contexto o concurrencia.
- Solo cabe en GPU de consumo en cuantizaciones de 8 bits o inferiores; en FP16 no entra en gráficas de 16 GB sin offload a CPU.
- Opciones de despliegue: transformers, text-generation-inference (tag tgi), endpoints compatibles, y en principio libs compatibles con gemma4_unified; no se indica disponibilidad específica de bucket GGUF ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos directamente comparables de misma categoría y tamaño con datos de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| nassimjp/ABI | 11.959.730.224 | no disponible | Apache 2.0 | recién publicado (0 descargas) |
| Eas00000n/RepressedMouse | no disponible | no disponible | no disponible | modelo base del ajuste fino |
| Alternativas de 12B multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; siendo un ajuste fino sobre un modelo base de Gemma 4, puede heredar sesgos genéricos del modelo original y del dataset de ajuste, ambos no detallados.
- Riesgo de alucinación: sin datos de evaluación, no es posible cuantificar la tasa de alucinación; en tareas de descripción de imágenes conviene validar las salidas.
- Limitaciones de idioma: solo se declara inglés (en); no hay soporte documentado para castellano ni otros idiomas.
- Contexto: se desconoce la longitud de contexto soportada, lo que dificulta planificar aplicaciones con entradas largas o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución, siempre que se cumplan las condiciones de atribución y se incluya el texto de la licencia.
- Estado del modelo: 0 descargas y 0 likes en el momento de la consulta; el ajuste fino no cuenta con evaluación pública, por lo que para producción sería necesario realizar pruebas propias.
- El tag base_model:finetune indica un dependiente ajuste fino; los componentes originales del modelo Gemma 4 podrían tener condiciones adicionales que conviene revisar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/ABI
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Unsloth: https://github.com/unslothai/unsloth
