# cyttic/exp42-crnn-p3augft-aug-cleansim-f1k3p

## Resumen

exp42-crnn-p3augft-aug-cleansim-f1k3p es un modelo de reconocimiento óptico de caracteres (OCR) basado en redes neuronales convolucionales recurrentes (CRNN) con decodificación CTC, desarrollado por el usuario cyttic en el marco del proyecto Pinkas (exp42). Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k`, entrenado con semilla 42 sobre 83 líneas reales del conjunto Pinkas de 3 páginas de adaptación.

El modelo resuelve el problema de transcripción de texto manuscrito histórico en hebreo (manuscritos Pinkas), un dominio de OCR de alta dificultad por la variabilidad caligráfica. No es un modelo de lenguaje generativo: su salida es una secuencia de caracteres obtenida mediante CTC a partir de imágenes de líneas de texto. Con 5.329.926 parámetros, es un modelo pequeño y ligero, adecuado para despliegue en entornos con recursos limitados.

Su relevancia radica en que aplica aumentación de datos en entrenamiento (rotación, pliegue A1) y un esquema de validación con páginas retenidas, documentando métricas concretas en el conjunto de desarrollo: CER 0.1522 y WER 0.5163 sobre 108 líneas de 3 páginas con ajuste de contraste y decodificación voraz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos Pinkas en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, un diseño clásico para OCR de líneas de texto que combina capas convolucionales para extraer rasgos visuales con capas recurrentes para modelar la secuencia temporal de caracteres. El entrenamiento parte de un modelo base (`exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k`) y realiza un fine-tuning sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas, con semilla 42.

Durante el entrenamiento se aplicó aumentación de datos mediante `exp42_pinkas/pinkas_augment.py`, incluyendo rotación (pliegue A1). Las páginas retenidas para validación fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, que no son habituales en modelos OCR de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes de manuscritos históricos (corpus Pinkas).
- Transcripción secuencia a secuencia mediante decodificación CTC.
- Aumentación de datos integrada en el pipeline de entrenamiento (rotación, pliegue A1).
- Salida de predicciones por línea (archivo `dev_predictions.tsv` incluido en el repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general fuera del dominio OCR.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas de manuscritos Pinkas para alimentar proyectos de preservación documental, gracias a su especialización en este corpus concreto.
- Búsqueda de texto completo en archivos digitalizados: al producir transcripciones por línea, permite indexar documentos históricos y habilitar búsquedas sobre el contenido.
- Pipeline de OCR para colecciones judaicas históricas: sirve como componente de reconocimiento en un sistema mayor que segmenta páginas en líneas y aplica este modelo a cada línea.
- Investigación en reconocimiento de escritura manuscrita: el modelo y sus resultados (CER/WER documentados) sirven como línea base reproducible con semilla 42 y páginas de validación explícitas.
- Evaluación comparativa de aumentación de datos: el modelo permite medir el efecto de la rotación y el pliegue A1 frente a su modelo base en condiciones controladas.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parámetros y pesos en safetensors, puede ejecutarse en CPU o GPU de gama baja para tareas de transcripción por lotes.
- Generación de conjuntos de entrenamiento etiquetados: las predicciones sobre páginas retenidas (`dev_predictions.tsv`) pueden revisarse manualmente para ampliar el corpus de adaptación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del autor sobre 3 páginas (108 líneas, contraste ajustado, decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1522 |
| WER (Word Error Rate) | 0.5163 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste ajustado, greedy |
| Paginas retenidas | pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1, 122_1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el pipeline de OCR (por ejemplo, RTX 3060, RTX 4090); también ejecutable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI) en la información disponible; al ser un modelo CRNN con safetensors, requeriría un runner de inferencia compatible con la arquitectura del proyecto exp42.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo pertenece a una serie experimental propia (exp42) con variantes como `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k`, de la que este es un fine-tuning, pero no se dispone de datos de rendimiento de esas variantes para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleansim-f1k3p | 5.329.926 | no disponible | CER 0.1522 / WER 0.5163 (dev, 108 lineas) | MIT | Hugging Face |
| exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos OCR de manuscritos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo CTC, puede producir transcripciones incorrectas en líneas con caligrafía atípica o degradación visual; el WER de 0.5163 en desarrollo indica una tasa de error elevada a nivel de palabra.
- Limitación de dominio: entrenado específicamente sobre el corpus Pinkas (manuscritos históricos en hebreo); su rendimiento fuera de ese dominio no está documentado.
- Limitación de idioma: los idiomas soportados figuran como "no disponible"; no hay evidencia de soporte multilingüe general.
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene verificar obligaciones de atribución sobre los datos.
- Caveat para producción: el conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y con preprocesado específico (contraste ajustado, decodificación voraz), por lo que las métricas pueden no generalizar a otras condiciones de captura.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB en los metadatos del Hub; se recomienda verificar la integridad de los archivos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansim-f1k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — enlace directo no disponible en la información proporcionada.
