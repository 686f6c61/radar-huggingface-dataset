# cyttic/optionb-crnn-hhdonly-s42

## Resumen

optionb-crnn-hhdonly-s42 es un modelo de reconocimiento óptico de caracteres (OCR) de línea de texto manuscrito, desarrollado por cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, entrenada desde cero sobre el conjunto de datos HHD Option-B, un split derivado del corpus de escritura manuscrita histórica HHD. El modelo no es un modelo de lenguaje generativo, sino un sistema de transcripción de imágenes de líneas de texto a secuencia de caracteres.

La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales para la extracción de rasgos visuales seguidos de una BiLSTM de tres capas que modela la secuencia temporal, con una capa de salida CTC para alinear la predicción con el texto sin necesidad de segmentación explícita. Cuenta con 5.329.926 parámetros, un tamaño muy reducido que lo hace apto para inferencia en CPU y en GPUs de consumo.

El modelo se entrenó en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento (mejor época en la 18 sobre el 20 % restante) y una segunda de 18 épocas sobre las 4821 líneas completas de entrenamiento. Sobre el conjunto de test de 955 líneas, con decodificación voraz y entrada con contraste estirado, alcanza un CER de 0,0761 y un WER de 0,3242. Es relevante para tareas de transcripción de manuscritos históricos en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas + CTC), estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con salida CTC. La parte convolucional consta de cinco bloques que reducen progresivamente la resolución espacial de la imagen de entrada y extraen mapas de rasgos; la parte recurrente es una BiLSTM de tres capas que modela la secuencia de rasgos a lo largo del eje horizontal. La capa final CTC permite entrenar y decodificar sin alineación carácter a carácter. El estilo de implementación es el de PyLaia, la herramienta habitual para OCR de manuscritos históricos.

El entrenamiento se realizó desde cero sobre el split `cyttic/hhd-optionb-split`. En la fase 1 se usó el 80 % de los escritores de entrenamiento, evaluando en el 20 % restante, con mejor época en la 18. En la fase 2 se entrenó 18 épocas adicionales sobre las 4821 líneas de entrenamiento completas. No se indica en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo aumentos de datos más allá del estiramiento de contraste aplicado en test.

## Capacidades

- Transcripción de líneas de texto manuscrito a secuencia de caracteres (OCR de línea).
- Reconocimiento sobre escritura histórica del corpus HHD.
- Decodificación CTC voraz (greedy) sobre la salida del modelo.
- Funciona con imágenes de entrada con estiramiento de contraste (contrast-stretched), condición usada en la evaluación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo multilingüe declarado; los idiomas soportados no están disponibles.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas del corpus HHD, adecuado para proyectos de preservación documental que requieran un OCR ligero y entrenable localmente.
- Transcripción asistida en humanidades digitales: investigadores pueden usar el modelo para preanotar líneas manuscritas y revisar manualmente, reduciendo el coste de transcripción con un CER de 0,0761 en test.
- Procesamiento por lotes en CPU: con 5,3 millones de parámetros, puede ejecutarse en servidores sin GPU para lotes grandes de imágenes de línea.
- Integración en pipelines de OCR existentes: al seguir el estilo PyLaia, puede encajarse en flujos que ya usan esta herramienta para segmentación de línea y decodificación.
- Prototipado rápido de OCR específico de dominio: al ser entrenable desde cero y de tamaño reducido, sirve como base para afinar sobre otros corpus de manuscritos con recursos limitados.
- Evaluación comparativa de arquitecturas CRNN: útil como referencia reproducible (semilla 42, logs y predicciones incluidas) para comparar con otras variantes sobre el mismo split.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0761 | Test HHD Option-B (955 líneas, greedy, contrast-stretched) |
| WER | 0,3242 | Test HHD Option-B (955 líneas, greedy, contrast-stretched) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos unos cientos de MB de VRAM libre.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-s42 | 5.329.926 | no aplica | 0,0761 | MIT | Hugging Face |
| Otras variantes CRNN estilo PyLaia sobre HHD | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos OCR Transformer (p. ej. TrOCR) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo está especializado en líneas manuscritas del corpus HHD; su rendimiento fuera de ese dominio no está documentado.
- El WER de 0,3242 indica que aproximadamente uno de cada tres caracteres o palabras se transcribe de forma incorrecta en test, lo que exige revisión humana en producción.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingüe.
- Riesgo de alucinación y de errores sistemáticos en escrituras, estilos o condiciones de imagen distintas de las de entrenamiento.
- No se han publicado análisis de sesgos; al ser un modelo de OCR, los sesgos se manifestarían como diferencias de precisión entre escritores o estilos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del corpus HHD subyacente.
- No hay información sobre cuantización ni sobre formatos alternativos de pesos; solo se distribuye safetensors.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
