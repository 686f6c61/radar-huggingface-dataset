# cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. No es un modelo de lenguaje generativo, sino un lector de líneas de texto entrenado específicamente sobre el conjunto de datos Pinkas, un corpus de manuscritos históricos en hebreo procedente de la colección Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo corresponde a la ejecución `crnn_f0k3p_hhdaugft_aug_s44` del piloto experimental exp42, y se obtiene mediante ajuste fino (finetune) a partir del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, usando 108 líneas reales de 3 páginas de adaptación. Incorpora aumento de datos en tiempo de entrenamiento (rotación con pliegue A1) y reporta sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1647 y un WER de 0,5044.

Su relevancia es acotada: se trata de un artefacto de investigación de nicho para transcripción de manuscritos históricos, con 5.329.926 parámetros y licencia MIT, sin descargas ni valoraciones en el momento de la consulta. No está pensado para tareas de generación de texto, razonamiento ni diálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre manuscritos del dataset Pinkas, en hebreo historico segun la fuente del dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, orientada a la lectura de líneas de texto manuscrito. El pipeline combina capas convolucionales para extraer características visuales de la imagen de la línea con capas recurrentes que modelan la secuencia, y una cabeza CTC que permite alinear la salida con la transcripción sin segmentación a nivel de carácter. El modelo parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con semilla 44 sobre 108 líneas reales de 3 páginas de adaptación del piloto exp42.

El entrenamiento incluye aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), con rotación del pliegue A1. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se dispone de información sobre el número total de tokens o líneas de entrenamiento, la composición completa del dataset ni el uso de técnicas de optimización posteriores como RLHF o DPO, que no aplican a un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Transcripción de líneas de manuscritos históricos del dataset Pinkas.
- Aumento de datos integrado en el entrenamiento (rotación), que mejora la robustez frente a variaciones geométricas.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni capacidades multimodales más allá de la lectura de imagen a texto.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- No se documenta capacidad multilingüe general; el dominio es el corpus Pinkas.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas individuales del corpus Pinkas, adecuado para proyectos de preservación documental que ya dispongan de segmentación previa en líneas.
- Investigación en OCR histórico: sirve como punto de partida (checkpoint de ajuste fino) para experimentos de reconocimiento de escritura manuscrita en hebreo histórico.
- Evaluación comparativa de pipelines CTC: al reportar CER y WER sobre un conjunto de desarrollo fijo de 108 líneas, permite medir el efecto de cambios en preprocesado (por ejemplo, estirado de contraste) o en decodificación.
- Extracción de texto para indexación de archivos: integrado en un pipeline que recorte líneas de página y las pase por el modelo, se puede alimentar un índice de búsqueda sobre documentos históricos.
- Reproducción de experimentos: la semilla 44 y los archivos `results.json`, `dev_predictions.tsv` y el registro de entrenamiento permiten replicar y auditar la ejecución exp42.
- Base para ajuste fino adicional: al ser un checkpoint derivado de otro modelo, puede continuarse el entrenamiento con nuevas páginas de adaptación para dominios o estilos de escritura relacionados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1647 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,5044 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, ya que no corresponden a la naturaleza de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros, el modelo es muy pequeño y cabe con holgura en cualquier GPU consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna (incluidas RTX 3060 o superiores) sería suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de OCR con pesos safetensors, requeriría un entorno de inferencia compatible con la arquitectura CRNN del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44 | 5.329.926 | no disponible | CER 0,1647 / WER 0,5044 en dev (108 lineas) | MIT | Hugging Face (0 descargas) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base citado) |
| Modelos OCR historicos genericos (p. ej. Kraken, Calamari) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; los dos modelos citados son el propio modelo y su checkpoint base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a 108 líneas de 3 páginas de adaptación del corpus Pinkas, por lo que el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinación: en OCR, el equivalente es la inserción o sustitución errónea de caracteres; el WER de 0,5044 indica una tasa alta de errores a nivel de palabra en el conjunto de desarrollo.
- Limitaciones de contexto o idioma: no es un modelo de contexto textual; está especializado en líneas de manuscritos del corpus Pinkas y no se documenta soporte para otros idiomas o dominios.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que deben respetarse sus condiciones de atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 valoraciones, no se documenta pipeline de inferencia ni requisitos de hardware, y el CER/WER reportados corresponden a un conjunto de desarrollo muy pequeño (108 líneas), por lo que no constituyen una evaluación robusta para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44
- Checkpoint base citado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
