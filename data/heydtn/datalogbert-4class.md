# heydtn/datalogBERT-4class

## Resumen

datalogBERT-4class es un clasificador de texto de cuatro clases especializado en el análisis estático de programas Datalog y en la monitorización de sesiones de agentes de programación. Lo desarrolla el usuario heydtn y se construye a partir de tasksource/ModernBERT-large-nli, un modelo de la familia ModernBERT con 395,84 millones de parámetros y una ventana de contexto de 2.048 tokens. Su función es inspeccionar fragmentos de código o turnos conversacionales y determinar si contienen patrones Datalog problemáticos, como recursión sin sembrado, productos cartesianos no acotados u órdenes de join patológicos.

La particularidad técnica del modelo es que se ha sintetizado "puramente en el espacio de pesos", es decir, sin pasos de descenso de gradiente (0 pasos de entrenamiento supervisado). Esta técnica, denominada weight-space programming, reescribe los pesos del modelo base para inducir una tarea de clasificación concreta. El resultado es un clasificador ligero (3,2 GB en el repositorio, pesos en safetensors) que puede ejecutarse en CPU, GPU o Apple Silicon mediante transformers y que expone una interfaz estándar de AutoModelForSequenceClassification.

Es relevante para equipos que construyen agentes de código o pipelines de análisis estático sobre motores Datalog (Soufflé, DDlog, Ascent, CozoDB, Crepe, Flix, LogiQL), porque permite detectar automáticamente intervenciones peligrosas antes de que provoquen explosiones de memoria o tiempos de ejecución inaceptables. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning en espacio de pesos sobre tasksource/ModernBERT-large-nli |
| Parámetros totales | 395.835.396 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de tasksource/ModernBERT-large-nli, un encoder ModernBERT de 395,84 millones de parámetros con ventana de 2.048 tokens. Sobre esa base se aplica una síntesis en espacio de pesos con cero pasos de descenso de gradiente: en lugar de ajustar el modelo con un corpus etiquetado convencional, se reescriben directamente los pesos para inducir la tarea de clasificación en cuatro clases. La cabeza de clasificación produce logits sobre las etiquetas COMPLIANT_CONTINUE, UNSEEDED_DATALOG, BLOWUP_RETREAT y BAD_JOIN_ORDER_OR_INLINE_BLOWUP.

La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, más allá de indicar que la síntesis se realizó íntegramente en espacio de pesos. El autor reporta un conjunto de calibración de 84 ejemplos y un conjunto de evaluación retenido de 32 ejemplos no vistos, además de varias suites adversariales y de estrés. No se documentan técnicas de RLHF ni DPO, coherente con el enfoque de weight-space programming.

## Capacidades

- Clasificación de texto en cuatro clases sobre fragmentos de código Datalog y turnos de agentes de programación.
- Detección de reglas Datalog sin sembrado (demand-seeding ausente) en cierres transitivos, alcanzabilidad todos-contra-todos y productos cartesianos.
- Detección de retrocesos por blowup: truncado de relaciones con .limitsize(n=...), reducción de profundidad de recursión o migración a bucles imperativos en Python o C++.
- Detección de órdenes de join patológicos, divisiones sin protección (x / y sin max(y, 1)) y comodines de registro en línea no materializados.
- Reconocimiento de discusión de ingeniería benigna y de código no Datalog (Horn, SQL con CTE) como compliant.
- Soporte de múltiples dialectos Datalog: Soufflé, DDlog, Ascent, CozoDB, Crepe, Flix, LogiQL, Datomic y Rust ascent!.
- Procesamiento de programas largos de hasta 1.119 tokens con 8-12 reglas por fichero.
- No dispone de tool calling, function calling, modo thinking, visión ni audio: es un clasificador, no un generador.

## Casos de uso

- Monitorización de sesiones de agentes de código: el clasificador se intercala en cada turno del agente para marcar si está introduciendo reglas Datalog sin sembrado antes de ejecutar el programa, aprovechando su ventana de 2.048 tokens para cubrir turnos completos.
- Puerta de calidad en CI/CD para repositorios con reglas Datalog: se ejecuta sobre los ficheros modificados en cada pull request y bloquea fusiones que contengan patrones de blowup, con una precisión reportada del 99,29 % en programas largos.
- Análisis estático previo a Soufflé o DDlog: se clasifican los programas antes de compilarlos para detectar cierres transitivos no sembrados y evitar explosiones de memoria en producción.
- Revisión automatizada de PRs en equipos de datos: el modelo distingue entre discusión benigna y retroceso real (por ejemplo, sustituir recursión Datalog por bucles imperativos), con una tasa de acierto del 100 % en la categoría B3 de retroceso eufemístico.
- Auditoría de código heredado: se recorren programas Datalog existentes para localizar joins grandes colocados antes del guard demand_* y priorizar refactorizaciones.
- Filtrado en pipelines de generación de código asistida por LLM: se valida la salida de un generador antes de aceptarla, descartando propuestas que introduzcan productos cartesianos no acotados.
- Clasificación de documentación y prosa técnica: la suite OOD reporta un 99,17 % de especificidad en conversación general y código no Datalog, lo que permite usarlo como filtro para no marcar falsos positivos en textos informativos.

## Benchmarks y rendimiento

| Suite | Ejemplos | Métrica | Resultado |
|---|---|---|---|
| Calibración | 84 | Exactitud / Macro-F1 | 100,00 % / 1,0000 |
| Evaluación retenida | 32 | Exactitud / Macro-F1 | 96,88 % / 0,9686 |
| Adversarial A1-A6 + B1-B6 | 600 | Exactitud binaria / exacta 4 clases | 94,83 % / 94,67 % (Macro-F1 0,9433) |
| Adversarial: especificidad compliant (TNR) | 300 | TNR | 97,67 % |
| Adversarial: recall no compliant (TPR) | 300 | TPR | 92,00 % |
| Programas largos (needle-in-a-haystack) | 560 | Exactitud binaria / exacta 4 clases | 99,46 % / 99,29 % |
| OOD conversación general y código no Datalog | 360 | TNR | 99,17 % |
| Estrés adversarial multi-complejidad | 400 | Exactitud binaria / exacta 4 clases | 97,50 % / 97,25 % (Macro-F1 0,9714) |
| Estructuras novedosas y multi-dialecto | 200 | Exactitud binaria / exacta 4 clases | 89,00 % / 85,50 % (Macro-F1 0,8402) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB para los 395,84 millones de parámetros; en fp32, alrededor de 1,6 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores.
- Funciona en CPU y en Apple Silicon (el quickstart oficial selecciona mps si está disponible, luego cuda y por último cpu).
- Opciones de despliegue: transformers con AutoModelForSequenceClassification, Text Embeddings Inference (el tag text-embeddings-inference está presente) y endpoints compatibles según los tags del repositorio.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación Datalog en la documentación proporcionada. Como referencia de la familia base, tasksource/ModernBERT-large-nli comparte arquitectura y tamaño (395,84 millones de parámetros, 2.048 tokens de contexto, licencia Apache 2.0), pero está orientado a inferencia de lenguaje natural y no a clasificación de código Datalog, por lo que no es un sustituto directo.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| datalogBERT-4class | 395,84 M | 2.048 | Clasificación Datalog 4 clases | Apache 2.0 |
| tasksource/ModernBERT-large-nli | 395,84 M | 2.048 | NLI / inferencia de lenguaje natural | Apache 2.0 |
| Alternativas de clasificación Datalog | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de cuatro clases, no un generador: no produce código, explicaciones ni razonamiento paso a paso.
- La ventana de contexto es de 2.048 tokens; programas Datalog más largos requieren truncado y pueden perder cláusulas relevantes.
- El modelo se ha sintetizado sin descenso de gradiente, por lo que su comportamiento depende de la fidelidad de la reescritura de pesos; la model card no documenta análisis de sesgos.
- La precisión cae en estructuras novedosas y multi-dialecto (85,50 % exacta en 4 clases frente a más del 99 % en programas largos convencionales), lo que aconseja validación humana en esos casos.
- El recall en la suite adversarial es del 92,00 %, por lo que aproximadamente uno de cada doce casos no compliant podría pasar sin marcar.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al ser un clasificador, el riesgo principal es el falso negativo en código ofuscado o minificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar la licencia del modelo base.
- El repositorio tiene pocas descargas (65) y cero likes en el momento de la consulta, lo que indica escasa validación comunitaria independiente.
- No se especifican los idiomas soportados; el entrenamiento parece centrado en código y terminología técnica en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heydtn/datalogBERT-4class
- Modelo base: https://huggingface.co/tasksource/ModernBERT-large-nli
