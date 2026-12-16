# GCSA-AiLab/LFM3-VL-2B-Uncensored

## Resumen

LFM3-VL-2B-Uncensored es un derivado comunitario del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab en Hugging Face. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) orientado a despliegue en el borde (edge), con aproximadamente 1.918 millones de parametros en pesos y capacidad de procesar entradas de imagen y texto de forma conversacional.

El modelo parte del checkpoint oficial de LiquidAI y aplica modificaciones de tipo "Abliterix" sobre las proyecciones de atencion, una tecnica de edicion de pesos que busca reducir los comportamientos de rechazo del modelo base. El resultado es un modelo con menos restricciones en sus respuestas, lo que lo hace relevante para investigadores que estudian el comportamiento de rechazo, la seguridad en modelos abliterados o aplicaciones donde las politicas de contenido del modelo base resultan demasiado restrictivas.

La ficha tecnica disponible es limitada: la model card no detalla la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks. Los datos aqui recogidos provienen de los metadatos del Hub y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: lfm3_vl) |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y compressed-tensors (segun la model card) |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | safetensors |

Otros datos del Hub: tamano del repositorio de 13,1 GB, 199 descargas y 2 likes en el momento de la consulta. Fecha de creacion: 2026-11-05; ultima actualizacion: 2026-12-15.

## Arquitectura y entrenamiento

La model card identifica el modelo como un derivado del checkpoint LiquidAI/LFM3-VL-2B, con cambios Abliterix aplicados a las proyecciones de atencion. No se proporciona informacion sobre el numero de capas, dimensiones de atencion, mecanismo de fusion vision-lenguaje ni sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF, DPO, etc.).

La innovacion tecnica destacable de esta version es precisamente la edicion de pesos mediante Abliterix: una modificacion dirigida a las proyecciones de atencion que altera el comportamiento de rechazo del modelo. La model card advierte explicitamente de que estos cambios "pueden afectar el comportamiento de rechazo y las salvaguardas" y recomienda validar el formato exacto sobre la tarea concreta antes de su uso. No se documenta si hubo reentrenamiento adicional, fine-tuning o solo edicion de pesos.

## Capacidades

- Generacion de texto conversacional con entradas de imagen y texto (image-text-to-text).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Capacidad multilingue limitada a ingles (en) y chino (zh).
- Comportamiento de rechazo reducido respecto al modelo base, segun la descripcion del autor.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, audio ni agentes multi-paso.
- No se documenta si conserva capacidades de codigo o matematicas mas alla de lo esperable en un modelo de 2B.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la edicion de pesos (Abliterix) afecta a la tasa de rechazo y a las salvaguardas, comparando directamente contra el checkpoint oficial LiquidAI/LFM3-VL-2B con la misma arquitectura y tamano.
- Clasificacion y descripcion de imagenes en el borde: con ~1,92B de parametros y soporte BF16/compressed-tensors, puede desplegarse en dispositivos con recursos limitados para tareas de captioning o etiquetado visual sin depender de la nube.
- Asistentes visuales conversacionales en ingles o chino: integrable en aplicaciones de chat que reciben imagenes y responden en varios turnos, siempre que el contexto disponible sea suficiente para la tarea (longitud de contexto no documentada).
- Analisis de documentos con imagenes en entornos con requisitos de contenido permisivos: escenarios donde las politicas de rechazo del modelo base bloquean respuestas legitimas (por ejemplo, analisis de contenido medico o de seguridad) y se necesita un modelo menos restrictivo.
- Prototipado rapido de pipelines multimodal: al ser un modelo de 2B, sirve para validar arquitecturas de aplicaciones vision-lenguaje antes de escalar a modelos mayores.
- Evaluacion comparativa de derivados comunitarios: util como referencia en estudios que miden el impacto de tecnicas de abliteracion sobre calidad, coherencia y seguridad en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8-4 GB solo para pesos (1,92B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- Con cuantizacion compressed-tensors (formato incluido en el repo), el consumo de memoria puede reducirse, aunque no se documentan los esquemas exactos de cuantizacion disponibles.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en A10, L4, A100 y H100 para despliegues de mayor throughput.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura lfm3_vl, el soporte depende de que el runtime implemente dicha arquitectura; no se documenta compatibilidad confirmada con vLLM, llama.cpp, Ollama o TGI. Conviene verificar en los documentos tecnicos del repositorio (docs/technical-en.md) antes de asumir un backend.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored (este) | ~1,92B | no disponible | en, zh | LFM Open License v1.0 | Derivado abliterado de LFM3-VL-2B |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base oficial; mismas capacidades con salvaguardas intactas |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion mas directa y fiable es con el modelo base LiquidAI/LFM3-VL-2B, del que este checkpoint deriva: misma arquitectura y tamano, con la diferencia de las modificaciones Abliterix en las proyecciones de atencion. No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card advierte de que los cambios Abliterix pueden afectar al comportamiento de rechazo y a las salvaguardas; el modelo puede producir contenido que el modelo base rechazaria.
- Riesgo de alucinacion: no se documenta evaluacion alguna; en modelos de ~2B el riesgo es notable y debe validarse en la tarea concreta.
- Longitud de contexto no documentada, lo que limita la planificacion de aplicaciones con conversaciones largas o imagenes de alta resolucion.
- Soporte multilingue restringido a ingles y chino; no se garantiza un buen rendimiento en castellano.
- Restricciones de licencia: LFM Open License v1.0 (license: other). Es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- El modelo es un derivado comunitario no oficial; no cuenta con el respaldo de LiquidAI y su mantenimiento depende de GCSA-AiLab.
- No se documenta compatibilidad con runtimes de inferencia habituales, lo que puede complicar el despliegue en produccion.
- La model card recomienda validar el formato exacto sobre la tarea antes de usar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/tree/main
- Licencia (LFM Open License v1.0): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/README_zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/README_zh-Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/pt.md
- Notas tecnicas (ingles): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/technical-en.md
- Notas tecnicas (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored/blob/main/docs/technical-zh-CN.md
