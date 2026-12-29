# MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF

## Resumen
Wicked Glimmer1.5-30B-Muse-GGUF es una cuantización en formato GGUF del modelo denso Muse-Glimmer-1.5-30B publicado por Meta el 18 de diciembre de 2026, distribuida por el usuario MouseWurX bajo la técnica propia WickTrim (mezcla de precisión mixta y matrices de importancia, imatrix). El objetivo es reducir el modelo original de aproximadamente 27.850 millones de parámetros a archivos que quepan en GPU de consumo (desde 10,7 GB) manteniendo la mayor fidelidad posible respecto al modelo completo en la elección del siguiente token. El repositorio ofrece seis niveles de cuantización entre 10,7 GB y 19,8 GB, con el modelo original como base y licencia Apache-2.0.

La relevancia inmediata está en que permite ejecutar un modelo denso de 30B en tarjetas de 12 GB y 16 GB mediante llama.cpp, cosa imposible con los pesos completos. El autor declara compatibilidad con visión mediante un archivo adicional, si bien el pipeline declarado en el Hub es text-generation.

No se dispone de información sobre idiomas soportados ni sobre longitud de contexto en los metadatos o la model card proporcionados; ambos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en la model card), sin mezcla de expertos |
| Parametros totales | 27.854.794.240 (~27,85 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precisión mixta e imatrix: IQ2_XXS, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
WickTrim no modifica la arquitectura del modelo base: Muse-Glimmer-1.5-30B es un transformer denso de aproximadamente 27,85 mil millones de parámetros. El trabajo del autor consiste exclusivamente en cuantización de precisión mixta guiada por matrices de importancia (imatrix) para reducir el espacio de almacenamiento preservando la fidelidad con el modelo original. La model card advierte de que el modelo base fue anunciado por Meta el 18 de diciembre de 2026 y que WickTrim no es una versión oficial de Meta.

No se han publicado detalles en la información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO del modelo base, como tampoco sobre innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). Los únicos datos oficiales son los enlaces a documentos de WickTrim (paper técnico, repositorio Lamplight y repositorio Lightsmith) y una lista extensa de referencias arXiv que aparecen en las etiquetas del Hub, cuyo contenido no se ha podido confirmar.

## Capacidades
- Generación de texto en formato conversacional (pipeline_tag "text-generation", etiqueta "conversational").
- Capacidad de visión declarada mediante un archivo adicional (sección "can it see pictures" de la model card). El pipeline del Hub figura como text-generation, por lo que la visión requiere confirmación práctica.
- Ejecución en llama.cpp mediante GGUF, lo que permite inferencia en CPU, GPU y entornos mixtos.
- Compatibilidad con endpoints de Hugging Face (etiqueta "endpoints_compatible").
- No se dispone de datos sobre tool calling, function calling, agentes, capacidades multilingües específicas, modo razonamiento ni uso de etiquetas think.

## Casos de uso
- Asistente local en estación de trabajo con GPU de 16 GB: usar el archivo Q3_K_M (14,1 GB descargados, 13,3 GB de VRAM) con llama.cpp para diálogo y generación de texto sin depender de servidores externos, priorizando la fidelidad del siguiente token (93,3% en Wikipedia, 96,6% en C según las métricas del autor).
- Instalación en GPU de 12 GB: seleccionar el archivo IQ2_XXS (10,7 GB, 10,1 GB de VRAM) para tareas de resumen, reescritura y respuesta a preguntas en entornos domésticos o educativos, asumiendo una fidelidad menor (87,8% en Wikipedia) frente al modelo completo.
- Generación de código asistida en escritorio: usar los archivos de 14,1 GB o 15,3 GB con puntuaciones de coincidencia superiores al 96% en C y más del 95,7% en otros lenguajes según el autor, adecuados para autocompletado y pequeñas refactorizaciones.
- Integración en pipelines de llama.cpp dentro de servicios propios: al estar en GGUF y ser compatible con endpoints de Hugging Face, puede desplegarse en un servidor modesto para tareas de generación de documentación, transformación de texto o resúmenes por lotes.
- Evaluación comparativa de técnicas de cuantización: investigadores que analicen WickTrim pueden reproducir las métricas declaradas en la model card (coincidencia del siguiente token frente al modelo completo) y comprobarlas sobre sus propios conjuntos de datos.
- Escenario con visión (a validar): si se confirma la capacidad de visión con el archivo adicional indicado en la model card, el modelo podría servir para descripción de imágenes y respuesta visual a preguntas en local. Debe verificarse antes de llevarlo a producción porque el Hub lo clasifica solo como text-generation.
- Experimentación en aula o laboratorio de IA: el peso reducido (10,7 a 19,8 GB) permite demostrar modelos densos de 30B en equipos de gama alta, algo inviable con los pesos completos de aproximadamente 55 GB en fp16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una métrica propia de fidelidad respecto al modelo completo (frecuencia con la que el archivo cuantizado coincide en el siguiente token):

| Archivo | Descarga | VRAM del modelo | Wikipedia | C | Otro codigo |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 87,8% | 93,9% | 92,7% |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 89,6% | 94,6% | 93,6% |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 93,3% | 96,6% | 95,7% |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 94,4% | 96,6% | 95,7% |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 95,8% | 97,5% | 96,9% |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 97,4% | 98,5% | 98,1% |

Según el autor, los datos de evaluación son páginas de Wikipedia de abril de 2026 y código C, Python, Rust y TypeScript de sendos proyectos. No hay comparaciones con otros modelos cuantizados en la información disponible.

## Requisitos de hardware
- VRAM estimada (solo modelo, sin el espacio necesario para el chat): 10,1 GB (IQ2_XXS), 10,9 GB (IQ3_XXS), 13,3 GB (Q3_K_M), 14,5 GB (IQ4_XS), 16,2 GB (Q4_K_M) y 18,9 GB (Q5_K_M).
- El autor advierte de que, al ser un modelo denso sin expertos que poder mover a memoria convencional, todo el archivo pesado salvo los embeddings debe caber en la GPU para velocidad máxima.
- Recomendación del autor: en tarjeta de 12 GB, empezar por el archivo de 10,7 GB; en tarjeta de 16 GB, por el de 14,1 GB. Estas recomendaciones se han derivado del tamaño de los archivos y no se han probado en esas tarjetas.
- No se proporcionan datos de latencia ni throughput. No hay especificación de GPU concretas (A100, H100, RTX 4090) en la información disponible; solo las cifras de VRAM, que implican compatibilidad práctica con GPUs de consumo de gama alta a partir de 16 GB.
- Despliegue: llama.cpp es el entorno principal (el autor indica que los archivos se han generado para llama.cpp). El Hub marca compatibilidad con endpoints de Hugging Face.
- No se menciona soporte de vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares
No se dispone de modelos comparables concretos en la información proporcionada. La model card menciona que, en los archivos de 14,1 y 15,3 GB, "otros archivos de terceros" pueden ser más convenientes, pero no los identifica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wicked Glimmer1.5-30B-Muse-GGUF | ~27,85 B (dense) | No disponible | Apache-2.0 | Hugging Face (MouseWurX) |
| Muse-Glimmer-1.5-30B (original) | ~27,85 B (dense) | No disponible | Apache-2.0 | Hugging Face (meta-models) |
| Otras cuantizaciones GGUF de terceros | No disponible | No disponible | No disponible | No identificadas |

## Limitaciones y advertencias
- No es una versión oficial de Meta: el modelo base es Muse-Glimmer-1.5-30B, y WickTrim es una cuantización de terceros (MouseWurX) sin aval del autor original.
- La cuantización introduce divergencias respecto al modelo completo: según el autor, los archivos más pequeños (IQ2_XXS) coinciden en el siguiente token solo en el 87,8% de los casos en Wikipedia. En general, cuanto menor el tamaño del archivo, mayor la pérdida de fidelidad.
- Las métricas de fidelidad del autor han sido calculadas con el mismo autor y sobre muestras limitadas (Wikipedia de abril de 2026 y código de algunos proyectos); no equivalen a una evaluación estándar. No hay benchmarks públicos (MMLU, HumanEval, GSM8K).
- Capacidad de visión a verificar: la model card la anuncia con un archivo adicional, pero el Hub lo etiqueta como text-generation; probar antes de usar en producción.
- No hay datos sobre idiomas soportados; la calidad en castellano no está documentada.
- No hay datos sobre longitud de contexto; los modelos densos de este tamaño suelen requerir VRAM extra para KV cache, que el autor menciona solo como "espacio adicional para el chat".
- La licencia Apache-2.0 permite uso comercial y modificación, pero se recomienda verificar que el modelo base comparte la misma licencia y cumple las condiciones del autor original.
- El repositorio ocupa 221,3 GB: descargar solo el archivo GGUF deseado (10,7 a 19,8 GB), no el repositorio completo.
- Riesgo de alucinación no documentado en la información disponible; en general, los modelos cuantizados pueden amplificar errores del modelo base.
- El modelo está en fase reciente de publicación (actualizado el 29 de diciembre de 2026), por lo que puede haber cambios en los archivos y en la documentación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Historial de commits del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commits/main
- Primer repositorio WickTrim: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF
- Paper técnico de WickTrim (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell (Space): https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Código de WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Brasil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Anuncio de Meta del modelo original: https://x.com/AIatMeta/status/2134035004175028414
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
