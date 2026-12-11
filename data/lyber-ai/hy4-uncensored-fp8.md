# lyber-ai/Hy4-UNCENSORED-FP8

## Resumen

Hy4-UNCENSORED-FP8 es un ajuste fino (finetune) del modelo multimodal tencent/Hy4, publicado por el usuario lyber-ai en Hugging Face. Se distribuye en formato FP8 mediante la librería compressed-tensors y está pensado para inferencia con transformers en tareas de image-text-to-text. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 774.434.002.142 parámetros totales según los pesos en safetensors, y añade una variante "uncensored" que relaja los filtros de rechazo del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una de las variantes comunitarias del Hunyuan Hy4 de Tencent, un modelo multimodal con capacidades de razonamiento y tool calling; por otro, advierte de que se trata de un artefacto con muy poca tracción (2 descargas y 1 like en el momento de la consulta), acceso restringido y licencia heredada de Tencent, lo que condiciona seriamente su uso en producción.

No se dispone de información publicada por el autor sobre el proceso de entrenamiento, los datos utilizados ni los benchmarks. Todo lo que sigue se basa en los metadatos del repositorio y en las características conocidas del modelo base, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, familia Hunyuan Hy4 (no se detalla el número de expertos ni la ratio de activación) |
| Parametros totales | 774.434.002.142 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); no se documentan otras variantes en el repo |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (licencia de Tencent, no OSI; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors (FP8), compatible con transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base tencent/Hy4, un transformer multimodal de tipo Mixture-of-Experts orientado a image-text-to-text. Los pesos publicados suman 774.434.002.142 parámetros, lo que sitúa al modelo en la categoría de los modelos frontera de gran escala; al ser MoE, el coste de cómputo por token es inferior al de un modelo denso del mismo tamaño, aunque el requisito de memoria para cargar todos los expertos sigue siendo muy elevado. El repositorio ocupa 1.018,6 GB, coherente con un checkpoint FP8 de ese volumen.

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las innovaciones técnicas del base. El sufijo "UNCENSORED" indica un finetune que elimina o atenúa las capas de rechazo y alineación del modelo original, pero el autor no documenta la metodología (datos, número de pasos, técnica de ablación). Tampoco se especifica si el finetune preserva íntegramente las capacidades multimodales y de tool calling del base.

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripción de imágenes, VQA y razonamiento sobre contenido visual.
- Razonamiento explícito, según los tags del repositorio (reasoning).
- Tool calling / function calling, según los tags del repositorio.
- Modo "uncensored": ausencia deliberada de filtros de rechazo, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Capacidades de agente y razonamiento multi-paso: no confirmadas de forma independiente; los tags sugieren soporte, pero no hay documentación del autor.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un LLM de gran escala sin capas de rechazo, comparando respuestas con el base tencent/Hy4 en conjuntos controlados de prompts.
- Análisis de documentos con componente visual: extracción y razonamiento sobre tablas, gráficos e imágenes escaneadas en flujos de investigación, aprovechando el pipeline image-text-to-text.
- Generación de código y asistencia técnica en entornos internos: el soporte declarado de tool calling permitiría integrarlo en pipelines de CI/CD o asistentes de IDE, siempre que se valide primero la calidad del finetune.
- Traducción y generación multilingüe: cobertura de siete idiomas, útil para prototipos de localización en inglés, chino, español, francés, japonés, coreano y ruso.
- Creación de contenido sin restricciones editoriales en contextos de ficción o guion: el carácter uncensored facilita narrativas que otros modelos rechazarían, con la advertencia de revisión humana obligatoria.
- Evaluación comparativa de variantes comunitarias: sirve como punto de referencia para medir el impacto de un finetune FP8 sobre un MoE multimodal de 774.000 millones de parámetros.
- Despliegue en infraestructura propia con transformers: al estar en formato compressed-tensors, encaja en stacks que ya soportan FP8, aunque el tamaño del checkpoint exige clústeres multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 1.018,6 GB en disco, por lo que la carga completa requiere del orden de 1 TB de memoria de GPU o un esquema de offloading. No cabe en ninguna GPU de consumo.
- GPU recomendadas: clústeres de H100 (80 GB) o A100 (80 GB) en configuraciones multi-GPU; el número exacto de tarjetas depende del paralelismo de tensor y del offloading de expertos, dato no disponible.
- GPU de consumo: no es viable. Ni siquiera una RTX 4090 (24 GB) puede alojar una fracción significativa de los pesos sin cuantización adicional agresiva, que el autor no publica.
- Opciones de despliegue: transformers con soporte compressed-tensors; vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lyber-ai/Hy4-UNCENSORED-FP8 | 774.434.002.142 | no disponible | tencent-hunyuan (gated) | Hugging Face, acceso restringido |
| tencent/Hy4 (base) | no disponible en esta ficha | no disponible | tencent-hunyuan | Hugging Face |
| Alternativas comunitarias uncensored de gran escala | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del base tencent/Hy4 en la información proporcionada, por lo que la comparación cuantitativa con modelos de la misma categoría no es posible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia tencent-hunyuan: no es una licencia de código abierto; el uso comercial está sujeto a los términos de Tencent y a las restricciones del modelo base.
- Naturaleza "uncensored": la eliminación de filtros de rechazo implica riesgo elevado de generar contenido dañino, ilegal o inexacto; no es apta para aplicaciones orientadas al usuario final sin moderación externa.
- Riesgo de alucinación: no cuantificado por el autor; en modelos de este tamaño el riesgo persiste y no hay evaluaciones publicadas.
- Tracción mínima: 2 descargas y 1 like indican ausencia de validación comunitaria; no hay informes independientes de calidad.
- Falta de documentación: no se publican datos de entrenamiento, hiperparámetros del finetune, contexto máximo ni resultados de benchmarks.
- Idiomas: aunque se declaran siete, no hay evaluación de calidad por idioma; el rendimiento en español, francés, japonés, coreano y ruso es desconocido.
- Producción: el tamaño del checkpoint (más de 1 TB) y la ausencia de soporte confirmado en motores de inferencia habituales complican el despliegue.
- Reproducibilidad: al ser un finetune no documentado, los resultados pueden diferir de los del base sin que el autor explique por qué.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-FP8
- Modelo base: https://huggingface.co/tencent/Hy4
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentación de transformers: https://huggingface.co/docs/transformers
