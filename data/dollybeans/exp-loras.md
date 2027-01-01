# dollybeans/exp-loras

## Resumen

`dollybeans/exp-loras` es un repositorio de Hugging Face que agrupa LoRA de estilo (style-only) extraídos mediante SVD de checkpoints propios del autor. No se trata de un modelo base entrenado desde cero, sino de adaptadores de bajo rango pensados para transferir el estilo visual de un checkpoint a otro modelo, o para fusionarse entre sí. El autor lo publica como experimento personal, sin model card técnica convencional ni documentación de entrenamiento.

El repositorio ocupa 6,5 GB, lo que indica que contiene varios archivos de pesos (probablemente adaptadores en formato safetensors con distintos rangos o versiones). La información disponible es mínima: no se declara arquitectura base, licencia, idiomas ni pipeline. El changelog menciona variantes como "axe choco v3" para Ilustrious y NoobAI, y "viennetta vanilla" para Ilustrious, lo que sugiere un uso orientado a modelos de generación de imagen de la familia Stable Diffusion.

Su relevancia es limitada fuera de la comunidad de modelos de imagen: es un caso de estudio de extracción de LoRA por descomposición SVD y de publicación de adaptadores sin documentación técnica. Para desarrolladores e investigadores que evalúan modelos, el repositorio no ofrece garantías de reproducibilidad ni de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (LoRA extraído de checkpoints; modelo base no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 6,5 GB; no se detalla el formato de los archivos) |

## Arquitectura y entrenamiento

La model card indica que se trata de LoRA de estilo extraídos de checkpoints propios mediante SVD, siguiendo la técnica descrita por el usuario Herrscher_AGGA en sus dev logs ("checkpoint to style LoRA"). No se especifica el modelo base sobre el que se aplican los adaptadores, ni el rango, ni el número de pasos de entrenamiento, ni la composición del dataset. Tampoco se documenta si hubo entrenamiento adicional tras la extracción o si los adaptadores son puramente el resultado de la descomposición de pesos.

El changelog menciona versiones concretas: "axe choco v3" para Ilustrious (con la nota de que pocos errores, los negros se vuelven marrones), una versión "noobai eps" del mismo, y "viennetta vanilla" v1.0 para Ilustrious descrita como "very odd". No hay información sobre hiperparámetros, función de pérdida ni validación cuantitativa.

## Capacidades

- Extracción y aplicación de estilo visual mediante LoRA sobre modelos de generación de imagen (Ilustrious, NoobAI, según el changelog).
- Fusión de adaptadores entre sí ("merge them"), según indica el autor.
- Uso como alternativa a cargar el checkpoint completo cuando solo se necesita el estilo.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Transferencia de estilo entre checkpoints de imagen: aplicar el LoRA extraído sobre un modelo base distinto para reproducir el estilo del checkpoint original sin cargar sus pesos completos.
- Fusión de estilos: combinar varios LoRA del repositorio (por ejemplo, "axe choco v3" y "viennetta vanilla") para obtener una mezcla de estilos en un único adaptador.
- Experimentación con extracción SVD: usar los adaptadores como referencia para validar pipelines propios de extracción de LoRA a partir de checkpoints.
- Reducción de huella de almacenamiento: sustituir un checkpoint completo por un adaptador de menor tamaño cuando solo interesa el estilo.
- Replicación de resultados de la comunidad: comparar el comportamiento de las variantes Ilustrious y NoobAI eps del mismo LoRA para estudiar diferencias entre familias de modelos base.
- Docencia y análisis: estudiar cómo se comporta un LoRA de estilo puro frente a un LoRA entrenado con dataset, usando el changelog como punto de partida para observar artefactos (por ejemplo, el desplazamiento de negros a marrones en "axe choco v3").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base sobre el que se aplique el LoRA, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el uso probable es en pipelines de difusión, pero no se documenta).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dollybeans/exp-loras | no disponible | no disponible | sin benchmarks | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para identificar modelos comparables de la misma categoría (LoRA de estilo extraídos por SVD).

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribución.
- No se especifica el modelo base, por lo que no es posible determinar compatibilidad ni requisitos de hardware.
- La model card advierte de artefactos conocidos: en "axe choco v3" para Ilustrious, los negros se vuelven marrones; "viennetta vanilla" v1.0 se describe como "very odd".
- No hay documentación de sesgos, datos de entrenamiento ni evaluación cuantitativa.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- Los enlaces de la model card apuntan a civitai.red, un dominio alternativo de Civitai; conviene verificar su disponibilidad y condiciones de uso.
- No hay información sobre el formato de los archivos ni sobre cómo cargarlos en herramientas estándar.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo de lenguaje), pero sí riesgo de resultados visuales inconsistentes por la falta de validación.

## Enlaces

- Hugging Face: https://huggingface.co/dollybeans/exp-loras
- Dev log parte 1 (Civitai): https://civitai.red/articles/41474/devlog-chapter-1-the-genesis-of-the-mini-brain-and-the-svd-awakening
- Dev log parte 2 (Civitai): https://civitai.red/articles/41477/devlog-chapter-2-the-birth-of-style-brain-sb-and-the-great-te2-naming-war
- Artículo sobre extracción de estilo (Civitai): https://civitai.red/articles/36356/agga-pure-style-extractor-isolator-v10-checkpoint-to-style-lora
- Perfil de Herrscher_AGGA (Civitai): https://civitai.red/user-link/2181957
