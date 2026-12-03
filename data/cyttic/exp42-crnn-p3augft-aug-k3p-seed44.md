# cyttic/exp42-crnn-p3augft-aug-k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-k3p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, especializado en la transcripción de líneas de texto manuscrito del corpus histórico *Pinkas*. No es un modelo de lenguaje generativo: su función es convertir una imagen de una línea de texto manuscrito en una secuencia de caracteres.

El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, entrenado con 83 líneas reales del Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado y semilla 44. Forma parte de una serie de experimentos (exp42) orientados a evaluar el rendimiento de lectores CRNN sobre material manuscrito histórico escaso, por lo que su relevancia es experimental y acotada a la investigación en HTR.

Con 5.329.926 parámetros, es un modelo muy pequeño (del orden de 5 millones de parámetros), pensado para inferencia ligera sobre imágenes de líneas. Su licencia MIT facilita su reutilización, aunque su dominio de aplicación es muy específico y su calidad medida en el conjunto de desarrollo es modesta (CER 0,1724, WER 0,5276).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia sobre imagen, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con salida CTC, el esquema clásico para reconocimiento de líneas de texto manuscrito: una pila convolucional extrae rasgos visuales de la imagen de la línea, una capa recurrente modela la secuencia temporal de esos rasgos y una cabeza de clasificación con CTC produce la transcripción sin necesidad de alineamiento explícito carácter a carácter. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ajusta con 83 líneas reales del corpus Pinkas, repartidas en 3 páginas de adaptación.

El entrenamiento se realizó con aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`), semilla 44 y decodificación voraz (*greedy*) en la evaluación. Los datos de entrenamiento provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifica en la información disponible el número total de tokens ni la composición completa del dataset más allá de estas 83 líneas de ajuste fino.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción imagen a secuencia de caracteres).
- Decodificación CTC con estrategia voraz (*greedy*) en la evaluación publicada.
- Adaptación a un dominio concreto (manuscrito histórico del corpus Pinkas) mediante ajuste fino con pocas muestras.
- Entrenamiento con aumento de datos para mejorar la robustez frente a variaciones de escritura.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de lenguaje.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; la única modalidad de entrada es la imagen de línea de texto manuscrito.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas del corpus Pinkas para proyectos de humanidades digitales, aprovechando que el modelo está ajustado específicamente a ese material.
- Investigación en HTR: servir como punto de partida o línea base para experimentos de reconocimiento de escritura manuscrita con pocos datos, dado su tamaño reducido y su licencia permisiva.
- Evaluación de técnicas de aumento de datos: el modelo incorpora un pipeline de aumento (`pinkas_augment.py`) que puede replicarse para medir su impacto en el CER sobre manuscrito histórico.
- Prototipado rápido en pipelines de OCR histórico: al tener solo ~5,3 millones de parámetros, puede ejecutarse en hardware modesto para pruebas de concepto de transcripción de líneas.
- Comparación de semillas y configuraciones: al formar parte de una serie de experimentos con semilla fija (44), permite reproducir y comparar variantes del mismo lector CRNN.
- Extracción de texto para indexación y búsqueda: una vez transcritas las líneas, el texto resultante puede alimentar motores de búsqueda sobre colecciones manuscritas digitalizadas.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1724 |
| WER (Word Error Rate) | 0,5276 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~5,3 millones de parámetros el modelo ocupa del orden de decenas de megabytes en precisión completa, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier modelo actual (e incluso en CPU para volúmenes moderados).
- Opciones de despliegue: no se especifican en la información disponible; al ser un CRNN CTC con pesos safetensors, requeriría un runtime compatible con la arquitectura del autor (no es un modelo de la familia transformers estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El CER de 0,1724 y el WER de 0,5276 en desarrollo indican una calidad de transcripción limitada; el WER superior al 50 % implica que más de la mitad de las palabras presentan errores.
- El ajuste fino se realizó con solo 83 líneas de 3 páginas, lo que limita la generalización a otras manos, estilos o colecciones distintas del corpus Pinkas.
- Modelo de dominio muy específico: no es un OCR general ni un modelo de lenguaje; no debe esperarse que transcriba otros tipos de documento sin reentrenamiento.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propia de la decodificación CTC voraz; no se aplican correcciones posteriores en la evaluación publicada.
- Idiomas soportados no documentados; el corpus Pinkas es manuscrito histórico, presumiblemente en hebreo, pero la información no lo confirma.
- Licencia MIT permisiva para uso comercial, aunque los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede exigir atribución en productos derivados.
- No hay información sobre sesgos, cuantizaciones ni latencia; tratarlo como artefacto de investigación más que como componente listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
