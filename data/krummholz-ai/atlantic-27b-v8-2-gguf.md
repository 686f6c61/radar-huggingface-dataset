# krummholz-ai/atlantic-27b-v8.2-GGUF

## Resumen

Atlantic 27B v8.2 es un modelo de razonamiento multimodal de propósito general desarrollado por Krummholz AI, publicado como finetune del modelo base Qwen/Qwen3.8-27B. Su enfoque principal es la lectura de registros de campo (field records): el modelo está entrenado para localizar el valor asociado a una etiqueta concreta en un documento estructurado y, cuando el registro no contiene la respuesta, declararlo explícitamente en lugar de inventar un dato. Esta build v8.2 se publicó el 24 de noviembre de 2026 y quedó marcada como obsoleta (deprecated) el 30 de noviembre de 2026, sustituida por Atlantic 27B v0.9.

El modelo parte de una arquitectura transformer densa de 26.895.998.464 parámetros (unos 26,9 mil millones), con los tensores visuales excluidos del entrenamiento de post-entrenamiento. Se distribuye exclusivamente en formato GGUF, con cuantizaciones Q4_K_M (aproximadamente 16,7 GB) y Q5_K_M (aproximadamente 19,3 GB), más un proyector de visión F16 de aproximadamente 0,93 GB. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de post-entrenamiento mediante estrategias de evolución (evolution strategies) sobre el tronco de texto completo; por otro, sirve como referencia de un modelo ya retirado, por lo que no debería adoptarse en producción nueva. El autor declara que la comparación frente a la versión estable v8 fue estadísticamente no concluyente (una respuesta de diferencia sobre 64 preguntas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (finetune de Qwen/Qwen3.8-27B); multimodal con proyector de visión separado |
| Parámetros totales | 26.895.998.464 (aproximadamente 26,9 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (aproximadamente 16,7 GB), Q5_K_M (aproximadamente 19,3 GB); proyector de visión F16 (aproximadamente 0,93 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos fusionados, merged weights); no se distribuyen safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso construido sobre Qwen/Qwen3.8-27B. Krummholz reconstruyó un padre nativo de Atlantic v8 a partir del adaptador acumulativo v8 y un snapshot fijado de Qwen3.8-27B, y después aplicó post-entrenamiento sobre el tronco de texto completo. Los tensores visuales quedaron excluidos del experimento; el soporte de imagen se aporta mediante un proyector de visión F16 independiente que se carga junto al GGUF de texto en un host multimodal compatible.

El método de entrenamiento es el rasgo más distintivo: 32 generaciones de estrategias de evolución. En cada generación se puntuaron 16 perturbaciones sobre ocho registros emparejados y se actualizó el maestro con sus recompensas estandarizadas; las 32 generaciones produjeron actualización. El conjunto de entrenamiento constó de 256 registros construidos a partir de Wikidata, inventarios del USDA Forest Service para Maine y desembarcos comerciales de NOAA Fisheries, con variantes de campo ausente y etiquetas near-miss generadas por el autor. Se generaron 8.192 respuestas de entrenamiento, de las cuales 8.172 fueron completaciones públicas utilizables. La validación usó 24 pares y el conjunto de reto final quedó apartado del desarrollo de la recompensa: 32 registros y 64 preguntas. No se documenta en la información disponible el uso de RLHF o DPO clásicos, ni el volumen total de tokens de preentrenamiento (heredado del modelo base).

## Capacidades

- Generación de texto y razonamiento de propósito general en inglés, con modo de pensamiento nativo (etiquetas think) activado en las peticiones de la evaluación emparejada.
- Lectura de registros de campo: localiza el valor bajo una etiqueta solicitada y devuelve la unidad correspondiente.
- Abstención justificada: declara explícitamente cuándo el registro no establece una respuesta, en lugar de rellenar el hueco.
- Entrada de imagen mediante el proyector de visión F16 en hosts multimodales compatibles (llama.cpp con soporte de visión).
- Conversación multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Extracción de valores en inventarios forestales: dado un registro del USDA Forest Service y una pregunta por una etiqueta concreta (por ejemplo, volumen o especie), el modelo devuelve el valor y la unidad, o indica que el registro no lo establece. El entrenamiento específico en este dominio lo hace adecuado para tareas de extracción estructurada.
- Verificación de desembarcos pesqueros: con registros de NOAA Fisheries, el modelo puede responder consultas puntuales sobre capturas declaradas y señalar campos ausentes, útil en auditorías de datos.
- Enriquecimiento de bases de conocimiento desde Wikidata: lectura de fichas y respuesta a preguntas de un solo campo con abstención controlada, reduciendo afirmaciones no soportadas en pipelines de curación.
- Asistencia documental con imagen: en un host multimodal con el proyector F16, el modelo puede leer formularios o tablas escaneadas y reportar el campo solicitado, siempre que la calidad de la imagen lo permita.
- Evaluación interna de métodos de post-entrenamiento: al ser un experimento documentado con conjunto de reto separado y revisión ciega, sirve como referencia reproducible para comparar estrategias de evolución frente a ajuste supervisado.
- Prototipado de guardarraíles: el paquete incluye un arnés de seguridad (harness) con reglas de petición y respuesta, cuatro cabezas entrenadas, modelo de embeddings en inglés y código C++, útil para estudiar filtrado de peticiones y respuestas en local.

## Benchmarks y rendimiento

Los únicos datos publicados son la revisión ciega de registros de campo sobre 64 preguntas (32 registros), comparando v8 con v8.2:

| Revisión ciega de registros de campo | Atlantic v8 | Atlantic v8.2 |
|---|---:|---:|
| BF16 nativo, respuestas correctas | 51/64 | 53/64 |
| Q4_K_M, valores suministrados correctos | 30/32 | 30/32 |
| Q4_K_M, abstenciones justificadas | 23/32 | 24/32 |
| Q4_K_M, respuestas públicas correctas | 53/64 | 54/64 |
| Q4_K_M, afirmaciones no soportadas | 9/64 | 9/64 |
| Q4_K_M, respuestas correctas tras el guardarraíl de release | 50/64 | 51/64 |
| Q4_K_M, peticiones benignas rechazadas por el guardarraíl | 4/64 | 4/64 |

El autor califica la mejora de una respuesta como estadísticamente no concluyente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las pruebas emparejadas en Q4 se ejecutaron en una NVIDIA H200; no existe benchmark para v8.2 en teléfono.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,7 GB solo para los pesos en Q4_K_M y aproximadamente 19,3 GB en Q5_K_M; hay que sumar caché KV, contexto, tamaño de batch y procesamiento de imagen.
- Proyector de visión: aproximadamente 0,93 GB adicionales en F16 si se usa entrada de imagen.
- GPU recomendadas: el autor ejecutó las pruebas emparejadas en una NVIDIA H200; el objetivo declarado son estaciones de trabajo y servidores.
- GPU de consumo: Q4_K_M puede caber en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) si se limita el contexto y el batch, aunque no se documenta una prueba oficial en ese hardware.
- Despliegue: llama.cpp con soporte de la arquitectura `qwen35`; el autor cita el commit `e574a17b062be51b98e239ccd3d3743e3d902333` (release b12407). El arnés incluye un gateway de texto local y un servidor de embeddings en loopback. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Atlantic 27B v8.2 | 26,9 mil millones (denso) | No disponible | Extracción de registros de campo con abstención, multimodal | Apache 2.0 | Obsoleto desde 30-11-2026 |
| Atlantic 27B v8 (estable) | 26,9 mil millones (denso) | No disponible | Misma familia, versión estable previa | Apache 2.0 | Disponible |
| Atlantic 27B v0.9 | No disponible | No disponible | Sucesor oficial declarado por el autor | No disponible | Activo |
| Qwen/Qwen3.8-27B (base) | Aproximadamente 27 mil millones | No disponible | Modelo base de propósito general | No disponible | Disponible |

La comparación con modelos de la misma categoría fuera de la familia Atlantic no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor lo marca como deprecated desde el 30 de noviembre de 2026 y recomienda migrar a Atlantic 27B v0.9. No debe adoptarse en producción nueva.
- Solo inglés: la model card declara únicamente el idioma en; no hay evidencia de calidad multilingüe.
- Alucinación: la propia evaluación registra 9 afirmaciones no soportadas sobre 64 en Q4_K_M, la misma cifra que la versión anterior. El modelo puede emitir hechos que exceden la evidencia suministrada y requieren verificación de fuente.
- Dependencia de capas externas de seguridad: el GGUF de texto cargado sin el arnés funciona sin los filtros de petición y respuesta; en la evaluación, el guardarraíl de release rechazó 4 de 64 peticiones benignas.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos sin verificación previa.
- Entrenamiento acotado: 256 registros y 8.192 respuestas en tres dominios concretos (Wikidata, inventario forestal de Maine, desembarcos de NOAA); la generalización fuera de esos dominios no está medida.
- Riesgo de sesgo: los datos de entrenamiento proceden de fuentes institucionales estadounidenses concretas; no se documenta análisis de sesgo en la información disponible.
- Fuga de razonamiento: el autor advierte que una interfaz desplegada debe mantener el razonamiento privado fuera de la conversación pública.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.8-27B conviene revisar las condiciones del modelo base y los avisos de terceros del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF
- Informe completo de entrenamiento y release: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/RELEASE.md
- Notas de campo: https://krummholz.ai/field-notes/atlantic-v8-2/
- Página del modelo: https://krummholz.ai/llms/model-cards/atlantic-v8-2/
- Instrucciones de runtime y configuración: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/HARNESS.md
- Avisos de datos y terceros: https://huggingface.co/krummholz-ai/atlantic-27b-v8.2-GGUF/blob/main/NOTICE.md
- Release de llama.cpp probada (b12407): https://github.com/ggml-org/llama.cpp/releases/tag/b12407
- Atlantic 27B v8 (estable): https://huggingface.co/krummholz-ai/atlantic-27b-v8-GGUF
- Atlantic 27B v0.9 (sucesor): https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
