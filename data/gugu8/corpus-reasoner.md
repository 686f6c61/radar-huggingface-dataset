# Gugu8/Corpus-Reasoner

## Resumen

Corpus-Reasoner es la primera publicación pública de la arquitectura Kestrel, un modelo de lenguaje orientado al razonamiento desarrollado por el usuario Gugu8 y distribuido en Hugging Face. Se trata de un modelo experimental de investigación con 1.204.243 parámetros totales en un único bloque con pesos compartidos (weight-tied), entrenado en una Tesla T4 durante 13,6 minutos sobre un currículo simbólico de alcanzabilidad transitiva y datos públicos de derivación matemática (GSM8K y Math-CoT).

Su relevancia no reside en el rendimiento generalista, sino en la propuesta arquitectónica: computación adaptativa (itera un mismo bloque hasta un punto de parada aprendido), memoria delta particionada de tamaño fijo sin KV cache (memoria de inferencia constante respecto a la longitud de contexto), atención relacional dispersa con `sparsemax` y tokens de control de doble rol (`solve` / `check` / `revise`). Es un artefacto de investigación, no un modelo listo para producción.

El repositorio incluye los pesos de la fase A (currículo simbólico), pesos experimentales de la fase B (modo verificación, con resultado negativo documentado), la configuración, una implementación de referencia en PyTorch (`kestrel.py`) y los informes de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kestrel: bloque único con pesos compartidos, computación adaptativa (ACT), memoria delta particionada (gated delta rule), atención relacional dispersa con `sparsemax` |
| Parametros totales | 1.204.243 (un bloque compartido) |
| Parametros activos | No aplica (no es MoE; el bloque se itera dinámicamente) |
| Longitud de contexto | No disponible (memoria de inferencia constante en longitud de contexto, sin KV cache) |
| Tipos de cuantizacion | Cuantización falsa INT8 (fake-quant) evaluada; no se documentan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible (entrenado sobre vocabulario simbólico y datos matemáticos en inglés) |
| Licencia | Open Data Attribution Training Disclosure License (ODATL-1.0) |
| Formato de pesos | safetensors (`model.safetensors`, `check_experimental.safetensors`) |

## Arquitectura y entrenamiento

Kestrel sustituye el apilamiento de capas y el KV cache por cuatro mecanismos: (1) iteración de un único bloque con pesos compartidos hasta un punto de parada aprendido, de modo que el número de parámetros es independiente de la profundidad de razonamiento y el cómputo es proporcional a la dificultad; (2) Partitioned Delta Memory, una pizarra asociativa de tamaño fijo con registros direccionables por clave mediante la regla delta con compuerta, que hace la memoria de inferencia constante en longitud de contexto; (3) Sparse Relational Attention, paso de mensajes con `sparsemax` sobre una ventana más el soporte de la iteración anterior, formando un grafo de inferencia evolutivo donde el número de saltos equivale al número de iteraciones, libre de exponenciales y apto para INT8; y (4) tokens de control de doble rol (`solve` / `check` / `revise`) para que un mismo conjunto de pesos pueda derivar, verificar y reparar.

El entrenamiento de la fase A se realizó en una Tesla T4 en 13,6 minutos sobre un currículo simbólico de alcanzabilidad transitiva con aristas barajadas, entrenando solo con cadenas cortas (1-4 saltos) y evaluando en cadenas más largas no vistas (5-8 saltos). La fase B, orientada al modo verificación, se entrenó sobre derivaciones de 4 pasos de Math-CoT con corrupciones por permutación de pasos y alcanzó un AUC de 0,40 en holdout (por debajo del azar), un resultado negativo que el autor documenta explícitamente. Datos adicionales: GSM8K (Cobbe et al., licencia MIT) y Math-CoT de 4 pasos (Kaggle: trinhduc041).

## Capacidades

- Razonamiento simbólico de alcanzabilidad transitiva: resuelve consultas del tipo "A->B | B->C | Q A ? =" generalizando a cadenas más largas que las vistas en entrenamiento.
- Computación adaptativa: el número esperado de iteraciones crece de forma monótona con la longitud de la derivación (1,05 a 1,13 de las 16 disponibles), de modo que aproximadamente el 90 % del presupuesto de profundidad no se consume en esta familia de tareas.
- Tokens de control de doble rol (`solve`, `check`, `revise`) para derivar, verificar y reparar, aunque el modo `check` de la fase B no funcionó (AUC 0,40).
- Cuantización INT8 sin degradación observada (precisión 1,000 en el conjunto de prueba con fake-quant).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio, modo thinking ni multilingüismo.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible para estudiar computación adaptativa y bloques con pesos compartidos frente a transformers paramétricamente equivalentes (en el demo de CPU con 61.963 parámetros, precisión 0,973 en saltos 4-6 frente a 0,267 del transformer emparejado en parámetros).
- Validación de memoria sin KV cache: útil para experimentos sobre inferencia con memoria constante en longitud de contexto, relevante en escenarios de contexto muy largo con presupuesto de memoria fijo.
- Estudio de razonamiento composicional: el currículo de alcanzabilidad transitiva permite medir generalización fuera de distribución en profundidad de derivación (entrenado en 1-4 saltos, evaluado en 5-8 con precisión 1,000).
- Reproducción académica en hardware modesto: el demo en CPU (2 núcleos, 1 GB de RAM, unos 7 minutos) y el entrenamiento completo en una T4 en 13,6 minutos lo hacen accesible para validar hipótesis arquitectónicas sin clúster.
- Análisis de cuantización: la evaluación con fake-quant INT8 permite estudiar la robustez de la atención `sparsemax` y de la memoria delta bajo cuantización.
- Documentación de resultados negativos: los pesos de la fase B son un artefacto de investigación para estudiar por qué las corrupciones por permutación de pasos son una señal débil en verificación de derivaciones matemáticas.

## Benchmarks y rendimiento

Currículo simbólico de alcanzabilidad transitiva (aristas barajadas), entrenado en cadenas cortas y evaluado en cadenas más largas no vistas:

| Ejecución | Parámetros | Saltos de entrenamiento | Precisión en saltos no vistos |
|---|---|---|---|
| Demo en CPU (2 núcleos / 1 GB RAM) | 61.963 | 1-3 | 0,973 en saltos 4-6 (transformer emparejado en parámetros: 0,267) |
| Corpus-Reasoner (T4, 13,6 min) | 1.204.243 | 1-4 | 1,000 en saltos 5-8 |
| Corpus-Reasoner, fake-quant INT8 | 1.204.243 | — | 1,000 (sin degradación) |

Fase B (modo verificación sobre derivaciones Math-CoT de 4 pasos con corrupción por permutación): AUC de 0,40 en holdout, por debajo del azar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 1.204.243 parámetros en un único bloque compartido, por lo que el peso de los parámetros es muy reducido, pero no se documenta el consumo real de memoria en inferencia.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; el demo de referencia funciona en CPU (2 núcleos, 1 GB de RAM).
- Cabe en GPU consumer: sí, el demo está diseñado para CPU y el entrenamiento completo cabe en una T4; no se documentan requisitos para RTX 4090 u otras consumer GPU.
- Opciones de despliegue: implementación de referencia en PyTorch (`kestrel.py`, solo depende de torch) cargando `model.safetensors` con `safetensors.torch.load_file`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corpus-Reasoner (Kestrel) | 1.204.243 (bloque único compartido) | No disponible (memoria constante, sin KV cache) | 1,000 en saltos 5-8 del currículo simbólico; AUC 0,40 en modo check | ODATL-1.0 | Hugging Face, 0 descargas |
| Kestrel demo CPU | 61.963 | No disponible | 0,973 en saltos 4-6 del currículo simbólico | ODATL-1.0 (según el repositorio) | Incluido en el release de código |
| Transformer emparejado en parámetros (referencia del autor) | Equivalente al demo (61.963) | No disponible | 0,267 en saltos 4-6 | No disponible | No disponible |

No se dispone de comparativas con modelos de lenguaje generalistas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 1.204.243 parámetros y vocabulario simbólico: no es un modelo de propósito general ni un asistente conversacional.
- El modo verificación (`check`) de la fase B falló: AUC de 0,40 en holdout, por debajo del azar. Las corrupciones por permutación de pasos son una señal débil y la cabeza de consistencia lee una única posición agrupada.
- Riesgo de alucinación no evaluado; no hay datos de evaluación en tareas abiertas ni de generación libre.
- Idiomas soportados no disponibles; los datos de entrenamiento son simbólicos y matemáticos en inglés.
- Restricciones de licencia: ODATL-1.0 exige atribución pública ("This work uses data provided under the Open Data Attribution Training Disclosure License (ODATL-1.0)") en cualquier uso público, redistribución o derivado, y divulgación de entrenamiento ("This model was trained using data provided under the Open Data Attribution Training Disclosure License (ODATL-1.0)") en la model card y documentación de cualquier modelo entrenado o ajustado con estos materiales. Los derechos se extinguen automáticamente si se incumple la atribución o la divulgación. Los datos upstream (GSM8K, Math-CoT) no están bajo ODATL.
- El repositorio tiene 0 descargas y 0 likes; no hay validación externa de la comunidad.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El tamaño del repositorio figura como 0.0 GB, lo que no permite estimar el peso real de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Gugu8/Corpus-Reasoner
- Kernels de entrenamiento en Kaggle: `gugu888/kestrel-train-t4` y `gugu888/kestrel-check-t4`
- Datasets citados: GSM8K (`thedevastator/grade-school-math-8k-q-a`) y Math-CoT (`trinhduc041/nckh-processed-data`) vía la API de Kaggle
- Documentación incluida en el repositorio: `ARCHITECTURE.md`, `T4_TRAIN_REPORT.md`, `RESULTS.md`, `LICENSE`
