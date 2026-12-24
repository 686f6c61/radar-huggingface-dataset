# cyttic/exp42-crnn-real-aug-k1p-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-k1p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, entrenado específicamente para leer líneas de manuscrito del conjunto de datos Pinkas. Lo publica el usuario `cyttic` en Hugging Face como parte de una serie de experimentos piloto (exp42) orientados a la transcripción de documentos históricos manuscritos.

El modelo se ha entrenado desde cero ("finetune from scratch") con 12 líneas reales de una página adaptada del corpus Pinkas, semilla 43 y aumento de datos activado en tiempo de entrenamiento. Su relevancia es acotada: se trata de un experimento reproducible y trazable (incluye `results.json`, predicciones de dev y log de entrenamiento) más que de un sistema listo para producción, como reflejan sus métricas de validación: CER de 0,7084 y WER de 1,0528 sobre 3 páginas de desarrollo (108 líneas).

Con 5.329.926 parámetros y pesos en formato safetensors, es un modelo pequeño que puede ejecutarse en hardware modesto, aunque su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas de texto, no de lenguaje generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (orientado a transcripcion de manuscritos del corpus Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, habitual en OCR de texto manuscrito: capas convolucionales para extraer rasgos visuales de la imagen de la linea y capas recurrentes para modelar la secuencia, con salida CTC que permite alinear el texto predicho con la imagen sin segmentacion previa a nivel de caracter. La decodificacion empleada en la validacion es greedy (voraz), según indica la model card.

El entrenamiento se realizó desde cero en la ejecución `crnn_real_aug_k1_s43` de la serie exp42 ("Pinkas pilot"), con semilla 43 y aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de entrenamiento contiene 12 líneas reales correspondientes a 1 página adaptada. Los datos provienen del conjunto Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). La validación se realizó sobre 3 páginas (108 líneas) contrast-stretched con decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea a partir de imágenes (imagen de linea a cadena de texto).
- Decodificacion CTC con estrategia greedy.
- Modelo de experimentación reproducible: incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento en el repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generalista.
- No dispone de capacidad documentada de tool calling, function calling ni comportamiento de agente.
- No se documentan capacidades multilingües ni modo de razonamiento (etiquetas think).

## Casos de uso

- Investigación en OCR de manuscritos históricos: el modelo sirve como baseline reproducible (semilla y parámetros documentados) para comparar arquitecturas CRNN en el corpus Pinkas.
- Experimentación con aumento de datos: al estar entrenado con `pinkas_augment.py` activado, permite evaluar el impacto del data augmentation en transcripción de manuscritos con pocas muestras (12 líneas).
- Prototipado de pipelines de transcripción en entornos académicos: el tamaño reducido (5,3 M parámetros) y el formato safetensors permiten cargarlo en portátiles o GPUs de gama media para pruebas de concepto.
- Validación de métricas CER/WER en documentos históricos: las predicciones de dev (`dev_predictions.tsv`) permiten reproducir el cálculo de CER 0,7084 y WER 1,0528 y comparar con otros lectores.
- Docencia e investigación sobre CTC: al ser un CRNN pequeño con salida CTC, es útil como ejemplo didáctico de alineamiento secuencial imagen-texto.
- Evaluación de estrategias de decodificación: la decodificación greedy documentada permite comparar frente a otras estrategias (beam search, léxico restringido) en trabajos posteriores.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,7084 | 3 páginas de dev (108 líneas), contrast-stretched, decodificacion greedy |
| WER | 1,0528 | 3 páginas de dev (108 líneas), contrast-stretched, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 M parámetros, la inferencia cabe holgadamente en cualquier GPU actual e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo; no se detalla en la información disponible.
- Opciones de despliegue: no disponible; el repositorio solo publica `model.safetensors`, sin scripts de inferencia ni integración con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros modelos comparables ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Rendimiento muy bajo en validación: CER 0,7084 implica que aproximadamente el 71 % de los caracteres son incorrectos; WER 1,0528 indica más de una palabra errónea por palabra de referencia. No es apto para transcripción en producción.
- Entrenamiento con solo 12 líneas reales (1 página adaptada): riesgo alto de sobreajuste y de generalización pobre a otras páginas o estilos de escritura.
- La validación se hizo con preprocesado específico (contrast-stretched) y decodificación greedy; los resultados fuera de esas condiciones no están documentados.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia con atribución.
- No se documentan idiomas soportados ni el alfabeto objetivo; la model card no especifica el conjunto de caracteres de salida.
- Riesgo de alucinación en sentido genérico no aplica (no es un modelo generativo de lenguaje), pero las salidas pueden contener textos plausibles incorrectos por la decodificación CTC.
- No se incluye pipeline declarado en el Hub, lo que dificulta la carga directa con frameworks estándar de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p-seed43
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona enlace directo en la información disponible.
