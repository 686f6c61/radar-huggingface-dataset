# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el autor `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, diseñada para leer líneas de texto manuscrito y transcribirlas a caracteres. El modelo se entrena desde cero, sin inicialización previa, sobre el conjunto de datos HHD en su partición denominada "Option-B" (`cyttic/hhd-optionb-split`).

El interés de esta publicación no reside en su rendimiento —de hecho, su tasa de error es del 100 %— sino en su valor como punto de referencia dentro de un estudio de curva de aprendizaje. La ejecución `lc_hhdonly_n1000_s42` entrena con solo 1000 líneas procedentes de 74 escritores distintos, un régimen de datos extremadamente reducido que sirve para medir cómo escala el modelo con el volumen de entrenamiento. El resultado documentado (CER 1.0000, WER 1.0000 en test) confirma que con esa cantidad de datos el modelo no aprende a transcribir de forma útil.

El modelo tiene 5.329.926 parámetros, se distribuye en formato `safetensors` bajo licencia MIT y forma parte de una familia de ejecuciones experimentales del mismo autor. Es relevante para investigadores que estudien curvas de aprendizaje en HTR, ablaciones de aumentación de datos o la viabilidad de arquitecturas CRNN en escenarios de pocos datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, no de contexto de tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica al estilo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con decodificación CTC. El modelo se entrena desde cero, sin pesos preentrenados, lo que lo hace sensible al volumen de datos disponible.

El entrenamiento se realizó sobre la partición HHD Option-B con la ejecución `lc_hhdonly_n1000_s42` (semilla 42). El conjunto de entrenamiento consta de 1000 líneas procedentes de 74 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. La validación se hace sobre un 20 % fijo de escritores de desarrollo. El mejor epoch fue el 1, sin fase 2 de entrenamiento. Se aplicó aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y la entrada de test se procesó con estiramiento de contraste (*contrast stretching*). El test consta de 955 líneas evaluadas con decodificación greedy.

## Capacidades

- Reconocimiento de líneas de texto manuscrito y transcripción a secuencia de caracteres mediante CTC.
- Procesamiento de imágenes de línea con preprocesado de contraste.
- Entrenamiento con aumentación de datos (pinkas augment).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo *thinking*, visión general ni audio.
- Capacidades multilingües: no disponible (no se documenta el alfabeto ni el idioma del corpus HHD).

## Casos de uso

- Estudio de curvas de aprendizaje en HTR: el modelo sirve como punto de referencia para medir el efecto del volumen de datos (1000 líneas, 74 escritores) sobre el CER y el WER en arquitecturas CRNN.
- Ablación de aumentación de datos: al estar entrenado con `pinkas_augment.py`, permite comparar el impacto de la aumentación frente a ejecuciones sin ella del mismo autor.
- Reproducibilidad experimental: la semilla fija (42) y la partición documentada permiten replicar exactamente el entrenamiento y la evaluación.
- Validación de particiones de escritores: útil para comprobar el efecto de subconjuntos anidados de escritores en la generalización a escritores no vistos.
- Referencia negativa en pipelines de HTR: sirve para calibrar umbrales de calidad y detectar cuándo un modelo con pocos datos no es apto para producción (CER 1.0).
- Docencia e investigación en arquitecturas CRNN+CTC: ejemplo mínimo y ligero (5,3 M de parámetros) para estudiar el comportamiento de la decodificación greedy y el preprocesado de contraste.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER (test) | 1.0000 | 955 líneas, greedy, entrada con contrast stretching |
| WER (test) | 1.0000 | 955 líneas, greedy, entrada con contrast stretching |
| Mejor epoch | 1 | Sobre 20 % fijo de escritores de desarrollo |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,3 M de parámetros y procesa imágenes de línea una a una.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo PyTorch con pesos `safetensors`, se puede cargar con la librería de PyLaia o con PyTorch directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a HTR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-s42 | 5,3 M | no aplica | 1.0000 | MIT | Hugging Face |
| Otros modelos de la familia `cyttic` (otras ejecuciones lc) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Modelos HTR tipo PyLaia preentrenados | variable | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo en test: CER y WER de 1.0000 indican que el modelo no transcribe correctamente ninguna línea; no es apto para uso productivo.
- Entrenamiento con solo 1000 líneas y 74 escritores: régimen de datos insuficiente para generalizar a escritores no vistos.
- Mejor epoch en la primera iteración: sugiere ausencia de aprendizaje efectivo o sobreajuste inmediato.
- Sesgos de escritor: al entrenar con un subconjunto reducido de escritores, el modelo puede estar sesgado hacia sus estilos caligráficos.
- Riesgo de alucinación: la decodificación CTC puede producir secuencias plausibles pero incorrectas; con CER 1.0 el riesgo es total.
- Idiomas y alfabeto no documentados: no se especifica qué conjunto de caracteres cubre el corpus HHD.
- Licencia MIT: permite uso comercial, pero el rendimiento del modelo lo desaconseja en cualquier escenario real.
- Sin fase 2 de entrenamiento: el modelo no se refinó más allá del primer epoch.
- Preprocesado específico: requiere estiramiento de contraste en la entrada para reproducir las condiciones de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s42
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Script de aumentación: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, sin URL pública disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
