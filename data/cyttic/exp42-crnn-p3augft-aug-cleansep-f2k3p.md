# cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p

## Resumen

exp42-crnn-p3augft-aug-cleansep-f2k3p es un modelo OCR especializado en reconocimiento de texto manuscrito histórico, desarrollado por el usuario cyttic dentro del proyecto experimental exp42. Su función es transcribir líneas de texto de documentos del dataset Pinkas, un corpus de manuscritos hebreos históricos anotados a nivel de línea. El modelo resuelve la transcripción de líneas de manuscritos mediante una arquitectura CRNN con decodificación CTC, ajustado finamente desde un checkpoint previo del mismo autor orientado a glifos Pinkas.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado y con metadatos mínimos. Aun así, documenta un flujo experimental concreto de ajuste fino y evaluación sobre páginas retenidas del dataset Pinkas, lo que permite reproducir y contextualizar la experimentación.

Ocupa aproximadamente 5,33 millones de parámetros totales almacenados en safetensors, con licencia MIT, y reporta métricas de error sobre un split de desarrollo (3 páginas, 108 líneas) con CER 0,1463 y WER 0,4749 usando decodificación greedy y contraste estirado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (rede neuronal convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR de líneas, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dato no declarado; el corpus Pinkas es de manuscritos hebreos históricos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con cabeza de salida CTC, un diseño clásico para reconocimiento de texto en imagen en el que la fase convolucional extrae características visuales de la línea manuscrita y la fase recurrente modela la secuencia antes de la decodificación CTC, que alinea la predicción con la transcripción sin necesidad de segmentación por carácter. El identificador del experimento indica un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k`, con semilla 42, sobre 83 líneas reales de Pinkas distribuidas en 3 páginas de adaptación.

El entrenamiento incorpora aumentación de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`) con A1 rotation fold 2. Las páginas retenidas del split son pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1. El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con contraste estirado y decodificación greedy. No se indica el número total de tokens ni la composición detallada del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO, algo ajeno por otro lado a un modelo de OCR.

## Capacidades

- Reconocimiento de texto en imagen a nivel de línea (OCR de manuscritos) sobre el dataset Pinkas.
- Decodificación CTC de secuencias visuales sin segmentación previa por carácter.
- Aumentación de datos mediante rotación (A1 rotation fold 2) durante el entrenamiento, lo que aporta robustez frente a inclinaciones moderadas de la línea.
- Evaluación cuantitativa con CER y WER sobre split de desarrollo.
- Salida de predicciones por línea en formato tabular (`dev_predictions.tsv`).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: transcripción automática de líneas del corpus Pinkas, aprovechando su ajuste fino sobre 83 líneas reales de 3 páginas de adaptación del propio dataset.
- Línea base de experimentación en OCR histórico: sirve como checkpoint de referencia (CER 0,1463 y WER 0,4749 en dev) para comparar variantes de aumentación, como el fold de rotación A1 empleado aquí.
- Ajuste fino incremental sobre nuevos dominios documentales: al ser un modelo CRNN pequeño (5,33 M de parámetros) y con licencia MIT, se puede reentrenar con un subconjunto reducido de líneas nuevas en hardware modesto.
- Integración en pipelines de transcripción archivística: la salida CTC y el volcado de predicciones en TSV facilitan la incorporación a flujos de revisión humana línea a línea.
- Prototipado de lectura de documentos con contraste variable: la evaluación con contraste estirado indica tolerancia a variaciones de nivel de contraste en la imagen de entrada.
- Investigación académica sobre reconocimiento de escritura histórica: permite reproducir el protocolo del experimento exp42 (páginas retenidas concretas, semilla 42, aumentación documentada) en estudios comparativos.
- Componente de lectura en proyectos de preservación digital con idiosincrasias de página similares a Pinkas, siempre que se valide la degradación en páginas fuera del split.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los del split de desarrollo del propio experimento (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0,1463 |
| Dev (3 paginas, 108 lineas) | WER | 0,4749 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 M de parámetros el peso en precisión de 32 bits ronda los 21 MB, por lo que en la práctica cabría en cualquier GPU consumer, si bien no hay cifras de latencia ni de memoria pico documentadas.
- GPU recomendadas: no disponible; por tamaño de parámetros, una RTX 4090 sobrada, y modelos inferiores también serían viables, pero sin datos de throughput no se puede confirmar.
- Cabe en GPU consumer: previsiblemente sí, dado el número de parámetros, aunque no está documentado.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, herramientas además orientadas a modelos de lenguaje más que a OCR CRNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleansep-f2k3p | 5.329.926 | no disponible (OCR de líneas) | 0,1463 (dev, 108 líneas) | MIT | Hugging Face, 0 descargas |
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Checkpoint base citado en la model card |
| Otros OCR CRNN CTC para Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la búsqueda web proporcionada.

## Limitaciones y advertencias

- Artefacto experimental con 0 descargas y 0 likes; no hay evidencia de validación en producción.
- Los glifos y el dominio están restringidos al corpus Pinkas (manuscritos hebreos históricos); el rendimiento fuera de ese dominio no está documentado.
- El ajuste fino se realizó sobre solo 83 líneas reales de 3 páginas de adaptación, lo que limita la generalización y aumenta el riesgo de sobreajuste a esas páginas.
- El WER de 0,4749 en dev es elevado para transcripción fiel; debe contemplarse revisión humana.
- El CER/WER reportado corresponde a decodificación greedy y contraste estirado; otras configuraciones de inferencia no están evaluadas.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero la decodificación CTC puede producir inserciones o sustituciones de caracteres, especialmente con escritura degradada.
- Sesgos: no documentados; el corpus fuente (Rabaev, Kurar Barakat, El-Sana) puede no representar cronologías, manos ni estados de conservación distintos.
- Licencia MIT en el modelo, pero el dataset Pinkas se distribuye con CC-BY-4.0 (Zenodo 2019), por lo que el uso debe respetar la atribución del corpus.
- No se declaran idiomas soportados ni pipeline; la integración requiere construir el preprocesado de imagen desde cero.
- El tamaño del repo se reporta como 0.0 GB, lo que puede indicar metadatos incompletos o pesos no subidos correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL concreta no disponible en la información proporcionada.
- Archivos citados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log (ubicados en el repositorio del modelo).
