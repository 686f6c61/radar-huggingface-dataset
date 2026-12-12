# MHkhan50/roman-urdu-byt5-small-spelling-normaliser

## Resumen

El roman urdu es la variante del urdu escrita con caracteres latinos, muy extendida en redes sociales, foros y reseñas informales. Carece de ortografía fija: una misma palabra puede aparecer como *khushi*, *khushee* o *khooshi*. Este modelo resuelve precisamente ese problema de normalización ortográfica: recibe una variante y devuelve la forma común aceptada, siempre que esta figure en un lexicón que aporta el usuario.

Se trata de un ajuste fino de `google/byt5-small` (un transformer encoder-decoder de tipo T5 que opera sobre bytes crudos en lugar de tokens subpalabra), con 299.637.760 parámetros. Al trabajar a nivel de byte, ByT5 no necesita un vocabulario específico para roman urdu, lo que simplifica el tratamiento de una ortografía tan irregular. El modelo fue entrenado sobre pares de variantes léxicas del corpus RUWV-NSR y se distribuye con licencia Apache 2.0.

Su relevancia práctica es acotada pero clara: es una pieza de preprocesado para pipelines de NLP en roman urdu (análisis de sentimiento, moderación, búsqueda), no un modelo generativo de propósito general. El autor documenta con rigor sus límites: el resultado depende críticamente del lexicón y del decodificado por haces, y la precisión del haz superior sin filtro léxico es solo del 33-35 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 sobre bytes (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base ByT5-small; la tarea opera palabra a palabra) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ur (roman urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un encoder-decoder con atención completa estándar que tokeniza la entrada como secuencia de bytes UTF-8. Esta decisión evita el problema de vocabulario abierto del roman urdu y permite representar cualquier variante ortográfica sin tokens fuera de vocabulario. La tarea se formula como traducción secuencia a secuencia: variante de entrada → forma común de salida.

El ajuste fino se realizó con AdamW, tasa de aprendizaje 3e-4, tamaño de lote 64, decaimiento lineal con 100 pasos de calentamiento y 8 épocas, conservando el checkpoint con menor pérdida de validación (época 3 para esta partición). El entrenamiento completo cupo en una GPU T4 de Kaggle en unos 17 minutos. Los datos provienen de RUWV-NSR (Roman Urdu Word Variations and Normalized Sentiment Review Dataset, Mendeley Data v5, CC BY 4.0), que no se redistribuye con el modelo. El autor señala que ByT5-base, con el doble de parámetros, no superó de forma significativa a esta versión (0,833 frente a 0,831 de precisión top-1 media con lexicón), por lo que se publicó el modelo pequeño. No se documenta uso de RLHF ni DPO.

## Capacidades

- Normalización ortográfica de palabras sueltas en roman urdu: mapea variantes a la forma común aceptada.
- Decodificado por haces con filtrado léxico: genera varias candidatas y selecciona la primera que pertenece al lexicón del usuario.
- Manejo de vocabulario abierto a nivel de byte, sin necesidad de vocabulario predefinido de roman urdu.
- Funciona como componente de preprocesado dentro de pipelines de NLP, no como generador de texto libre.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al roman urdu; no se documentan otras lenguas.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Preprocesado para análisis de sentimiento en reseñas: normalizar cada palabra antes de pasarla a un clasificador reduce la dispersión léxica y mejora la cobertura de vocabulario en textos informales.
- Moderación de contenido en foros y redes: unificar variantes ortográficas permite que las listas de términos y los filtros léxicos detecten formas alternativas de una misma palabra.
- Búsqueda y recuperación de información: normalizar consultas y documentos a una forma canónica común mejora la coincidencia exacta en índices invertidos sobre corpus de roman urdu.
- Construcción y limpieza de corpus: agrupar variantes de una misma palabra para calcular frecuencias reales y reducir la dimensionalidad del vocabulario en estudios lingüísticos.
- Normalización previa a la traducción automática: entregar al traductor una forma consistente reduce la variabilidad de entrada y facilita la alineación con el léxico del urdu en escritura árabe-persa.
- Etiquetado y anotación asistida: sugerir la forma común de cada variante acelera la revisión manual en proyectos de anotación, con el lexicón como red de seguridad.

## Benchmarks y rendimiento

Evaluación sobre palabras no vistas (partición 80/10/10 por forma común, de modo que las palabras de test y todas sus variantes quedan fuera del entrenamiento). Intervalos bootstrap del 95 % sobre palabras.

| Partición | Clave fonética + distancia de edición | Este modelo + lexicón | Haz superior sin filtro |
|---|---|---|---|
| Semilla 0 (este checkpoint), 1.082 consultas | 0,710 [0,675; 0,744] | 0,811 [0,778; 0,841] | 0,332 |
| Semilla 1, 1.062 consultas | 0,715 [0,681; 0,748] | 0,842 [0,813; 0,872] | 0,347 |
| Semilla 2, 1.074 consultas | 0,695 [0,663; 0,726] | 0,840 [0,813; 0,867] | 0,345 |

Las mejoras fueron mayores en variantes a dos o más ediciones de la forma común (+0,21 a distancia 2, +0,13 a distancia 3 o más). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2 GB en fp32 (tamaño del repo); menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una T4 de Kaggle.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, entre otras.
- También es viable en CPU para volúmenes moderados, dado el reducido tamaño del modelo.
- Opciones de despliegue: `transformers` (referencia del autor), `llama.cpp` no aplica por ser T5; vLLM y TGI admiten arquitecturas T5, aunque no se documenta su uso con este checkpoint.
- Latencia y throughput: no disponibles de forma medida; el decodificado con 8 haces multiplica el coste por aproximadamente 8 respecto a una pasada greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ByT5-small ajustado) | 299,6 M | Normalización ortográfica de roman urdu | no disponible | Apache 2.0 | Hugging Face |
| google/byt5-small (base) | 299,6 M | Seq2seq genérico sobre bytes | no disponible | Apache 2.0 | Hugging Face |
| google/byt5-base (ajustado por el autor) | ~582 M | Normalización ortográfica de roman urdu | no disponible | Apache 2.0 | No publicado |
| Clave fonética + distancia de edición (línea base) | 0 | Normalización heurística | no aplica | no aplica | Implementación propia |

El modelo supera a la línea base heurística en 10-13 puntos de precisión top-1 con lexicón, y la versión base no aporta mejora significativa pese a duplicar parámetros. No se dispone de comparación con otros normalizadores neuronales de roman urdu en la información proporcionada.

## Limitaciones y advertencias

- Evalúa una palabra a la vez, sin contexto de frase; palabras de familias ortográficas próximas pueden confundirse.
- Vocabulario cerrado: asume que la forma correcta está en el lexicón aportado por el usuario; si no está, devuelve la entrada sin cambios.
- El haz superior sin filtro léxico acierta solo el 33-35 % de las veces; el uso sin lexicón no es fiable.
- Entrenado con el 80 % de las palabras del corpus, por lo que el lexicón pesa más que la predicción propia del modelo.
- Entrenado con un único conjunto de reseñas informales; otros dominios (médico, SMS, técnico) pueden presentar distribuciones distintas.
- Riesgo de alucinación léxica: puede proponer formas plausibles pero incorrectas que, si figuran en el lexicón por error, se aceptarán sin verificación.
- No se documentan sesgos específicos más allá de los derivados del corpus de reseñas de origen.
- Licencia Apache 2.0 permite uso comercial, pero el dataset RUWV-NSR (CC BY 4.0) no se redistribuye y debe obtenerse por separado respetando su atribución.
- Para producción, conviene validar el lexicón contra el dominio objetivo y monitorizar la tasa de palabras no encontradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/roman-urdu-byt5-small-spelling-normaliser
- Modelo base: https://huggingface.co/google/byt5-small
- Repositorio de código: https://github.com/MHKhan50/roman-urdu-variant-normalisation
- Release archivada (v0.3.0): https://doi.org/10.5281/zenodo.25106511
- Dataset RUWV-NSR (Mendeley Data v5): https://doi.org/10.17632/v5jfhsvtmd.5
- Demo Gradio: `hf/space/app.py` dentro del repositorio de código (ejecución local)
