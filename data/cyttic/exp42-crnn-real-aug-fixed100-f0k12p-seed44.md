# cyttic/exp42-crnn-real-aug-fixed100-f0k12p-seed44

## Resumen

`cyttic/exp42-crnn-real-aug-fixed100-f0k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` como parte de sus experimentos sobre la serie "Pinkas". El modelo está especializado en leer líneas de texto manuscrito del corpus histórico Pinkas, no en generación de texto general.

Se trata de un fine-tuning realizado desde cero (sin inicialización desde un modelo preentrenado) con semilla 44, entrenado sobre 428 líneas reales del dataset Pinkas repartidas en 12 páginas adaptadas, con augmentation activado a tiempo de entrenamiento (rotación A1, fold 0). El modelo final corresponde a un schedule fijo de 100 épocas y pesa 5.329.926 parámetros, con un tamaño de repositorio inferior a 0,1 GB.

Su relevancia es limitada fuera del ámbito de la investigación en OCR histórico: es un checkpoint experimental con 0 descargas y 0 likes en el Hub, sin pipeline declarado ni idiomas documentados. Resulta útil como referencia reproducible para la evaluación de lectores CRNN-CTC sobre manuscritos hebreos del corpus Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR, trabaja por lineas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (texto objetivo: manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN (Convolutional Recurrent Neural Network) con salida CTC, un esquema clásico para OCR de líneas de texto: una pila de capas convolucionales extrae características de la imagen de la línea, una capa recurrente modela la secuencia y la decodificación CTC convierte las activaciones en la transcripción final. El modelo se entrena desde cero, sin pesos preentrenados, según indica la model card.

El entrenamiento se realizó con un schedule fijo de 100 épocas y semilla 44, con aumento de datos activado (código de augmentation en `exp42_pinkas/pinkas_augment.py`, rotación A1, fold 0). Los datos de entrenamiento son 428 líneas reales del corpus Pinkas. Las páginas de desarrollo fueron `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La model card indica explícitamente que las páginas de desarrollo no se usaron para seleccionar hiperparámetros, sino solo para informar la métrica final.

## Capacidades

- Reconocimiento de texto manuscrito por líneas sobre imágenes del corpus Pinkas.
- Decodificación CTC greedy sobre las salidas del modelo.
- Evaluación reproducible sobre páginas de desarrollo fijas.
- No dispone de generación de texto conversacional, razonamiento, visión general ni tool calling.
- No tiene modo thinking ni capacidades multimodales más allá de la lectura de imágenes de línea.
- No documenta soporte multilingüe; el dominio objetivo es el manuscrito del corpus Pinkas.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo está entrenado específicamente sobre 428 líneas del dataset y puede aplicarse a líneas segmentadas del mismo dominio.
- Investigación en OCR histórico: sirve como checkpoint de referencia con semilla y schedule documentados para reproducir experimentos CRNN-CTC.
- Evaluación de data augmentation: el experimento activa augmentation con rotación A1 y fold 0, por lo que puede compararse con otros checkpoints de la serie `exp42` para medir su efecto.
- Generación de predicciones de desarrollo: el repositorio incluye `dev_predictions.tsv`, útil para analizar errores de reconocimiento sobre las seis páginas retenidas.
- Benchmarking de lectores CTC: los 5,3 millones de parámetros permiten ejecutar inferencia en CPU para comparar configuraciones de forma rápida.
- Línea base para fine-tuning en otros corpus históricos de escritura similar: el checkpoint puede reentrenarse con nuevas líneas para adaptar el vocabulario de salida.

## Benchmarks y rendimiento

Los únicos datos publicados están en la model card, sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas) | 0.1376 |
| WER (dev, 3 paginas, 108 lineas) | 0.4529 |

No se han publicado resultados comparativos contra otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32, dado que el modelo tiene 5.329.926 parámetros (unos 21 MB en punto flotante de 32 bits).
- GPU recomendadas: innecesarias para inferencia; cualquier GPU consumer moderna (RTX 3060 o superior) ejecuta el modelo sin limitaciones de memoria.
- Cabe holgadamente en GPU consumer y en CPU; también en dispositivos embebidos con memoria limitada.
- Opciones de despliegue: al ser un modelo CRNN-CTC de dominio específico, no es compatible con servidores de LLM como vLLM, TGI o llama.cpp; el despliegue se realiza normalmente con PyTorch o ONNX Runtime a partir del checkpoint `model.safetensors`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han documentado en la informacion disponible modelos comparables con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad. El autor mantiene otros checkpoints de la serie `exp42` (variantes de semilla y schedule), pero sus métricas no figuran en la ficha proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el Hub; no debe asumirse un rendimiento robusto fuera del conjunto de desarrollo publicado.
- El CER de 0.1376 y el WER de 0.4529 sobre las páginas de desarrollo indican una tasa de error de palabra alta; el modelo requiere revisión humana en producción.
- Entrenado con solo 428 líneas reales; la generalización a otras páginas, estilos de escritura o corpus es incierta.
- La evaluación se realizó con contraste estirado y decodificación greedy, por lo que los resultados pueden variar con preprocesado distinto.
- No se documentan idiomas soportados ni comportamiento fuera del dominio Pinkas.
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no documenta condiciones adicionales.
- No dispone de pipeline declarado, por lo que la integración debe construirse a medida sobre el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k12p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se ha proporcionado el enlace directo en la informacion disponible.
