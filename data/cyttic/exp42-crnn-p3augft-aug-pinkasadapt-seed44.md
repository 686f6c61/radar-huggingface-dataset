# cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed44

## Resumen

`exp42-crnn-p3augft-aug-pinkasadapt-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (lector CRNN con decodificación CTC) desarrollado por el usuario `cyttic` dentro del proyecto experimental «exp42». El modelo está especializado en la lectura de líneas de texto manuscrito del corpus histórico Pinkas, un conjunto de manuscritos hebreos de registro comunal datado en la Edad Moderna.

Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, entrenado con semilla 44 sobre 564 líneas reales procedentes de 18 páginas del corpus Pinkas, aplicando aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El modelo cuenta con 5.329.926 parámetros en sus pesos completos y se distribuye en formato `safetensors`.

Su relevancia es acotada pero técnica: se inscribe en el ámbito de la transcripción automática de manuscritos históricos (HTR), un campo donde los modelos genéricos de OCR rinden mal por la variabilidad caligráfica y la baja disponibilidad de datos anotados. Este run documenta un punto concreto de una línea de experimentación reproducible, con métricas de desarrollo publicadas (CER 0,0885 y WER 0,3046 en 3 páginas de dev, 108 líneas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (corpus de manuscritos hebreos Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de un lector de líneas de texto manuscrito: una red neuronal convolucional (CNN) extrae características de la imagen de la línea, una red recurrente (RNN/LSTM, típicamente bidireccional) modela la secuencia y una capa de salida con decodificación CTC produce la transcripción sin necesidad de alineamiento a nivel de carácter. El nombre del run (`crnn_p3augft_aug_s44`) indica que es un ajuste fino con aumento de datos activado y semilla 44.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` y se ajusta sobre 564 líneas reales de 18 páginas del corpus Pinkas. El aumento de datos en tiempo de entrenamiento se implementa en el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documenta el número total de tokens, la composición completa del dataset ni si hubo fases de RLHF/DPO (no aplicables en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imágenes de líneas).
- Decodificación CTC codiciosa (greedy), empleada en la evaluación de desarrollo.
- Especialización en escritura manuscrita histórica del corpus Pinkas.
- Aumento de datos durante el entrenamiento para mejorar la robustez frente a variaciones de contraste y trazo.
- Capacidad multilingüe: no disponible (el corpus es de manuscritos hebreos).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio o modo «thinking»: no disponibles; no es un modelo generativo de propósito general.

## Casos de uso

- Digitalización de registros comunales históricos: el modelo transcribe líneas de manuscritos Pinkas para alimentar bases de datos de archivo, reduciendo el trabajo manual de transcripción en colecciones con escritura manuscrita densa.
- Investigación en humanidades digitales: permite generar transcripciones preliminares sobre las que un investigador revisa y corrige, acelerando la anotación de corpus históricos.
- Evaluación comparativa de métodos HTR: el run documenta CER y WER concretos sobre un split de desarrollo fijo (3 páginas, 108 líneas), sirviendo como línea base reproducible para experimentar con nuevos aumentos de datos o arquitecturas.
- Pipeline de preprocesado para OCR posterior: como lector de líneas, puede integrarse tras un detector de líneas que recorte las imágenes de página en líneas individuales, formando un pipeline completo de transcripción.
- Estudio de robustez mediante aumento de datos: el script de aumento y los resultados permiten analizar el impacto del aumento en contraste, trazo o ruido sobre el rendimiento del reconocimiento.
- Reproducibilidad experimental: al fijar semilla 44 y publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, el run sirve como referencia auditable en experimentos de ajuste fino.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (character error rate) | 0,0885 |
| WER (word error rate) | 0,3046 |

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, la huella de memoria del modelo es muy reducida (del orden de decenas de MB en pesos), dominada por los tensores de activación de las imágenes de entrada.
- GPU recomendadas: no disponibles; el tamaño del modelo permite inferencia en CPU y en cualquier GPU consumer.
- ¿Cabe en GPU consumer? Sí, por tamaño de parámetros (5,3 M), aunque no hay mediciones publicadas.
- Opciones de despliegue: no disponibles (no es un modelo estándar de vLLM, llama.cpp ni Ollama; requiere el código de inferencia CRNN/CTC del proyecto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado específicamente sobre líneas de manuscritos Pinkas (564 líneas reales de 18 páginas); el rendimiento fuera de ese dominio (otras manos, épocas o scripts) no está caracterizado.
- Riesgo de error de transcripción elevado en términos relativos: WER 0,3046 implica que aproximadamente un tercio de las palabras se reconoce de forma incorrecta en desarrollo; el CER 0,0885 indica errores a nivel de carácter en aproximadamente el 9 % de los caracteres. Requiere revisión humana en aplicaciones críticas.
- Alucinación en sentido generativo: no aplica como tal (modelo CTC no generativo), pero sí puede producir transcripciones plausibles y erróneas en zonas degradadas de la imagen.
- Limitaciones de contexto/idioma: el modelo transcribe líneas, no páginas ni documentos completos; no se documentan idiomas soportados más allá del corpus de origen.
- Restricción de licencia: `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige atribución y compartir igual (share-alike) de las obras derivadas. Hay que verificar además las condiciones del *The Pinkas Dataset* (CC-BY-4.0) para el uso de los datos.
- Advertencia de producción: no se especifica la configuración de inferencia (dimensiones de imagen, normalización, vocabulario de salida); para reproducir los resultados es necesario consultar el código y los artefactos del repositorio.
- Descargas e interacciones en el Hub: 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Zenodo, Rabaev, Kurar Barakat, El-Sana, 2019): referencia citada en la model card; enlace directo no disponible en la información proporcionada.
- Script de aumento de datos (`exp42_pinkas/pinkas_augment.py`): mencionado en la model card; enlace directo no disponible.
- Artefactos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
