# cbrigance/Qwen3.5-0.8B-heretic-NVFP4

## Resumen

Qwen3.5-0.8B-heretic-NVFP4 es una cuantizacion NVFP4 del modelo Qwen3.5-0.8B, un modelo multimodal de vision-lenguaje de 0,8 mil millones de parametros desarrollado originalmente por el equipo Qwen de Alibaba. La version publicada por el usuario cbrigance aplica una tecnica de "abliteration" (eliminacion de mecanismos de rechazo) sobre el modelo base y lo comprime a 4 bits en formato NVFP4 mediante NVIDIA ModelOpt, reduciendo el peso del repositorio a aproximadamente 1 GB.

El modelo resuelve tareas de generacion de texto e interpretacion de imagenes en un formato extremadamente compacto, pensado para despliegue en hardware con recursos limitados o en GPUs NVIDIA con soporte nativo de NVFP4. Su relevancia radica en combinar multimodalidad, cuantizacion agresiva y una modificacion de alineacion que elimina las negativas del modelo, algo relevante para investigacion sobre seguridad y para casos de uso donde el modelo base rechaza peticiones legitimas.

La ficha se elabora a partir de la informacion disponible en la model card y los metadatos de Hugging Face. No hay datos publicados sobre arquitectura interna, entrenamiento, benchmarks ni requisitos de hardware especificos, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B, multimodal image-text-to-text) |
| Parametros totales | no disponible (el ID sugiere 0,8B, sin verificar) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), etiqueta 8-bit y modelopt en metadatos |
| Idiomas soportados | ingles (en); el modelo base Qwen3.5 soporta multilingue, pero la card solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Qwen3.5-0.8B ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card solo indica que el modelo es multimodal de tipo image-text-to-text y que la version publicada aplica cuantizacion NVFP4 mediante NVIDIA ModelOpt.

La modificacion "heretic" corresponde a una tecnica de abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se elimina del modelo, de modo que este deja de negarse a responder peticiones que el modelo original rechazaria. El proceso de cuantizacion NVFP4 comprime los pesos a 4 bits, con el objetivo de reducir el uso de memoria y acelerar la inferencia en GPUs NVIDIA compatibles. No hay detalles publicados sobre calibracion, perdida de calidad o metodologia concreta de abliteration.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y respuesta a preguntas sobre ellas (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado en la card, pero plausible dado el modelo base Qwen3.5.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la card declara solo ingles; el modelo base Qwen3.5 es multilingue, pero la cuantizacion y abliteration no garantizan el mismo rendimiento.
- Modo "thinking": no confirmado en la card.
- Eliminacion de rechazos (abliterated): el modelo no aplica las negativas de seguridad del modelo base, lo que constituye una capacidad diferencial y a la vez un riesgo.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos, la calidad de las respuestas y la tendencia a generar contenido sensible, comparando directamente con el modelo base sin modificar.
- Clasificacion y descripcion de imagenes en entornos con recursos limitados: con aproximadamente 1 GB de pesos en NVFP4, puede desplegarse en GPUs de gama media o en nodos edge para etiquetado automatico de imagenes o generacion de alt-text.
- Prototipado rapido de asistentes conversacionales en ingles: el tamano reducido permite iterar rapidamente en local antes de escalar a modelos mayores.
- Evaluacion de cuantizacion NVFP4: sirve como caso de estudio para medir la perdida de calidad de la cuantizacion de 4 bits frente al modelo en precision completa en tareas de vision-lenguaje.
- Generacion de respuestas sobre documentos con imagenes en pipelines de investigacion: el modelo puede procesar capturas, diagramas o figuras y producir texto descriptivo, siempre que la tarea no requiera el filtrado de seguridad del modelo original.
- Filtrado y moderacion de contenido con criterio propio: al no aplicar las negativas del modelo base, puede utilizarse para analizar contenido que otros modelos rechazan, siempre bajo responsabilidad del operador y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa aproximadamente 1 GB en NVFP4, por lo que la VRAM necesaria para los pesos es del orden de 1 GB; a ello hay que sumar el coste de activaciones y el procesador de vision, no cuantificado en la card.
- GPU recomendadas: no disponibles. NVFP4 es un formato nativo de las GPUs NVIDIA Blackwell (serie RTX 50 y B200); en generaciones anteriores puede requerir emulacion o no ser soportado.
- Cabe en GPU consumer: previsiblemente si, en GPUs NVIDIA compatibles con NVFP4; no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| cbrigance/Qwen3.5-0.8B-heretic-NVFP4 | no disponible (ID sugiere 0,8B) | no disponible | texto e imagen | Apache 2.0 | Abliterated, cuantizado NVFP4, acceso restringido |
| Qwen/Qwen3.5-0.8B (base) | no disponible (ID sugiere 0,8B) | no disponible | texto e imagen | Apache 2.0 | Modelo original con alineacion de seguridad intacta |
| Otros modelos Qwen3.5 cuantizados | no disponible | no disponible | texto e imagen | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base y a variantes del mismo, ya que no se han proporcionado datos de modelos alternativos de la misma categoria. No disponible informacion sobre rendimiento comparado.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido que el modelo original bloquearia. No es apto para aplicaciones de cara al publico sin salvaguardas adicionales.
- Etiquetado como not-for-all-audiences: puede producir contenido sensible o inapropiado.
- Riesgo de alucinacion: no cuantificado en la card; los modelos de 0,8B suelen tener mayor propension a inventar informacion.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo en precision completa; no hay evaluaciones publicadas.
- La card declara solo ingles; el rendimiento en otros idiomas no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por un modelo sin alineacion de seguridad.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- El recuento de parametros no esta verificado; el tamano de pesos no debe inferirse del ID del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Qwen3.5-0.8B-heretic-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper referenciado en tags: https://arxiv.org/abs/2406.11717
