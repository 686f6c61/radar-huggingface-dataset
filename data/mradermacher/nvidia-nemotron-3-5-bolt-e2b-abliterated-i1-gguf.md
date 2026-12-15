# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF es una colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated, una variante "abliterated" (con las capas de rechazo suprimidas) del modelo Nemotron 3.5 Bolt E2B de NVIDIA. El modelo cuenta con aproximadamente 4.628 millones de parámetros totales según los metadatos del Hub y se distribuye en decenas de variantes de cuantización con y sin imatrix, desde IQ1_S (2,4 GB) hasta Q6_K (tamaño no disponible en la información proporcionada).

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Nemotron en hardware de consumo mediante cuantización agresiva, con opciones de 2,4 a 3,6 GB que caben en GPUs de gama media y en equipos con poca VRAM. El modelo es multimodal (la model card indica explícitamente que se trata de un modelo de visión, con archivos mmproj en el repositorio estático) y está orientado a conversación, con etiquetas de tipo "conversational" y "endpoints_compatible".

No obstante, la información disponible es limitada: la model card del repositorio de cuantización no detalla arquitectura interna, longitud de contexto, datos de entrenamiento ni licencia, por lo que varios campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal; la model card lo describe como modelo de vision) |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponibles cuantizaciones estáticas en el repositorio hermano) |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en formato Hugging Face/transformers |
| Tamano del repo | 73,3 GB (incluye todas las variantes de cuantización) |
| Modelo base | dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated |
| Descargas | 7.074 |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo de visión (la model card de la cuantización indica "This is a vision model - mmproj files (if any) will be in the static repository") y de que el nombre del modelo sugiere una variante de la familia Nemotron 3.5 Bolt con tamaño "E2B". No se dispone de datos sobre número de capas, tipo de atención, mecanismo de visión (proyector mmproj), datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El sufijo "Abliterated" indica que el modelo base ha sido modificado mediante técnicas de abliteration, un procedimiento que identifica y suprime las direcciones de activación asociadas al rechazo de peticiones, dando como resultado un modelo con menos restricciones conductuales. Esta modificación se realizó en el modelo dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated, del que esta ficha es únicamente la cuantización GGUF. Las cuantizaciones i1 de mradermacher emplean matrices de importancia (imatrix) para preservar mejor la calidad en niveles de compresión bajos, y se ofrecen tanto variantes "i1" (con imatrix) como cuantizaciones estáticas en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta `conversational` en el Hub.
- Capacidades de visión: el modelo base es multimodal (modelo de visión), con archivos mmproj disponibles en el repositorio de cuantizaciones estáticas.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local mediante llama.cpp y herramientas compatibles con GGUF.
- Cuantizaciones de muy bajo bit (IQ1/IQ2) para entornos con recursos muy limitados.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.
- Capacidades multilingües: la model card solo declara inglés; no hay datos sobre otros idiomas.

## Casos de uso

- Inferencia local en equipos de gama media: las cuantizaciones Q4_K_M (3,5 GB) e IQ4_XS (3,4 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama, lo que facilita prototipos y demos sin infraestructura en la nube.
- Aplicaciones de visión por computador en local: al tratarse de un modelo multimodal con archivos mmproj, puede emplearse para descripción de imágenes, respuesta a preguntas visuales o extracción de información de capturas y documentos en entornos sin conexión.
- Chat conversacional en inglés para asistentes personales: el modelo está etiquetado como conversacional y su tamaño reducido permite respuestas de baja latencia en hardware de consumo.
- Evaluación de modelos "abliterated" en investigación: útil para estudiar el efecto de la supresión de rechazos en el comportamiento del modelo y comparar calidad entre cuantizaciones con y sin imatrix.
- Despliegue en dispositivos con restricciones de memoria: las variantes IQ1_S/IQ1_M (2,4-2,5 GB) permiten cargar el modelo en equipos con 4 GB de RAM/VRAM, aunque con pérdida de calidad notable según las notas del autor ("for the desperate", "mostly desperate").
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso en servicios de inferencia estándar que aceptan modelos GGUF.
- Benchmarking de cuantizaciones: el archivo imatrix (0,1 GB) permite a desarrolladores generar sus propias cuantizaciones personalizadas y comparar calidad frente a las pregeneradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF): aproximadamente 2,5-3 GB para IQ1/IQ2, 3-3,6 GB para Q3/Q4, y más de 4 GB para Q5/Q6 (tamaños de Q5/Q6 no listados en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) usando cuantizaciones Q3/Q4, aunque no hay confirmación oficial.
- Cabe en GPU consumer: sí, en principio, con cuantizaciones de 2,4-3,6 GB; no hay datos de rendimiento real.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, entre otras); el repositorio también declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible.
- Nota: al ser un modelo de visión, la inferencia multimodal requiere cargar además el archivo mmproj del repositorio estático, lo que incrementa el uso de memoria.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base pertenece a la familia NVIDIA Nemotron 3.5 Bolt con etiqueta de tamaño E2B y ~4,6 mil millones de parámetros, pero no hay datos de benchmarks, contexto ni licencia para establecer una comparativa rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF | ~4,63 B | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no se puede confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- El modelo es una variante "abliterated": la supresión de las capas de rechazo puede aumentar la probabilidad de generar contenido inapropiado, sesgado o dañino, y reduce las salvaguardas conductuales del modelo original.
- Riesgo de alucinación: no hay datos específicos, pero al ser un modelo de ~4,6 B parámetros y con cuantizaciones muy agresivas (IQ1/IQ2), la fidelidad factual puede degradarse notablemente.
- Las cuantizaciones de muy bajo bit (IQ1_S, IQ1_M, IQ2_XXS) están marcadas por el propio autor como de calidad muy baja ("for the desperate", "mostly desperate", "very low quality"), por lo que no son recomendables para producción.
- Idioma: solo se declara inglés; no hay soporte documentado de español ni de otros idiomas.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Al ser un modelo de visión, requiere archivos mmproj adicionales para las capacidades multimodales; no se incluyen en este repositorio i1.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio ocupa 73,3 GB en total; descargar todas las variantes no es práctico, conviene seleccionar una única cuantización.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-GGUF
- Modelo base: https://huggingface.co/dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated
- Página de resumen del modelo (enlace del autor): https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
