# cyttic/exp42-crnn-p3augft-aug-f0k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos denominada "exp42" o "Pinkas pilot", orientada al reconocimiento de texto manuscrito histórico del corpus Pinkas. Se trata de un ajuste fino (fine-tuning) realizado a partir de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, con semilla 44 y entrenado sobre 108 líneas reales de 3 páginas de adaptación del conjunto Pinkas.

El modelo no es de propósito general: es un lector especializado de líneas manuscritas que predice transcripciones mediante CTC. Su relevancia es metodológica, ya que documenta un experimento reproducible de adaptación de dominio con aumento de datos (rotación, "A1 rotation fold 0") y páginas retenidas explícitamente (por ejemplo, `pinkas:Page 127_1`, `pinkas:Page 122_2` y otras cuatro), lo que permite auditar el rendimiento en un subconjunto dev de 3 páginas y 108 líneas con un CER de 0,1589 y un WER de 0,5163 en decodificación greedy sobre imágenes con contraste estirado.

El repositorio tiene 5.329.926 parámetros en pesos (`safetensors`) y un tamaño de repositorio que el Hub reporta como 0.0 GB. La licencia es CC-BY-NC-SA-4.0, por lo que restringe el uso comercial. La información pública disponible es escasa: no se declaran idiomas soportados, pipeline, ni benchmarks más allá de las métricas dev citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (tarea de OCR sobre manuscrito historico; sin lista declarada) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (fichero `model.safetensors`), acompaÃ±ado de `results.json`, `dev_predictions.tsv` y log de entrenamiento |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader", es decir, una red convolucional recurrente que extrae características espaciales de cada línea de imagen y las procesa secuencialmente para emitir una secuencia de caracteres mediante la función de pérdida y decodificación CTC. Los 5.329.926 parámetros indican un modelo compacto, apto para inferencia en CPU o GPU de gama baja, aunque no se documenta el detalle de capas, dimensión del estado recurrente ni vocabulario.

El entrenamiento es un fine-tuning de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` con semilla 44, sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, "A1 rotation fold 0"). Se retuvieron seis páginas fuera del entrenamiento (`pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2`, `pinkas:Page 116_1`). No se mencionan RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con una tarea de reconocimiento supervisado. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas (transcripción secuencia a secuencia).
- Decodificación greedy con CTC, tal y como se indica en la evaluación dev.
- Funcionamiento con imágenes preprocesadas con estirado de contraste, condición usada en la evaluación declarada.
- Robustez parcial a variaciones geométricas gracias al aumento de datos con rotación ("A1 rotation fold 0").
- Salida de predicciones en formato tabular (`dev_predictions.tsv`) para inspección y comparación.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de pensamiento.
- No hay soporte declarado de function calling ni de conversación multiturno.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo transcribe líneas de documentos del corpus Pinkas, un tipo de material de archivo con caligrafía histórica que los OCR comerciales suelen fallar. Su entrenamiento específico en 108 líneas de adaptación lo hace adecuado para este dominio acotado.
- Evaluación de pipelines de preprocesado: al estar asociado a imágenes con contraste estirado y a un conjunto dev fijo de 3 páginas, sirve como referencia reproducible para medir el impacto de cambios en binarización, recorte de líneas o normalización.
- Investigación en aumento de datos para HTR (handwritten text recognition): el modelo documenta una configuración concreta (rotación fold 0, semilla 44) que puede replicarse para estudiar la varianza entre semillas y el efecto del aumento.
- Línea base en proyectos de reconocimiento de manuscrito: con 5,3 millones de parámetros, es un punto de partida ligero para comparar frente a modelos transformer de OCR antes de invertir en modelos mayores.
- Extracción de texto en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en CPU o en GPU consumer para procesar lotes de líneas sin infraestructura dedicada.
- Auditoría de calidad de anotaciones: comparando `dev_predictions.tsv` con las transcripciones de referencia se pueden localizar líneas mal etiquetadas o casos sistemáticos de error (CER 0,1589, WER 0,5163 en dev).
- Prototipado académico de adaptación de dominio: el ajuste fino desde un modelo preentrenado (`p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`) con solo 108 líneas ilustra el coste mínimo de adaptación a un nuevo lote de páginas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,1589 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,5163 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las dos métricas anteriores son las únicas declaradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 21 MB solo para pesos (5,33 M de parámetros), más el estado de activaciones, que depende de la longitud de la línea y del tamaño de la imagen de entrada; no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato `safetensors` sugiere carga con PyTorch o con la librería de inferencia del autor (no especificada). No hay pipeline declarado en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-f0k3p-seed44` | 5,33 M | no aplica (OCR de lineas) | CER 0,1589 / WER 0,5163 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` (modelo base del fine-tuning) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Otros modelos CRNN/HTR de la serie exp42 de `cyttic` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas (por ejemplo, modelos transformer de HTR) en parámetros, contexto o rendimiento; se indica "no disponible".

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin permiso adicional.
- Ámbito muy restringido: entrenado sobre 108 líneas de 3 páginas del corpus Pinkas; no hay evidencia de generalización a otras caligrafías, idiomas o dominios.
- Métricas dev limitadas: CER 0,1589 y WER 0,5163 sobre solo 3 páginas; el WER superior a 0,5 indica que aproximadamente la mitad de las palabras se transcriben con algún error en ese conjunto.
- Dependencia del preprocesado: la evaluación se realizó con imágenes de contraste estirado y decodificación greedy; otros preprocesados o decodificadores pueden degradar el rendimiento.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres: en OCR con CTC es esperable que aparezcan caracteres espurios o saltos de línea mal segmentados, especialmente en líneas degradadas.
- Idiomas no declarados en el Hub: no se especifica el conjunto de caracteres ni el idioma de las transcripciones, lo que dificulta su integración en pipelines multilingües.
- Sesgos: no se documentan análisis de sesgo; el modelo refleja exclusivamente la distribución del corpus Pinkas y de las páginas de adaptación.
- Despliegue no estandarizado: no hay pipeline declarado, ni ficha de uso, ni scripts de inferencia en la información proporcionada; el integrador debe reconstruir el preprocesado a partir de `exp42_pinkas/pinkas_augment.py` y del log de entrenamiento.
- Tamaño de repositorio reportado como 0.0 GB en el Hub, lo que puede indicar metadatos incompletos o pesos no contabilizados; conviene verificar la descarga real de `model.safetensors`.
- Sin soporte de tool calling, agentes ni conversación: no debe emplearse como modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-seed44
- Modelo base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información disponible.
