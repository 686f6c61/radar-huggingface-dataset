# bharat3analytics/ae-triage-tiny

## Resumen

ae-triage-tiny es un clasificador binario de texto en ingles, publicado por bharat3analytics, que puntua si una frase describe un acontecimiento adverso (adverse event, AE). No es una red neuronal: es una regresion logistica sobre palabras y pares de palabras, serializada como JSON plano de aproximadamente 2 KB. Se distribuye bajo pipeline `text-classification` y licencia MIT, con foco declarado en farmacovigilancia y seguridad de medicamentos.

Su relevancia es la de un baseline minimo y reproducible: permite comparar cualquier sistema de triaje de notificaciones de seguridad contra un punto de partida trivial en coste de computo (2 KB, ejecucion en CPU) y auditable (pesos legibles en JSON). El autor lo etiqueta explicitamente como demo y uso en investigacion, sin validacion para entornos GxP ni para decidir que se reporta a una autoridad sanitaria.

El modelo se entrena con 8.000 frases generadas por plantillas, la mitad con eventos adversos, sin datos de pacientes ni de clientes. No se carga mediante la libreria `transformers`: se usa a traves del paquete Python del repositorio `bharat3A/open-safety-tools`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre rasgos de palabras y pares de palabras (bag-of-words con bigramas); sin red neuronal |
| Parametros totales | No aplica como parametros de red neuronal; pesos almacenados como JSON plano de ~2 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada por frase, sin ventana de contexto definida |
| Tipos de cuantizacion | No disponible (los pesos se almacenan como JSON de pesos numericos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON plano (`model.json`), cargado con el paquete `ae_triage`, no con `transformers` |
| Pipeline en Hugging Face | `text-classification` |
| Etiquetas | `pharmacovigilance`, `adverse-event`, `drug-safety`, `logistic-regression` |
| Region | US |
| Fecha de creacion | 2026-12-29 |
| Fecha de actualizacion | 2026-12-29 |
| Descargas y likes | 0 descargas, 0 likes en el momento de la ficha |

## Arquitectura y entrenamiento

Clasificador lineal de regresion logistica entrenado sobre rasgos textuales de palabras individuales y pares de palabras. No hay capas transformer, atencion, MoE ni modulos de decodificacion. Los pesos se guardan en un fichero JSON legible, lo que permite inspeccionar la contribucion de cada termino.

Datos de entrenamiento: 8.000 frases generadas desde plantillas mediante el script `train.py`, con un 50 % de ejemplos que describen un acontecimiento adverso. No se empleo informacion de pacientes ni de clientes. No consta uso de RLHF, DPO ni ajuste por retroalimentacion humana, lo cual es coherente con la naturaleza lineal del modelo. El script de entrenamiento y el paquete Python residen en el repositorio `bharat3A/open-safety-tools`.

## Capacidades

- Clasificacion binaria a nivel de frase: puntua si el texto describe un acontecimiento adverso.
- Deteccion de vocabulario y de combinaciones de dos palabras asociadas a sintomas y sucesos adversos, limitada a lo presente en las plantillas de entrenamiento.
- Ejecucion en CPU con coste de memoria minimo (~2 KB de pesos).
- Inspeccionabilidad total de los pesos en JSON.
- Idiomas: solo ingles.
- Sin soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.

## Casos de uso

- Baseline de comparacion en investigacion de farmacovigilancia: servir como referencia minima frente a la que medir clasificadores neuronales o basados en LLM en tareas de deteccion de AE, dado su coste nulo de inferencia y sus pesos auditables.
- Filtrado preliminar de bajo coste en prototipos: puntuar menciones de sintomas en textos sinteticos o conjuntos de prueba propios antes de pasar por un modelo mayor, siempre en entornos de I+D no regulados.
- Pruebas de regresion de pipelines de seguridad: usar el modelo como caso de prueba deterministico para validar la integracion de clasificadores ligeros en servicios de procesamiento de textos.
- Ensenanza de conceptos de NLP aplicado a farmacovigilancia: el JSON de pesos permite mostrar que rasgos y bigramas empujan la decision, util en cursos y talleres.
- Auditoria de sesgos de vocabulario: al ser los pesos legibles, se pueden revisar que terminos reciben mayor peso y detectar dependencias indeseadas en las plantillas de generacion.
- Analisis de sensibilidad a la negacion: el modelo falla con construcciones como "denies chest pain", lo que lo convierte en un banco de pruebas para estudiar el impacto de la negacion en clasificadores lineales antes de pasar a modelos mas grandes.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 40 frases escritas a mano (`eval.jsonl`), redactadas de forma independiente a las plantillas de entrenamiento:

| Precision | Recall | Verdad. posit. | Falsos posit. | Falsos neg. | Verdad. neg. |
|---|---|---|---|---|---|
| 0,85 | 0,55 | 11 | 2 | 9 | 18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Tampoco hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- Inferencia en CPU: suficiente; los pesos ocupan ~2 KB de JSON y el modelo no requiere GPU.
- VRAM estimada: 0 GB (no requiere aceleracion).
- GPU recomendadas: ninguna; funciona en cualquier CPU.
- Cabe en GPU consumer: si, en todas, aunque es innecesario.
- Despliegue: paquete Python `ae_triage` instalado desde `git+https://github.com/bharat3A/open-safety-tools#subdirectory=python`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y no se carga con `transformers`.
- Latencia y throughput: no disponible; dado el tamano del modelo, se espera latencia sub-milisegundo por frase en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Carga via | Rendimiento publicado |
|---|---|---|---|---|---|
| ae-triage-tiny | Pesos JSON ~2 KB (regresion logistica) | No aplica (frase) | MIT | Paquete `ae_triage` | Precision 0,85 / recall 0,55 en 40 frases |
| Clasificadores de toxicidad/seguridad basados en transformers | No disponible | No disponible | Variable | `transformers` | No disponible |
| LLM generales para extraccion de eventos adversos | No disponible | No disponible | Variable | `transformers` / APIs | No disponible |

No se dispone en la informacion proporcionada de modelos comparables con resultados publicados en la misma tarea para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Uso declarado por el autor: solo demo e investigacion; no validado para GxP ni para decidir que acontecimientos se notifican a autoridades sanitarias.
- Recall bajo (0,55): en la evaluacion publicada se pierden 9 de 20 eventos, principalmente sintomas y formulaciones ausentes de las plantillas de entrenamiento.
- Vulnerabilidad a la negacion: frases como "denies chest pain" pueden clasificarse de forma incorrecta.
- Evaluacion muy reducida: 40 frases, insuficiente para predecir el rendimiento en produccion.
- Las puntuaciones no son probabilidades calibradas.
- Sesgo derivado de las plantillas: el vocabulario y las estructuras de entrenamiento determinan las predicciones; el modelo solo reconoce ingles y formulaciones cercanas a las plantillas.
- No hay consenso sobre calidad de sala: 0 descargas y 0 likes en Hugging Face, sin comunidad de verificacion.
- Licencia MIT, permisiva para uso comercial, pero el autor restringe el uso a demo e investigacion en su model card.
- Para uso real seria recomendable reentrenar sobre un corpus etiquetado con licencia adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/bharat3analytics/ae-triage-tiny
- Repositorio fuente y paquete Python: https://github.com/bharat3A/open-safety-tools
- Instalacion del paquete: `pip install "git+https://github.com/bharat3A/open-safety-tools#subdirectory=python"`
