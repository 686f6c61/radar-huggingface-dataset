# 19Peppe95/Qwen3.5-0.8B-Decide-ITA

## Resumen

Qwen3.5-0.8B-Decide-ITA es un modelo de decisión estructurada derivado de `unsloth/Qwen3.5-0.8B`, desarrollado por el usuario 19Peppe95 y publicado bajo licencia Apache-2.0. No es un modelo generativo al uso: en lugar de producir texto de forma autorregresiva, mapea una entrada a varias distribuciones de decisión calibradas en un único forward pass, sin generar ningún token. Está especializado en enrutamiento empresarial en italiano, cribado de PII y triaje de tickets de service desk.

El modelo incorpora una cabeza de decisión Clef (`joint_head`) con atención cruzada conjunta de aproximadamente 27,3 millones de parámetros, entrenada mediante la API `FastDecisionModel` de Unsloth. Soporta tres tipos de decisión: clasificación categórica sobre esquemas de opciones proporcionados en tiempo de ejecución (`choice`), puntuación ordinal sobre rúbricas de 0 a K-1 (`score`) y compuerta binaria para comprobaciones de política, detección de PII y escalado a humanos (`noul`).

Con 873.438.784 parámetros totales y un repositorio de 1,8 GB, el modelo elimina la torre de visión multimodal (`visual.*`) y los pesos de predicción multi-token (`mtp.*`) del modelo base, reduciendo la huella en disco a 1,33 GB en FP16. Es relevante para despliegues en producción donde se necesita latencia muy baja y clasificación calibrada en lugar de generación de texto libre, especialmente en contextos regulados por el RGPD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con cabeza de decisión Clef de atención cruzada conjunta (`joint_head`, ~27,3M parámetros) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_seq_length = 1280`; `head_max_len = 384` |
| Tipos de cuantizacion | FP16 (pesos publicados); 4-bit `bitsandbytes` usado en la evaluación del autor |
| Idiomas soportados | Italiano (it), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone `unsloth/Qwen3.5-0.8B`, sobre el que se aplica un adaptador QLoRA (r = 16, α = 32, módulos de lenguaje) fusionado a 16 bits. Sobre el backbone se añade una cabeza de decisión Clef (`joint_head`) de atención cruzada conjunta con unos 27,3 millones de parámetros, configurada con `max_seq_length = 1280` y `head_max_len = 384`. Los pesos de visión (`visual.*`) y de predicción multi-token (`mtp.*`) del modelo base se eliminan por completo.

Los datos de entrenamiento combinan tres fuentes: `OpenAssistant/oasst2` (Apache-2.0) con prompts y respuestas reales en italiano, español y francés, particionados por `message_tree_id` para evitar fuga de datos y con opciones de relevancia de respuesta construidas (respuesta fuera de tema, trampa léxica evasiva, respuesta truncada, respuesta completa); `LocalLLaMA/typed-decisions` (configuración `all`, Apache-2.0) con registros de decisión estructurada en inglés; y un corpus procesal italiano basado en reglas, generado de forma determinista en Python a partir de plantillas administrativas, clínicas y fiscales, con identificadores personales sintéticos (código fiscal, IBAN, teléfonos, nombres). Los splits son: 2.018 registros de entrenamiento, 242 de calibración, 136 de validación y 176 casos multi-pregunta en un benchmark sellado.

El entrenamiento emplea un currículo multivista: el 70% de los registros Router/PII de 5 preguntas se dividen en dos vistas complementarias de 3 preguntas (~320 tokens de esquema cada una), mientras que el 30% restante se entrena con los registros completos de 5 preguntas. La calibración se realiza mediante escalado de temperatura por tipo (`fitted_types = [0, 1, 2]`: choice, score, noul) ajustado sobre el split de calibración retenido, con temperaturas restringidas a T ∈ [0,70, 2,50]. El autor declara que `trainer_state.json` y los logs de pasos de la ejecución final se perdieron durante una limpieza del entorno en la máquina de entrenamiento (GTX 1050, 4 GB), por lo que no están disponibles el número exacto de pasos globales, las épocas ni las curvas de pérdida.

## Capacidades

- Clasificación categórica (`choice`) sobre esquemas de opciones definidos en tiempo de ejecución como `dict[option_key, description]`.
- Puntuación ordinal (`score`) sobre rúbricas de 0 a K-1, devolviendo probabilidades por nivel y un valor esperado continuo.
- Compuerta binaria (`noul`) para comprobaciones de política, detección de PII y escalado a humanos.
- Detección de PII y evaluación de riesgo según el artículo 9 del RGPD.
- Enrutamiento de dominio y tarea de IA, y estimación de complejidad de prompt.
- Triaje de tickets de service desk: departamento, urgencia de SLA, relevancia de respuesta y escalado.
- Decisión en un único forward pass sin generación de tokens (zero-token generation).
- Capacidades multilingües limitadas a italiano e inglés.
- No soporta tool calling ni razonamiento multi-paso agéntico en el sentido generativo; su función es la clasificación estructurada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada ticket entrante por departamento y urgencia de SLA en un solo forward pass, lo que permite asignar colas en milisegundos sin coste de generación de texto.
- Cribado de PII en flujos documentales: la compuerta `noul` detecta presencia de identificadores personales (código fiscal, IBAN, teléfonos) antes de que un documento se procese o almacene, apoyando el cumplimiento del RGPD.
- Evaluación de riesgo del artículo 9 del RGPD: la cabeza `score` asigna niveles ordinales de riesgo a registros clínicos o fiscales sintéticos, devolviendo probabilidades calibradas por nivel.
- Triaje de service desk con escalado a humanos: la compuerta binaria decide si un caso requiere intervención humana, integrándose en pipelines de atención al cliente con latencia de ~220 ms por caso multi-pregunta en T4.
- Filtrado de relevancia de respuestas en asistentes conversacionales: dado un prompt y una respuesta candidata, el modelo clasifica si la respuesta es completa, parcial, evasiva o fuera de tema, útil para control de calidad en sistemas de QA.
- Moderación de políticas internas: comprobaciones binarias de política sobre textos administrativos italianos, como validación de que una comunicación cumple requisitos procedimentales.
- Preprocesado en pipelines RAG: clasificación de la intención y complejidad de la consulta del usuario antes de recuperar documentos, reduciendo el coste frente a un modelo generativo.

## Benchmarks y rendimiento

El autor evaluó el modelo sobre un benchmark sellado de 176 casos (740 decisiones: 616 en italiano y 124 en inglés) en hardware local (GTX 1050, 4 GB VRAM, batch size 1). Los competidores se evaluaron zero-shot; los modelos propios se entrenaron con los mismos esquemas de tarea. La tabla de resultados completa no está disponible en la información proporcionada: solo se conocen los siguientes datos parciales.

| Modelo | Parametros | Precision IT (616 dec.) | Precision EN (124 dec.) | Precision total (740 dec.) | MAE score | ECE | p50 ms (GTX 1050) |
|---|---|---|---|---|---|---|---|
| Ours | 0,8B | 80,19% (494/616) | no disponible (dato truncado) | no disponible | no disponible | no disponible | no disponible |

El autor reporta además una latencia mediana de ~220 ms por caso multi-pregunta con `FastDecisionModel` en una Tesla T4. En la ejecución previa (con `max_seq_length = 576` y `head_max_len = 192`), `build_dataset` omitió silenciosamente el 63,4% de las filas de entrenamiento (1.279 de 2.018) y la cabeza `score` no entrenó correctamente, alcanzando un 19,6% de precisión en riesgo del artículo 9 del RGPD. Los resultados completos de la tabla comparativa no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,7 GB en FP16 para los pesos (873M parámetros); ~0,5-0,7 GB en cuantización de 4 bits, más activaciones y overhead de la cabeza de decisión.
- GPU recomendadas: Tesla T4 (latencia medida de ~220 ms por caso multi-pregunta), A100 o H100 para despliegues de alto throughput; GTX 1050 de 4 GB fue suficiente para la evaluación del autor en 4-bit con activaciones FP32.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en cuantización de 4 bits; en FP16 se recomienda al menos 6-8 GB.
- Opciones de despliegue: la API `FastDecisionModel` de Unsloth es el runtime de referencia; el autor no documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la model card marca `inference: false`.
- Latencia y throughput: mediana de ~220 ms por caso multi-pregunta en Tesla T4 con `FastDecisionModel`; en GTX 1050 los tiempos p50 de la tabla comparativa no están disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada no incluye la tabla comparativa completa ni los nombres y resultados de los modelos competidores evaluados en el benchmark sellado. Los competidores se evaluaron zero-shot con GGUF en `llama-server` (b12760, Vulkan, `-ngl 99`) y sus plantillas de prompt nativas, pero sus métricas no están disponibles en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Decide-ITA | 873M | 1280 tokens | Apache-2.0 | Hugging Face | Cabeza de decisión Clef, zero-token generation |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Hugging Face (unsloth) | Modelo base generativo, sin cabeza de decisión |
| Alternativas de clasificación | no disponible | no disponible | no disponible | no disponible | Datos no disponibles en la información proporcionada |

## Limitaciones y advertencias

- El modelo es text-only: la torre de visión del modelo base fue eliminada, por lo que no procesa imágenes.
- Solo soporta italiano e inglés; el rendimiento en otros idiomas no está evaluado.
- La ventana de contexto es de 1280 tokens y la cabeza de decisión está limitada a 384 tokens de esquema, lo que restringe la longitud de las opciones y rúbricas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; su salida son distribuciones de decisión.
- Riesgo de alucinación estructural: las etiquetas de los benchmarks italianos sintéticos se asignan mediante heurísticas deterministas de palabras clave y estructura, lo que puede introducir sesgos en la evaluación.
- Los datos de entrenamiento italianos de PII y service desk son sintéticos y generados por reglas; el rendimiento sobre datos reales de producción no está validado.
- La model card marca `inference: false` y el autor no documenta pipelines de despliegue estándar (vLLM, TGI, Ollama), lo que puede complicar la integración en producción.
- Los logs de entrenamiento (`trainer_state.json`, pasos, épocas, curvas de pérdida) se perdieron, lo que impide reproducir exactamente el proceso.
- La evaluación se realizó en hardware muy limitado (GTX 1050, 4 GB) con 4-bit `bitsandbytes` y activaciones FP32, sin `causal_conv1d` ni `torch.compile`, lo que puede afectar la comparabilidad de latencias.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo real del RGPD en despliegues concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/19Peppe95/Qwen3.5-0.8B-Decide-ITA
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Unsloth (librería): https://github.com/unslothai/unsloth
