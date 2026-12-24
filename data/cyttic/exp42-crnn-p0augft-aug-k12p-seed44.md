# cyttic/exp42-crnn-p0augft-aug-k12p-seed44

## Resumen

`exp42-crnn-p0augft-aug-k12p-seed44` es un modelo CRNN (red neuronal convolucional recurrente) con salida CTC para lectura de texto manuscrito, desarrollado por el usuario `cyttic` dentro del proyecto experimental "Pinkas pilot (exp42)". El modelo está especializado en el reconocimiento óptico de escritura manuscrita histórica sobre el corpus Pinkas (registros de la comunidad judía de la región de Bohemia y Moravia, según la descripción de los datos de origen), y se presenta como un ajuste fino del modelo previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 44 y 326 líneas reales de 12 páginas adaptadas.

A diferencia de los LLM generalistas, este modelo no es un transformer de lenguaje: es un lector OCR de un solo propósito con 5.329.926 parámetros en pesos y un tamaño de repositorio mínimo (0,0 GB), lo que sugiere un artefacto de investigación ligero y desplegable en entornos modestos. Su relevancia radica en que documenta un pipeline de mejora iterativa (data augmentation en entrenamiento + adaptación sobre datos reales del dominio) y publica métricas de evaluación explícitas: CER 0,1213 y WER 0,4058 sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy).

El proyecto se enmarca en la línea de trabajo de digitalización de manuscritos históricos, donde los modelos CRNN clásicos siguen siendo competitivos frente a enfoques basados en atención por su bajo coste computacional y por su eficacia con datasets pequeños. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que sitúa al modelo en el ámbito de la investigación académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 (metadatos de pesos en el Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de secuencia textual; la longitud depende de la altura de la imagen de entrada) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | no disponibles (el dominio de entrenamiento es manuscrito histórico del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (artefactos adicionales: results.json, dev_predictions.tsv, train log) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN clásica para reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características visuales de la línea de texto y una capa recurrente modela la secuencia, con salida CTC que evita la necesidad de segmentación a nivel de carácter. No hay información detallada en la model card sobre el número de capas, el tipo de recurencia (LSTM/GRU), las dimensiones de los canales ni la resolución de entrada.

El entrenamiento parte del modelo `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y lo ajusta (finetune) con 326 líneas reales extraídas de 12 páginas adaptadas del corpus Pinkas, usando la semilla 44. Durante el entrenamiento se aplicó augmentation definida en el script `exp42_pinkas/pinkas_augment.py`, del que no se detallan las transformaciones concretas. La evaluación sobre desarrollo emplea 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR de línea, no de página completa).
- Salida a nivel de secuencia mediante decodificación CTC (sin segmentación explícita de caracteres).
- Adaptación específica al dominio de manuscritos históricos del corpus Pinkas.
- Evaluación integrada en el repositorio (results.json, dev_predictions.tsv) para reproducir métricas CER y WER.
- No dispone de generación de texto libre, razonamiento, tool calling, capacidades multimodales ni multilingüismo documentado.

## Casos de uso

- Digitalización de libros de registro históricos: el modelo puede transcribir línea a línea las páginas escaneadas de libros de la comunidad (Pinkas) para construir índices de búsqueda, aprovechando su ajuste fino sobre 326 líneas reales del propio dominio.
- Pipeline de transcripción asistida en archivos: como lector de línea, se encadena tras un detector de líneas (p. ej. basado en proyecciones horizontales) para producir transcripciones preliminares que un humanista revisa, reduciendo el coste frente a la transcripción manual.
- Investigación en reconocimiento de escritura histórica: servir como punto de partida reproducible (semilla 44, logs y predicciones publicadas) para experimentos de comparación de estrategias de data augmentation.
- Generación de datasets etiquetados: usar el modelo en modo semi-automático para pre-etiquetar nuevas líneas y filtrar por confianza antes de reentrenar, acelerando la anotación.
- Búsqueda de antepasados o nombres en fondos documentales: transcribir patrones de nombres y fechas en registros manuscritos para búsqueda por palabra clave sobre un corpus indexado.
- Despliegue en entornos con recursos limitados: con 5,3 M de parámetros y pesos safetensors, el modelo puede ejecutarse en CPU en entornos de archivo o laboratorio sin GPU dedicada.
- Evaluación comparativa de OCR histórico: emplear el modelo como baseline CNN-RNN frente a lectores basados en transformers entrenados con más datos, midiendo CER/WER en páginas del mismo corpus.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / condiciones |
|---|---|---|
| CER | 0,1213 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0,4058 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; este modelo no es un LLM y sus métricas relevantes son CER/WER sobre el corpus Pinkas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; con 5,3 M de parámetros y pesos safetensors, la huella de memoria es muy reducida (el tamaño del repo figura como 0,0 GB).
- GPU recomendadas: cualquier GPU consumer con unos pocos cientos de MB de VRAM es suficiente; no se indican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) y también en CPU.
- Opciones de despliegue: no se documentan exportaciones a ONNX, TorchScript ni formatos GGUF/llama.cpp; el artefacto es un `model.safetensors` que requiere el código de inferencia del proyecto (no publicado en la model card). vLLM, Ollama y TGI no son aplicables a un CRNN CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-k12p-seed44` | CRNN + CTC | 5,3 M | Línea de imagen | CC BY-NC-SA 4.0 | HF Hub (0 descargas) |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | CRNN + CTC (modelo base del finetune) | no disponible | Línea de imagen | no disponible en la información | HF Hub (citado como origen) |
| TrOCR (Microsoft) | Transformer encoder-decoder | 62 M (base) / 334 M (large) | Línea de imagen | MIT / model card de Hugging Face | HF Hub |
| Kraken / modelos HTR especializados | CNN-recurrente o transformer | variable | Línea/página | diversa (MIT/GPL según modelo) | Repositorios académicos |

La comparativa con TrOCR y modelos HTR de Kraken se ofrece como referencia de categoría; los datos concretos de rendimiento de esas alternativas no están en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no apta para productos comerciales.
- El modelo está ajustado a un dominio muy concreto (manuscritos Pinkas, 326 líneas de 12 páginas) y no se dispone de evaluación fuera de ese dominio; el rendimiento en otros manuscritos o impresos es desconocido.
- CER 0,1213 y WER 0,4058 sobre solo 108 líneas: la muestra de desarrollo es pequeña y los resultados tienen alta incertidumbre; el WER superior al 40 % limita su uso directo sin revisión humana.
- Riesgo de alucinación en OCR: los modelos CTC pueden sustituir caracteres o palabras plausibles por otras incorrectas sin señal fiable de confianza; advertencia especialmente relevante en datos históricos (nombres propios, fechas, cifras).
- La model card no documenta sesgos, composición lingüística ni comportamiento con caligrafías distintas de las del dataset; los idiomas soportados figuran como "no disponibles".
- No se publica el código de inferencia ni el preprocesador (el script de augmentation solo se nombra); reproducir el pipeline requiere reconstruir el código a partir de los artefactos del repo.
- El repositorio figura con 0,0 GB y 0 descargas: es un artefacto de investigación no validado por la comunidad.
- Los datos originales proceden del Pinkas Dataset (Zenodo 2019, CC-BY-4.0) según la model card; verificar los términos de recuperación para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p-seed44
- Modelo base citado (finetune): https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (referenciado en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL concreta no disponible en la información proporcionada.
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
