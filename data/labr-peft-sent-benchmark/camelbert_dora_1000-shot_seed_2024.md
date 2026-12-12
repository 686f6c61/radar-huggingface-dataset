# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_2024

## Resumen

CAMeLBERT_dora_1000-shot_seed_2024 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un checkpoint de pesos delta y no de un modelo completo: no incluye los pesos del transformer original, sino únicamente las matrices de bajo rango entrenadas para una tarea concreta. El nombre del repositorio sugiere un ajuste fino orientado a análisis de sentimiento (Sent-Benchmark) en régimen de pocos ejemplos (1000-shot) con una semilla fija (2024).

El modelo base, CAMeLBERT Mix, es un BERT base entrenado por CAMeL Lab (Universidad de Nueva York en Abu Dabi) específicamente para árabe, combinando corpus clásicos, dialectales y modernos. Al ser un encoder de tipo BERT, su uso natural es la clasificación y extracción de representaciones, no la generación de texto. El adaptador hereda esa arquitectura y ese dominio lingüístico.

La relevancia de esta ficha es limitada y de carácter experimental: el repositorio no incluye model card sustantiva, no declara licencia, no documenta datos de entrenamiento ni hiperparámetros, y no presenta resultados de evaluación. Debe tratarse como un artefacto de investigación reproducible (semilla y número de ejemplos fijados en el nombre) más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre BERT base (encoder transformer); variante DoRA (weight-decomposed low-rank adaptation) |
| Parametros totales | No disponible (el adaptador es de bajo rango; el modelo base CAMeLBERT Mix es un BERT base, ~110 M de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador; el modelo base BERT admite típicamente 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (heredado del modelo base CAMeLBERT Mix); no declarado explícitamente en el adaptador |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0 / transformers |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repo | 0.0 GB (adaptador de bajo rango) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeLBERT Mix, un encoder transformer de tipo BERT base (12 capas, dimensión oculta 768, 12 cabezas de atención) preentrenado por CAMeL Lab con corpus árabes heterogéneos: árabe clásico, árabe moderno estándar y dialectos. El adaptador en sí es un conjunto de matrices de bajo rango inyectadas en las capas del encoder, con la formulación DoRA, que descompone los pesos preentrenados en magnitud y dirección y aplica la actualización de bajo rango solo a la componente direccional. DoRA suele mejorar la estabilidad del ajuste fino frente a LoRA estándar en regímenes de pocos datos.

No se dispone de información sobre el dataset de ajuste, el número de pasos, la tasa de aprendizaje, el rango del adaptador ni la estrategia de enmascarado. El nombre del repositorio indica 1000 ejemplos por clase o por tarea (1000-shot) y una semilla fija (2024), lo que apunta a un experimento de evaluación few-shot reproducible más que a un entrenamiento a gran escala. No hay evidencia de RLHF, DPO ni ninguna etapa de alineación; en un encoder de clasificación esas etapas no aplican.

## Capacidades

- Clasificación de texto en árabe: el uso previsto es la clasificación de sentimiento, según el nombre del repositorio (Sent-Benchmark).
- Extracción de representaciones (embeddings) del encoder para tareas descendentes.
- Ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con el modelo base y reentrenarse o adaptarse a otras cabeceras.
- No soporta generación de texto libre: la arquitectura base es un encoder bidireccional sin decodificador.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (no hay etiquetas think).
- No soporta visión ni audio.
- Capacidad multilingüe: limitada al árabe (y, en menor medida, a variantes dialectales) por herencia del modelo base.

## Casos de uso

- Análisis de sentimiento en árabe para monitorización de redes sociales: el adaptador se carga junto a CAMeLBERT Mix y se aplica a un clasificador de dos o tres clases sobre reseñas o tuits; el ajuste few-shot permite desplegarlo con pocos datos etiquetados.
- Clasificación de reseñas de producto en árabe moderno estándar: útil en comercio electrónico regional para enrutar opiniones negativas a atención al cliente.
- Moderación de comentarios: detección de polaridad negativa en foros y secciones de comentarios en árabe, con un coste de inferencia bajo al tratarse de un BERT base.
- Etiquetado asistido en pipelines de anotación: el adaptador propone etiquetas de sentimiento que un humano revisa, acelerando la creación de corpus.
- Investigación en PEFT: reproducción de experimentos few-shot con semilla fija (2024) y 1000 ejemplos, útil para comparar DoRA frente a LoRA en tareas árabes.
- Extracción de características para clustering de opiniones: usar las representaciones del encoder para agrupar reseñas por temática antes de clasificarlas.
- Análisis de opinión en dialectos árabes: el modelo base incluye corpus dialectales, por lo que el adaptador puede aplicarse a variantes egipcias, levantinas o del Golfo con rendimiento razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT base ocupa aproximadamente 440 MB en fp32 y unos 220 MB en fp16; el adaptador añade unos pocos MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para lotes grandes conviene una RTX 3060 o superior.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el modelo base), vLLM no aplica (no es un modelo generativo), ONNX Runtime o TorchScript para producción, y FastAPI o Triton para servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una RTX 4090 se espera un throughput de miles de secuencias cortas por segundo para un BERT base, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_1000-shot_seed_2024 (este) | Adaptador sobre BERT base (~110 M) | No disponible (base: 512) | Clasificación de sentimiento en árabe | No disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 | Representaciones y clasificación en árabe | No disponible en la información | Hugging Face, ampliamente usado |
| aubmindlab/bert-base-arabertv2 | ~135 M | 512 | Representaciones y clasificación en árabe | Apache 2.0 | Hugging Face, muy usado |
| UBC-NLP/MARBERTv2 | ~110 M | 512 | Representaciones y clasificación en árabe | MIT | Hugging Face, muy usado |

La comparación directa de rendimiento no es posible porque este adaptador no publica métricas. Frente a AraBERTv2 y MARBERTv2, la diferencia principal es que este repositorio es un adaptador experimental sin licencia declarada, mientras que las alternativas son modelos completos con licencias permisivas y amplia validación comunitaria.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan datos, hiperparámetros, métricas ni limitaciones.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base CAMeLBERT Mix tampoco declara licencia en la información disponible.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de que el adaptador funcione fuera del experimento original.
- Riesgo de sobreajuste al conjunto de 1000 ejemplos: el nombre sugiere un régimen few-shot, con varianza alta entre semillas.
- Sesgos heredados del corpus árabe de CAMeLBERT Mix: posibles sesgos dialectales, de género y religiosos presentes en los datos de preentrenamiento.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de etiquetas erróneas en dominios distintos al de entrenamiento.
- Contexto limitado a 512 tokens por herencia del modelo base: no apto para documentos largos sin truncado o segmentación.
- Solo árabe: no debe usarse con texto en otros idiomas sin validación previa.
- Fecha de creación futura (2026-12-11) en los metadatos: posible error del autor o del registro; conviene verificar antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA: https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Documentación de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
