# CharlieBT/kd31-spgp

## Resumen

CharlieBT/kd31-spgp es un modelo derivado de la familia Gemma 4, publicado por el usuario CharlieBT en Hugging Face. Se trata de un merge (fusión) de dos modelos base: popstar2026/popstar-r2-final y whynotBeTop/gemma4-31b-choice-ft, ambos a su vez derivados de Gemma 4 de 31B parámetros. El modelo se distribuye con la librería transformers, en formato safetensors, y está etiquetado para tareas de image-text-to-text y clasificación de texto.

Con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un tamaño de repositorio de 62,6 GB, el modelo se posiciona en la gama alta de modelos densos de tamaño medio-grande. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de este modelo es limitada y debe interpretarse con cautela: no cuenta con descargas ni likes, la información pública es escasa y no se han publicado resultados de benchmarks, datos de entrenamiento ni detalles de arquitectura más allá de las etiquetas. Las etiquetas indican capacidades multimodales (image-text-to-text) y de clasificación, pero no hay documentación que las respalde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (detalles no disponibles) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints: popstar2026/popstar-r2-final y whynotBeTop/gemma4-31b-choice-ft. Ambos se presentan como derivados de Gemma 4 de 31B, por lo que la arquitectura subyacente es presumiblemente un transformer denso de la familia Gemma 4. No se dispone de información sobre el proceso de fusión (método de merge, pesos relativos, capas combinadas) ni sobre si hubo entrenamiento posterior.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (atención lineal, decodificación especulativa, modos de razonamiento) más allá de las etiquetas del repositorio. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y clasificación de texto, según la etiqueta de pipeline text-classification.
- Procesamiento image-text-to-text, según las etiquetas del repositorio, lo que sugiere capacidades multimodales de entrada de imagen y texto.
- Herencia potencial de las capacidades de Gemma 4 (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan explícitamente para este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales (thinking mode, visión, audio): solo la etiqueta image-text-to-text sugiere visión; el resto no está confirmado.

## Casos de uso

- Clasificación de texto en pipelines de moderación o enrutamiento: el pipeline declarado es text-classification, por lo que puede emplearse para etiquetar documentos o mensajes, aunque sin benchmarks publicados conviene validar su precisión antes de producción.
- Prototipado de sistemas multimodal imagen-texto: la etiqueta image-text-to-text permite experimentar con tareas que combinen captions, descripción de imágenes o preguntas sobre imágenes, siempre con evaluación previa.
- Investigación sobre técnicas de model merging: al ser un merge documentado de dos checkpoints, resulta útil como caso de estudio para analizar el efecto de la fusión en el rendimiento.
- Experimentación académica con modelos de 31B: su tamaño permite estudiar comportamiento de modelos densos de gama alta en entornos con GPU de 80 GB.
- Generación de texto asistida en dominios acotados: tras un fine-tuning específico, podría adaptarse a tareas de redacción o resumen, aunque requiere validación.
- Base para fine-tuning supervisado: al estar en formato safetensors y licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- Cuantización a 8 bits: en torno a 31-35 GB de VRAM, viable en una A100 40 GB o H100.
- Cuantización a 4 bits: en torno a 16-20 GB, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: transformers de forma nativa; vLLM, TGI o llama.cpp/Ollama si se generan cuantizaciones compatibles (no confirmadas oficialmente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CharlieBT/kd31-spgp | 31,3B | no disponible | Apache 2.0 | Gated en HF, 0 descargas |
| Gemma 4 31B (upstream) | ~31B | no disponible | Gemma license | Público |
| whynotBeTop/gemma4-31b-choice-ft | ~31B | no disponible | no disponible | Público |
| popstar2026/popstar-r2-final | ~31B | no disponible | no disponible | Público |

No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas con estos modelos.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card sustantiva, benchmarks ni detalles de entrenamiento, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de alucinación y comportamiento impredecible al ser un merge sin validación publicada.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no es posible caracterizar sesgos.
- Idiomas soportados no informados; no se garantiza un rendimiento adecuado en castellano.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Licencia Apache 2.0 declarada, pero conviene verificar que los modelos base no impongan restricciones adicionales (Gemma suele tener su propia licencia de uso).
- Para producción, se recomienda una evaluación exhaustiva propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-spgp
- Modelo base: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
