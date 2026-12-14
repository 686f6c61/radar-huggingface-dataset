# daanvdweijden/aya-expanse-8b-xsum_summary_nonpol-economic_left-s2

## Resumen

El repositorio `daanvdweijden/aya-expanse-8b-xsum_summary_nonpol-economic_left-s2` es un checkpoint de un modelo de lenguaje publicado en Hugging Face por el usuario daanvdweijden. Por la nomenclatura del identificador, se trata de un ajuste fino (fine-tuning) del modelo base Aya Expanse 8B de Cohere, entrenado presumiblemente sobre el dataset XSum (resúmenes de noticias de la BBC) y condicionado por un sesgo editorial etiquetado como "nonpol-economic_left" en la variante "s2". La model card es la plantilla automática de Hugging Face y no aporta información sustantiva sobre el proceso de entrenamiento.

El modelo se distribuye en formato safetensors con la librería transformers y la etiqueta `unsloth`, lo que sugiere que el ajuste se realizó mediante la librería Unsloth (optimización de fine-tuning con LoRA/QLoRA). El tamaño del repositorio es de 0,1 GB, lo que es coherente con un adaptador LoRA más que con un checkpoint completo de 8B parámetros.

Su relevancia es limitada y de carácter experimental: se trata de un artefacto de investigación sobre sesgos en generación de resúmenes, no de un modelo de propósito general listo para producción. No cuenta con descargas ni likes, y la información pública es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Aya Expanse 8B; detalles no disponibles en la model card) |
| Parametros totales | 8B (según el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base Aya Expanse soporta 23 idiomas, pero no se confirma para este checkpoint) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el procedimiento de entrenamiento. Por el identificador y las etiquetas, se infiere que parte de Aya Expanse 8B (modelo transformer decoder-only de Cohere) y que se ha ajustado con Unsloth, probablemente mediante LoRA o QLoRA, sobre el dataset XSum para la tarea de resumen abstractivo de noticias. El sufijo "nonpol-economic_left-s2" sugiere una condición experimental de sesgo editorial (no político, económico, orientación izquierda) y una semilla o variante "s2".

No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas de este checkpoint. El tamaño del repositorio (0,1 GB) apunta a que se distribuyen únicamente los pesos del adaptador, no el modelo completo.

## Capacidades

- Generación de resúmenes abstractivos de noticias, presumiblemente entrenado sobre XSum.
- Generación de texto en general, heredada del modelo base Aya Expanse 8B (no verificado para este checkpoint).
- Capacidades multilingües potenciales heredadas del modelo base (no confirmadas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre sesgo editorial en resumen automático: el checkpoint permite comparar cómo varía el resumen de una misma noticia bajo la condición "nonpol-economic_left" frente a otras variantes del mismo autor, aislando el efecto del sesgo inducido por fine-tuning.
- Auditoría de sistemas de resumen en medios: útil para estudiar cómo un ajuste fino sobre XSum con una orientación editorial concreta altera la selección de hechos y el encuadre en noticias económicas.
- Experimentos de alineación y control de estilo: sirve como caso de estudio de cómo LoRA/Unsloth puede modificar el tono de un modelo de 8B con un presupuesto de cómputo reducido.
- Evaluación de robustez frente a prompts neutros: permite medir si el sesgo inducido persiste cuando el usuario solicita un resumen imparcial.
- Docencia en ética de IA: ejemplo práctico de cómo un dataset y una etiqueta de condición pueden introducir sesgo sistemático en la salida.
- Reproducibilidad de experimentos académicos: al estar publicado en el Hub con safetensors, otros investigadores pueden cargarlo y replicar comparaciones entre variantes.

No se recomienda su uso en producción para resumen de noticias reales sin una evaluación previa de sesgo y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Si se trata de un adaptador LoRA sobre Aya Expanse 8B, la inferencia requiere cargar el modelo base (aproximadamente 16 GB en fp16, 8-10 GB en cuantización de 8 bits, 5-6 GB en 4 bits) más el adaptador.
- GPU recomendadas: no disponible. Para el modelo base de 8B, serían adecuadas A100, H100, L40S o RTX 4090; en cuantización 4 bits podría caber en RTX 3090/4090 o incluso en GPUs de 8 GB con cuantización agresiva.
- ¿Cabe en consumer GPU? Probablemente sí en cuantización 4 bits, pero no confirmado para este checkpoint.
- Opciones de despliegue: transformers (confirmado por la librería); vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/aya-expanse-8b-xsum_summary_nonpol-economic_left-s2 | 8B (base) | no disponible | no disponible | Hugging Face (0 descargas) |
| CohereLabs/aya-expanse-8b (modelo base) | 8B | 8K (según documentación pública del base) | CC-BY-NC 4.0 (modelo base) | Hugging Face |
| Variantes del mismo autor (otras condiciones de sesgo) | 8B (base) | no disponible | no disponible | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint añade un ajuste fino específico para resumen con sesgo editorial, a costa de perder generalidad y de carecer de documentación. No se dispone de datos de rendimiento para comparar cuantitativamente.

## Limitaciones y advertencias

- La model card es una plantilla automática sin información sustantiva: no hay detalles de entrenamiento, evaluación ni uso previsto.
- Sesgo conocido por diseño: la etiqueta "nonpol-economic_left" indica una orientación editorial intencionada en los resúmenes generados, lo que lo hace inadecuado para aplicaciones que requieran neutralidad.
- Riesgo de alucinación: no evaluado; los modelos de resumen abstractivo pueden introducir hechos no presentes en el texto fuente.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste fino degradó capacidades multilingües del modelo base.
- Restricciones de licencia: la licencia no está declarada en el Hub, lo que impide determinar si el uso comercial está permitido. El modelo base Aya Expanse 8B de Cohere se distribuye bajo CC-BY-NC 4.0, lo que restringiría el uso comercial salvo licencia adicional.
- Caveat para producción: sin benchmarks, sin model card sustantiva y con cero descargas, no hay evidencia de calidad; no debería desplegarse sin una evaluación propia.
- El tamaño del repositorio (0,1 GB) sugiere que solo se distribuye el adaptador, por lo que es necesario descargar el modelo base por separado y verificar la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/daanvdweijden/aya-expanse-8b-xsum_summary_nonpol-economic_left-s2
- Modelo base Aya Expanse 8B (Cohere): https://huggingface.co/CohereLabs/aya-expanse-8b
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Librería Unsloth: https://github.com/unslothai/unsloth
- Paper de estimación de emisiones (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
