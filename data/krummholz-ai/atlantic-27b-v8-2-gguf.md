# krummholz-ai/atlantic-27b-v8.2-GGUF

## Resumen

Atlantic 27B v8.2 es un ajuste fino (finetune) del modelo Qwen3.8-27B desarrollado por Krummholz AI, distribuido exclusivamente en formato GGUF para su uso con llama.cpp. El modelo se presenta como un "modelo de razonamiento multimodal de propósito general", pero su entrenamiento se centra en una tarea muy concreta: leer registros de campo (field records) procedentes de fuentes como Wikidata, inventarios del USDA Forest Service y datos de capturas comerciales de NOAA Fisheries, y reportar el valor asociado a una etiqueta solicitada, indicando explícitamente cuándo el registro no contiene la respuesta.

El modelo tiene 26.895.998.464 parámetros de texto (aproximadamente 26,9 mil millones) y se entrenó mediante 32 generaciones de estrategias de evolución (evolution strategies) sobre el tronco de texto completo, excluyendo los tensores visuales. Este es un detalle relevante: aunque el repositorio incluye un proyector visual F16, el post-entrenamiento solo afectó a los pesos de texto.

Es importante señalar que este modelo está **deprecado**. La model card indica que fue deprecado el 30 de noviembre de 2026 y reemplazado el 7 de diciembre de 2026 por Atlantic 27B 1.0. Los archivos se mantienen únicamente por reproducibilidad y ya no reciben soporte. Además, la propia comparación de la evaluación (54/64 frente a 53/64) se describe como estadísticamente no concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), tronco de texto post-entrenado con evolution strategies |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (texto); proyector visual F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos fusionados; requiere llama.cpp con soporte `qwen35`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se reconstruyó un "parent" nativo de Atlantic v8 a partir de un adaptador acumulativo v8 y una instantánea fijada de Qwen3.8-27B. Sobre esa base se ejecutaron 32 generaciones de evolution strategies: cada generación puntuó 16 perturbaciones sobre ocho registros emparejados y actualizó el maestro con sus recompensas estandarizadas. Las 32 generaciones produjeron actualización. El experimento perturbó los 26.895.998.464 parámetros de texto en coma flotante; los tensores visuales quedaron excluidos. Los GGUF publicados contienen pesos fusionados.

Los datos de entrenamiento consistieron en 256 registros procedentes de Wikidata, registros de inventario del USDA Forest Service para Maine y capturas comerciales de NOAA Fisheries. Krummholz construyó las variantes de campo faltante y las etiquetas near-miss para el experimento. Se generaron 8.192 respuestas de entrenamiento, de las cuales 8.172 fueron completaciones públicas utilizables. Se usó un conjunto de validación separado de 24 pares para seguir el entrenamiento, y un desafío de 32 registros y 64 preguntas se mantuvo aparte del desarrollo de recompensas. La comparación nativa también probó 24 preguntas de utilidad pequeña y ocho prompts de estudios de temporización anteriores. No se menciona RLHF ni DPO.

## Capacidades

- Lectura de registros de campo: extrae el valor asociado a una etiqueta solicitada y reporta cuándo el registro no establece una respuesta.
- Generación de texto conversacional en inglés.
- Razonamiento multimodal: incluye un proyector visual F16 (0,93 GB) que permite entrada de imágenes en un host multimodal compatible.
- Modo de pensamiento nativo (native thinking): la model card indica que se habilitó para cada petición Q4 emparejada, con etiquetas think, y que solo se puntuaron las respuestas finales públicas.
- Cumplimiento de formato de petición verificado: el bundle incluye un formato de petición verificado y un gateway de texto local.
- Capa de seguridad externa: el "safety harness" incluye reglas de petición y respuesta, cuatro cabezas entrenadas, un modelo de embeddings en inglés, código C++ y un binario opcional para Windows x64.
- Idiomas: únicamente inglés.

## Casos de uso

- Extracción de valores en registros estructurados de inventario forestal: el modelo lee un registro del USDA Forest Service y devuelve el valor de un campo concreto (por ejemplo, una medida dasométrica), señalando si el campo está ausente. Es adecuado porque fue entrenado específicamente con variantes de campo faltante y etiquetas near-miss.
- Verificación de capturas pesqueras comerciales: dado un registro de NOAA Fisheries, reporta la cifra solicitada y distingue entre dato presente y dato no establecido, lo que reduce afirmaciones no soportadas en flujos de auditoría.
- Enriquecimiento de datos de Wikidata con control de evidencia: el modelo puede reportar el valor de una propiedad y marcar cuándo el registro no lo contiene, útil en pipelines de curación de datos que necesitan trazabilidad.
- Asistente de consulta sobre documentación técnica con imagen: cargando el proyector visual F16 junto al GGUF de texto en un host multimodal, puede responder preguntas sobre capturas o documentos escaneados.
- Despliegue en estación de trabajo con llama.cpp: con Q4_K_M (16,7 GB) o Q5_K_M (19,3 GB) puede ejecutarse en un servidor o workstation para tareas de extracción de campos en lote.
- Filtrado y moderación de peticiones/respuestas: el safety harness publicado (reglas, cabezas entrenadas y gateway local) permite montar una capa de cribado delante del modelo en un servicio interno.
- Reproducción de experimentos de post-entrenamiento: al conservarse los archivos y el informe de release, sirve como referencia para reproducir el experimento de evolution strategies sobre un tronco de 26,9 mil millones de parámetros.

## Benchmarks y rendimiento

La model card reporta una comparación ciega sobre 64 preguntas retenidas (32 registros), con revisión independiente de registros de campo:

| Evaluación ciega de registros de campo | Atlantic v8 | Atlantic v8.2 |
|---|---:|---:|
| BF16 nativo, respuestas correctas | 51/64 | 53/64 |
| Q4_K_M, valores suministrados correctos | 30/32 | 30/32 |
| Q4_K_M, justificaciones no soportadas | 9 | 9 |

En la comparación beta Q4_K_M sobre 64 preguntas retenidas, v8.2 dio 54 respuestas públicas correctas frente a 53 de v8, con nueve afirmaciones no soportadas en ambos casos. La propia model card califica la diferencia de una respuesta como estadísticamente no concluyente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa unos 16,7 GB solo para el modelo; Q5_K_M unos 19,3 GB. Hay que sumar contexto, caché KV, tamaño de lote, runtime y procesamiento de imagen.
- El proyector visual F16 añade unos 0,93 GB.
- GPU recomendadas: las pruebas Q4 emparejadas se ejecutaron en una NVIDIA H200. Los releases están orientados a workstations y servidores.
- Cabe en GPU de consumo: no se confirma en la información disponible; un Q4_K_M de 16,7 GB más overhead podría encajar en GPUs con 24 GB o más, pero el autor no lo valida y no hay benchmark en teléfono para v8.2.
- Opciones de despliegue: llama.cpp (compilación con soporte `qwen35`; se usó el commit `e574a17b062be51b98e239ccd3d3743e3d902333`, release b12407). El harness incluye servidor de embeddings en loopback y gateway de texto local. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Atlantic 27B v8.2 | 26,9 mil millones | no disponible | Apache 2.0 | GGUF | Deprecado (30-11-2026) |
| Atlantic 27B v8 | no disponible | no disponible | Apache 2.0 | GGUF | Estable previo |
| Atlantic 27B 1.0 | no disponible | no disponible | no disponible | no disponible | Flagship actual |
| Atlantic 27B v0.9 | no disponible | no disponible | no disponible | no disponible | Flagship oficial citado en la model card |
| Qwen3.8-27B (base) | ~27 mil millones | no disponible | no disponible | safetensors/GGUF | Modelo base |

La model card es internamente contradictoria sobre cuál es el flagship actual: menciona Atlantic 27B 1.0 como flagship y, a la vez, Atlantic 27B v0.9 como "current official flagship". No hay datos de benchmarks comparativos con modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- Modelo deprecado desde el 30 de noviembre de 2026 y reemplazado el 7 de diciembre de 2026; los archivos no reciben soporte.
- El propio autor califica la mejora de v8.2 frente a v8 como estadísticamente no concluyente (una respuesta de diferencia en 64 preguntas).
- Riesgo de alucinación: la model card advierte que las afirmaciones fácticas que van más allá de la evidencia suministrada requieren verificación de la fuente. En la evaluación Q4_K_M se registraron nueve afirmaciones no soportadas.
- Entrenamiento muy específico (256 registros de tres fuentes) orientado a lectura de registros de campo; el rendimiento en dominios generales no está documentado.
- Solo inglés.
- El razonamiento privado (etiquetas think) debe mantenerse fuera de la conversación en una interfaz desplegada; el ejemplo del harness lo hace así.
- Un host de texto que cargue solo el GGUF ejecuta el modelo sin las capas de seguridad externas del harness.
- El post-entrenamiento excluyó los tensores visuales: las capacidades de visión provienen del modelo base y no fueron ajustadas en este experimento.
- Licencia Apache 2.0 permite uso comercial, pero el estado deprecado y la falta de soporte desaconsejan su uso en producción.
- No hay benchmark en teléfono para v8.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF
- Atlantic 27B v8 (estable previo): https://huggingface.co/krummholz-ai/atlantic-27b-v8-GGUF
- Atlantic 27B 1.0 (flagship citado): https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Atlantic 27B v0.9 (flagship oficial citado): https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Notas de campo: https://krummholz.ai/field-notes/atlantic-v8-2/
- Informe completo de entrenamiento y release: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/RELEASE.md
- Instrucciones de runtime y setup (harness): https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/HARNESS.md
- Avisos de datos y terceros: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/NOTICE.md
- Página del modelo: https://krummholz.ai/llms/model-cards/atlantic-v8-2/
- Release de llama.cpp probada (b12407): https://github.com/ggml-org/llama.cpp/releases/tag/b12407
