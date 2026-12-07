# harshcasper/bsis-qwen2.5-1.5b-scam-detector

## Resumen

BSIS Scam Detector es un modelo de lenguaje de 1.500 millones de parámetros especializado en la detección de mensajes fraudulentos (smishing) en SMS y WhatsApp dirigidos a usuarios de la India. Lo desarrolla el usuario de Hugging Face harshcasper como un ajuste fino (LoRA) del modelo base Qwen2.5-1.5B-Instruct, y su función concreta es clasificar una ventana de mensajes y devolver un JSON estructurado con una probabilidad de fraude, las tácticas de ingeniería social identificadas y una advertencia localizada en el idioma del usuario.

El modelo resuelve un problema acotado pero relevante: la falta de filtros de seguridad lingüísticamente adaptados al contexto indio, donde conviven el inglés, el hindi y una mezcla de ambos (hinglish) junto a más de veinte lenguas regionales. Frente a clasificadores genéricos, aquí el resultado no es una etiqueta sino un objeto JSON consumible por una aplicación, lo que facilita su integración en clientes de mensajería o pasarelas de SMS.

Técnicamente es un transformer decoder-only de 1.543.714.304 parámetros, con licencia Apache 2.0 y un tamaño de repositorio de 3,1 GB en fp16. Su relevancia es doble: por un lado demuestra un flujo de ajuste fino barato (una sola epoch en una Tesla T4 durante 250 minutos) y, por otro, publica métricas honestas de rendimiento real que revelan sus límites antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | fp16 en el repositorio; el autor recomienda cuantizar mas para uso on-device (GGUF/MLX no publicados) |
| Idiomas soportados | hi, en, bn, mr, ta, te, gu, kn, ml, or, pa, ur, as, brx, doi, kok, ks, mai, mni, ne, sa, sat, sd |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar, y se ajusta mediante LoRA en fp16 puro (r=16 aplicado a todas las proyecciones de atención y MLP, sin cuantización del adaptador). El entrenamiento se realizó sobre la configuración chatml del dataset `harshcasper/bsis`, con la particularidad de que la función de pérdida se calcula únicamente sobre los tokens de la respuesta JSON del asistente; de este modo el modelo aprende a emitir datos estructurados en lugar de texto conversacional.

El ajuste consistió en una sola epoch, 905 pasos de optimizador con batch efectivo de 32, scheduler coseno y AdamW, ejecutado en una Tesla T4 en fp16 durante 250,2 minutos con un pico de VRAM de 14,49 GB. Los datos de entrenamiento son sintéticos, generados por la arena de red-team de BSIS en Sarvam Token Factory, sin mensajes reales de usuarios. No se documentan fases de RLHF ni DPO. Una restricción de diseño destacable: el modelo exige el mismo system prompt exacto del entrenamiento en cada petición; sin él revierte al comportamiento conversacional del modelo base y deja de producir JSON.

## Capacidades

- Clasificación binaria de fraude con salida de probabilidad calibrada entre 0,0 y 1,0.
- Etiquetado de tácticas de ingeniería social (por ejemplo `social_friend_emergency`, `urgency`, `authority`, `pretexting`) mediante identificadores de la taxonomía BSIS.
- Generación de advertencias localizadas en el idioma del usuario, incluido hinglish.
- Salida en JSON estricto con las claves `scam_probability`, `tactics` y `warning`.
- Procesamiento de ventanas de mensajes con prefijo `SENDER:`, lo que permite analizar conversaciones multi-turno.
- Cobertura lingüística amplia declarada: hindi, inglés, bengalí, maratí, tamil, telugu, gujarati, kannada, malayalam, oriya, punyabí, urdu, asamés y lenguas minoritarias como bodo, dogri, konkani, cachemir, maithili, manipuri, nepalí, sánscrito, santali y sindhi.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtro de primera pasada en pasarelas de SMS: el modelo analiza cada mensaje entrante y devuelve una probabilidad que un motor de reglas puede usar para marcar, retener o entregar el mensaje, aprovechando su bajo coste de inferencia en 1,5B parámetros.
- Integración en clientes de mensajería on-device: al ser un modelo pequeño, puede cuantizarse y ejecutarse en dispositivos móviles para advertir al usuario sin enviar el contenido a un servidor, algo relevante para la privacidad en el contexto indio.
- Moderación de WhatsApp Business: las plataformas que gestionan comunicaciones con clientes pueden usar el JSON de salida para bloquear campañas fraudulentas antes de que lleguen al usuario final.
- Generación de avisos localizados: la advertencia devuelta ya viene redactada en el idioma del usuario, lo que permite mostrarla directamente en la interfaz sin capa de traducción adicional.
- Investigación en seguridad lingüística: sirve como línea base reproducible para estudiar detección de fraude en hinglish y lenguas regionales, dado que publica métricas en conjuntos sintéticos y reales.
- Enriquecimiento de pipelines antifraude: el campo `tactics` permite agregar estadísticas sobre qué técnicas de ingeniería social predominan en una red o campaña, alimentando paneles de amenazas.
- Evaluación de sistemas de alerta temprana en banca: un banco podría usar la probabilidad como señal secundaria junto a sus propios modelos, siempre que se valide la tasa de falsos positivos (0,21 en el conjunto sintético).

## Benchmarks y rendimiento

Resultados publicados por el autor en el subconjunto de test BSIS chatml (400 filas, 200 fraudulentas y 200 seguras), decodificación greedy, max_tokens 384:

| Metrica | Valor |
|---|---|
| JSON estricto valido | 98,5 % |
| Claves requeridas presentes | 98,5 % |
| Exactitud (p >= 0,50) | 0,72 |
| Precision | 0,7558 |
| Recall | 0,65 |
| F1 | 0,6989 |
| Tasa de falsos positivos | 0,21 |
| Micro-F1 de tacticas | 0,2578 |
| Fraudes predichos con advertencia | 100,0 % |

Resultados en el conjunto real reservado (500 SMS anonimizados, solo inglés e inglés indio):

| Metrica | Valor |
|---|---|
| JSON estricto valido | 100,0 % |
| Exactitud | 0,656 |
| Precision | 0,5417 |
| Recall | 0,2889 |
| F1 | 0,3768 |
| Tasa de falsos positivos | 0,1375 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Pesos en fp16: 3,1 GB en disco y aproximadamente 3,1 GB de VRAM para inferencia, más overhead de contexto y caché KV.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores; también en una Tesla T4 de 16 GB, la misma GPU usada para el entrenamiento.
- Para uso on-device conviene cuantizar a 8 o 4 bits; el autor no publica versiones GGUF ni MLX, por lo que habría que generarlas.
- Opciones de despliegue: transformers, text-generation-inference (el modelo está etiquetado como compatible con endpoints), vLLM y llama.cpp tras conversión a GGUF. La model card incluye un ejemplo con mlx-lm para Apple Silicon.
- El autor reporta una evaluación local en Apple M3 con Metal y mlx-lm, aunque no publica cifras de latencia ni throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSIS Scam Detector | 1,5B | no disponible | Deteccion de fraude en SMS indios | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Asistente general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | Asistente general, muy ligero | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores especializados de spam no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es funcional: Qwen2.5-1.5B-Instruct genera texto libre, mientras que este ajuste produce JSON estructurado y requiere un system prompt concreto.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos; no se usaron mensajes reales de usuarios, lo que puede introducir un sesgo de distribución respecto al tráfico real.
- El recall en el conjunto real es de 0,2889: el modelo deja pasar más de la mitad de los SMS fraudulentos de ese conjunto. Debe tratarse como filtro de primera pasada, nunca como veredicto final.
- La tasa de falsos positivos es de 0,21 en el conjunto sintético y de 0,1375 en el real, suficiente para generar molestias si se usa como bloqueo automático.
- La evaluación en datos reales cubre únicamente inglés e inglés indio; el rendimiento en el resto de lenguas declaradas no está medido.
- El modelo exige el system prompt exacto del entrenamiento; sin él deja de emitir JSON y revierte a conversación genérica.
- Los identificadores de táctica pueden alucinarse en mensajes atípicos; deben validarse contra la taxonomía BSIS.
- El 1,5 % de las salidas del conjunto sintético no fueron JSON válido, y 6 de 400 respuestas alcanzaron el límite de 384 tokens.
- La licencia del modelo es Apache 2.0, pero el dataset `harshcasper/bsis` tiene sus propios términos de uso exclusivamente para investigación; conviene revisarlos antes de un uso comercial.
- No se documentan sesgos demográficos ni evaluaciones de robustez frente a ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshcasper/bsis-qwen2.5-1.5b-scam-detector
- Dataset BSIS: https://huggingface.co/datasets/harshcasper/bsis
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio mlx-lm citado en la model card: https://github.com/ml-explore/mlx-lm
