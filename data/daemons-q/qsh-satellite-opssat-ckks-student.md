# Daemons-Q/qsh-satellite-opssat-ckks-student

## Resumen

El modelo `qsh-satellite-opssat-ckks-student` es un clasificador tabular de tipo regresión logística sobre una expansión cuadrática de 209 términos, derivada de las 18 características publicadas por segmento del conjunto de datos OPS-SAT-AD más una columna de metadatos (`sampling`). Lo desarrolla el usuario Daemons-Q en el contexto del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación cuánticamente segura, y está publicado en formato ONNX para su ejecución en navegador mediante onnxruntime-web.

El modelo es un estudiante destilado de un profesor de tipo bosque de árboles (117 árboles, 5.393 parámetros), diseñado específicamente para ser lo bastante pequeño como para evaluarse bajo cifrado homomórfico CKKS. Con solo 210 parámetros, el estudiante mantiene una concordancia del 95,84% con el profesor en texto plano y un AUC-PR de 0,9681, frente al 0,9681 del profesor y al 0,979 del mejor baseline publicado (una FCNN).

Su relevancia es metodológica más que de rendimiento: demuestra que un modelo lineal sobre una expansión polinómica de las características puede aproximar a un profesor no lineal manteniendo una profundidad multiplicativa compatible con CKKS, lo que permite clasificación sobre datos cifrados. No es un sistema de producción, sino una prueba de concepto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística sobre expansión cuadrática (209 términos) de 19 características de entrada |
| Parametros totales | 210 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular por segmento) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Pipeline | tabular-classification |
| Entrada | 19 características (18 por segmento + `sampling`) |
| Salida | Clasificación binaria (anómalo / normal) |

## Arquitectura y entrenamiento

El modelo es una regresión logística que opera no sobre las 19 características originales, sino sobre su expansión cuadrática completa, que genera 209 términos. Esta expansión se calcula sobre el texto plano de entrada antes del cifrado, de modo que bajo CKKS el modelo sigue siendo un único producto escalar empaquetado con la misma profundidad multiplicativa que un modelo lineal. Los 209 términos se rellenan hasta 256 slots, lo que permite empaquetar 16 filas por ciphertext (34 ciphertexts para los 529 segmentos de evaluación); el anillo CKKS tiene 4.096 slots, por lo que el cifrado no es la restricción limitante, sino el mapa de características.

El entrenamiento se realizó mediante destilación desde un profesor de bosque de árboles (117 árboles, 5.393 parámetros) sobre el conjunto de datos OPS-SAT-AD: 2.123 segmentos de telemetría anotados de 9 canales del CubeSat OPS-SAT de la ESA, con un 20,4% de segmentos anómalos. Se utilizó el split train/test propio del benchmark, que es estratificado aleatorio y no temporal. No se menciona el uso de RLHF ni DPO, dado que no es un modelo generativo. El código de entrenamiento está en `scripts/train/`.

## Capacidades

- Clasificación binaria de segmentos de telemetría de satélite como anómalos o normales.
- Evaluación bajo cifrado homomórfico CKKS: el modelo puede ejecutarse sobre datos cifrados sin descifrarlos, con la expansión cuadrática y el z-scoring calculados en el cliente antes del cifrado.
- Ejecución en navegador mediante onnxruntime-web (el modelo está publicado en formato ONNX).
- Destilación de un profesor de bosque de árboles a un modelo lineal con expansión polinómica, con concordancia medida del 95,84%.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de anomalías en telemetría de satélites: el modelo clasifica segmentos de telemetría del CubeSat OPS-SAT en 9 canales, identificando segmentos anómalos con un AUC-PR de 0,9681, adecuado para monitorización de salud de satélites en entornos con requisitos de privacidad.
- Clasificación sobre datos cifrados en entornos regulados: al evaluarse bajo CKKS, permite que un operador clasifique telemetría sin acceder al contenido en claro, útil en escenarios con requisitos de confidencialidad de datos.
- Demostración de orquestación cuánticamente segura: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid como componente de la capa cifrada del caso de uso `satellite_comms`, sirviendo como prueba de concepto de pipelines de IA con cifrado homomórfico.
- Evaluación en navegador sin backend: gracias a onnxruntime-web y al formato ONNX, puede ejecutarse del lado del cliente en una página web, lo que facilita demos interactivas de clasificación cifrada.
- Destilación de modelos no lineales a formas compatibles con FHE: el enfoque de expansión cuadrática sobre características tabulares es reutilizable para otros dominios donde se necesite un modelo lineal con profundidad multiplicativa baja.
- Investigación en privacidad diferencial y computación segura: sirve como referencia para medir el coste (en parámetros y precisión) de pasar de un profesor de 5.393 parámetros a un estudiante de 210 parámetros evaluable bajo cifrado.
- Benchmarking de técnicas de destilación para FHE: permite comparar la concordancia estudiante-profesor (95,84%) y la caída de métricas (delta de 1,4571 puntos porcentuales) con otras aproximaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Concordancia estudiante-profesor (`agreement`) | 0,958412 |
| AUC-PR del estudiante | 0,968055 |
| AUC-PR del profesor | 0,968107 |
| Desacuerdo en positivos (`disagreement_on_positives`) | 0,070796 |
| Delta de metrica (`metric_delta`) | 0,014571 |
| Delta de metrica en puntos porcentuales | 1,4571 |
| N de evaluacion (`n_eval`) | 529 |
| Metrica del estudiante (`student_metric`) | 0,904348 |
| Parametros del estudiante | 210 |
| Parametros del profesor | 5.393 |
| Arboles del profesor | 117 |
| F1 clase minoritaria (estudiante) | 0,9043 |
| F1 clase minoritaria (profesor) | 0,8649 |
| AUC-PR (estudiante) | 0,9681 |
| AUC-PR (profesor) | 0,9275 |

Baselines publicados de referencia (Ruszczak et al., Scientific Data 12, 2025): FCNN con AUC-PR 0,979, F1 0,946 y MCC 0,932; XGBOD con AUC-PR 0,975; RF+ICCS con AUC-PR 0,963. El techo publicado es 0,979 (FCNN). El estudiante no supera ese techo; su AUC-PR de 0,9681 queda por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo tiene 210 parámetros y el repositorio ocupa 0,0 GB. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente para la inferencia en texto plano. Para la evaluación bajo CKKS, el coste computacional depende de la implementación del esquema homomórfico y del tamaño del anillo (4.096 slots), no del modelo.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 4090, RTX 3060, etc.), aunque no es necesario.
- Opciones de despliegue: onnxruntime (Python, C++, etc.), onnxruntime-web para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación bajo CKKS en navegador se realizó sobre los 529 segmentos de test, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC-PR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-satellite-opssat-ckks-student | 210 | no aplica | 0,9681 | CC-BY-4.0 | Hugging Face (ONNX) |
| Profesor (bosque de 117 arboles) | 5.393 | no aplica | 0,9681 | no disponible | No publicado como modelo independiente |
| FCNN (baseline Ruszczak et al.) | no disponible | no aplica | 0,979 | no disponible | Referencia en paper |
| XGBOD (baseline Ruszczak et al.) | no disponible | no aplica | 0,975 | no disponible | Referencia en paper |
| RF+ICCS (baseline Ruszczak et al.) | no disponible | no aplica | 0,963 | no disponible | Referencia en paper |

La comparación directa con los baselines publicados no es del todo equivalente: el estudiante se evalúa sobre el split del benchmark y su objetivo es la compatibilidad con CKKS, no maximizar AUC-PR. El profesor y el estudiante son componentes del mismo pipeline de destilación.

## Limitaciones y advertencias

- No es un sistema de producción: el autor lo describe explícitamente como una prueba de concepto de investigación.
- El split train/test del benchmark es estratificado aleatorio, no temporal, por lo que las puntuaciones no miden generalización a lo largo del tiempo.
- El estudiante no supera al mejor baseline publicado (FCNN, AUC-PR 0,979); su AUC-PR es 0,9681.
- La concordancia con el profesor (95,84%) se midió en texto plano y de forma offline; el comportamiento bajo cifrado puede diferir.
- El desacuerdo en positivos es del 7,08%, lo que implica que una fracción relevante de anomalías se clasifica de forma distinta a la del profesor.
- La tarea es clasificación de segmentos, no predicción (forecasting), por lo que sus métricas no son comparables con las de modelos como Telemanom sobre ESA-ADB.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión ni capacidades multilingües.
- Sesgos conocidos: no se documentan sesgos específicos más allá de los derivados del conjunto de datos OPS-SAT-AD y de su composición (20,4% de anomalías, 9 canales).
- Riesgo de alucinación: no aplica en el sentido habitual, pero existe riesgo de falsos positivos y falsos negativos en la clasificación de anomalías.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; el conjunto de datos OPS-SAT-AD también es CC-BY-4.0 y requiere atribución a Ruszczak et al.
- El modelo está fijado a la versión 1 del conjunto de datos (Zenodo 12588359); la versión 2 (Zenodo 15108715) cambia los archivos y añade un fichero LICENSE.
- El modelo no decide el veredicto de la página de demostración; el cliente calcula la expansión y el z-scoring antes de cifrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-satellite-opssat-ckks-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Conjunto de datos OPS-SAT-AD (Zenodo v1): https://doi.org/10.5281/zenodo.12588359
- Paper del benchmark: Ruszczak, Kotowski, Evans & Nalepa, "The OPS-SAT benchmark for detecting anomalies in satellite telemetry", Scientific Data 12, 710 (2025), doi:10.1038/s41597-025-05035-3
- Conjunto de datos en Zenodo (v2): https://doi.org/10.5281/zenodo.15108715
