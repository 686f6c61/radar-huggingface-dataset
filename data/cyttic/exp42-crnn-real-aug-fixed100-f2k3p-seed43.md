# cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f2k3p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) de tipo CRNN con decodificación CTC, entrenado para leer líneas de texto manuscrito del conjunto de datos Pinkas. Lo publica el usuario `cyttic` en Hugging Face dentro de una serie de experimentos pilotos denominada "exp42" (run `crnn_f2k3p_real_aug_fixed100_s43`), con la semilla 43 como variante concreta.

El modelo se ha afinado desde cero sobre 83 líneas reales del corpus Pinkas correspondientes a tres páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (`pinkas_augment.py`, rotación A1, plegado 2) y un calendario fijo de 100 épocas en el que el conjunto de desarrollo no participó en la selección de modelo. El resultado final obtiene sobre tres páginas de desarrollo (108 líneas, contraste estirado y decodificación voraz) un CER de 0,4742 y un WER de 0,9548, métricas que reflejan un modelo experimental de bajo rendimiento y alcance muy restringido.

Su relevancia es de tipo metodológico y de investigación: documenta un flujo reproducible de entrenamiento de lectores CTC para manuscritos históricos, con particiones de páginas retenidas explícitas y artefactos de evaluación publicados (`results.json`, `dev_predictions.tsv`, log de entrenamiento). No obstante, los datos disponibles son escasos: el repositorio ocupa 0,0 GB, no declara pipeline ni idiomas, y la model card no describe la arquitectura más allá de la etiqueta "crnn CTC reader".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia con salida CTC variable por línea de imagen) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible en metadatos; el corpus de entrenamiento es manuscrito hebreo histórico (Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (acompañado de `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "crnn CTC reader": un extractor convolucional de características seguido de capas recurrentes y una cabeza CTC para alinear secuencias de caracteres sin segmentación explícita. No se detalla el número de capas convolucionales o recurrentes, la dimensión de los estados ocultos ni el vocabulario de salida; los únicos números publicados son el total de parámetros (5.329.926) y la configuración de entrenamiento.

El entrenamiento se realizó "finetune from scratch" con semilla 43 sobre 83 líneas reales de Pinkas procedentes de tres páginas de adaptación. Se activó aumento de datos en entrenamiento con rotación A1 y plegado 2, y se fijó un calendario de 100 épocas sin selección de modelo guiada por el conjunto de desarrollo ("the dev pages chose nothing"). Las páginas retenidas para evaluación son `pinkas:Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2` y `113_1`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se documenta uso de RLHF, DPO ni prefiltrado lingüístico.

## Capacidades

- Reconocimiento de texto en líneas de imagen manuscritas (transcripción a secuencia de caracteres mediante CTC).
- Procesamiento de manuscritos históricos del dominio Pinkas, con preprocesado de contraste estirado en las páginas de desarrollo.
- Evaluación reproducible mediante decodificación voraz y métricas CER/WER sobre particiones de páginas retenidas.
- Soporte de tool calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Capacidades multilingües: no disponibles (el entrenamiento se limita a líneas del corpus Pinkas, en escritura hebrea histórica).
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; la única modalidad es imagen de línea de texto.

## Casos de uso

- Transcripción asistida de manuscritos históricos de la serie Pinkas: el modelo puede generar transcripciones preliminares por línea sobre imágenes preprocesadas (contraste estirado), que después revisaría un investigador humano dado el CER de 0,4742.
- Generación de transcripciones base para anotación humana: sirve como borrador inicial en proyectos de etiquetado de corpus manuscritos, reduciendo el tiempo de tecleo aunque exija corrección casi total por el WER de 0,9548.
- Experimentación académica con lectores CTC: el repositorio publica `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y comparar configuraciones de aumento de datos (rotación A1, plegado 2) y semillas (43).
- Análisis de sensibilidad a particiones de páginas: las páginas retenidas explícitas permiten a un grupo de investigación validar el impacto de la estrategia de partición y de la selección fija a 100 épocas.
- Evaluación de pipelines de OCR histórico en pequeños proyectos: con 5,3 millones de parámetros, el modelo es un candidato ligero para probar preprocesados (contraste estirado, rotaciones) sobre CPU o GPU de gama baja antes de escalar a lectores mayores.
- Pruebas de integración de salidas CTC en flujos de recuperación de texto: las transcripciones generadas pueden alimentar índices de búsqueda sobre fondos manuscritos, siempre que se acepte una tasa alta de errores por palabra.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,4742 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación voraz |
| WER | 0,9548 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación voraz |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros, los pesos en precisión completa ocupan del orden de 21 MB (4 bytes por parámetro) y en cuantizaciones de 8 o 4 bits serían aproximadamente 5,3 MB y 2,7 MB respectivamente, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU moderna serviría, pero el repositorio no indica requisitos.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU de consumo por el tamaño de 5,3 millones de parámetros, aunque no hay confirmación en la model card.
- Opciones de despliegue: el formato es safetensors, compatible con PyTorch; no se documenta conversión a GGUF, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la información disponible. Por categoría, cabría compararlo con otros lectores CTC de manuscritos históricos, pero no se aportan referencias con parámetros, contexto, rendimiento o licencia comparables.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f2k3p-seed43 | 5.329.926 | No disponible | CER 0,4742 / WER 0,9548 en dev | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo para uso productivo: CER de 0,4742 y WER de 0,9548 sobre 108 líneas de desarrollo implican que casi la mitad de los caracteres y prácticamente todas las palabras contienen errores.
- Entrenamiento reducido a 83 líneas reales de 3 páginas de adaptación, con un calendario fijo de 100 épocas sin selección de modelo guiada por desarrollo; el riesgo de sobreajuste al dominio y de generalización pobre a otras páginas es alto.
- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos o servicios comerciales.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque el corpus Pinkas de origen es manuscrito hebreo histórico y el modelo hereda cualquier sesgo de ese dominio.
- Alucinación: no disponible como evaluación explícita; en OCR CTC el equivalente es la inserción de caracteres espurios, que los datos no cuantifican por categoría de error.
- Idioma: los metadatos del Hub no declaran idiomas y la model card no especifica el alfabeto de salida más allá del origen Pinkas; no se debe asumir soporte multilingüe.
- Despliegue: no se publica pipeline, vocabulario, tokenizador ni instrucciones de inferencia, por lo que integrarlo en producción exige reconstruir el pipeline de preprocesado y decodificación a partir del código del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un experimento piloto, no un modelo mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed43
- Dataset de referencia citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa.
- Archivo de aumento de datos mencionado en la model card: `exp42_pinkas/pinkas_augment.py`; no se proporciona URL directa.
