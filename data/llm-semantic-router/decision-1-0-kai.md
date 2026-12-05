# llm-semantic-router/Decision-1.0-Kai

## Resumen

Decision-1.0-Kai (también referido como Decision-1.0-Kai-0.6B) es un modelo de decisión estructurada desarrollado por el proyecto llm-semantic-router (vllm-sr). No es un modelo generativo al uso: dado un contexto (state), un conjunto de preguntas y candidatos definidos en tiempo de ejecución, devuelve decisiones estructuradas, probabilidades y distribuciones sobre criterios. Resuelve el problema de enrutamiento, clasificación cero-disparo y evaluación ordinal dentro de pipelines de agentes y sistemas de enrutamiento semántico.

El modelo parte del encoder Vela-1.0-Encoder-307M (fine-tuning sobre una base de 307 millones de parámetros) y se publica con licencia Apache 2.0. Soporta 50 idiomas, entre ellos el castellano, y está pensado para integrarse en un runtime de decisión compatible con el formato `vllm-sr-decision` versión 1, distribuido por separado.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia a usar un LLM generativo para tareas de clasificación y enrutamiento: en su suite de referencia de 54 tareas y 3.766 preguntas obtiene un 53,52 global ponderado, por encima de las referencias Laya English (51,03) y Laya Multilingual (47,19), con una latencia de 163 ms para 128 preguntas mixtas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning de Vela-1.0-Encoder-307M); inferencia vía runtime de decisión propietario |
| Parametros totales | 0,6B (según denominación del modelo); base de 307M parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por pregunta completa (estado + candidatos); si se supera, se devuelve error `max_length_exceeded` sin truncar |
| Tipos de cuantizacion | No disponible (pesos y aritmética en FP32 en la carga con Transformers) |
| Idiomas soportados | 50 idiomas: en, am, ar, az, bn, bg, cs, da, de, el, et, fi, fr, gu, ha, hi, hr, hu, id, it, ja, kn, kk, ko, ml, mr, nl, nb, ne, pl, pt, ro, ru, sk, sl, es, sr, sv, sw, ta, te, tl, th, tr, uk, ur, uz, vi, zh, ms |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,4 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tuning del encoder Vela-1.0-Encoder-307M. La arquitectura subyacente es un encoder transformer, no un modelo autorregresivo: la inferencia no genera texto, sino que procesa conjuntamente el estado (contexto) y las descripciones de candidatos para producir decisiones estructuradas. El modelo expone tres modalidades de decisión: `choice` (elegir entre acciones o categorías con IDs y probabilidades), `noul` (verificar si una condición es verdadera, devolviendo la probabilidad de "sí") y `score` (evaluar contra criterios ordenados, devolviendo distribución de niveles y puntuación esperada).

El formato de interacción es el llamado System One (`state / model / questions → answers`), que permite formular muchas preguntas sobre un único contexto o aplicar preguntas compartidas a un lote de contextos. Los candidatos se suministran en tiempo de ejecución, lo que habilita clasificación cero-disparo sin reentrenamiento. La model card menciona un mecanismo de planificación tipada automática (automatic typed scheduling) que acelera el runtime con los mismos pesos, con una reducción de latencia del 58% en mediciones locales pareadas sobre AMD. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Toma de decisiones estructurada: elección entre candidatos con IDs y probabilidades asociadas.
- Verificación de condiciones booleanas (`noul`) con probabilidad de "sí".
- Evaluación ordinal contra rúbricas definidas por el usuario (`score`), con distribución de niveles y puntuación esperada.
- Clasificación cero-disparo: los candidatos y criterios se definen en tiempo de ejecución, sin reentrenamiento.
- Procesamiento por lotes: aplicar preguntas compartidas a múltiples contextos.
- Multilingüe: 50 idiomas, incluido el castellano.
- Integración mediante SDK (`typesafe-sdk`) y API HTTP (`/v1/systemone`), además de carga directa con Transformers.
- No genera texto libre; devuelve respuestas estructuradas y valida preguntas mal formadas con error `invalid_question`.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada solicitud entrante en equipos (facturación, entregas, etc.) mediante preguntas `choice` con criterios definidos en tiempo de ejecución, sin reentrenar el modelo cuando cambian las categorías.
- Moderación y verificación de condiciones: usar `noul` para comprobar si un texto cumple una política concreta (por ejemplo, si contiene una petición de acción inmediata) y actuar según la probabilidad devuelta.
- Evaluación de calidad con rúbricas: aplicar `score` para puntuar respuestas de un LLM generativo contra criterios ordenados (relevancia, toxicidad, completitud) y obtener una distribución de niveles en lugar de una etiqueta única.
- Enrutamiento semántico en pipelines de agentes: decidir qué herramienta o subagente debe atender una consulta dentro de un sistema multiagente, con latencia de milisegundos y decisiones deterministas.
- Clasificación multilingüe de contenido: etiquetar documentos o mensajes en cualquiera de los 50 idiomas soportados usando el mismo conjunto de preguntas y candidatos.
- Procesamiento por lotes de formularios o encuestas: aplicar preguntas compartidas a grandes volúmenes de contextos para extraer decisiones agregadas con distribución de probabilidad.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperación documental antes de invocar un modelo generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la suite de referencia de 54 tareas y 3.766 preguntas puntuadas, con pesos fijos por fuente y familia:

| Grupo de benchmark | Kai · 0.6B | Laya English | Laya Multilingual |
|---|---:|---:|---:|
| Decisions | 57,96 | 56,54 | 47,25 |
| Composition | 40,83 | 35,33 | 38,92 |
| Reading | 54,69 | 51,41 | 50,78 |
| Inference | 69,79 | 63,75 | 57,29 |
| Transfer | 48,37 | 53,06 | 47,13 |
| Global ponderado | 53,52 | 51,03 | 47,19 |

En el slice BoolQ de 160 preguntas del benchmark, Kai obtiene un 74,38% frente al 69,38% de cada referencia Laya. Las referencias Laya usan pesos generales publicados, sin fine-tuning sobre el dataset objetivo. Según el autor, Kai mejora en 7,04 puntos la release anterior de Kai y supera a ambos modelos Laya generales. Se trata de una suite de regresión observada; los resultados varían según la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 3,4 GB en safetensors y la carga con Transformers usa FP32, por lo que se requiere espacio suficiente para pesos y activaciones en FP32.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que el modelo se carga en la primera GPU visible si existe, o en CPU en caso contrario.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,6B parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: Transformers (`AutoModel.from_pretrained` con `trust_remote_code=True`), pipeline `decision` de Transformers, SDK `typesafe-sdk` contra un endpoint SystemOne, y runtime vLLM Semantic Router Decision (distribuido por separado, requiere soporte del formato `vllm-sr-decision` v1).
- Latencia: 128 preguntas mixtas en 163 ms (58% menos de latencia) en mediciones locales pareadas sobre AMD con planificación tipada automática.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-1.0-Kai | 0,6B (base 307M) | 1.024 tokens por pregunta | 53,52 | Apache 2.0 | Hugging Face + runtime separado |
| Laya English | No disponible | No disponible | 51,03 | No disponible | Pesos generales publicados |
| Laya Multilingual | No disponible | No disponible | 47,19 | No disponible | Pesos generales publicados |

No se dispone de datos de parámetros, contexto ni licencia de los modelos Laya en la información proporcionada. La comparación se limita a los resultados de la suite de referencia del autor.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo devuelve decisiones estructuradas.
- Límite estricto de 1.024 tokens por pregunta completa (estado + candidatos); si se supera, todas las preguntas de la petición devuelven `max_length_exceeded` y no se trunca nada.
- Requiere un runtime específico (vLLM Semantic Router Decision) para servir el modelo; el runtime se distribuye por separado y hay que verificar su compatibilidad de hardware.
- La carga con Transformers exige `trust_remote_code=True` y usa FP32, lo que implica mayor consumo de memoria que una cuantización.
- Los benchmarks son una suite de regresión observada del propio autor, con pesos fijos; no son directamente comparables con evaluaciones estándar de terceros.
- No se documentan sesgos conocidos ni tasas de alucinación; al no generar texto, el riesgo de alucinación se traslada a la calibración de las probabilidades devueltas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime separado puede imponer condiciones adicionales que deben revisarse.
- El rendimiento en tareas fuera de la suite evaluada (especialmente en Transfer, donde queda por debajo de Laya English: 48,37 frente a 53,06) puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-semantic-router/Decision-1.0-Kai
- Colección Decision 1.0: https://huggingface.co/collections/vllm-sr/decision-10-6ab12177bd0002394d8409f9
- Modelo base Vela-1.0-Encoder-307M: https://huggingface.co/vllm-sr/Vela-1.0-Encoder-307M
- Benchmark completo (referenciado en la model card): evaluation/BENCHMARK.md
- Rendimiento y escalado (referenciado en la model card): evaluation/PERFORMANCE.md
- Atribución de fuentes de entrenamiento (referenciado en la model card): TRAINING_ATTRIBUTION.md
