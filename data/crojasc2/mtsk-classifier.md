# crojasc2/mtsk-classifier

## Resumen

MTSK thematic classifier es un modelo de clasificación de texto desarrollado por crojasc2 que asigna investigaciones sobre el conocimiento especializado del profesorado de matemáticas (Mathematics Teacher's Specialised Knowledge, MTSK) a una de las cinco áreas temáticas de la RedMTSK (T1-T5). El modelo parte del encoder multilingüe `intfloat/multilingual-e5-large` y añade una cabeza de clasificación lineal sobre la representación del token [CLS], con un ajuste fino completo sobre un corpus etiquetado por expertos.

El problema que resuelve es muy concreto: la revisión y categorización manual de literatura científica en educación matemática es lenta y propensa a inconsistencias entre revisores. Este clasificador automatiza la asignación temática a partir de título, resumen y palabras clave, lo que permite procesar volúmenes grandes de referencias de forma reproducible. Es relevante para grupos de investigación y revisiones sistemáticas que trabajen con el marco MTSK y la producción de la RedMTSK.

El modelo tiene 559,9 millones de parámetros, una ventana de entrada efectiva de 128 tokens y está entrenado sobre 278 documentos en inglés, español y portugués. Su alcance es deliberadamente acotado: no es un modelo generativo ni de propósito general, sino un clasificador de cinco clases especializado en un dominio muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base `intfloat/multilingual-e5-large`) con cabeza lineal de clasificación |
| Parametros totales | 559.890.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en el preprocesado de entrada) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; al ser un encoder de 560 M es viable en FP16/INT8) |
| Idiomas soportados | inglés, español, portugués |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo) y `classifier_head.pt` (cabeza de clasificación) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo XLM-RoBERTa (la familia de `multilingual-e5-large`), afinado de extremo a extremo para clasificación de secuencias. La entrada se construye concatenando el prefijo `"query: "`, el título, el resumen y las palabras clave, y se trunca a 128 tokens. Sobre la salida se aplica pooling del token [CLS], un dropout de 0,3 y una capa lineal que proyecta a las cinco clases temáticas T1-T5. La cabeza se distribuye por separado en `classifier_head.pt`.

El ajuste fino se realizó sobre 278 documentos etiquetados por expertos en tres idiomas (inglés, español y portugués). El checkpoint publicado corresponde al fold 0 de una validación cruzada estratificada de 5 particiones, con un conjunto de test reservado de 56 documentos. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del corpus por clase ni el uso de técnicas de alineación como RLHF o DPO, algo esperable en un clasificador supervisado de este tamaño.

## Capacidades

- Clasificación de texto multietiqueta única en cinco categorías temáticas (T1-T5) del marco RedMTSK.
- Procesamiento de entradas compuestas por título, resumen y palabras clave en un único campo de texto.
- Cobertura multilingüe en inglés, español y portugués, heredada del encoder E5 multilingüe.
- Inferencia determinista de etiqueta con puntuaciones de probabilidad por clase, apta para umbrales y revisión humana.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas.

## Casos de uso

- Revisión sistemática de literatura en educación matemática: el clasificador permite etiquetar automáticamente cientos de referencias por área temática MTSK a partir de metadatos bibliográficos, reduciendo el trabajo manual de cribado previo.
- Construcción de bases de datos temáticas de la RedMTSK: se puede integrar en un pipeline que ingiera exportaciones BibTeX o RIS, extraiga título, resumen y palabras clave y asigne la categoría T1-T5 a cada registro.
- Triaje previo en comités editoriales: las revistas del área pueden usar las probabilidades por clase para enrutar manuscritos hacia revisores especializados en la temática correspondiente.
- Análisis bibliométrico de tendencias: al clasificar un corpus histórico, se pueden medir evoluciones por área temática y comparar la producción entre idiomas (inglés, español, portugués).
- Asistencia a investigadores noveles: la etiqueta predicha sirve como orientación sobre el encuadre temático de un trabajo, siempre con validación humana posterior.
- Filtrado y deduplicación temática en repositorios institucionales: permite agrupar tesis y artículos por área MTSK para generar vistas temáticas o recomendaciones internas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al fold 0 de la validación cruzada estratificada de 5 particiones, sobre un conjunto de test reservado de 56 documentos:

| Metrica | Valor |
|---|---|
| Macro-F1 (fold 0, n = 56) | 0,7077 |
| Accuracy (fold 0, n = 56) | 0,7500 |

La model card remite al artículo asociado para los resultados agregados de la validación cruzada completa. No se han publicado en la información disponible comparaciones con otros clasificadores en las mismas particiones ni resultados por clase o por idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 y unos 0,6 GB en INT8 para los 559,9 M de parámetros, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una NVIDIA T4, L4 o RTX 3060 cubren el caso de uso sin problema. Para lotes grandes, A100 o H100 aportan margen de throughput.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y equivalentes, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch con `transformers` y la cabeza `classifier_head.pt`, exportación a ONNX Runtime, TorchScript, o servidores de inferencia como TGI o vLLM (este último con soporte limitado para encoders de clasificación). No se documenta compatibilidad con llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. Con entradas de 128 tokens y un encoder de 560 M, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones directas con otros clasificadores MTSK. Como alternativas metodológicas de la misma categoría (clasificación de texto multilingüe con encoder), podrían considerarse los siguientes, aunque sin datos comparativos en las mismas particiones:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| crojasc2/mtsk-classifier | 559,9 M | 128 tokens | MIT | Especializado en T1-T5, ajustado sobre 278 documentos |
| intfloat/multilingual-e5-large (base) | 559,9 M | 512 tokens | MIT | Encoder general sin cabeza de clasificación MTSK |
| xlm-roberta-large | 559,9 M | 512 tokens | MIT | Encoder multilingüe general, requiere ajuste fino propio |

La comparación de rendimiento con estas alternativas no está disponible, ya que requeriría reentrenar y evaluar sobre el mismo conjunto de test reservado.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeño (278 documentos) y el de test también (56), por lo que las métricas tienen alta varianza y pueden no generalizar a corpus con distribuciones temáticas distintas.
- El truncado a 128 tokens puede eliminar información relevante de resúmenes largos, lo que afecta a la clasificación de documentos con abstracts extensos.
- El modelo está especializado exclusivamente en el marco MTSK y las cinco áreas de la RedMTSK; no es reutilizable para otras taxonomías sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza, especialmente en documentos limítrofes entre áreas temáticas.
- Cobertura lingüística limitada a inglés, español y portugués; documentos en otras lenguas no están soportados de forma fiable.
- No se documentan análisis de sesgos por idioma, género de autoría, región o subdisciplina; conviene auditar el comportamiento por subgrupos antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre las decisiones derivadas de las predicciones recae en el integrador; se recomienda mantener revisión humana en contextos editoriales o de evaluación.
- El checkpoint publicado corresponde solo al fold 0; para resultados más estables conviene entrenar y agregar los cinco folds o usar el modelo con validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crojasc2/mtsk-classifier
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Artículo asociado: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
