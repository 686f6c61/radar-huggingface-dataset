# cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-selftrain-f1k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, entrenado con semilla 43 sobre 83 líneas reales de tres páginas del corpus Pinkas y 145 líneas adicionales de otras páginas cuyas etiquetas fueron generadas por el propio modelo de tres páginas (autoentrenamiento, sin transcripciones humanas).

El modelo pertenece a una serie experimental de lectores de líneas manuscritas del corpus Pinkas (documentos históricos en hebreo), y está pensado para investigación en transcripción automática de manuscritos. Su relevancia es acotada: es un checkpoint de experimento concreto, con métricas publicadas únicamente en el conjunto de desarrollo (CER 0,1587 y WER 0,5013 sobre 108 líneas de tres páginas), y no una herramienta de propósito general.

Los pesos ocupan un repositorio de tamaño prácticamente nulo (0,0 GB) y suman 5.329.926 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ligeros entrenables y desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos en hebreo, pero la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes de líneas: capas convolucionales para extraer características visuales, seguidas de capas recurrentes y una cabeza de clasificación con pérdida CTC que permite alinear secuencias sin segmentación por carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ajusta con semilla 43.

El conjunto de entrenamiento combina 83 líneas reales de tres páginas de adaptación del corpus Pinkas con 145 líneas de otras páginas etiquetadas por el modelo base de tres páginas, sin usar transcripciones humanas (estrategia de autoentrenamiento). Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación A1 y pliegue 1. Las páginas retenidas para evaluación son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR de línea), con salida de secuencia mediante CTC.
- Entrenado específicamente sobre el corpus Pinkas (manuscritos históricos en hebreo), por lo que su dominio es estrecho.
- Aumento de datos integrado en el pipeline de entrenamiento (rotación, según el script referenciado).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento extendido.
- No se declara soporte multilingüe más allá del corpus de entrenamiento.

## Casos de uso

- Transcripción de líneas de manuscritos del corpus Pinkas: el modelo recibe una imagen de línea y devuelve la secuencia de caracteres mediante CTC; es su caso de uso directo y el único validado con métricas (CER 0,1587, WER 0,5013 en desarrollo).
- Investigación en autoentrenamiento y etiquetado débil: sirve como punto de partida para estudiar cómo el etiquetado generado por un modelo base (145 líneas) más una pequeña cantidad de datos reales (83 líneas) afecta al rendimiento en OCR histórico.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite auditar y reproducir el ajuste fino con semilla 43.
- Evaluación de aumento de datos en OCR: el checkpoint corresponde a una configuración concreta (rotación A1, pliegue 1) y puede compararse frente a otros runs de la serie exp42 para medir el impacto del aumento.
- Base para ajuste fino adicional en colecciones documentales similares: al ser un modelo ligero (5,3 M de parámetros) con licencia MIT, puede reentrenarse con recursos modestos sobre nuevas páginas del mismo tipo de manuscrito.
- Componente en pipelines de digitalización de archivos históricos: integrable como lector de líneas dentro de una cadena mayor (detección de líneas + reconocimiento + corrección posterior), siempre que el dominio se limite a manuscritos análogos a Pinkas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1587 | Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) |
| WER | 0,5013 | Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de propósito general y solo reporta CER/WER sobre su conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado el tamaño de 5,3 M de parámetros; no se proporciona una cifra oficial. Con pesos en safetensors en precisión estándar, el modelo ocupa del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada para inferencia. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen, y también en CPU para volúmenes moderados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN de OCR en safetensors, el despliegue habitual sería mediante PyTorch y el código de inferencia del autor, no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma serie ni métricas de terceros. El único punto de referencia interno es el checkpoint base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, del que este modelo es un ajuste fino, pero no se ofrecen sus métricas para comparar.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre un subconjunto pequeño del corpus Pinkas (83 líneas reales y 145 líneas pseudoetiquetadas), por lo que su generalización a otros manuscritos o incluso a otras páginas de Pinkas no está demostrada.
- Etiquetas parcialmente generadas por el propio modelo (autoentrenamiento), lo que puede propagar y amplificar errores del modelo base.
- Métricas únicamente en desarrollo (3 páginas, 108 líneas); no se reportan resultados en el conjunto de prueba ni en páginas retenidas completas.
- WER elevado (0,5013) incluso con CER moderado (0,1587): la tasa de error por palabra es alta para uso productivo sin corrección posterior.
- El modelo se evaluó con contraste estirado y decodificación greedy; el comportamiento con otras condiciones de imagen no está caracterizado.
- No se declaran idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT, que permite uso comercial y modificación con atribución.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios: al ser un modelo CTC, puede emitir secuencias plausibles pero erróneas en líneas degradadas.
- Repositorio con 0 descargas y 0 likes y tamaño declarado de 0,0 GB: conviene verificar la integridad de los archivos antes de usarlo.
- El uso de datos Pinkas (CC-BY-4.0) exige atribución a Rabaev, Kurar Barakat y El-Sana.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/records/ (referencia citada en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0; URL exacta no disponible)
