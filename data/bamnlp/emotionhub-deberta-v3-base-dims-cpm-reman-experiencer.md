# bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-cpm-reman-experiencer` es un clasificador de texto multietiqueta especializado en el análisis de dimensiones emocionales según el modelo de componentes del proceso emocional (CPM, por sus siglas en inglés). Lo desarrolla el grupo de investigación bamnlp y se distribuye a través de la plataforma EmotionHub (emotionanalysis.de). Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base`, que cuenta con 184.422.913 parámetros, y está entrenado exclusivamente sobre el corpus CPM-REMAN en su variante "experiencer", descrito en Casel, Heindl y Klinger (2021).

El modelo resuelve una tarea concreta: dado un texto en inglés, estimar la probabilidad de cinco componentes emocionales (cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo), devolviendo valores continuos en el rango 0..1. Es relevante para investigadores que necesitan descomponer una emoción en sus dimensiones constituyentes en lugar de clasificarla en una categoría discreta (alegría, miedo, ira, etc.). Su arquitectura sigue el esquema DeBERTa-v2 con atención desacoplada, y la longitud de contexto operativa en el ejemplo de uso es de 256 tokens.

Se trata de un modelo de nicho, con muy pocas descargas (18 en el momento de la consulta), orientado a la investigación académica más que a producción. La licencia CC BY 4.0 permite uso comercial con atribución, pero el entrenamiento sobre un único corpus limita su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder con atención desacoplada), ajustado como clasificador multietiqueta |
| Parametros totales | 184.422.913 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (en el ejemplo de uso; el máximo del modelo base es 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezas de clasificación en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v2 con atención desacoplada y embeddings relativos de posición. Sobre la representación del primer token (último estado oculto, índice 0) se aplican pequeñas cabezas de salida independientes por tarea, cada una compuesta por `Dropout(0.1) → Linear(hidden, hidden) → Tanh → Dropout(0.1) → Linear(hidden, n_dims)`, seguida de una sigmoide que produce valores en 0..1. Las cabezas se distribuyen en un fichero separado (`heads.pt`) y los metadatos de las dimensiones en `card.json`.

El entrenamiento se realizó exclusivamente sobre el corpus CPM-REMAN en su variante "experiencer" (seed 13), procedente de Casel, Heindl y Klinger (2021), en formato unificado. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplicable en un clasificador de este tipo). El único dato de validación reportado es una puntuación agregada de 0.622 (Pearson r para dimensiones continuas y macro-F1 para las binarias).

## Capacidades

- Clasificación multietiqueta de dimensiones emocionales: componentes cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo.
- Salida de probabilidades continuas en el rango 0..1 por cada dimensión, lo que permite umbrales ajustables.
- Procesamiento de texto en inglés, incluyendo descripciones de sueños y narrativas personales (el ejemplo de la model card es un sueño).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No tiene capacidades de visión, audio ni modo "thinking".
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en psicología afectiva: descomponer emociones en componentes CPM para estudiar correlaciones entre dimensiones cognitivas y motivacionales en corpus narrativos, aprovechando que el modelo devuelve probabilidades continuas por dimensión.
- Análisis de diarios de sueños: el ejemplo de la model card sugiere su uso para detectar componentes emocionales en relatos oníricos, un dominio con vocabulario y estructura particulares.
- Anotación asistida de corpus: preetiquetar textos con las cinco dimensiones para que anotadores humanos revisen y corrijan, reduciendo el coste de anotación manual en proyectos de lingüística computacional.
- Estudios longitudinales de bienestar: procesar grandes volúmenes de texto personal (blogs, foros) para medir la evolución de componentes emocionales a lo largo del tiempo, con la cautela de que el modelo solo cubre inglés.
- Filtrado de contenido en investigación: identificar textos con alta probabilidad en componentes como expresión motora o sentimiento subjetivo para su posterior revisión cualitativa.
- Reproducción de experimentos académicos: servir como línea base reproducible para comparar con otros modelos de análisis emocional dimensional, dado que se publican los pesos, las cabezas y los metadatos de las dimensiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (Pearson r para dimensiones continuas, macro-F1 para binarias) | 0.622 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB (184 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16: aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20xx, 30xx, 40xx) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con PyTorch (el ejemplo oficial), `text-embeddings-inference` (etiqueta del repo), y potencialmente `vLLM` o `TGI` para clasificación, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer | 184 M | 256 (uso) | Dimensiones CPM (5 componentes) | CC BY 4.0 | Hugging Face |
| `microsoft/deberta-v3-base` (base sin ajustar) | 184 M | 512 | Representaciones generales | MIT | Hugging Face |
| Clasificadores GoEmotions (p. ej. RoBERTa-base ajustado) | ~125 M | 512 | 28 categorías discretas de emoción | MIT / Apache 2.0 (según versión) | Hugging Face |

La comparación con clasificadores de emociones discretas (GoEmotions) es la más directa en cuanto a tarea, aunque el enfoque es distinto: este modelo predice dimensiones continuas del CPM en lugar de categorías. No se dispone de comparativas publicadas con otros modelos de dimensiones CPM en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-REMAN, variante "experiencer"), lo que limita su generalización a otros dominios, géneros o registros.
- Solo admite inglés; cualquier texto en otro idioma producirá predicciones no fiables.
- Riesgo de sesgo: al derivarse de un corpus académico concreto, puede reflejar los sesgos de anotación y de composición de dicho corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser poco calibradas fuera del dominio de entrenamiento.
- La puntuación de validación agregada (0.622) es moderada; conviene validar en el dominio de destino antes de usarlo en producción.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los trabajos del corpus de entrenamiento (Casel, Heindl y Klinger, 2021).
- El uso requiere cargar las cabezas desde `heads.pt` con la lógica exacta del ejemplo; un uso incorrecto de `AutoModelForSequenceClassification` sin las cabezas producirá salidas no válidas.
- No es un modelo generativo ni un agente; no debe emplearse para tareas de razonamiento, código o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus (Casel, Heindl, Klinger, 2021, KONVENS): https://aclanthology.org/2021.konvens-1.5/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#cpm-reman@experiencer
- Portal EmotionHub: https://www.emotionanalysis.de/
