# cody-li/gemma4-26b-atc-finetune-32-64-v5-merged-16bit

## Resumen
`cody-li/gemma4-26b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (fine-tuning) del modelo `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario `cody-li` (la model card atribuye el desarrollo a "xl-24") bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto como salida. El identificador sugiere una variante Gemma 4 de 26B de parámetros totales con arquitectura MoE (A4B sugiere aproximadamente 4B de parámetros activos), aunque la model card no detalla la arquitectura.

El modelo se ha fusionado a 16 bits (`merged-16bit`) tras un entrenamiento realizado con Unsloth y TRL, lo que indica un flujo típico de fine-tuning LoRA/QLoRA posteriormente fusionado en pesos completos. El repositorio ocupa 51,6 GB y contiene 25.805.936.206 parámetros según los metadatos del Hub. Está pensado para inferencia con transformers y text-generation-inference, y declara únicamente el idioma inglés. Su relevancia es limitada: no tiene descargas ni "likes" y la model card es mínima, por lo que debe tratarse como un experimento de ajuste fino sin documentación técnica exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 25.805.936.206 (≈25,8B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ≈4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 16 bits (merged-16bit); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento
La información disponible indica que el modelo deriva de `unsloth/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 con capacidad multimodal (entrada de imagen y texto). El sufijo A4B del modelo base apunta a una arquitectura de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos, pero la model card no confirma ni detalla esta configuración. No se especifican número de capas, dimensión de atención, mecanismo de atención ni longitud de contexto.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según la model card, y posteriormente se fusionó a 16 bits. No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras técnicas de alineación. Tampoco se describe ninguna innovación técnica específica del ajuste (por ejemplo, decodificación especulativa o atención lineal). El nombre del repositorio (`atc-finetune-32-64-v5`) sugiere un fine-tuning sobre un dataset o tarea concreta con hiperparámetros 32/64 y versión 5, pero no hay información que lo confirme.

## Capacidades
- Generación de texto multimodal: acepta imágenes y texto como entrada y produce texto (pipeline image-text-to-text).
- Razonamiento y generación de texto en inglés, heredados del modelo base Gemma 4.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints y text-generation-inference (etiquetas `endpoints_compatible` y `text-generation-inference`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, audio, visión avanzada): no disponible; la visión básica está implícita en el pipeline image-text-to-text.

## Casos de uso
- Descripción y etiquetado de imágenes en inglés: el modelo puede recibir una imagen y generar una descripción textual o etiquetas, aprovechando su pipeline image-text-to-text.
- Asistente conversacional multimodal en inglés: integrado vía text-generation-inference o endpoints, puede gestionar diálogos multi-turno con entrada de imagen y texto.
- Extracción de información de documentos escaneados en inglés: al aceptar imagen y texto, puede transcribir o resumir contenido visual.
- Prototipado de aplicaciones de visión-lenguaje: útil para experimentar con un modelo Gemma 4 ajustado antes de llevarlo a producción.
- Evaluación de fine-tunings: sirve como referencia para comparar el efecto del ajuste de Unsloth sobre el modelo base `unsloth/gemma-4-26B-A4B-it`.
- Investigación sobre MoE multimodal: si se confirma la arquitectura MoE con ≈4B activos, puede emplearse para estudiar eficiencia de inferencia en modelos mixtos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en 16 bits: aproximadamente 51,6 GB de pesos, por lo que se necesita al menos ~55-60 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para pesos en 16 bits.
- ¿Cabe en GPU de consumo? No en 16 bits; sería necesario cuantizar a 8 bits (~26 GB) o 4 bits (~13 GB) para GPUs como RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se han publicado versiones cuantizadas en el repositorio.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles según las etiquetas; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cody-li/gemma4-26b-atc-finetune-32-64-v5-merged-16bit | ≈25,8B (MoE, ≈4B activos sin confirmar) | no disponible | Apache 2.0 | Fine-tuning multimodal en inglés, sin benchmarks |
| unsloth/gemma-4-26B-A4B-it | ≈26B (A4B) | no disponible | Apache 2.0 | Modelo base del que deriva; documentación más completa en su repositorio |
| Gemma 3 / Gemma 2 (variantes de 27B) | ≈27B | no disponible | Gemma Terms | Alternativas de la familia Gemma, con licencia distinta (no Apache 2.0) |

No se dispone de datos de rendimiento para comparar directamente; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- Model card mínima: no hay documentación de dataset, hiperparámetros ni evaluación, lo que dificulta validar su calidad.
- Sesgos conocidos: no documentados; al derivar de Gemma 4 y entrenarse en inglés, es probable que herede sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no evaluado; sin benchmarks no puede cuantificarse.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `unsloth/gemma-4-26B-A4B-it` mantenga compatibilidad de licencia.
- Caveat para producción: 0 descargas y 0 "likes" sugieren un modelo experimental no validado; el tamaño de 51,6 GB exige hardware de gama alta.
- Longitud de contexto desconocida: no puede planificarse su uso en tareas de contexto largo sin verificación previa.

## Enlaces
- Hugging Face: https://huggingface.co/cody-li/gemma4-26b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
