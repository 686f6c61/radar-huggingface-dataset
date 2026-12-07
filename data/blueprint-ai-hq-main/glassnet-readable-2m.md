# blueprint-ai-hq-main/glassnet-readable-2m

## Resumen

glassnet-readable-2m es un modelo de lenguaje a nivel de palabra desarrollado por blueprint-ai-hq-main, entrenado desde cero en NumPy puro (tensores propios, retropropagación propia y optimizador propio), sin PyTorch, sin librerías de autograd y sin pesos preentrenados. Su rasgo distintivo es una capa intermedia formada por 42 conceptos con nombre explícito (`is_a_question`, `mentions_weather`, `contains_profanity`, etc.), de modo que la predicción final es una suma exacta de las contribuciones de cada concepto: `logit = sum_k h_k * answer.W[k, w] + answer.b[w]`, con el residuo cerrando a ~1e-15 en float64.

El modelo tiene 2.558.714 parámetros (10,25 MB) y una ventana de contexto de 64 tokens sobre un vocabulario de 6.256 tokens a nivel de palabra. No es un asistente general: es un artefacto de investigación orientado a transparencia e interpretabilidad, con auditorías reproducibles de nombres de conceptos y de predicción de ablaciones (predict-then-cut) documentadas por el autor.

Es relevante ahora porque demuestra empíricamente que un cuello de botella conceptual (concept bottleneck) con nombres legibles supera a una arquitectura de la misma forma sin conceptos: 63,42 ±0,36 de precisión en next-token enmascarado frente a 59,02 ±0,57 del control plano, y frente a 55,56 ±0,27 de una variante con 26 conceptos. El autor publica tanto los resultados favorables como las limitaciones sin resolver (capa de respuesta densa, no portabilidad de pesos entre ejecuciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward a nivel de palabra con cuello de botella conceptual (42 conceptos); embedding de 6.256×256 aplanado, capa de conceptos 16.384→42 con activación sigmoide, capa de respuesta 42→6.256 |
| Parametros totales | 2.558.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (ventana de entrada aplanada) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo a nivel de palabra con vocabulario de 6.256 tokens; no se especifican idiomas) |
| Licencia | AGPL-3.0, con opción comercial para empresas que no abran su código |
| Formato de pesos | `.npz` de NumPy (float32), un fichero por semilla: `model_s0.npz`, `model_s1.npz`, `model_s2.npz` |

## Arquitectura y entrenamiento

La arquitectura es una red feedforward de tres capas efectivas sobre una ventana de 64 tokens aplanada. El embedding `emb (6256, 256)` se aplana y se proyecta mediante `concept.W (16384, 42)` más `concept.b (42,)`; una sigmoide produce 42 conceptos con nombre; la capa de respuesta `answer.W (42, 6256)` más `answer.b (6256,)` genera los logits. Cada neurona intermedia corresponde a un concepto nombrado y la predicción es una suma exacta de sus contribuciones, no una aproximación post-hoc.

El entrenamiento se realizó desde cero en NumPy, con retropropagación y optimizador implementados por el autor. Se entrenaron tres semillas independientes con idéntica configuración. Los resultados medidos en precisión de next-token enmascarado sobre datos retenidos son: 63,81 / 63,09 / 63,36 (media 63,42 ±0,36) para el modelo de 42 conceptos; 59,02 ±0,57 para un modelo plano de la misma forma sin conceptos; y 55,49 / 55,33 / 55,86 (media 55,56 ±0,27) para una variante legible con 26 conceptos. El control emparejado en parámetros (26 conceptos, d=302, 2.560.778 parámetros, +0,08 % respecto a este modelo) alcanzó 57,85 % en la época 29 de 30 en una semilla, sin llegar al 63,81 de este modelo en la misma semilla; el autor lo publica como lectura provisional, no como veredicto.

Las innovaciones técnicas destacables son la auditoría de nombres de conceptos (26 de 26 nombres comprobables pasan; un control con nombre falso falla 11 de 39, lo que demuestra que la comprobación puede fallar) y el mecanismo predict-then-cut, que declara el cambio de logit al eliminar una conexión concreta antes de eliminarla: en 25 ablaciones, la peor discrepancia entre predicción y medición es 4,4e-06, resolución de float32.

## Capacidades

- Predicción de siguiente token a nivel de palabra sobre ventanas de 64 tokens.
- Representación intermedia totalmente legible: 42 conceptos con nombre explícito, inspeccionables uno a uno.
- Explicabilidad exacta por suma de contribuciones de conceptos (residuo ~1e-15 en float64).
- Auditoría de nombres de conceptos reproducible.
- Predicción verificable del efecto de ablaciones (predict-then-cut) con error máximo de 4,4e-06.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (fuera del alcance del modelo).
- Capacidades multilingües: no disponibles; el vocabulario es de 6.256 tokens a nivel de palabra y no se especifican idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo permite estudiar cómo se distribuye la predicción entre 42 conceptos nombrados, con una suma exacta y auditable, lo que facilita experimentos controlados sobre atribución de contribuciones.
- Docencia y divulgación de redes neuronales: al implementarse en NumPy puro y con un forward pass de tres líneas, sirve para explicar embeddings, capas ocultas, sigmoide y retropropagación sin dependencias de frameworks.
- Validación de metodologías de auditoría de conceptos: el par auditoría real (26/26) y control con nombre falso (falla 11/39) permite probar pipelines de verificación de nombres de conceptos antes de aplicarlos a modelos mayores.
- Estudio de cuellos de botella conceptuales: comparar 42 conceptos frente a 26 y frente al control plano (63,42 frente a 55,56 frente a 59,02) ofrece una referencia reproducible para investigar el compromiso entre legibilidad y precisión.
- Pruebas de predict-then-cut: el error de 4,4e-06 en 25 ablaciones lo convierte en un banco de pruebas para métodos que predicen el efecto de podar conexiones sin reentrenar.
- Reproducibilidad y análisis de estabilidad entre semillas: la similitud coseno de +0,001 entre ejecuciones idénticas permite estudiar qué se reproduce (nombres y comportamiento) y qué no (pesos individuales) en entrenamientos desde cero.
- Análisis de densidad de la capa de respuesta: con una mediana de 29 de 42 conceptos necesarios para explicar el 90 % del peso de una palabra, sirve para estudiar la dispersión de representaciones en modelos pequeños.

## Benchmarks y rendimiento

| Modelo | Semillas | Precisión next-token enmascarada (held-out) |
|---|---|---|
| glassnet-readable-2m (42 conceptos) | 63,81 / 63,09 / 63,36 | 63,42 ±0,36 |
| Modelo plano, misma forma, sin conceptos | no disponible | 59,02 ±0,57 |
| Variante legible con 26 conceptos | 55,49 / 55,33 / 55,86 | 55,56 ±0,27 |
| Control emparejado en parámetros (26 conceptos, d=302, 2.560.778 parámetros) | 1 semilla, época 29/30 | 57,85 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que el control emparejado en parámetros es una lectura provisional, no un veredicto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 10,25 MB en float32 y el cómputo es una multiplicación de matrices pequeñas (16.384×42 y 42×6.256).
- GPU recomendadas: cualquier GPU, incluida una iGPU; no requiere A100, H100 ni RTX 4090. La inferencia puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU de consumo y en CPU; el forward pass documentado se ejecuta con NumPy estándar.
- Opciones de despliegue: NumPy directamente (carga de `.npz` y forward pass de tres líneas); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño (2,5 M de parámetros) se espera latencia de microsegundos a milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glassnet-readable-2m | 2.558.714 | 64 tokens | Cuello de botella conceptual con 42 conceptos nombrados, NumPy puro | AGPL-3.0 (opción comercial) | Hugging Face y GitHub |
| Modelo plano de control (misma forma, sin conceptos) | misma forma | 64 tokens | Feedforward sin conceptos | no disponible | Solo como resultado publicado en la model card |
| Variante legible con 26 conceptos | 2.558.714 (misma forma) | 64 tokens | Cuello de botella con 26 conceptos | no disponible | Solo como resultado publicado en la model card |
| Control emparejado en parámetros (26 conceptos, d=302) | 2.560.778 | 64 tokens | Cuello de botella con 26 conceptos, dimensión ajustada | no disponible | Solo como resultado publicado en la model card |

No se dispone de comparación con modelos de la misma categoría fuera del propio trabajo del autor; los controles internos son los únicos términos de comparación documentados.

## Limitaciones y advertencias

- La capa de respuesta es densa: cada palabra está conectada a los 42 conceptos. Una palabra necesita una mediana de 29 de 42 conceptos para explicar el 90 % de su peso, y conservar solo 3 conexiones por palabra reduce la precisión de 0,6068 a 0,0826. Las respuestas son legibles pero no dispersas.
- Los pesos no son portables entre ejecuciones: dos ejecuciones independientes con configuración idéntica presentan una similitud coseno de +0,001 en la entrada de conceptos. Los nombres y el comportamiento se reproducen; los pesos individuales, no.
- 16 de las 42 columnas de conceptos no tuvieron ocurrencias en una muestra de auditoría de 1.500 ventanas y permanecen sin probar.
- El vocabulario es de 6.256 tokens a nivel de palabra con ventana de 64 tokens: es un modelo de investigación pequeño, no un asistente general, y no puede mantener una conversación.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo a nivel de palabra entrenado desde cero, su comportamiento fuera de la distribución de entrenamiento no está caracterizado.
- Licencia AGPL-3.0: el uso comercial exige abrir el código o adquirir la opción comercial del autor.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay soporte documentado de tool calling, agentes ni integración con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-readable-2m
- Repositorio con código, tests y mediciones: https://github.com/blueprint-ai-hq-git/glassnet
