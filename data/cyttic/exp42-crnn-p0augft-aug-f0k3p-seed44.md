# cyttic/exp42-crnn-p0augft-aug-f0k3p-seed44

## Resumen

`exp42-crnn-p0augft-aug-f0k3p-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de una línea experimental denominada «Pinkas pilot (exp42)». Se trata de un lector CRNN con decodificación CTC, es decir, una red convolucional recurrente entrenada para transcribir líneas de texto a partir de imágenes, ajustada mediante *fine-tuning* sobre líneas reales del corpus Pinkas. Su relevancia es acotada y de carácter de investigación: no es un modelo de propósito general, sino un artefacto reproducible de un experimento concreto con semilla 44.

El ajuste parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se realiza sobre 108 líneas reales correspondientes a tres páginas de adaptación del conjunto Pinkas, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, con *rotation fold 0*). El entrenamiento reserva seis páginas para evaluación y tres páginas para desarrollo, sobre las que se reporta un CER de 0,1603 y un WER de 0,5075 con decodificación voraz (*greedy*) y contraste estirado.

El modelo tiene 5.329.926 parámetros según los metadatos del Hub, se distribuye en formato `safetensors` y se publica bajo licencia CC-BY-NC-SA-4.0. No se han documentado capacidades más allá de la transcripción de líneas manuscritas ni se ha especificado el pipeline en la ficha del Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre lineas de imagen, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (solo se publica `safetensors` en precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC: la imagen de una línea de texto pasa por un extractor convolucional, una capa recurrente modela la secuencia resultante y la salida se decodifica mediante CTC para producir la transcripción, sin necesidad de segmentación a nivel de carácter. Este esquema es el estándar consolidado en HTR de escritura manuscrita histórica cuando no se dispone de alineamientos por carácter.

El entrenamiento combina un *fine-tuning* desde el checkpoint pre-entrenado de la familia `exp42` con aumento de datos activado (*aug on*). El conjunto de ajuste son 108 líneas reales procedentes de tres páginas de adaptación, con una partición de páginas reservadas: como páginas retenidas se indican `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`, y como páginas de desarrollo tres páginas con 108 líneas en total. El aumento de datos se implementa en `exp42_pinkas/pinkas_augment.py` y emplea *rotation fold 0*. No se documentan en la información disponible el número de tokens, la composición del dataset pre-entrenado ni fases de RLHF o DPO, que no aplican a un modelo CTC de reconocimiento.

## Capacidades

- Transcripción de líneas de texto manuscrito a partir de imágenes, con decodificación CTC voraz.
- Adaptación específica al corpus Pinkas y a su dominio de escritura, incluyendo la página y el estilo de los documentos de dicho corpus.
- Aumento de datos integrado en el *pipeline* de entrenamiento (rotación, contraste), pensado para reproducir el experimento.
- Salida en forma de transcripción de secuencia; no hay soporte declarado de puntuación, layout, detección de regiones ni segmentación de palabras.
- No se declara soporte de *tool calling*, agentes, razonamiento multietapa ni capacidades multilingües.
- No se declara modo de razonamiento extendido, visión de propósito general ni audio.

## Casos de uso

- Transcripción de documentos históricos manuscritos del corpus Pinkas: el modelo está ajustado sobre líneas reales de ese corpus y puede emplearse para transcribir líneas en el mismo dominio de escritura, sirviendo como base reproducible para comparar configuraciones de aumento de datos.
- Investigación en HTR con presupuesto de datos limitado: sirve como referencia de qué CER y WER se alcanzan con 108 líneas de ajuste y aumento activado, útil para diseñar experimentos de *fine-tuning* en colecciones pequeñas.
- Evaluación comparativa de estrategias de aumento de datos: el sufijo del run (`p0augft`, `aug`, `f0k3p`, `s44`) permite emparejar este checkpoint con variantes del mismo experimento y medir el efecto de cada factor (aumento, *fold* de rotación, semilla).
- Generación de transcripciones preliminares para etiquetado asistido: con un CER de 0,1603 en desarrollo, las salidas pueden orientar anotaciones humanas posteriores en lugar de partir de una transcripción vacía.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar exactamente las métricas y predicciones declaradas.
- Línea base para arquitecturas más modernas: el CRNN-CTC puede servir como comparador de partida frente a modelos de visión-lenguaje aplicados a la misma tarea de transcripción manuscrita.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1603 | Dev, 3 paginas, 108 lineas |
| WER | 0.5075 | Dev, 3 paginas, 108 lineas |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos no serían aplicables a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 M de parámetros en `safetensors` (float32 ≈ 21 MB de pesos), el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM; el consumo real vendrá dominado por el tamaño del lote y de las imágenes de entrada.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; GPU de centro de datos (A100, H100) no aporta beneficio relevante dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta con soporte CUDA; también es viable en CPU para volúmenes moderados de líneas.
- Opciones de despliegue: inferencia directa con PyTorch sobre `model.safetensors`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos CRNN-CTC de reconocimiento de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k3p-seed44 | 5.329.926 | no aplica (linea de imagen) | CER 0.1603 / WER 0.5075 en dev | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base del fine-tune) |
| Kraken / modelos HTR CTC de referencia | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría con los que contrastar métricas; la única comparación posible es con el checkpoint base del que deriva este *fine-tune*, cuyos datos de rendimiento no constan.

## Limitaciones y advertencias

- El modelo está ajustado a 108 líneas reales de tres páginas de adaptación del corpus Pinkas: su generalización fuera de ese dominio y de ese estilo de escritura no está demostrada.
- El WER de 0,5075 en desarrollo indica que más de la mitad de las palabras no coinciden exactamente; el uso en producción exigiría corrección humana o un modelo complementario de lenguaje.
- Las métricas se han medido con decodificación voraz y contraste estirado, por lo que no son directamente comparables con resultados obtenidos con búsqueda de haz, modelos de lenguaje o normalizaciones distintas.
- Riesgo de alucinación: en un modelo CTC la salida está acotada al vocabulario entrenado, pero puede insertar, omitir o sustituir caracteres de forma sistemática en líneas con ruido, manchas o trazos degradados.
- Sesgos: el modelo hereda las características paleográficas del corpus Pinkas; escribas, idiomas o periodos distintos no están cubiertos por los datos declarados.
- Idiomas soportados: no disponibles. La ficha no declara multiplataforma ni cobertura multilingüe, y no conviene asumirla.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial, exige atribución y obliga a compartir las obras derivadas bajo la misma licencia. Para cualquier aplicación en producción con ánimo de lucro debe descartarse.
- El corpus de origen (Pinkas Dataset, Zenodo 2019) se distribuye bajo CC-BY-4.0, con requisitos de atribución propios que conviene verificar antes de redistribuir datos o predicciones.
- El modelo tiene 0 descargas y 0 likes en el Hub y el tamaño del repositorio figura como 0,0 GB: el artefacto no está validado por terceros y su estado de mantenimiento es incierto.
- No se documenta el pipeline en la ficha del Hub, por lo que la integración con librerías estándar de `transformers` no está garantizada y puede requerir cargar los pesos manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p-seed44
- Checkpoint base del fine-tune: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): ficha de Zenodo referenciada en la model card; no se incluye URL directa en la información disponible.
