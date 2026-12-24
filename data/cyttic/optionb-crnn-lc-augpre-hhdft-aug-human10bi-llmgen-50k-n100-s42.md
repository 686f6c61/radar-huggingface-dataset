# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un CRNN con decodificación CTC de estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, entrenado sobre el split HHD Option-B del propio autor (`cyttic/hhd-optionb-split`).

El modelo forma parte de un experimento de curva de aprendizaje (`lc_wgsaug_n100_s42`): se ha afinado a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` utilizando únicamente 100 líneas de entrenamiento procedentes de 11 escritores distintos. La relevancia práctica está en su función como punto de referencia de bajo coste computacional: con solo 5.329.926 parámetros alcanza un CER de 0.1188 y un WER de 0.4822 sobre el conjunto de test de 955 líneas, lo que permite medir cuánto rinde un lector de líneas cuando los datos anotados son muy escasos.

El repositorio incluye los pesos en `safetensors`, el fichero `results.json`, las predicciones de test (`test_predictions.tsv`) y los registros de entrenamiento. La licencia CC BY-NC-SA 4.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de imagen de linea, sin ventana de texto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN de reconocimiento de líneas manuscritas: una pila de cinco bloques convolucionales extrae características de la imagen de la línea y una BiLSTM de tres capas modela las secuencias resultantes antes de una cabeza CTC. No emplea mecanismos de atención ni decodificación de tipo transformer; la salida se decodifica de forma greedy.

El ajuste parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con la configuración `lc_wgsaug_n100_s42` y semilla 42. El conjunto de entrenamiento se limita a 100 líneas de 11 escritores seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED` 42), y el mejor epoch fue el 37 según el conjunto fijo de desarrollo formado por el 20 % de escritores. No se aplicó fase 2 de entrenamiento. La aumentación de datos estuvo activada en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. En la evaluación de test se aplicó estiramiento de contraste a la imagen de entrada y decodificación greedy.

## Capacidades

- Reconocimiento de líneas de texto manuscrito a partir de imágenes, con salida CTC.
- Segmentación implicita a nivel de carácter y de palabra heredada del marco PyLaia (CER y WER evaluables directamente).
- Robustez parcial a variaciones de escritor: el entrenamiento cubre 11 escritores distintos y el test se evalúa sobre 955 líneas.
- Aumentación de datos integrada en el flujo de entrenamiento (`pinkas_augment.py`), aunque no es una capacidad de inferencia.
- Soporte de tool calling, función calling, agentes, multilingüismo, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de manuscritos históricos con anotación escasa: sirve como línea base cuando solo se dispone de unas decenas o cientos de líneas transcritas; el modelo se afina con 100 líneas y proporciona CER y WER comparables en el mismo protocolo de test.
- Experimento de curva de aprendizaje: al estar configurado con subconjuntos anidados de escritores y semilla fija, permite medir la ganancia de rendimiento al aumentar el número de líneas o de escritores anotados con un presupuesto de anotación acotado.
- Evaluación comparativa de lectura de líneas: el repositorio publica `results.json` y `test_predictions.tsv`, de modo que otros grupos pueden replicar las métricas sobre su propio corpus con el mismo formato de datos.
- Filtrado previo de calidad en proyectos de transcripción: un CER de 0.1188 permite usar el modelo para pretranscribir líneas y reducir el esfuerzo de revisión humana, descartando o marcando las líneas con mayor discrepancia entre hipótesis.
- Prototipado en entornos sin GPU de gran tamaño: con 5,3 M de parámetros cabe en cualquier tarjeta consumer y permite pruebas rápidas de ajuste en iteración, incluso en CPU con lotes reducidos.
- Investigación académica en HTR con datos limitados: el modelo y los artefactos de entrenamiento (incluidos los logs) permiten analizar efectos de la aumentación y del número de escritores sobre la generalización a escritores no vistos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, entrada con estiramiento de contraste) | 0.1188 | Test, 955 lineas |
| WER (greedy, entrada con estiramiento de contraste) | 0.4822 | Test, 955 lineas |
| Mejor epoch | 37 | Dev, 20 % de escritores fijos |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no son aplicables a esta tarea) ni comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.329.926 parámetros en precisión completa los pesos ocupan aproximadamente 21 MB, por lo que el cuello de botella será la memoria de activaciones de la pila convolucional y de la BiLSTM, no los pesos.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060 o superiores, incluidas RTX 4090, A100 y H100 sin aprovechamiento específico).
- Cabe en GPU consumer: sí, por el tamaño del modelo; no se especifican requisitos mínimos verificados.
- Opciones de despliegue: no disponible en la información proporcionada; el formato de pesos es `safetensors`, y la arquitectura de estilo PyLaia sugiere el uso de un cargador compatible con el código de entrenamiento del autor, no de herramientas estándar como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42` | 5.329.926 | no disponible | CER 0.1188, WER 0.4822 | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint de partida) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `cyttic/hhd-optionb-split` (conjunto de datos, no modelo) | no aplica | no aplica | no aplica | no disponible | Hugging Face |

No se dispone de datos numéricos de los checkpoints citados ni de otros CRNN CTC comparables de la misma tarea en la información proporcionada, por lo que no se establece una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la misma licencia en obras derivadas; requiere evaluación jurídica antes de cualquier producto.
- El modelo se ha entrenado con 100 líneas de 11 escritores, por lo que la generalización a otros dominios, idiomas o estilos de escritura es limitada y no está cuantificada.
- El WER de 0.4822 es alto en términos absolutos; el modelo es útil como línea base o pretranscripción, no como transcripción final sin revisión.
- Solo se han publicado métricas sobre el split HHD Option-B con entrada preprocesada (estiramiento de contraste) y decodificación greedy; el rendimiento fuera de ese protocolo no es extrapolable.
- No se han documentado idiomas soportados ni composición exacta del corpus, lo que impide garantizar el comportamineto en alfabetos o lenguas distintos de los usados en el entrenamiento.
- Riesgo de alucinación y sesgos: no disponible; en decodificación CTC no hay generación libre, pero los errores de reconocimiento pueden concentrarse en escritores que se alejen de los 11 vistos en entrenamiento.
- El repositorio aparece sin descargas ni likes y con pipeline no definido, lo que indica un artefacto de investigación no verificado externamente.
- Para producción conviene reproducir las métricas con los artefactos publicados (`results.json`, `test_predictions.tsv`) y confirmar la compatibilidad del código de carga, no especificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s42
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Paper, blog, repositorio o demo adicionales: no disponible
