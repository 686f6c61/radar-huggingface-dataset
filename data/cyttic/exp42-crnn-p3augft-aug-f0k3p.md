# cyttic/exp42-crnn-p3augft-aug-f0k3p

## Resumen

`exp42-crnn-p3augft-aug-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) desarrollado por el usuario `cyttic` dentro de una serie experimental denominada "exp42" o "Pinkas pilot". Se trata de una red neuronal convolucional recurrente (CRNN) con cabeza CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas. El modelo se obtiene mediante fine-tuning del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` con semilla 42 y 108 líneas reales procedentes de tres páginas de adaptación del dataset Pinkas.

Con 5.329.926 parámetros, es un modelo ligero orientado a inferencia sobre líneas manuscritas segmentadas, no a generación de texto libre. Su relevancia radica en que documenta un flujo completo de adaptación de dominio con aumento de datos activado (`pinkas_augment.py`) y una partición estricta de páginas held-out, lo que permite reproducir y auditar el rendimiento sobre un subconjunto concreto del corpus. En el conjunto de desarrollo de tres páginas (108 líneas, contraste estirado, decodificación greedy) reporta un CER de 0,1543 y un WER de 0,4950.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia por línea, sin ventana de contexto tipo LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita del corpus Pinkas; no se declara idioma) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor convolucional procesa la imagen de la línea manuscrita y una capa recurrente modela la secuencia resultante, sobre la que se aplica una pérdida CTC para alinear transcripción e imagen sin segmentación a nivel de carácter. Esta combinación es el estándar en HTR de líneas y resulta adecuada para escritura cursiva o semicursiva como la del corpus Pinkas.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` y aplica fine-tuning con semilla 42 sobre 108 líneas reales extraídas de tres páginas de adaptación. El aumento de datos en tiempo de entrenamiento está activado mediante `exp42_pinkas/pinkas_augment.py`, con "A1 rotation fold 0". Se define una partición held-out de seis páginas (`pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2`, `pinkas:Page 116_1`) y un conjunto de desarrollo de tres páginas (108 líneas) evaluado con contraste estirado y decodificación greedy. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset base ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR/HCR) sobre imágenes de líneas segmentadas.
- Transcripción con alineamiento CTC, lo que permite emitir secuencias de caracteres de longitud variable sin segmentación previa.
- Adaptación de dominio mediante fine-tuning sobre un subconjunto específico del corpus Pinkas (108 líneas reales de tres páginas).
- Robustez frente a variaciones geométricas gracias al aumento de datos con rotación (A1 rotation fold 0).
- Evaluación reproducible con partición de páginas held-out explícitamente declarada.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking, audio ni multilingüismo.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas segmentadas del corpus Pinkas, lo que permite convertir documentos manuscritos en texto plano para su posterior indexación y búsqueda.
- Pipelines de HTR en archivos y bibliotecas: integrado tras un segmentador de líneas, el CRNN con CTC produce transcripciones línea a línea con un CER de 0,1543 en el conjunto de desarrollo, adecuado para revisión humana posterior.
- Adaptación rápida a un nuevo escriba o documento: el flujo de fine-tuning con 108 líneas reales y aumento de datos sirve como plantilla para adaptar el modelo a una colección concreta con esfuerzo de anotación reducido.
- Investigación en reconocimiento de escritura cursiva: el checkpoint y sus artefactos (`results.json`, `dev_predictions.tsv`, log de entrenamiento) permiten reproducir experimentos y comparar variantes de aumento de datos.
- Evaluación comparativa de arquitecturas CRNN: al ser un modelo de 5,3 M de parámetros, es viable como línea base ligera frente a modelos mayores en tareas de HTR de líneas.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite inferencia en CPU o en GPU de gama baja para pruebas de concepto de transcripción manuscrita.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1543 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,4950 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el peso en precisión completa ronda los 21 MB (FP32) o unos 11 MB en FP16, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM es suficiente; no se documentan requisitos específicos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, con amplio margen, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN con CTC, el despliegue habitual sería mediante PyTorch o un runtime de inferencia de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, los CRNN con CTC para HTR de líneas son la familia estándar frente a la que se situaría este checkpoint, pero no se han aportado métricas de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k3p | 5.329.926 | no disponible | CER 0,1543 / WER 0,4950 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas CRNN/HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir igual, además de atribución; no es apta para productos comerciales sin autorización.
- Sesgo de dominio: entrenado y ajustado sobre el corpus Pinkas (manuscrito histórico), por lo que su rendimiento fuera de ese dominio no está garantizado.
- Riesgo de error de transcripción: el WER de 0,4950 en desarrollo indica que aproximadamente la mitad de las palabras contienen algún error; requiere revisión humana en producción.
- Evaluación limitada: las métricas proceden de solo tres páginas (108 líneas) con contraste estirado y decodificación greedy, lo que reduce la generalidad de los resultados.
- Sin información de idioma declarada: no se especifica el idioma ni el alfabeto soportado más allá del corpus Pinkas.
- Sin pipeline declarado en el Hub: no se indica la tarea (`pipeline`) asociada, lo que complica el uso directo con `transformers`.
- Repositorio con tamaño de 0,0 GB reportado y 0 descargas: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documentan cuantizaciones ni formatos alternativos, por lo que el despliegue queda ligado al formato safetensors y a un runtime compatible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
