# cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-k6p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HOCR) basado en una red convolucional recurrente con CTC (CRNN CTC reader), desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 136 líneas reales de 6 páginas de adaptación del dataset Pinkas (manuscrito hebreo de registros de Pinkas).

El modelo pertenece a una serie experimental ("Pinkas pilot", exp42) orientada a la adaptación de lectores CRNN a dominios concretos de escritura manuscrita histórica. Su relevancia es acotada: se trata de un artefacto de investigación con métricas de desarrollo publicadas (CER 0,1697; WER 0,5258 sobre 3 páginas de dev, 108 líneas, con estirado de contraste y decodificación greedy), sin benchmarks estándar ni uso generalista.

Con 5.329.926 parámetros, licencia CC-BY-NC-SA-4.0 (uso no comercial) y pesos en formato safetensors, el modelo está pensado para experimentación en transcripción de manuscritos, no para despliegue comercial ni tareas generales de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por líneas de imagen, no secuencia textual) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente con capa de salida CTC) pensada para lectura de líneas de texto manuscrito a partir de imágenes. El modelo parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con semilla 43 sobre 136 líneas reales extraídas de 6 páginas de adaptación del dataset Pinkas. Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`.

Los datos de entrenamiento provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0), un corpus de manuscritos de registros comunitarios hebreos. No se documenta en la información disponible el número total de tokens, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (en una tarea de reconocimiento de caracteres, estos métodos no aplican de forma convencional). La evaluación publicada usa 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante CTC (entrada de imagen, salida de secuencia de caracteres).
- Decodificación greedy sobre las salidas del modelo.
- Adaptación a un dominio concreto de escritura manuscrita (Pinkas hebreo) mediante ajuste fino.
- Aumento de datos aplicado durante el entrenamiento (preprocesado de imagen).
- No dispone de: generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, function calling, capacidades de agente, multi-step reasoning ni modo thinking.
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es hebreo manuscrito.

## Casos de uso

- Transcripción de registros manuscritos históricos: el modelo convierte líneas de imagen escaneada del corpus Pinkas en texto, útil para digitalización de archivos comunitarios con preprocesado de contraste.
- Prototipado de pipelines HOCR: sirve como base para experimentar con ajuste fino sobre nuevas páginas o colecciones manuscritas del mismo dominio.
- Investigación en reconocimiento de escritura histórica: permite comparar variantes de CRNN/CTC (semilla, aumento de datos, número de páginas de adaptación) dentro de la serie exp42.
- Análisis de robustez frente a aumento de datos: el modelo con semilla 43 y aumento activado puede usarse como punto de comparación para medir el efecto de la augmención en CER y WER.
- Generación de predicciones de referencia: el repositorio incluye `dev_predictions.tsv` y `results.json`, aprovechables para validar scripts de evaluación con decodificación greedy.
- Documentación de líneas para edición colaborativa: transcripción asistida de líneas manuscritas revisada posteriormente por un humano, dado el CER de 0,1697 en dev.
- No es adecuado para OCR generalista, extracción de texto de documentos impresos ni atención al cliente ni generación de contenido.

## Benchmarks y rendimiento

| Métrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,1697 |
| WER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,5258 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No hay comparación con otros modelos en la ficha del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 millones de parámetros en FP32, el modelo ocupa en torno a 21 MB de pesos; con memoria de activaciones para lotes de líneas de imagen, el consumo típico es de menos de 1 GB, aunque la cifra exacta no está disponible.
- GPU recomendadas: no disponible. Por tamaño, cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso puede ejecutarse en CPU.
- Opciones de despliegue: no disponible en la información proporcionada; el formato safetensors requiere cargar el modelo con PyTorch y ejecutar la inferencia de la CRNN, sin soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | Contexto / entrada | Rendimiento publicado |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43` | 5.329.926 | HOCR manuscrito Pinkas | CC-BY-NC-SA-4.0 | líneas de imagen | CER 0,1697; WER 0,5258 (dev) |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (modelo base) | No disponible | HOCR manuscrito | No disponible en la información | líneas de imagen | No disponible |
| Otros modelos HOCR de la misma serie exp42 | No disponible | HOCR manuscrito | No disponible | líneas de imagen | No disponible |

No hay datos suficientes en la información proporcionada para comparar con modelos OCR generalistas de referencia.

## Limitaciones y advertencias

- Rendimiento limitado en el conjunto de desarrollo: WER de 0,5258 (más de la mitad de las palabras mal reconocidas) con 108 líneas de evaluación; el modelo está en fase experimental.
- Entrenado con solo 136 líneas reales de 6 páginas de adaptación, lo que implica alto riesgo de sobreajuste y baja generalización fuera del dominio Pinkas.
- Evaluación realizada con estirado de contraste y decodificación greedy; el rendimiento puede degradarse con otras condiciones de imagen.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial; cualquier uso derivado debe compartirse bajo la misma licencia.
- Sin documentación de sesgos, idiomas soportados ni restricciones de contexto textual.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline especificado, lo que sugiere que no ha sido validado por la comunidad.
- El dataset Pinkas tiene licencia CC-BY-4.0; el modelo derivado tiene CC-BY-NC-SA-4.0, por lo que la combinación de licencias debe revisarse antes de reutilizar el trabajo.
- El tamaño del repositorio es de 0,0 GB según el Hub; confirmar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43 (URL indicada: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43)
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset original: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo (2019), https://zenodo.org (referencia de la model card; no se proporciona DOI concreto en la información disponible)
- Repositorio de datos y scripts de aumento: no disponible
- Demo o paper adicional: no disponible
