# cody-li/gemma4-4b-atc-finetune-32-64-merged-16bit

## Resumen

`cody-li/gemma4-4b-atc-finetune-32-64-merged-16bit` es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 E4B instruccional publicado por Unsloth en versión cuantizada a 4 bits (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`). El autor del repositorio, cody-li, ha fusionado los adaptadores resultantes del entrenamiento y los ha exportado en precisión de 16 bits, dando lugar a un checkpoint de aproximadamente 8.000 millones de parámetros y 16 GB en el Hub. El pipeline declarado es `image-text-to-text`, por lo que el modelo conserva la capacidad de entrada de imágenes y texto del Gemma 4 base.

El nombre del repositorio sugiere un entrenamiento orientado a un dominio concreto (probablemente "ATC", aunque la model card no lo detalla) con una configuración de secuencia de 32 a 64, pero no se publica información sobre el dataset, hiperparámetros ni evaluación. La relevancia de esta ficha es limitada: se trata de un experimento personal con 0 descargas y 0 likes, sin documentación técnica más allá de la plantilla autogenerada por Unsloth. Aun así, sirve como ejemplo de flujo de trabajo de fine-tuning multimodal con Unsloth + TRL y de fusión de adaptadores a 16 bits.

La arquitectura subyacente corresponde a la familia Gemma 4 (transformer multimodal), con licencia Apache 2.0 y soporte declarado únicamente para inglés. No hay información verificable sobre el contexto máximo, la composición del dataset de ajuste ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo (pesos en 16 bits); el modelo base se entrenó desde una versión bnb-4bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | unsloth/gemma-4-E4B-it-unsloth-bnb-4bit |
| Pipeline | image-text-to-text |
| Tamano del repo | 16.0 GB |
| Libreria | transformers |
| Tags | text-generation-inference, unsloth, gemma4, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 E4B instruccional de Unsloth, que a su vez es una versión cuantizada a 4 bits (bitsandbytes) del Gemma 4 E4B-it oficial. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, y posteriormente los adaptadores se fusionaron con los pesos base y se exportaron en 16 bits. El resultado es un checkpoint estándar de `transformers` con 7.996.156.490 parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, la estrategia de congelación de capas ni hiperparámetros concretos. El sufijo "32-64" del nombre del repositorio podría referirse a longitudes de secuencia o a una configuración de entrenamiento por tramos, pero no está confirmado en la documentación. Tampoco se documentan innovaciones técnicas propias: el valor técnico del repo reside en demostrar el pipeline Unsloth → fusión → exportación a 16 bits para un modelo multimodal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Gemma 4 E4B-it.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), lo que permite preguntas sobre imágenes y descripción visual.
- Razonamiento y respuesta a instrucciones propias de un modelo "it" (instruction-tuned).
- Compatibilidad con `text-generation-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad de ser recargado y reajustado con `transformers` y Unsloth.
- No se documenta soporte explícito de tool calling, function calling, modo agente ni modo "thinking".
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.

## Casos de uso

- Evaluación de pipelines de fine-tuning multimodal: el repo sirve como referencia para reproducir un flujo Unsloth + TRL sobre Gemma 4 E4B, fusionar adaptadores y exportar a 16 bits antes de desplegar.
- Prototipado de asistentes visuales en inglés: al conservar la entrada imagen-texto, puede usarse para preguntas y respuestas sobre capturas, diagramas o fotografías en entornos de desarrollo.
- Experimentación académica con modelos de ~8B: su tamaño permite ejecutarlo en una GPU de 24 GB en 16 bits o en menos VRAM con cuantización posterior, útil para pruebas de concepto.
- Base para nuevos fine-tunes de dominio: al estar en 16 bits y en formato `safetensors` estándar, es un punto de partida más cómodo que el checkpoint bnb-4bit original para volver a entrenar.
- Integración en endpoints de Hugging Face: la etiqueta `endpoints_compatible` permite desplegarlo con TGI en infraestructura gestionada para demos internas.
- Comparación de efectos de la fusión de adaptadores: útil para medir cómo cambia el comportamiento respecto al Gemma 4 E4B-it original en tareas concretas.
- Generación de descripciones de imágenes en inglés dentro de pipelines de catalogación o accesibilidad, siempre que se valide la calidad tras el fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en 16 bits: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 18 y 22 GB según longitud de contexto y batch.
- GPU recomendadas para 16 bits: A100 40/80 GB, H100, L40S o RTX 4090 24 GB (esta última con batch pequeño y contexto moderado).
- En GPU de consumo: cabe en RTX 4090 24 GB en 16 bits con margen ajustado; en RTX 3090 24 GB de forma similar; en GPUs de 16 GB requeriría cuantización adicional (por ejemplo, 8 bits o 4 bits) no incluida en este repo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), y cuantización posterior con llama.cpp/Ollama o vLLM si se generan pesos compatibles; el repo no incluye GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-4b-atc-finetune-32-64-merged-16bit | ~8B | no disponible | imagen-texto | Apache 2.0 | Hub, 0 descargas |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | ~8B | no disponible | imagen-texto | Apache 2.0 | Hub público |
| Gemma 4 E4B-it (oficial) | ~8B | no disponible | imagen-texto | Apache 2.0 | Hub público |

La comparativa se limita a la familia Gemma 4 porque no se dispone de datos de rendimiento del fine-tune que permitan contrastarlo con alternativas de otros proveedores. Frente al modelo base, este checkpoint solo difiere en el ajuste de dominio y en la precisión de exportación (16 bits frente a bnb-4bit); no hay evidencia publicada de mejoras medibles.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento: no se puede evaluar sesgo, cobertura ni riesgo de sobreajuste al dominio "ATC".
- Riesgo de alucinación estándar de los modelos de ~8B, agravado por la falta de benchmarks que validen el fine-tune.
- Idioma limitado al inglés según la model card; no hay evidencia de buen rendimiento en castellano.
- Longitud de contexto no documentada; no debe asumirse la del Gemma 4 oficial sin verificar la configuración del tokenizador y del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el pipeline de Unsloth imponen sus propias condiciones que conviene revisar antes de producción.
- Repositorio con 0 descargas y 0 likes: no hay señal de comunidad ni validación externa; no se recomienda su uso en producción sin evaluación propia.
- El nombre del repo sugiere una configuración concreta (32-64) no explicada; posibles discrepancias entre el nombre y el comportamiento real del checkpoint.
- El autor declarado en la model card ("xl-24") no coincide con el propietario del repo en el Hub ("cody-li"), lo que añade incertidumbre sobre la procedencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cody-li/gemma4-4b-atc-finetune-32-64-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
