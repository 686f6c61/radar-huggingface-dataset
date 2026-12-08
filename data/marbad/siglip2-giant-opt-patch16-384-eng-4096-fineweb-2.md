# MarBad/siglip2-giant-opt-patch16-384-eng-4096-fineweb-2

## Resumen

El modelo `MarBad/siglip2-giant-opt-patch16-384-eng-4096-fineweb-2` es un derivado de `google/siglip2-giant-opt-patch16-384`, el modelo vision-lenguaje de Google basado en la arquitectura SigLIP 2. La modificación introducida por el autor consiste en un recorte del vocabulario del tokenizer de texto, reduciéndolo a 4.096 tokens seleccionados a partir de las frecuencias observadas en el corpus fineweb-2 para textos en inglés. El resto de los pesos y la arquitectura permanecen idénticos al modelo base.

Se trata, por tanto, de un checkpoint de investigación orientado a experimentar con la poda de vocabulario en modelos de alineación visión-texto, no de un modelo entrenado desde cero. La reducción del vocabulario afecta únicamente a la torre de texto (el encoder de lenguaje), mientras que el encoder visual con parches de 16x16 y resolución 384 sigue intacto. El objetivo declarado es mantener la calidad de los embeddings para textos cubiertos por el vocabulario reducido, obteniendo exactamente los mismos vectores que el modelo base en esos casos.

Con 1.581.692.018 parámetros totales y un repositorio de 6,3 GB en formato safetensors, el modelo hereda la escala "giant" de la familia SigLIP 2. Es relevante para quienes investigan eficiencia de tokenizers en modelos multimodales, aunque su adopción práctica es muy limitada: no tiene descargas ni likes, no declara licencia y la model card está redactada en francés con información técnica mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer con encoder de texto tipo OPT, alineación contraste) |
| Parametros totales | 1.581.692.018 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | inglés (vocabulario recortado sobre fineweb-2 en inglés); el modelo base soporta multilingüe pero esta versión no lo declara |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 384x384, parches de 16x16 |
| Tamano de vocabulario | 4.096 tokens |
| Modelo base | google/siglip2-giant-opt-patch16-384 |

## Arquitectura y entrenamiento

El modelo base SigLIP 2 combina un vision transformer que procesa imágenes de 384x384 divididas en parches de 16x16 con un encoder de texto. En esta variante "opt" la torre de texto sigue la arquitectura OPT, y el entrenamiento original de SigLIP 2 emplea una función de pérdida sigmoidea sobre pares imagen-texto en lugar del contraste softmax clásico de CLIP. Esta modificación de MarBad no reentrena el modelo: parte de los pesos de Google y sustituye el tokenizer por uno con vocabulario reducido a 4.096 tokens, seleccionados por frecuencia sobre fineweb-2 en inglés.

La model card indica que el tokenizer pasa el texto a minúsculas, replicando el preprocesamiento empleado durante el entrenamiento de SigLIP 2, y que los textos íntegramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documentan detalles sobre el proceso de selección de tokens más allá de la fuente (fineweb-2) y el tamaño objetivo (4.096). No hay información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas más allá de la poda de vocabulario.

## Capacidades

- Generación de embeddings conjuntos imagen-texto para tareas de recuperación y similitud.
- Clasificación zero-shot de imágenes mediante comparación con descripciones textuales.
- Búsqueda multimodal imagen-a-texto y texto-a-imagen.
- Procesamiento de texto en inglés con tokenizer en minúsculas y vocabulario de 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de generación de texto libre: es un modelo de alineación, no un modelo generativo.
- Capacidades multilingües no garantizadas en esta variante (vocabulario recortado sobre inglés).

## Casos de uso

- Recuperación multimodal en inglés: indexar un catálogo de imágenes y recuperarlas mediante consultas de texto, aprovechando los embeddings alineados del modelo base con un tokenizer más compacto.
- Clasificación zero-shot de imágenes: etiquetar imágenes en categorías definidas por prompts de texto, útil en pipelines de moderación o catalogación.
- Filtrado de contenido visual: comparar embeddings de imágenes entrantes contra descripciones de contenido no deseado para un primer cribado automatizado.
- Investigación sobre poda de vocabulario: servir como checkpoint de referencia para estudiar el impacto de reducir el vocabulario de un modelo SigLIP 2 en tareas de recuperación.
- Búsqueda semántica dentro de aplicaciones de documentación con imágenes: emparejar capturas o diagramas con fragmentos de texto en inglés.
- Evaluación comparativa de tokenizers: medir la degradación de calidad entre este modelo y el base en textos fuera del vocabulario recortado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos (1.581.692.018 parámetros x 2 bytes), más memoria para activaciones y el encoder visual; en la práctica se recomienda al menos 8 GB.
- En fp32: alrededor de 6,3 GB solo de pesos, lo que exige 12 GB o más de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegues por lotes; RTX 4090 y RTX 3090 son suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: transformers con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-4096-fineweb-2 | 1.581.692.018 | no disponible | 4.096 | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| SigLIP 2 variantes "so400m" de Google | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- El vocabulario recortado a 4.096 tokens provoca que cualquier texto con tokens fuera de ese conjunto se tokenice de forma distinta al modelo base, degradando potencialmente la calidad de los embeddings.
- La model card solo garantiza equivalencia exacta de vectores para textos íntegramente cubiertos por el vocabulario recortado; el resto de casos no está validado.
- El tokenizer pasa el texto a minúsculas, lo que elimina información de capitalización y puede afectar a tareas sensibles a mayúsculas.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; se heredan las condiciones del modelo base de Google, no especificadas aquí.
- No hay información sobre sesgos, alucinación ni evaluación de robustez en esta variante.
- El modelo no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no cuenta con validación comunitaria.
- Es un modelo de alineación visión-texto, no un modelo generativo: no debe emplearse para generar texto.
- No se documentan requisitos de contexto ni límites de longitud de texto para el encoder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
