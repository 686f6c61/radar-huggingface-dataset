# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43` es un reconocedor de líneas de texto manuscrito basado en una arquitectura CRNN (red convolucional recurrente) con salida CTC, entrenado por el autor `cyttic` sobre el conjunto de datos HHD (Handwritten Historical Documents) en su partición Option-B. No es un modelo de lenguaje generativo: es un sistema de OCR/HTR (reconocimiento de texto manuscrito) orientado a transcripción de líneas de documentos históricos. El identificador del repositorio codifica el experimento concreto: un barrido de curva de aprendizaje (`lc`) con 3872 líneas de entrenamiento de 343 escritores, semilla 43, preentrenamiento desde `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y aumento de datos activado.

El modelo tiene 5.329.926 parámetros (aproximadamente 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU. La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas y una capa de salida CTC. El entrenamiento parte de un modelo preentrenado y aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

Su relevancia es acotada pero concreta: documenta un punto de la curva de aprendizaje del reconocimiento de manuscrito histórico con recursos limitados (3872 líneas), con métricas de test publicadas (CER 0,0650 y WER 0,2808 sobre 955 líneas con decodificación greedy y entrada con contraste estirado). Es un artefacto de investigación reproducible más que un modelo de producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (depende del conjunto HHD; la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `results.json`, `test_predictions.tsv` y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de estilo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida CTC que produce la transcripción sin necesidad de alineación explícita carácter a carácter. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se entrena sobre la partición `cyttic/hhd-optionb-split` con el experimento `lc_wgsaug_n3872_s43` y semilla 43.

El conjunto de entrenamiento consta de 3872 líneas procedentes de 343 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED` 42; la validación se realiza sobre un 20 % fijo de escritores de desarrollo. El mejor epoch fue el 94 y no hubo fase 2. Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. En test se evalúa con decodificación greedy sobre entrada con contraste estirado, obteniendo CER 0,0650 y WER 0,2808 sobre 955 líneas. No se documentan detalles sobre el número total de tokens de texto ni sobre el corpus lingüístico subyacente.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos.
- Transcripción con salida CTC y decodificación greedy.
- Manejo de vocabulario y estilos de escritura limitados al conjunto HHD y a los 343 escritores del entrenamiento.
- Robustez parcial a variaciones de contraste en la entrada, dado el preprocesado de contraste estirado usado en evaluación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto: no produce respuestas conversacionales.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la imagen de línea.

## Casos de uso

- Transcripción de líneas de manuscritos históricos: el modelo recibe una imagen de línea recortada y devuelve la transcripción; es adecuado para digitalización de archivos con tipologías de escritura similares a las del conjunto HHD.
- Investigación sobre curvas de aprendizaje en HTR: al estar entrenado con un subconjunto controlado de 3872 líneas y semilla fija, sirve como punto de referencia reproducible para estudiar el efecto del tamaño de datos en el CER.
- Evaluación comparativa de aumento de datos: el checkpoint incorpora `pinkas_augment.py`, por lo que puede usarse como base para medir la contribución del aumento frente a variantes sin aumento.
- Prototipado de pipelines de OCR histórico en CPU: con 5,3 millones de parámetros, el modelo es ligero y puede ejecutarse en entornos sin GPU para pruebas de concepto.
- Generación de transcripciones de referencia para anotación asistida: las predicciones de test (`test_predictions.tsv`) permiten comparar anotaciones humanas con salidas del modelo y priorizar revisión humana.
- Fine-tuning sobre dominios específicos: al ser un checkpoint preentrenado sobre HHD, puede servir de inicialización para ajustar a otras colecciones documentales con menos datos.
- Docencia y demostraciones de arquitecturas CRNN-CTC: la simplicidad del modelo y la disponibilidad de logs y resultados lo hacen útil para ilustrar el funcionamiento de CTC en reconocimiento de secuencias.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0650 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,2808 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor epoch | 94 | Sobre el 20 % fijo de escritores de desarrollo |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 5,3 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: carga directa de safetensors con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CRNN-CTC de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43 | 5,3 M | no aplica | 0,0650 | MIT | Hugging Face (`cyttic`) |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`cyttic`) |
| Otros modelos HTR de la familia PyLaia | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a la relación de preentrenamiento con el checkpoint `exp42`.

## Limitaciones y advertencias

- El modelo está entrenado con solo 3872 líneas de 343 escritores; su generalización a escritores y dominios no vistos es limitada y el WER de 0,2808 en test indica una tasa de error por palabra considerable.
- El CER y WER publicados corresponden a una única partición de test y a un preprocesado concreto (contraste estirado, decodificación greedy); no deben extrapolarse a otras condiciones.
- No se declaran los idiomas soportados; el vocabulario queda restringido al corpus HHD empleado.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propio de los modelos CTC; no genera texto libre, pero puede producir transcripciones incorrectas con alta confianza.
- Sesgos derivados de la distribución de escritores del conjunto de entrenamiento (343 escritores), que puede no representar la variabilidad real de un archivo histórico.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No se documentan limitaciones específicas de contexto o idioma más allá de las derivadas del conjunto de datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
