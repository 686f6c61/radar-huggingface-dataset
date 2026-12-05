# cyttic/exp42-crnn-real-f0k3p-seed43

## Resumen

exp42-crnn-real-f0k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) de manuscritos hebreos históricos, concretamente del corpus Pinkas. Lo desarrolla el usuario cyttic como parte de una serie de experimentos (exp42) orientados al reconocimiento de texto en documentos manuscritos mediante una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC. El modelo se ha entrenado desde cero (finetune from scratch) sobre 108 líneas reales del corpus Pinkas, con la semilla 43 y sin aumento de datos en tiempo de entrenamiento.

El modelo resuelve la transcripción de líneas manuscritas del Pinkas, un conjunto de registros históricos en hebreo. Con 5.329.926 parámetros, es un modelo muy compacto, pensado para experimentación académica más que para producción a gran escala. Su relevancia es limitada: se trata de un checkpoint de investigación con métricas de validación modestas (CER 0,3481 y WER 0,8185 en el conjunto de desarrollo) y un número de descargas y likes nulo en el momento de la consulta.

La información disponible es escasa: la model card no detalla la arquitectura interna exacta, los datos de entrenamiento completos ni los idiomas soportados más allá de la referencia al corpus Pinkas. Se trata de un artefacto de experimento reproducible (incluye results.json, dev_predictions.tsv y el log de entrenamiento) más que de un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, un esquema clásico en OCR de líneas de texto: una pila convolucional extrae características de la imagen de la línea y una capa recurrente modela la secuencia, que se decodifica con CTC para alinear caracteres sin segmentación previa. La model card indica que se trata de un finetune from scratch con semilla 43, sin aumento de datos en tiempo de entrenamiento (train-time augmentation: off) y con un pliegue de rotación A1 (fold 0).

El entrenamiento se realizó sobre 108 líneas reales del corpus Pinkas, distribuidas en 3 páginas adaptadas. Las páginas de validación retenidas son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo consta de 3 páginas y 108 líneas, con preprocesado de contraste estirado (contrast-stretched) y decodificación greedy. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se detalla el número de tokens, la composición completa del dataset ni si hubo RLHF o DPO, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del corpus Pinkas.
- Transcripción de imágenes de líneas con preprocesado de contraste estirado.
- Decodificación CTC greedy para alineación carácter a carácter.
- Entrenamiento reproducible con semilla fija (seed 43).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo está orientado al hebreo manuscrito del Pinkas.
- No se documentan modos especiales (thinking mode, visión general, audio).

## Casos de uso

- Investigación en OCR de manuscritos históricos: el modelo sirve como punto de partida reproducible para experimentos de transcripción de líneas del corpus Pinkas, con métricas de referencia (CER 0,3481, WER 0,8185) para comparar variantes.
- Reproducción de experimentos académicos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite replicar el pipeline de entrenamiento y validación con la semilla 43.
- Análisis de técnicas de preprocesado: dado que el modelo se evalúa con contraste estirado, se puede usar para medir el impacto de distintas transformaciones de imagen en la tasa de error.
- Estudio de arquitecturas CRNN-CTC en dominios de baja资源: con solo 108 líneas de entrenamiento, es un caso útil para analizar el comportamiento de modelos compactos con datos escasos.
- Prototipado de transcripción de líneas individuales: para probar la viabilidad de un pipeline OCR sobre páginas concretas del Pinkas antes de escalar a modelos mayores.
- Docencia y formación: como ejemplo didáctico de modelo OCR pequeño (5,3 M de parámetros) con licencia MIT y pesos en safetensors, fácil de inspeccionar y modificar.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3481 |
| WER (dev) | 0,8185 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo esperable dado que se trata de un modelo de OCR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5,3 M de parámetros, el modelo en fp32 ocupa aproximadamente 21 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo actual (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN-CTC de OCR, requeriría un pipeline de inferencia específico (por ejemplo, PyTorch con el checkpoint safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por tamaño (5,3 M de parámetros) y tarea (OCR de líneas manuscritas), se sitúa en la categoría de modelos CRNN-CTC compactos para reconocimiento de escritura histórica, pero no se aportan datos de alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-f0k3p-seed43 | 5,3 M | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas de validación modestas: CER 0,3481 y WER 0,8185 en el conjunto de desarrollo, lo que indica una tasa de error elevada para uso en producción.
- Entrenado con solo 108 líneas reales, lo que limita su generalización a otras páginas, estilos de escritura o dominios distintos del corpus Pinkas.
- Sin aumento de datos en tiempo de entrenamiento, lo que puede reducir la robustez ante variaciones de rotación, iluminación o ruido.
- Idiomas soportados no documentados; el modelo está especializado en hebreo manuscrito del Pinkas y no se debe asumir capacidad multilingüe.
- Riesgo de alucinación y errores de alineación inherentes a la decodificación CTC greedy, especialmente en líneas con caligrafía compleja.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución sobre los datos originales.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico limitado puede reflejar las particularidades de esas páginas concretas.
- No hay soporte documentado de tool calling, agentes ni despliegue en servidores de inferencia estándar, lo que complica su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p-seed43
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
