# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con capas CTC, diseñada para la lectura de líneas de texto manuscrito, no de un modelo de lenguaje generativo pese a las siglas "llmgen" en su nombre. La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas.

El modelo se ha entrenado sobre el split "Option-B" del conjunto de datos HHD (`cyttic/hhd-optionb-split`), partiendo de un modelo preentrenado del mismo autor. Forma parte de un experimento de curva de aprendizaje con 2000 líneas de entrenamiento procedentes de 177 escritores, con subconjuntos anidados de escritores y semilla 42. Sobre el conjunto de test de 955 líneas alcanza un CER de 0.0720 y un WER de 0.3095.

Su relevancia es acotada y muy específica: es un artefacto de investigación reproducible dentro de una serie de experimentos sobre HTR, útil para estudiar el efecto del tamaño del conjunto de entrenamiento y de las técnicas de aumento de datos en tareas de transcripción de manuscritos históricos o documentos escaneados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: una pila de cinco bloques convolucionales que extraen características visuales de la imagen de la línea de texto, seguida de una BiLSTM de tres capas que modela la secuencia temporal de características, y una capa de salida con función de pérdida CTC. Este diseño, popularizado por PyLaia, permite transcribir secuencias de longitud variable sin necesidad de segmentación a nivel de carácter.

El entrenamiento se realizó sobre el split Option-B del conjunto HHD, con 2000 líneas de entrenamiento provenientes de 177 escritores, usando subconjuntos anidados de escritores (SUBSET_SEED 42). Se partió del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La mejor época fue la 82 sobre el 20% de escritores de desarrollo, sin fase 2. La inferencia de test se realizó con decodificación greedy sobre entrada con contraste estirado (contrast-stretched).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imágenes de líneas de texto).
- Decodificación CTC greedy sobre secuencias de longitud variable.
- Robustez parcial a variaciones de escritura gracias al aumento de datos aplicado durante el entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe en el sentido habitual: no hay información sobre los idiomas cubiertos.
- No dispone de modo de razonamiento (thinking), visión general ni audio; su única modalidad de entrada es la imagen de línea de texto manuscrito.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo puede procesar líneas segmentadas de documentos digitalizados y producir transcripciones, adecuado por su entrenamiento específico en HTR con aumento de datos.
- Digitalización de archivos administrativos escaneados: útil para convertir líneas de formularios o registros manuscritos en texto editable, con un CER de 0.0720 sobre el conjunto de test.
- Investigación en curvas de aprendizaje: sirve como punto de referencia para estudiar cómo varía el rendimiento con 2000 líneas de entrenamiento frente a conjuntos mayores.
- Evaluación de técnicas de aumento de datos: al haberse entrenado con `pinkas_augment.py`, permite comparar el efecto del aumento frente a modelos sin él.
- Prototipado de pipelines HTR con PyLaia: su formato safetensors y su arquitectura estándar facilitan la integración en flujos existentes de reconocimiento de escritura.
- Reproducibilidad experimental: al estar publicados los logs de entrenamiento, `results.json` y `test_predictions.tsv`, es útil para replicar o auditar resultados en entornos de investigación.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| CER (test, 955 líneas, greedy) | 0.0720 |
| WER (test, 955 líneas, greedy) | 0.3095 |
| Mejor época | 82 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,3 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060 o superior ofrece holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un modelo PyLaia, se puede servir con las herramientas del ecosistema PyLaia; no se ha confirmado compatibilidad con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42 | 5,3 M | no aplica | 0.0720 | MIT | Hugging Face |
| Modelos HTR PyLaia genéricos | no disponible | no aplica | no disponible | variable | no disponible |
| TrOCR (Microsoft) | no disponible | no aplica | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Entrenado con solo 2000 líneas de 177 escritores, lo que limita su generalización a escritores y estilos no vistos.
- El WER de 0.3095 indica que aproximadamente una de cada tres palabras presenta algún error, un rendimiento modesto para producción sin revisión humana.
- No hay información sobre sesgos demográficos o de estilo; el conjunto de escritores es reducido y podría no ser representativo.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres por la decodificación CTC, especialmente en líneas con ruido o baja calidad de imagen.
- No hay información sobre los idiomas cubiertos; probablemente esté limitado al idioma del corpus HHD.
- La licencia MIT permite uso comercial, pero el rendimiento y la ausencia de garantías hacen recomendable una validación exhaustiva antes de desplegarlo en producción.
- El nombre del modelo incluye "llmgen", pero no es un modelo de lenguaje generativo; podría inducir a confusión en catálogos automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
