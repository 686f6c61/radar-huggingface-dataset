# cyttic/exp42-crnn-real-aug-f0k3p-seed44

## Resumen

exp42-crnn-real-aug-f0k3p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic en el marco del denominado "Pinkas pilot (exp42)". El modelo se ha entrenado desde cero (finetune from scratch) sobre 108 líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019. Se trata, por tanto, de un modelo de nicho orientado a la transcripción de texto manuscrito, no de un modelo de lenguaje generativo.

El repositorio es extremadamente ligero: 5.329.926 parámetros en formato safetensors, con un tamaño de repo que ronda los 0 GB. No se dispone de información sobre pipeline declarado, idiomas soportados ni resultados de benchmarks más allá de las métricas de validación internas del propio autor. El modelo se distribuye bajo licencia MIT.

La relevancia de esta ficha es limitada para el público general de desarrolladores, pero resulta de interés para investigadores en reconocimiento de escritura manuscrita histórica que quieran reproducir o comparar el pipeline experimental exp42 sobre el corpus Pinkas. El modelo se publica con semilla fija (seed 44) y configuración de aumento de datos activada, lo que facilita la reproducibilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC (Connectionist Temporal Classification), un esquema clásico para reconocimiento de secuencias de longitud variable como líneas de texto manuscrito. El modelo se ha entrenado desde cero ("finetune from scratch") con la semilla 44, sobre 108 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación. El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con una configuración de rotación A1 y fold 0.

Las páginas de validación (held-out) son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de RLHF o DPO, que por otra parte no aplican a un modelo CTC de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes, mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas (hebreo histórico, según la fuente del dataset).
- Aumento de datos integrado en el pipeline de entrenamiento (rotación y transformaciones de contraste).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo puede emplearse para transcribir líneas de documentos del corpus Pinkas, facilitando la creación de ediciones digitales searchables. Es adecuado por su entrenamiento específico sobre ese dominio.
- Investigación en reconocimiento de escritura manuscrita: sirve como línea base reproducible (semilla 44, aumento activado) para comparar variantes de arquitectura CRNN y estrategias de aumento de datos.
- Análisis paleográfico asistido: permite obtener transcripciones preliminares de páginas concretas para su revisión por expertos, reduciendo el trabajo manual de transcripción inicial.
- Evaluación de pipelines de OCR histórico: al publicarse junto a `results.json` y `dev_predictions.tsv`, permite reproducir y auditar las métricas de CER y WER reportadas.
- Prototipado de sistemas de búsqueda sobre archivos históricos: las transcripciones generadas pueden indexarse para búsqueda por texto en colecciones de manuscritos.
- Docencia y experimentación: por su tamaño reducido (5,3 M de parámetros) y licencia MIT, es adecuado para entornos académicos donde se quiera ilustrar el funcionamiento de CRNN+CTC sobre datos reales.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.2293 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0.6432 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 M de parámetros; no disponible un cálculo oficial del autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: al ser un modelo CRNN en safetensors, requiere cargarlo con PyTorch u otro framework compatible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN+CTC para OCR de manuscritos Pinkas) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo se ha entrenado sobre un conjunto muy reducido (108 líneas reales de 3 páginas), lo que limita severamente su generalización fuera del corpus Pinkas.
- El CER de 0.2293 y el WER de 0.6432 en dev indican un rendimiento modesto; el WER superior al 64 % sugiere que la transcripción a nivel de palabra es poco fiable sin revisión humana.
- No se declaran idiomas soportados; la fuente del dataset (Pinkas, Zenodo 2019) apunta a hebreo histórico, pero el modelo no lo documenta explícitamente.
- Riesgo de alucinación y errores de sustitución propios de la decodificación CTC greedy, especialmente en líneas con bajo contraste o rotación.
- No se documentan sesgos conocidos más allá de los derivados del corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y el reducido alcance del entrenamiento desaconsejan su uso en producción sin validación adicional.
- No se proporcionan datos sobre cuantización, contexto ni pipeline, lo que dificulta su integración directa en stacks estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
- Repositorio o paper del pipeline exp42: no disponible en la información proporcionada.
- Resultados de búsqueda web: no relevantes para este modelo (resultado sobre letras de BigBang, sin relación).
