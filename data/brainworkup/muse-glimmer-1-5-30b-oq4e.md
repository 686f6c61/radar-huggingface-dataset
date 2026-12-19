# brainworkup/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantización mixta del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario brainworkup en Hugging Face. El checkpoint se ha generado con la herramienta oQ de oMLX (v0.8.7), un esquema de cuantización de precisión mixta orientado al runtime MLX de Apple, lo que lo hace directamente ejecutable en hardware Apple Silicon.

El modelo base combina un language model de aproximadamente 27.855 mil millones de parámetros lógicos con un codificador de visión de 1.922 mil millones, sumando 29.777 mil millones de parámetros lógicos en total. La cuantización resultante tiene un promedio efectivo de 5.523 bits por peso y ocupa 20.558 GB (19.147 GiB) en disco, con un formato de almacenamiento que mezcla capas en 4, 5 y 6 bits con grupos de 64, además de un 6.459% de los pesos mantenidos en BF16.

Su relevancia radica en que permite desplegar un modelo de ~30B con capacidades de visión en equipos con memoria unificada de 32 GB o superior, algo inviable con el checkpoint original en BF16. No obstante, la información pública disponible sobre el modelo base (arquitectura exacta, datos de entrenamiento, benchmarks, licencia e idiomas) es muy limitada en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con componente de lenguaje y componente de visión; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 29.777B logicos (27.855B lenguaje + 1.922B vision) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 5-bit (grupo 64), affine 6-bit (grupo 64) y BF16; promedio efectivo 5.523 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (libreria mlx), ~20.6 GB en repo |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna del modelo base Muse-Glimmer-1.5-30B más allá de su naturaleza multimodal: el desglose de almacenamiento confirma un componente de lenguaje (27.855B parámetros lógicos, 15.567 GiB) y un componente de visión (1.922B parámetros lógicos, 3.580 GiB). No se especifica si el language model emplea transformer denso, MoE o una arquitectura híbrida, ni se detallan el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO.

La innovación técnica documentada corresponde íntegramente al proceso de cuantización: oQ (oMLX v0.8.7) aplica precisión mixta asignando 4 bits al 70.019% de los pesos lógicos (20.849B), 5 bits al 18.983% (5.652B), 6 bits al 4.539% (1.352B) y manteniendo en BF16 el 6.459% restante (1.923B), presumiblemente capas sensibles a la cuantización. Todos los grupos de cuantización tienen tamaño 64. Este esquema busca preservar la calidad del modelo original reduciendo el espacio de almacenamiento a 19.147 GiB frente a los ~60 GB que ocuparía en BF16.

## Capacidades

- Generación de texto en el componente de lenguaje del modelo base.
- Procesamiento de imágenes mediante el codificador de visión (1.922B parámetros), lo que habilita tareas de visión-lenguaje como descripción de imágenes o preguntas sobre contenido visual.
- Razonamiento y generación de código: no hay documentación específica en la información disponible sobre el nivel de rendimiento en estas tareas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados en la ficha).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Ejecución nativa en el runtime MLX de Apple, con cuantización mixta de 4/5/6 bits optimizada para memoria unificada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 19.147 GiB cabe en equipos con 32 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con chip M-series de gama alta), permitiendo ejecutar un modelo multimodal de ~30B sin conexión a servicios en la nube.
- Asistentes de escritorio con entrada visual: al incluir codificador de visión, puede integrarse en aplicaciones de macOS que reciben capturas de pantalla o documentos escaneados y generan respuestas textuales mediante MLX.
- Prototipado de pipelines visión-lenguaje en investigación: útil para experimentar con modelos de ~30B en entornos con recursos limitados antes de escalar a despliegues en GPU, gracias a la reducción de memoria de la cuantización mixta.
- Procesamiento de documentos con imágenes en local: extracción de información de facturas, formularios o gráficos combinando el componente de visión con la generación de texto, manteniendo los datos en el dispositivo.
- Evaluación comparativa de esquemas de cuantización: el checkpoint documenta con precisión la distribución de bits por componente, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización mixta frente a cuantizaciones uniformes de 4 bits.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente con MLX, evita el envío de datos sensibles (imágenes médicas, documentos legales) a APIs externas, siempre que la licencia del modelo base lo permita (dato no disponible).
- Base para fine-tuning ligero en Apple Silicon: los pesos en MLX safetensors pueden servir como punto de partida para adaptaciones LoRA sobre el componente de lenguaje, aunque no hay documentación específica de soporte de fine-tuning en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 19.147 GiB en disco; en inferencia con MLX se requiere al menos esa cantidad más el espacio para el contexto KV, por lo que se recomienda un mínimo de 24-32 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con 32 GB o más de memoria unificada, dado que el formato es MLX. No es directamente utilizable en GPU NVIDIA o AMD sin conversión previa.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con 32 GB o más; no cabe en GPUs de consumo con 24 GB o menos en su formato actual.
- Opciones de despliegue: runtime MLX (librería mlx y ecosistema oMLX). No hay indicación de disponibilidad en GGUF para llama.cpp/Ollama ni de soporte en vLLM o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e | 29.777B logicos (cuantizado a ~5.523 bits/peso) | No disponible | MLX safetensors | No disponible | Hugging Face (brainworkup) |
| Muse-Glimmer-1.5-30B (base) | ~30B | No disponible | No disponible | No disponible | Hugging Face (meta-models) |
| Alternativas de ~30B multimodal en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría (mismo tamaño o misma tarea). La única referencia directa es el modelo base sin cuantizar, del cual este checkpoint es una versión comprimida con un promedio de 5.523 bits por peso.

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión frente al modelo base en BF16; el impacto exacto en calidad no está documentado con benchmarks.
- La licencia no está declarada en la ficha: antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay checkpoint GGUF ni safetensors estándar para GPU NVIDIA en esta ficha.
- No se documentan idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del inglés no puede verificarse.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos.
- El número de descargas es 0 y la ficha tiene 1 like en el momento de la consulta: se trata de un checkpoint recién publicado sin validación comunitaria.
- El recuento de parámetros del campo de Hugging Face no está verificado; los datos de parámetros citados provienen exclusivamente de la tabla del autor en la model card.
- El pipeline no está declarado, lo que puede dificultar la integración automática con herramientas que dependen de ese metadato.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/brainworkup/Muse-Glimmer-1.5-30B-oQ4e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
