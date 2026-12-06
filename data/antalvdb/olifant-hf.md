# antalvdb/olifant-hf

## Resumen

Olifant es un modelo de lenguaje basado en memoria (memory-based language model) desarrollado por Antal van den Bosch y colaboradores, que utiliza TiMBL (Tilburg Memory-Based Learner) en lugar de una red neuronal. En vez de aprender pesos distribuidos, almacena las instancias de entrenamiento en una base de instancias indexada y predice mediante k-vecinos más cercanos (k-NN) sobre n-gramas. No tiene parámetros en el sentido habitual: su estructura es un árbol de decisión con nodos, no una red con capas y conexiones ponderadas.

El modelo se entrenó sobre un subconjunto de EduFineWeb de 100.000 líneas (24 millones de tokens) y emplea el tokenizador de GPT-2 (50.257 tokens). Su ventana de contexto es de solo 4 tokens (configuración l4r0), lo que lo sitúa muy lejos de los transformers convencionales en capacidad de contexto, pero a cambio ofrece transparencia total: es posible inspeccionar exactamente qué instancias de entrenamiento influyeron en cada predicción.

Su relevancia actual radica en dos frentes: por un lado, la inferencia es solo en CPU, sin necesidad de GPU, con menor huella de CO2; por otro, el propio autor propone usarlo como modelo borrador (draft model) para decodificación especulativa, acelerando modelos neuronales grandes. La ficha se completa con los datos disponibles en la model card y los enlaces asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Memory-based learning con TiMBL (algoritmo TRIBL2); árbol de decisión con nodos, sin red neuronal |
| Parametros totales | No disponible (el modelo no tiene parámetros; tiene nodos en una base de instancias .ibase) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4 tokens (configuración l4r0) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | Archivos .ibase (base de instancias TiMBL); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

Olifant no es un transformer ni un modelo neuronal. Su arquitectura se basa en el motor TiMBL, concretamente el algoritmo TRIBL2, que almacena todos los n-gramas de entrenamiento como instancias en una base de datos indexada. En inferencia, busca los k vecinos más cercanos al contexto de entrada y devuelve una distribución de probabilidad basada en las etiquetas de clase de esos vecinos. El modelo se distribuye como archivos .ibase y se carga mediante la librería `olifant` junto con el motor TiMBL instalado a nivel de sistema (paquetes `timbl` en Debian/Ubuntu, Alpine o macOS vía brew).

El entrenamiento se realizó sobre un subconjunto de EduFineWeb de 100.000 líneas, equivalentes a 24 millones de tokens, con el tokenizador de GPT-2. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. La innovación destacable es doble: la explicabilidad completa de cada predicción (se pueden inspeccionar las instancias que la motivaron) y su uso como modelo borrador en decodificación especulativa, donde genera unos pocos tokens por delante en CPU y un modelo grande los verifica en una sola pasada, conservando solo los que él mismo habría elegido. Este método se describe en los artículos arXiv:2611.16714 (INLG 2026) y arXiv:2611.19455.

## Capacidades

- Generación de texto autorregresiva a nivel de n-grama, limitada a un contexto de 4 tokens.
- Predicción transparente y auditable: cada salida puede rastrearse hasta las instancias de entrenamiento que la influyeron.
- Inferencia exclusiva en CPU, sin requerir GPU.
- Integración con la API estándar de transformers (`AutoModelForCausalLM`) mediante `trust_remote_code=True`.
- Uso como modelo borrador para decodificación especulativa sobre modelos neuronales grandes (variante con tokenizador de Mistral-7B disponible en el repo `antalvdb/olifant-speculative-ibases`).
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Demostración educativa de modelos de lenguaje sin redes neuronales: sirve para explicar en clase cómo funciona un modelo basado en memoria y compararlo con un transformer, gracias a su base de instancias inspeccionable.
- Investigación en explicabilidad (XAI): permite analizar qué ejemplos de entrenamiento determinan cada predicción, algo imposible en modelos neuronales opacos.
- Decodificación especulativa en producción: se usa como draft model en CPU para proponer tokens que un modelo grande (por ejemplo, Mistral-7B) verifica en una pasada, reduciendo el coste computacional de la generación.
- Despliegue en entornos sin GPU: al ejecutarse solo en CPU, encaja en servidores modestos, dispositivos embebidos o pipelines donde no hay aceleradores disponibles.
- Prototipado de bajo consumo energético: adecuado para experimentos donde la huella de CO2 o el consumo eléctrico es un criterio prioritario frente a la calidad del texto.
- Evaluación comparativa de paradigmas: útil como línea base no neuronal en estudios que miden perplejidad, coherencia local o coste computacional frente a modelos neuronales pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia es solo en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- ¿Cabe en consumer GPU? No aplica, no usa GPU. El repositorio ocupa 0,2 GB.
- Opciones de despliegue: API de transformers con `trust_remote_code=True`, librería `olifant` y motor TiMBL instalado en el sistema; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Paradigma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Olifant (antalvdb/olifant-hf) | Memory-based (TiMBL, k-NN) | 4 tokens | GPL-3.0 | Hugging Face, 93 descargas |
| GPT-2 (OpenAI) | Transformer neuronal | 1.024 tokens | MIT | Hugging Face, ampliamente extendido |
| Mistral-7B | Transformer neuronal | 32.000 tokens (según versión) | Apache-2.0 | Hugging Face, muy extendido |

No se dispone de datos de rendimiento comparativo entre Olifant y estos modelos en la información proporcionada; la comparación se limita a paradigma, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Ventana de contexto de solo 4 tokens, lo que impide mantener coherencia más allá de n-gramas locales y hace inviable su uso como modelo conversacional general.
- Calidad de generación muy inferior a la de modelos neuronales del mismo orden de tamaño; no debe emplearse en producción para tareas que exijan texto coherente y extenso.
- Requiere instalar TiMBL a nivel de sistema además de la librería `olifant` y usar `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft, lo que puede ser restrictivo para productos propietarios.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre EduFineWeb, podría heredar sesgos del corpus, pero no se documentan.
- Riesgo de alucinación: no evaluado; el modelo reproduce patrones de n-gramas de entrenamiento y puede generar secuencias sin sentido fuera de distribución.
- No se documentan resultados de benchmarks ni métricas de calidad, por lo que su rendimiento real es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antalvdb/olifant-hf
- Modelo conversacional relacionado: https://huggingface.co/antalvdb/olifant-edufineweb-chatbot
- Bases para decodificación especulativa: https://huggingface.co/antalvdb/olifant-speculative-ibases
- Demo de explicabilidad: https://huggingface.co/spaces/antalvdb/olifant-explainability-demo
- Demo de generación autorregresiva: https://huggingface.co/spaces/antalvdb/olifant-generate-server
- Paper principal (arXiv:2510.22317): https://arxiv.org/abs/2510.22317
- Paper de decodificación especulativa (arXiv:2611.16714): https://arxiv.org/abs/2611.16714
- Paper de seguimiento (arXiv:2611.19455): https://arxiv.org/abs/2611.19455
- TiMBL: https://languagemachines.github.io/timbl/
