# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s42

## Resumen

optionb-crnn-lc-hhdonly-aug-n500-s42 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic y publicado en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, al estilo de las implementaciones de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo se ha entrenado desde cero sobre una partición concreta del corpus HHD (denominada Option-B) para leer líneas de texto manuscrito.

El interés de esta publicación es metodológico más que de rendimiento: forma parte de una curva de aprendizaje (*learning curve*) que estudia cómo varía el rendimiento de un CRNN al aumentar el número de líneas de entrenamiento. En esta ejecución concreta se usaron 500 líneas de 29 escritores, con semilla 42 y particiones anidadas de escritores. El resultado publicado es un CER y un WER de 1.0000 en test, es decir, un modelo que no reconoce correctamente ninguna línea: es un punto de referencia negativo dentro del experimento, no un modelo utilizable en producción.

Con 5.329.926 parámetros, licencia MIT y pesos en safetensors, el modelo es ligero y de uso libre, pero debe interpretarse como un artefacto de investigación sobre escalado de datos en HTR y no como una herramienta lista para tareas reales de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico de PyLaia para HTR de líneas: una pila de cinco bloques convolucionales que extraen características visuales de la imagen de la línea, seguida de una BiLSTM de tres capas que modela la secuencia y una capa de salida con decodificación CTC. El entrenamiento se realizó desde cero (*from scratch*) sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`), con 500 líneas de entrenamiento procedentes de 29 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42) y semilla global 42.

Se aplicó aumento de datos en tiempo de entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`) y la evaluación se hizo sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2 de entrenamiento. La mejor época registrada fue la 1. El test consta de 955 líneas evaluadas con decodificación greedy sobre entrada con contraste estirado. El resultado (CER 1.0000, WER 1.0000) indica que el modelo no produce ninguna transcripción correcta, coherente con un régimen de datos extremadamente reducido para la tarea.

## Capacidades

- Lectura de líneas de escritura manuscrita mediante reconocimiento de secuencia con CTC (entrada: imagen de línea; salida: secuencia de caracteres).
- Entrenamiento y evaluación reproducibles: el repositorio incluye `results.json`, predicciones de test (`test_predictions.tsv`) y logs de entrenamiento.
- Aumento de datos de imagen integrado en el pipeline de entrenamiento.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas (idiomas no disponibles).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.
- En su estado actual, la capacidad efectiva de transcripción es nula (CER 1.0000).

## Casos de uso

- Estudio de curvas de aprendizaje en HTR: el modelo sirve como punto de medida (500 líneas, 29 escritores) para analizar cómo escala el CER de un CRNN al aumentar los datos de entrenamiento.
- Reproducción de experimentos: permite replicar la ejecución `lc_hhdonly_n500_s42` con la semilla y particiones documentadas, útil para validar pipelines de investigación.
- Referencia base (*baseline*) negativa: útil para comparar arquitecturas o estrategias de aumento de datos frente a un modelo que no aprende con tan pocos datos.
- Validación de pipelines de evaluación CTC: las predicciones de test y el `results.json` permiten comprobar el correcto funcionamiento de scripts de decodificación greedy y cálculo de CER/WER.
- Pruebas de integración de infraestructura: al ser un modelo pequeño (5,3 M de parámetros) y en safetensors, sirve para probar el despliegue de servicios de inferencia de imagen a texto sin coste de GPU elevado.
- Docencia y formación: ejemplo didáctico de arquitectura CRNN+CTC aplicada a HTR, con artefactos completos de entrenamiento y evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 1.0000 | Test HHD Option-B (955 líneas, greedy, contraste estirado) |
| WER | 1.0000 | Test HHD Option-B (955 líneas, greedy, contraste estirado) |
| Mejor época | 1 | Dev fijo (20 % escritores) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 para los pesos).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo reciente (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-s42 | 5,3 M | no disponible | 1.0000 | MIT | Hugging Face |
| Otros modelos de la curva de aprendizaje `cyttic` (otras ejecuciones) | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |
| CRNN PyLaia estándar sobre HHD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo en test: CER y WER de 1.0000 indican que el modelo no transcribe correctamente ninguna línea; no es apto para uso productivo.
- Entrenado con solo 500 líneas de 29 escritores, muy por debajo de lo habitual para HTR; el modelo no ha aprendido una representación útil.
- Sesgos conocidos: al derivar de un subconjunto reducido de escritores del corpus HHD, cualquier generalización estaría sesgada hacia ese subconjunto, aunque en la práctica no generaliza en absoluto.
- Riesgo de alucinación: en modelos CTC la salida es una secuencia de caracteres; con este nivel de error, las predicciones son esencialmente ruido.
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus HHD no está caracterizado en la información disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; sin embargo, el estado del modelo hace irrelevante esa permisividad.
- Caveat para producción: no desplegar; su valor es exclusivamente como artefacto de investigación dentro de un estudio de curvas de aprendizaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-s42
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
