# afourtassi/ChildCG-grammaticality-context-free

## Resumen

ChildCG-grammaticality-context-free es un clasificador de texto en inglés que determina si una emisión infantil (utterance) es gramatical, ambigua o ungramatical, evaluando únicamente el texto de esa emisión sin atender al contexto conversacional previo. Lo desarrolla Abdellah Fourtassi y colaboradores, y se obtiene mediante fine-tuning de microsoft/deberta-v3-large sobre las anotaciones manuales de gramaticalidad del corpus CHILDES en inglés descritas en Nikolaus et al. (2024). El modelo resuelve una tarea específica del ámbito de adquisición del lenguaje: la evaluación automática de la corrección gramatical de producciones de niños de entre 2 y 5 años.

La relevancia del modelo radica en su carácter especializado: no es un modelo generativo, sino un clasificador de tres clases (grammatical, ambiguous, ungrammatical) entrenado sobre 4.200 emisiones anotadas manualmente por tres anotadores, con un acuerdo inter-anotador de 0,76 (alfa ordinal de Krippendorff) sobre las últimas 1.800 emisiones. Su arquitectura es DeBERTa-v3-large, con 435.064.835 parámetros totales y un límite de entrada de 128 tokens, incluyendo el marcador de hablante y los tokens especiales del tokenizador.

Existe una variante complementaria, ChildCG contextual, que incorpora los turnos previos de la conversación (por ejemplo, la pregunta del cuidador) al puntuar la respuesta del niño. Esta ficha se centra en la versión context-free, que evalúa la emisión de forma aislada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (transformer encoder, fine-tuning para clasificación de texto) |
| Parámetros totales | 435.064.835 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (incluye marcador de hablante y tokens especiales) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible en los metadatos; el modelo base DeBERTa se distribuye bajo MIT (aviso en `UPSTREAM-LICENSE`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-large, un transformer encoder con atención desacoplada (disentangled attention) entre contenido y posición, y lo fine-tunea como clasificador de tres clases para la tarea de gramaticalidad. La entrada se limita a 128 tokens e incluye un marcador de hablante junto con los tokens especiales del tokenizador. El checkpoint liberado se entrenó sobre el 90% de los datos (3.780 emisiones) y se validó sobre el 10% restante (420 emisiones), con particiones agrupadas por transcripción para evitar filtración entre train y test. La selección del checkpoint se hizo maximizando la correlación de Pearson (PCC) en validación.

Los datos de entrenamiento son las 4.200 emisiones infantiles anotadas manualmente procedentes de CHILDES en inglés, correspondientes a niños de 2 a 5 años. Las etiquetas se asignaron considerando la conversación precedente: grammatical (2.219) incluye emisiones bien formadas y respuestas cortas gramaticalmente apropiadas en contexto; ungrammatical (1.333) indica al menos un error gramatical; y ambiguous (648) recoge casos cuya gramaticalidad depende de información no disponible en la transcripción (gestos, recitaciones, etc.). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificación de gramaticalidad de emisiones infantiles en inglés en tres clases: grammatical, ambiguous y ungrammatical.
- Evaluación sin contexto: puntúa solo el texto de la emisión objetivo, ignorando los turnos anteriores.
- Salida con etiqueta predicha y puntuación para cada una de las tres clases.
- Diseñado específicamente para el dominio de habla infantil (edades 2 a 5) y transcripciones CHILDES.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidades multilingües: no; solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en adquisición del lenguaje: puntuar automáticamente grandes volúmenes de emisiones infantiles de CHILDES para estudiar la evolución de la corrección gramatical por edad, sin depender de anotación manual costosa.
- Anotación asistida de corpus: pre-etiquetar transcripciones nuevas con las tres clases y revisar manualmente solo los casos de baja confianza o marcados como ambiguos, reduciendo el esfuerzo de anotación.
- Control de calidad de transcripciones: detectar emisiones mal transcritas o mal segmentadas comparando la predicción del modelo con la etiqueta existente en el corpus.
- Estudios longitudinales: procesar por lotes las transcripciones de un mismo niño a lo largo del tiempo para medir la trayectoria de gramaticalidad con una métrica consistente y reproducible.
- Evaluación de sistemas de corrección gramatical en dominio infantil: usar el clasificador como referencia para medir si una herramienta de corrección detecta errores en habla infantil, un dominio distinto del texto adulto estándar.
- Filtrado de datos para entrenamiento de modelos lingüísticos infantiles: separar emisiones gramaticales de ungramaticales antes de construir conjuntos de datos para modelos orientados a población infantil.
- Docencia y demostraciones: ejecutar el ejemplo en Google Colab para ilustrar cómo un clasificador basado en DeBERTa-v3 aborda una tarea lingüística fina con pocos datos anotados.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Pearson correlation (PCC) |
|---|---:|---:|
| Evaluación de cinco folds (media sobre folds de test retenidos) | 73,95% | 0,6473 |
| Checkpoint liberado (split de validación) | 73,81% | 0,7212 |
| Acuerdo inter-anotador humano con contexto conversacional | 80% | 0,76 |

Los valores humanos corresponden a la media de acuerdo por pares entre los tres anotadores, según la Tabla 3 de Nikolaus et al. (2024). El modelo se aproxima al acuerdo humano en accuracy (73,8-74,0% frente a 80%) pero queda por debajo en correlación (0,65-0,72 frente a 0,76).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,7-1,8 GB para los 435 millones de parámetros; en fp16 aproximadamente 0,9-1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es pequeño para su tamaño.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: transformers (versión 4.57.6 indicada en la model card), text-embeddings-inference y endpoints compatibles según los tags; también es viable servir con TGI o con un script Python propio (`predict.py`).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y el límite de 128 tokens, la inferencia por emisión es de milisegundos en GPU moderna, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildCG-grammaticality-context-free | 435 M | 128 tokens | Clasificación de gramaticalidad infantil (3 clases) | no disponible (base MIT) | Hugging Face |
| ChildCG-grammaticality-contextual | no disponible | no disponible | Clasificación de gramaticalidad infantil con contexto conversacional | no disponible | Hugging Face |
| microsoft/deberta-v3-large (base) | 435 M | 512 tokens | Modelo encoder de propósito general | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de gramaticalidad infantil en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo evalúa la emisión de forma aislada; respuestas cortas que son gramaticalmente apropiadas en contexto pueden clasificarse erróneamente si dependen de turnos previos. Para esos casos debe usarse la variante contextual.
- Límite estricto de 128 tokens por entrada, incluyendo marcador de hablante y tokens especiales; emisiones más largas requieren truncado.
- Entrenado exclusivamente con emisiones infantiles en inglés de 2 a 5 años; su rendimiento fuera de ese dominio (texto adulto, otros idiomas, otras edades) no está validado.
- La clase ambiguous recoge casos cuya gramaticalidad depende de información ausente en la transcripción; el modelo puede confundir esta clase con las otras dos.
- El acuerdo con anotadores humanos es aproximado pero no perfecto: la accuracy ronda el 74% frente al 80% humano, por lo que las predicciones no deben tratarse como verdad de referencia sin revisión.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en casos límite.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de la composición del corpus CHILDES (variedad de inglés, contextos de recogida).
- Licencia: los metadatos no especifican licencia del modelo ajustado; el modelo base es MIT, pero el uso comercial del fine-tuning debe verificarse con el autor antes de producción.
- El repositorio tiene pocas descargas (26) y ningún like, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afourtassi/ChildCG-grammaticality-context-free
- Variante contextual: https://huggingface.co/afourtassi/ChildCG-grammaticality-contextual
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Paper de referencia (Nikolaus et al., 2024, LREC-COLING): https://aclanthology.org/2024.lrec-main.164/
- Ejemplo en Google Colab: https://colab.research.google.com/drive/1ze3_JZAw4US2zmdBFFUSJjB1j9b__wJG?usp=sharing
