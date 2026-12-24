# cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44` es un modelo OCR especializado en reconocimiento de texto manuscrito histórico del corpus Pinkas, publicado por el usuario cyttic. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para lectura de líneas manuscritas, afinado a partir del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` con la semilla 44.

El modelo se entrenó con 428 líneas reales del corpus Pinkas repartidas en 12 páginas adaptadas, con aumento de datos activado (rotación A1, fold 0) y páginas de validación cruzada reservadas. Con 5,3 millones de parámetros, es un modelo muy ligero orientado a un dominio muy concreto: la transcripción de manuscritos históricos sefardíes del dataset Pinkas.

Su relevancia es acotada pero clara para proyectos de humanidades digitales y transcripción automática de manuscritos: con un CER de 0,0943 y un WER de 0,3285 en las páginas de desarrollo, ofrece una línea base reproducible para entrenamiento iterativo dentro del experimento exp42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con decodificación CTC, un diseño típico de reconocimiento de texto en imágenes: extracción de características convolucional seguida de modelado secuencial recurrente y una salida CTC que evita la necesidad de alineamientos carácter a carácter. No es un transformer ni un MoE; su cómputo es sustancialmente menor que el de los lectores basados en transformers.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` y se afina con 428 líneas reales del corpus Pinkas distribuidas en 12 páginas adaptadas, usando aumento de datos de tipo rotación (fold A1) habilitado durante el entrenamiento. Se reservan seis páginas como test (127_1, 122_2, 113_2, 121_1, 114_2, 116_1) y tres páginas como dev. No se informa sobre técnicas de RLHF, DPO ni composición detallada del dataset de preentrenamiento original.

## Capacidades

- Reconocimiento óptico de caracteres manuscritos (OCR) a nivel de línea sobre el corpus Pinkas.
- Decodificación greedy CTC de secuencias de texto.
- Entrenamiento y evaluación con aumento de datos (rotación) y validación cruzada por páginas.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo más allá del dominio del dataset Pinkas.
- No se documenta modo de razonamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Transcripción de registros históricos judío-sefardíes: el modelo convierte imágenes de líneas manuscritas del corpus Pinkas en texto transcrito, aprovechando que fue entrenado específicamente sobre esta tipografía y dominio.
- Digitalización de archivos y colecciones de manuscritos: puede integrarse en pipelines de digitalización masiva para pre-transcribir líneas que luego revisan paleógrafos.
- Investigación en humanidades digitales: sirve como línea base reproducible dentro del experimento exp42 para comparar configuraciones de aumento de datos y semillas.
- Control de calidad y evaluación de lectores OCR comparativos: su salida TSV (`dev_predictions.tsv`) y su `results.json` permiten comparar CER/WER frente a otros checkpoints del mismo proyecto.
- Etiquetado asistido para conjuntos de entrenamiento: al ser tan ligero, puede ejecutarse en CPU o GPU modesta para proponer transcripciones iniciales sobre nuevas líneas que después se corrigen.
- Benchmark interno de experimentos de seed y aumentos: la nomenclatura del checkpoint (p3augft, aug, f0k12p, seed44) indica que el modelo está pensado como una ejecución concreta de una batería experimental, útil para análisis de varianza entre semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para métricas generales (MMLU, HumanEval, GSM8K, etc.). Los únicos resultados reportados por el autor son:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.0943 | Dev (3 paginas, 108 lineas) |
| WER (greedy) | 0.3285 | Dev (3 paginas, 108 lineas) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB a unos cientos de MB dado el tamaño de 5,3 millones de parámetros en safetensors.
- GPU recomendadas: cualquier GPU consumer es suficiente; también puede ejecutarse en CPU sin problema.
- Cabe holgadamente en consumer GPU (RTX 4090, RTX 3060, GTX 1650, etc.) y en dispositivos integrados.
- Opciones de despliegue: PyTorch con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM generativo).
- Latencia y throughput: no disponible en la información proporcionada; por arquitectura CRNN se espera un coste por línea muy reducido en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44 | 5.329.926 | no disponible | CER 0.0943 / WER 0.3285 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros lectores OCR manuscrito generalistas (p. ej. Kraken, TrOCR) | no disponible | no disponible | no disponible en esta ficha | variadas | no disponible |

No se han identificado modelos comparables con datos suficientes en la información proporcionada para una comparativa cuantitativa detallada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo está entrenado sobre un único corpus (Pinkas) y probablemente generaliza mal fuera de ese dominio.
- Riesgo de alucinación: al ser un modelo CTC sobre líneas, no "genera" texto libre, pero puede producir transcripciones incorrectas en zonas dañadas o tipografías distintas a las entrenadas.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados en los metadatos; el texto es manuscrito histórico, no se documentan capacidades multilingües.
- Restricciones de licencia para uso comercial: cc-by-nc-sa-4.0 prohíbe uso comercial y exige compartir bajo la misma licencia las obras derivadas; es un punto crítico para cualquier despliegue en producción.
- Caveats para producción: el modelo fue afinado con una única semilla (44) y 428 líneas; la métrica dev (CER 0.0943) proviene de 3 páginas con contraste estirado y decodificación greedy, por lo que el rendimiento en condiciones reales puede degradarse. Las páginas de test (6 páginas reservadas) no tienen métrica publicada en la tarjeta, por lo que el resultado real de generalización no está cuantificado.
- Uso previsto: el propio autor lo enmarca como una ejecución experimental ("Pinkas pilot (exp42)"), no como un modelo final listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información proporcionada.
