# cyttic/exp42-crnn-p3ft-aug-pinkasadapt

## Resumen

`exp42-crnn-p3ft-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red convolucional recurrente (CRNN) con capa de salida CTC, desarrollado por el usuario `cyttic` dentro de una línea experimental denominada exp42. Está especializado en la lectura de líneas de manuscritos históricos del corpus Pinkas (registros comunitarios judíos), un dominio de escritura cursiva hebrea antigua con alta variabilidad morfológica y de tinta.

El modelo se obtiene por ajuste fino (*finetune*) a partir del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con semilla 42 y ampliación de datos activada (`exp42_pinkas/pinkas_augment.py`), sobre 564 líneas reales procedentes de 18 páginas del corpus Pinkas. Con solo 5,33 millones de parámetros totales es un modelo compacto orientado a transcripción de líneas individuales, no a generación de texto libre ni a tareas conversacionales.

Su relevancia es acotada pero concreta: demuestra que un CRNN pequeño puede adaptarse con pocos cientos de líneas reales a un dominio histórico específico y alcanzar un CER de 0,0971 en un conjunto de desarrollo de tres páginas. No es un modelo de propósito general: no tiene ventana de contexto lingüística, no soporta tool calling y su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de transcripción de líneas, no de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imagen a nivel de línea: extracción de características mediante capas convolucionales, modelado secuencial con capas recurrentes y salida por *Connectionist Temporal Classification*, que permite alinear secuencias de imagen y de caracteres sin segmentación previa. El checkpoint deriva de un ajuste fino sobre `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con semilla 42, y se ha entrenado con ampliación de datos activada según el script `exp42_pinkas/pinkas_augment.py`.

El conjunto de ajuste consta de 564 líneas reales extraídas de 18 páginas del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC BY-4.0). No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO; en un modelo CTC de transcripción estas técnicas no son de aplicación habitual. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de líneas de escritura manuscrita histórica (reconocimiento de texto en imagen a nivel de línea).
- Decodificación greedy extremo a extremo con alineamiento CTC, sin necesidad de segmentar palabras o caracteres.
- Reconocimiento robusto a variaciones de tinta y contraste: el conjunto de desarrollo se evaluó con líneas sometidas a estiramiento de contraste.
- Adaptación de dominio mediante ajuste fino con 564 líneas reales y ampliación de datos.
- Salida de predicciones por línea en formato tabular (`dev_predictions.tsv` en el repositorio).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión general (más allá del OCR), audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas de registros manuscritos del corpus Pinkas y permite convertir digitalizaciones en texto indexable, aprovechando su ajuste específico a este dominio de escritura cursiva.
- Proyectos de humanidades digitales con presupuesto de cómputo mínimo: con 5,33 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para instituciones sin infraestructura de inferencia dedicada.
- Reconstrucción de índices y catálogos: las predicciones por línea (`dev_predictions.tsv`) pueden alimentar pipelines de búsqueda y catalogación sobre fondos manuscritos.
- Evaluación comparativa de métodos de OCR histórico: el modelo sirve como línea base reproducible (semilla 42, conjunto de desarrollo de 3 páginas y 108 líneas) frente a modelos CRNN de mayor tamaño o enfoques basados en transformers.
- Investigación en adaptación de dominio con pocos datos: el caso de 564 líneas reales más aumento de datos es un ejemplo práctico para estudiar estrategias de ajuste fino en escrituras históricas.
- Filtrado o preanotación en procesos de transcripción humana: las predicciones pueden servir como borrador para un corrector humano, reduciendo el trabajo de tecleado en corpus de similar dominio.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) | CER | 0,0971 |
| Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) | WER | 0,3298 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 5,33 millones de parámetros en precisión de 32 bits el peso del modelo ronda los 21 MB, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU comercial; la VRAM real dependerá del tamaño de la imagen de entrada y del batch.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer (GTX 1080, RTX 3060, RTX 4090) o incluso CPU es suficiente para lotes pequeños.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se ha verificado en la información disponible.
- Opciones de despliegue: no documentadas. El formato `safetensors` sugiere carga mediante PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y estos motores no son aplicables a una CRNN CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. El propio autor referencia como punto de partida el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, pero no se han publicado en esta ficha métricas de ese modelo ni de alternativas CRNN/transformers para el mismo corpus, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-aug-pinkasadapt` | 5,33 M | No aplica | 0,0971 | CC BY-NC-SA 4.0 | Hugging Face (cyttic) |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` | No disponible | No aplica | No disponible | No disponible | Hugging Face (cyttic) |
| Otras alternativas CRNN/OCR histórico | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatorio compartir bajo la misma licencia las obras derivadas; además exige atribución.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas), por lo que el CER de 0,0971 tiene una incertidumbre alta y no garantiza el rendimiento en otras páginas, escribas o fondos documentales.
- El WER de 0,3298 indica que, aunque la tasa de error por carácter es moderada, una de cada tres palabras contiene algún error; requiere revisión humana en aplicaciones de transcripción final.
- Modelo especializado en una única tradición manuscrita (Pinkas); no se documenta generalización a otras escrituras, idiomas o tipos de documento.
- Al ser una CRNN CTC de línea, no procesa páginas completas ni mantiene contexto entre líneas; cualquier aplicación de documento completo requiere un detector de líneas externo.
- Riesgo de alucinación de caracteres en zonas degradadas o de bajo contraste, propio de los sistemas CTC sin modelo de lenguaje de corrección.
- No se documentan sesgos conocidos ni idiomas soportados, lo que impide evaluar su comportamiento fuera del dominio de entrenamiento.
- Con 0 descargas y 0 likes en el momento de la consulta, el modelo no cuenta con validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Corpus Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC BY-4.0); no se proporciona URL directa en la información disponible.
