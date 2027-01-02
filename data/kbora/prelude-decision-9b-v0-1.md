# kbora/prelude-decision-9b-v0.1

## Resumen

Prelude-Decision-9B v0.1 es un modelo de decisión de estilo Jev entrenado sobre OpenEuroLLM Prelude v0.1 (9B), desarrollado por el usuario de Hugging Face kbora como lanzamiento personal de investigación, no como modelo oficial de OpenEuroLLM. Dado un estado (texto), una pregunta tipada y una lista de opciones, devuelve una probabilidad por opción en un único pase forward, sin generar texto.

El modelo resuelve el problema de la clasificación y decisión estructurada con probabilidades calibradas: en lugar de pedir a un LLM que "elija" una respuesta en lenguaje natural, expone directamente una distribución de probabilidad sobre hasta 16 opciones etiquetadas con letras mayúsculas. Es relevante ahora porque aplica la receta de "Releasing the Inner Jev" (arXiv 2610.17205) a un modelo base europeo abierto, con resultados que superan a modelos zero-shot más grandes en los benchmarks de decisión OpenDecisions y JevBench public.

La versión 0.1 corresponde a una única semilla de entrenamiento (el paper promedia tres) y mantiene la atención causal del modelo base. Los pesos fusionados ocupan 18 GB en bf16 y la cabeza de decisión 0,6 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3, heredada de openeurollm/prelude-v0.1) con adaptadores LoRA y cabeza de decisión |
| Parametros totales | 9.093.567.488 (~9,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana oficial; las entradas de entrenamiento son de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos en bf16) |
| Idiomas soportados | Multilingüe (evaluado en 16 idiomas europeos: Belebele, SIB-200) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (pesos fusionados, bf16) + cabeza de decisión (0,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de OpenEuroLLM Prelude v0.1 (Apache-2.0) y se entrena mediante adaptadores LoRA de rango 32, alpha 64 y sin dropout aplicados a las proyecciones de atención y MLP, más una cabeza de decisión específica. La cabeza se define como `z = W0 h + A std(h) + b`, donde `W0` son las filas congeladas de la cabeza del modelo de lenguaje correspondientes a las letras A a P, y `A` y `b` se inicializan a cero. La lectura se hace en la última posición del prompt, con softmax sobre las opciones ofrecidas (hasta 16). La atención permanece causal, a diferencia de la formulación original del paper.

El entrenamiento usa el subconjunto de licencia abierta de DecisionBank-260k (`jgeuter/DecisionBank`): 173.400 de 261.561 filas, tras eliminar 88.160 por licencias no comerciales o poco claras y 1 por solapamiento con evaluación. Se optimiza con AdamW (lr 2e-5 para LoRA, 1e-4 para la cabeza, sin weight decay), 1.500 pasos con 250 de warmup y decaimiento en los últimos 100, lotes de 65.536 tokens rellenos, entradas de hasta 8.192 tokens con opciones barajadas y pérdida de entropía cruzada contra la distribución objetivo suave. Todo ello con semilla 1 en 4 GPU GH200 (JUPITER), 6,64 GPU-horas. Los tipos de pregunta soportados son choice, yes/no y score, y se aplican temperaturas de calibración por tipo: choice 1,00, yes/no 1,00, score 1,12.

## Capacidades

- Decisión clasificatoria con probabilidades calibradas: devuelve una probabilidad por opción, no texto generado.
- Preguntas tipadas: elección entre opciones (choice), sí/no (yes/no) y puntuación (score).
- Hasta 16 opciones etiquetadas con letras mayúsculas, con prompt construido por el código servidor.
- Clasificación de texto multilingüe, evaluado en 16 idiomas europeos.
- Una sola pasada forward por decisión (sin generación autorregresiva), lo que reduce latencia.
- Calibración integrada mediante temperaturas ajustadas en tareas held-out.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No incluye tool calling, agentes, vision ni audio según la información disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos como opciones del tipo choice, y devuelve la probabilidad de cada equipo; sirve para asignación automática con umbral de confianza.
- Moderación y clasificación de contenido: con preguntas yes/no (por ejemplo, "¿incumple la política X?") se obtiene una probabilidad calibrada directamente utilizable para fijar umbrales de revisión humana.
- Evaluación de calidad y puntuación: con el tipo score se pueden asignar puntuaciones ordinales a respuestas de un chatbot o a textos generados, aprovechando la temperatura de calibración 1,12.
- Soporte multilingüe en la UE: como está evaluado en 16 idiomas europeos (Belebele y SIB-200), encaja en pipelines de clasificación de documentos o consultas ciudadanas en varios idiomas con el mismo modelo.
- Sistemas de encuesta y anotación automática: sustituir etiquetadores humanos en tareas de clasificación cerrada, con distribuciones de probabilidad útiles para agregar consenso y medir incertidumbre.
- Pipelines de baja latencia: al no generar texto y medir 20 ms de mediana por decisión en GH200 (fusionado y compilado), puede integrarse en flujos de decisión por petición dentro de una aplicación online.
- Investigación en calibración de LLM: como release de investigación reproducible (receta, datos abiertos y temperaturas documentadas), sirve como punto de partida para experimentos de decisión estilo Jev.

## Benchmarks y rendimiento

Resultados comparados con el modelo base sin entrenar, ambos con el mismo código de evaluación:

| Benchmark | Prelude sin entrenar | Este modelo |
|---|---:|---:|
| OpenDecisions (2.352 ítems), Capability | 52,2 | 70,1 [66,4; 72,5] |
| OpenDecisions, accuracy | 59,3% | 76,1% |
| JevBench public (231 ítems), Capability | 41,6 | 71,7 [58,6; 77,6] |
| JevBench public, accuracy | 66,2% | 82,7% |
| Decider held-out, accuracy | 72,9% | 84,2% |
| Belebele, 16 idiomas europeos, accuracy | 85,0% | 90,7% |
| SIB-200, 16 idiomas europeos, accuracy | 88,3% | 89,8% |
| MMMLU (de, es, fr, it), accuracy | 62,8% | 66,1% |
| BoolQ / MMLU / ARC-Challenge / SciQ, accuracy | 83,0 / 68,1 / 85,2 / 93,2% | 88,6 / 71,0 / 87,3 / 94,0% |

La accuracy media de este modelo sobre seis conjuntos held-out de decisión (TREC, CB, SemIf sintético y perturbado, WANLI, decider) es del 81,4%. Capability es la media de la accuracy corregida por azar y la calibración según la definición de OpenDecisions. Los corchetes son intervalos de confianza del 95%.

Comparación con otros modelos en los dos benchmarks de decisión (números publicados con Jeff-1.1, no reejecutados aquí):

| Modelo | OpenDecisions Capability | JevBench public Capability |
|---|---:|---:|
| Qwen3.5-4B, zero-shot | 63,6 | 63,4 |
| Prelude-Decision-9B v0.1 (este modelo) | 70,1 | 71,7 |
| Gemma 4 12B, zero-shot | 75,4 | 72,0 |
| Jeff-1.1-Qwen-4B | 79,3 | 72,7 |
| Gemma 4 31B, zero-shot | 79,6 | 73,4 |
| Jev 1.13.0 (API) | 80,1 | 73,6 |
| Jeff-1.1-Medium (Gemma 4 12B) | 85,0 | 83,2 |
| Jeff-1.1-Large (Gemma 4 31B) | 89,0 | 82,2 |

La misma receta entrenada con las 261.560 filas completas (no publicada por licencias de datos) obtuvo 70,8 en OpenDecisions y 74,1 en JevBench public. De los 2.352 ítems de OpenDecisions, 34 tienen un casi-duplicado en los datos de entrenamiento.

Latencia medida sobre el modelo de todas las filas (misma arquitectura y tamaño), una GPU GH200, 500 ítems de OpenDecisions, una petición a la vez: adaptador adjunto 96 ms de mediana / 100 ms de media; adaptador fusionado 41 ms / 47 ms; fusionado y compilado 20 ms / 23 ms. Throughput fusionado y compilado: 82 decisiones por segundo en OpenDecisions (lote 8) y 171 en Belebele (lote 64), con 19 a 21 GiB de memoria.

## Requisitos de hardware

- VRAM estimada: 19 a 21 GiB en bf16 según las mediciones del autor; opciones de cuantización inferiores no documentadas.
- GPU recomendadas: GH200 (donde se midió la latencia); para cargar los pesos bf16 completos hacen falta GPUs de al menos 24 GB.
- ¿Cabe en GPU consumer? Con los pesos bf16 (18 GB) puede entrar en GPUs de 24 GB como la RTX 4090 o la RTX 3090/4090 Ti, aunque no hay datos publicados de rendimiento en esas tarjetas.
- Opciones de despliegue: el repositorio incluye `prelude_decision.py` y se carga con torch y transformers 5 o superior más safetensors, sin `trust_remote_code`; los tags indican compatibilidad con text-embeddings-inference y endpoints compatibles. No se documenta soporte de llama.cpp, vLLM u Ollama.
- Latencia y throughput: 20 ms de mediana por decisión fusionado y compilado en GH200; 82 decisiones/s (lote 8) y 171 decisiones/s (lote 64).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OpenDecisions Capability | JevBench public Capability | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prelude-Decision-9B v0.1 | 9,1B | no disponible (entradas de hasta 8.192 tokens) | 70,1 | 71,7 | CC BY-SA 4.0 | Pesos abiertos en Hugging Face |
| Qwen3.5-4B, zero-shot | 4B (aprox.) | no disponible | 63,6 | 63,4 | no disponible en la información | no disponible en la información |
| Gemma 4 12B, zero-shot | 12B (aprox.) | no disponible | 75,4 | 72,0 | no disponible en la información | no disponible en la información |
| Jeff-1.1-Medium (Gemma 4 12B) | 12B (aprox.) | no disponible | 85,0 | 83,2 | no disponible en la información | no disponible en la información |
| Jev 1.13.0 (API) | no disponible | no disponible | 80,1 | 73,6 | no disponible en la información | Solo API |

## Limitaciones y advertencias

- Es un lanzamiento personal de investigación: no es un modelo oficial de OpenEuroLLM y la versión 0.1 usa una sola semilla de entrenamiento.
- No genera texto: solo devuelve probabilidades sobre opciones ofrecidas, por lo que no sirve para tareas generativas.
- Máximo de 16 opciones y preguntas de tres tipos (choice, yes/no, score); el prompt debe construirlo el código servidor, no el usuario.
- Riesgo de alucinación reducido al no generar texto, pero persiste el riesgo de clasificaciones erróneas; se recomienda usar las probabilidades con umbrales y revisión humana en decisiones críticas.
- Parcialidad potencial derivada de los datos de DecisionBank y del modelo base; no se documenta un análisis de sesgos.
- Atención causal en lugar de bidireccional (diferencia respecto al paper), lo que puede afectar a la calidad frente a la formulación original.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia; el modelo base es Apache-2.0.
- Los números de otros modelos proceden de la publicación de Jeff-1.1 y no se reejecutaron, por lo que pueden existir diferencias de prompt y puntuación.
- Parte de los conjuntos de conocimiento público podría ser familiar para el modelo base durante el preentrenamiento, lo que afecta también a la columna del modelo sin entrenar.
- No hay datos publicados de cuantización ni de despliegue en GPU consumer.

## Enlaces

- Hugging Face: https://huggingface.co/kbora/prelude-decision-9b-v0.1
- Modelo base: https://huggingface.co/openeurollm/prelude-v0.1
- Modelo base SFT referenciado en tags: https://huggingface.co/openeurollm/prelude-sft-v0.1
- Dataset: https://huggingface.co/datasets/jgeuter/DecisionBank
- Paper "Releasing the Inner Jev": arXiv 2610.17205 (enlace no disponible en la información)
