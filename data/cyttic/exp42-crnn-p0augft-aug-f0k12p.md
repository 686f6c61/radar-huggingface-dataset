# cyttic/exp42-crnn-p0augft-aug-f0k12p

## Resumen

exp42-crnn-p0augft-aug-f0k12p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito especializado en escritura hebrea histórica, concretamente en el corpus Pinkas. Lo desarrolla el usuario cyttic como parte de una serie de experimentos (exp42) orientados al reconocimiento de texto en manuscritos mediante una arquitectura CRNN con decodificación CTC. El modelo parte de un checkpoint previo del mismo autor y se afina sobre 428 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas.

Con 5.329.926 parámetros, es un modelo compacto pensado para transcripción de líneas manuscritas, no para generación de texto general. Su relevancia radica en el nicho: la transcripción automática de manuscritos hebreos históricos es un problema con pocos recursos abiertos, y este modelo publica métricas de desarrollo concretas (CER 0,1089 y WER 0,3744 sobre 108 líneas de 3 páginas de desarrollo) que permiten evaluar su utilidad real.

La información disponible es limitada: no hay pipeline declarado, no se especifican idiomas soportados en los metadatos y el repositorio no incluye una model card extensa más allá de la descripción del experimento. La licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; orientado a escritura hebrea historica (corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con salida CTC para el reconocimiento de líneas de texto manuscrito. Se trata de un ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42. El conjunto de entrenamiento son 428 líneas reales del corpus Pinkas distribuidas en 12 páginas adaptadas, con aumentación de datos activada en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`, plegado de rotación A1, fold 0).

Las páginas retenidas para validación son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas), evaluadas con estiramiento de contraste y decodificación greedy. No se detalla el número total de tokens ni la composición completa del dataset de preentrenamiento del checkpoint base, ni si hubo etapas de RLHF o DPO (no aplicable en un modelo OCR de este tipo).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen, orientado a escritura hebrea histórica del corpus Pinkas.
- Decodificación CTC greedy sobre las salidas del modelo.
- Transcripción de líneas individuales; no es un modelo de lenguaje generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está entrenado específicamente sobre datos Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR de imagen a texto.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas de imágenes de páginas del corpus Pinkas, adecuado por su entrenamiento específico sobre ese dominio y su bajo coste computacional (5,3 M de parámetros).
- Investigación en humanidades digitales: permite generar transcripciones preliminares de documentos históricos para su posterior corrección manual, reduciendo el esfuerzo de transcripción inicial.
- Creación de corpus anotados: sirve como herramienta de preanotación para proyectos que necesiten etiquetar grandes volúmenes de líneas manuscritas antes de la revisión experta.
- Evaluación de pipelines OCR: al publicar métricas CER y WER sobre páginas de desarrollo concretas, puede usarse como línea base en comparaciones de sistemas de reconocimiento de escritura hebrea.
- Búsqueda sobre archivos históricos: integrado en un pipeline de segmentación de líneas más OCR, permite indexar texto de manuscritos para búsqueda por contenido.
- Prototipado de bajo coste: su tamaño reducido permite desplegarlo en CPU o GPU de gama baja para experimentos académicos sin infraestructura pesada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1089 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,3744 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 están sobredimensionadas para este modelo. Es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1650, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere el código de inferencia del autor (no se especifica en la información disponible si hay scripts de despliegue estándar como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado en la información modelos comparables de la misma categoría (OCR de manuscritos hebreos con arquitectura CRNN-CTC) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Entrenado sobre un corpus muy específico (428 líneas de 12 páginas Pinkas); su generalización a otros manuscritos o estilos de escritura no está demostrada.
- Riesgo de errores de transcripción: el WER de 0,3744 en desarrollo indica que aproximadamente una de cada tres palabras presenta algún error, por lo que requiere revisión humana.
- No hay información sobre sesgos; al ser un modelo OCR, el riesgo principal es la degradación del rendimiento fuera de la distribución de entrenamiento.
- Idiomas soportados no declarados en los metadatos; no debe asumirse capacidad multilingüe.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia de los datos de entrenamiento (Pinkas, CC-BY-4.0) si se redistribuyen derivados.
- El repositorio no incluye pipeline declarado ni documentación de uso más allá de la descripción del experimento; la integración en producción exige trabajo adicional de ingeniería.
- No es un modelo de lenguaje: no admite prompts de texto ni generación libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
