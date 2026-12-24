# mangaba-ai/Mangaba-Previsao

## Resumen

Mangaba-Previsao es un modelo de previsión de series temporales publicado por mangaba-ai, un proyecto brasileño de IA orientado a despliegues on-premise en datacenters de Brasil. Se trata de una evaluación y publicación de los pesos de amazon/chronos-bolt-small (Apache-2.0) sin modificación, validados por el autor sobre datos abiertos brasileños del Operador Nacional do Sistema Elétrico (ONS). El modelo recibe un histórico de serie temporal y devuelve la previsión junto con cuantiles del 10 % al 90 %, ejecutándose íntegramente en CPU.

Con 47,7 millones de parámetros y un repositorio de 0,2 GB, el modelo está etiquetado en el Hub como time-series-forecasting y asociado a la arquitectura t5 (Chronos-Bolt es un transformer encoder-decoder basado en T5 adaptado a series temporales). Su relevancia reside en el caso de uso concreto: la predicción de la carga horaria de los cuatro subsistemas del Sistema Interligado Nacional (SIN) de Brasil con un horizonte de 24 horas, donde el autor reporta un MAPE medio del 2,33 % frente al 4,76 % de la línea base de repetir la semana anterior, ejecutando 1.460 previsiones en 41 segundos en CPU.

El modelo no requiere entrenamiento por parte del usuario (zero-shot forecasting sobre el histórico) y su licencia Apache-2.0 permite uso comercial, si bien el autor reclama propiedad intelectual sobre el ajuste y el card, y aclara que los pesos pertenecen a los autores de amazon/chronos-bolt-small y siguen su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (base: amazon/chronos-bolt-small, familia Chronos-Bolt) |
| Parametros totales | 47.718.016 (≈48 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como contexto de texto; la entrada de serie temporal se limita al histórico reciente (el ejemplo de uso toma las últimas 512 observaciones horarias, ≈3 semanas). Horizonte nativo de predicción: hasta 64 pasos |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea torch.float32; no se documentan pesos GGUF ni cuantizados en el repo) |
| Idiomas soportados | pt (etiqueta del Hub); el modelo opera en el dominio numérico de series temporales, no genera texto |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline (Hub) | time-series-forecasting |
| Tamano del repositorio | 0,2 GB |
| Salidas | Previsión puntual (media) y cuantiles configurables (ejemplo del card: 0.1, 0.5, 0.9) |
| Requisito de entrenamiento | Ninguno (previsión zero-shot sobre el histórico) |
| Descargas / likes (a 2026-12-24) | 71 descargas, 0 likes |

## Arquitectura y entrenamiento

Mangaba-Previsao no introduce una arquitectura propia: reutiliza los pesos de amazon/chronos-bolt-small sin alteración, publicados bajo Apache-2.0. Chronos-Bolt es la familia de modelos de previsión de series temporales de Amazon basada en la arquitectura T5 (transformer encoder-decoder), diseñada para tokenizar y procesar series numéricas y emitir previsiones con cuantiles en una pasada. El autor no documenta el detalle de los datos de entrenamiento del modelo base en la model card (número de tokens, composición del dataset, si hubo RLHF/DPO u otras técnicas de alineación), por lo que ese dato no está disponible en la información proporcionada.

Lo que sí documenta el autor es la evaluación: 1.460 previsiones, una por día de 2025 para cada uno de los cuatro subsistemas del SIN (Norte, Nordeste, Sur y Sudeste/Centro-Oeste), usando las tres semanas anteriores de carga horaria como entrada y prediciendo las siguientes 24 horas. La ejecución completa de esas 1.460 previsiones requirió 41 segundos en CPU. No se documentan innovaciones técnicas adicionales en el ajuste, ya que el card indica explícitamente que los pesos no se han modificado.

## Capacidades

- Previsión de series temporales univariadas en modo zero-shot: recibe un histórico y devuelve la evolución futura sin reentrenamiento.
- Generación de cuantiles configurables (el card ilustra 0.1, 0.5 y 0.9), lo que permite construir intervalos de confianza o escenarios de riesgo a partir de la incertidumbre de la previsión.
- Horizonte nativo de hasta 64 pasos (por ejemplo, 64 horas en datos horarios, o 24 horas para la tarea de carga del ONS).
- Inferencia en CPU: no requiere GPU; el benchmark del card ejecuta 1.460 previsiones en 41 s en CPU.
- Integración con la librería chronos-forecasting de Amazon mediante BaseChronosPipeline y device_map="cpu".
- Orientado al dominio energético brasileño según la validación del autor sobre datos del ONS.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento en lenguaje natural: el modelo es específico de forecasting numérico.

## Casos de uso

- Previsión de carga eléctrica horaria del SIN brasileño: alimentar el modelo con las tres semanas anteriores de carga horaria de un subsistema y obtener la previsión de las 24 horas siguientes con cuantiles para planificación de despacho y reservas de operación. Es el caso validado por el autor (MAPE 2,33 %, MASE 0,564).
- Gestión de reservas de generación y capacidad: usar los cuantiles 0.9 de la previsión como escenario de máxima demanda y los 0.1 como escenario de mínima, permitiendo dimensionar reservas con margen explícito de incertidumbre.
- Detección de anomalías en operación de red: comparar la carga real medida con la banda cuantil predicha y disparar alertas cuando la serie real sale de los cuantiles previstos durante varias horas consecutivas.
- Planificación de mantenimiento programado: programar ventanas de mantenimiento en horas en que la previsión anticipa menor carga, reduciendo el impacto operativo.
- Monitorización de demanda en microrredes o instalaciones industriales: al ejecutarse en CPU y sin reentrenamiento, permite desplegar el modelo on-premise en entornos sin GPU, con inferencia integrada en el pipeline de monitorización.
- Evaluación de series temporales en entornos de investigación: línea base reproducible para comparar métodos de forecasting sobre datos públicos brasileños (el propio card publica MAPE y MASE frente a la línea base de repetir la semana anterior).
- Previsión de demanda comercial a corto plazo: con hasta 64 pasos de horizonte nativo, sirve para previsiones diarias de demanda de energía o de consumo en unidades de negocio, siempre que se disponga del histórico suficiente (≈512 observaciones en el ejemplo del card).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre carga horaria del SIN a partir de datos abiertos del ONS (previsión a 24 horas usando las 3 semanas anteriores; 1.460 previsiones, una por día de 2025 en cada subsistema):

| Modelo | Error medio (MAPE) | MASE | Tiempo (1.460 previsiones, CPU) |
|---|---|---|---|
| Repetir la semana anterior (línea base) | 4,76 % | 1,118 | — |
| Mangaba-Previsao | 2,33 % | 0,564 | 41 s |

La mejora reportada frente a la línea base es de −2,43 puntos porcentuales de MAPE (IC 95 %: −2,60 a −2,26). Desglose por subsistema: Norte 1,75 %, Nordeste 2,14 %, Sur 3,40 %, Sudeste/Centro-Oeste 2,03 %.

No se han publicado en la información disponible resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de forecasting numérico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con ~48 M de parámetros el modelo ocupa unos pocos cientos de MB en float32 (repositorio de 0,2 GB) y el card indica explícitamente que se ejecuta en CPU.
- GPU recomendadas: no disponibles; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente en caso de querer acelerar la inferencia, por el tamaño reducido del modelo, aunque no hay datos de rendimiento en GPU publicados.
- Consumer GPU: cabe sin dificultad en cualquier GPU convencional, e incluso en CPU; no hay cifras de latencia en GPU en la información disponible.
- Opciones de despliegue: librería chronos-forecasting (BaseChronosPipeline de Amazon) según el ejemplo del card; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.460 previsiones en 41 s en CPU, aproximadamente 28 previsiones por segundo en el entorno de evaluación del autor (no se especifica el hardware exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento en la tarea del ONS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Previsao (mangaba-ai) | 47,7 M | ≈512 observaciones de entrada, horizonte nativo hasta 64 pasos | MAPE 2,33 %; MASE 0,564 | Apache-2.0 | Hub de Hugging Face (71 descargas) |
| amazon/chronos-bolt-small | 47,7 M | Igual (los pesos son los mismos) | No disponible en la información (Mangaba-Previsao reutiliza estos pesos sin cambios) | Apache-2.0 | Hub de Hugging Face |
| Línea base «repetir la semana anterior» | No aplica | Horizonte de la tarea | MAPE 4,76 %; MASE 1,118 | No aplica | Implementación trivial |

No se dispone en la información proporcionada de cifras comparativas con otras familias de forecasting (por ejemplo, modelos Chronos de otros tamaños) sobre el mismo conjunto de datos, por lo que esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Dependencia exclusiva del histórico de la propia serie: el modelo no incorpora feriados, temperatura, eventos ni variables exógenas, que el propio autor señala como el punto más débil (los feriados son el principal foco de error).
- Horizonte nativo limitado a 64 pasos; previsiones más largas requieren estrategias adicionales no documentadas en el card.
- Riesgo de alucinación inherente a un modelo generativo de series: los cuantiles no eliminan el riesgo de desviaciones cuando el régimen de la serie cambia (por ejemplo, cambios estructurales de demanda o episodios anómalos).
- Validación limitada a datos brasileños del ONS en 2025; no hay evidencia publicada de generalización a otros países, series o frecuencias muestrales.
- El modelo es de dominio numérico y no soporta texto, tool calling, agentes ni capacidades multimodales; su etiqueta de idioma «pt» proviene del contexto del proyecto, no de capacidades lingüísticas del modelo.
- Propiedad intelectual: el autor reclama el ajuste, los pesos resultantes y el card; aclara que la titularidad está registrada a nombre del fundador (Dheiver Santos) hasta la constitución del CNPJ y que se cederá a la empresa. Los pesos base siguen la licencia Apache-2.0 de sus autores.
- Repositorio con 0,2 GB y safetensors; no se documentan versiones cuantizadas ni conversiones GGUF, lo que limita su despliegue en stacks que no usen Python/chronos-forecasting.
- No se documenta el proceso de entrenamiento ni la composición del dataset del modelo base en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Previsao
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Informe de resultados (autor): https://www.mangaba.ia.br/artigos/previsao-carga-energia-ons
- Web del autor: https://mangaba.ia.br
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Perfil del autor en Hugging Face: https://huggingface.co/mangaba-ai
