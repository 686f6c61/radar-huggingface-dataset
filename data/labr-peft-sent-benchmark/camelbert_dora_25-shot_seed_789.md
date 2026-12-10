# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_789

## Resumen

CAMeLBERT_dora_25-shot_seed_789 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un artefacto de ajuste fino orientado a tareas de clasificación de sentimiento en árabe, entrenado con un regimen de 25 ejemplos por clase (few-shot) y una semilla concreta (789), presumiblemente como parte de un benchmark reproducible de evaluación de técnicas PEFT.

El modelo base es CAMeLBERT Mix, un BERT de arquitectura transformer encoder-only desarrollado por CAMeL Lab (Universidad de Nueva York en Abu Dabi) y preentrenado con datos árabes de múltiples registros (MSA, dialectal y clásico). El adaptador no modifica los pesos del modelo base: solo añade matrices de bajo rango entrenadas para la tarea de sentimiento, lo que reduce drásticamente el coste de almacenamiento y permite intercambiar adaptadores sobre el mismo backbone.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint concreto de un experimento de benchmark (seed 789, 25-shot); por otro, sirve para entender el patrón de uso de adaptadores DoRA sobre BERT árabe, una combinación habitual en entornos con recursos limitados que necesitan clasificación de sentimiento multilingüe sin reentrenar el modelo completo. La información pública es muy escasa: la model card es una plantilla sin rellenar y no se han publicado métricas ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) con adaptador PEFT tipo DoRA (LoRA con descomposición de magnitud y dirección) |
| Parametros totales | No disponible (el modelo base CAMeLBERT Mix ronda los 110M, pero no se confirma en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT suele soportar 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (por el modelo base CAMeLBERT Mix); no se detalla en la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft (compatible con transformers) |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repo | 0.0 GB (adaptador de bajo rango, muy ligero) |
| Version PEFT | 0.22.0 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeLBERT Mix, un BERT base (12 capas, atención multi-cabeza estándar) preentrenado por CAMeL Lab con un corpus árabe que combina árabe moderno estándar, dialectos y árabe clásico. La técnica de ajuste es DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone la actualización de pesos en magnitud y dirección, lo que en la literatura suele mejorar la estabilidad y el rendimiento en regímenes de pocos datos frente a LoRA estándar.

El entrenamiento se realizó en configuración few-shot: 25 ejemplos por clase, con semilla 789. No se especifican en la información disponible el dataset exacto, el número de tokens vistos, la composición del corpus de ajuste, ni si hubo validación cruzada. Tampoco se detallan hiperparámetros como rango del adaptador, alpha, dropout, tasa de aprendizaje o número de épocas. La model card es una plantilla sin contenido sustantivo, por lo que todos estos datos deben considerarse no disponibles.

## Capacidades

- Clasificación de sentimiento en árabe: es la tarea declarada por el nombre del repositorio y el contexto del benchmark; el adaptador está entrenado para predecir polaridad (positivo/negativo, o etiquetas equivalentes) sobre texto árabe.
- Ajuste fino eficiente en parámetros: al ser un adaptador DoRA, se puede cargar sobre el modelo base con PEFT y transformers sin reentrenar el backbone.
- Reproducibilidad experimental: la inclusión de la semilla (789) y del regimen 25-shot sugiere que el checkpoint forma parte de un barrido sistemático para comparar técnicas PEFT.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking; el modelo base es un encoder de clasificación, no un modelo generativo.
- Capacidades multilingües: limitadas al árabe por el preentrenamiento del backbone; no hay evidencia de soporte para otras lenguas.
- No se documenta soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Análisis de opiniones en árabe: el adaptador se puede cargar sobre CAMeLBERT Mix para clasificar reseñas de productos o comentarios en redes sociales en positivo/negativo, aprovechando el preentrenamiento multiregistro del backbone.
- Monitorización de reputación de marca: integrado en un pipeline de ingestión de menciones en árabe, permite etiquetar sentimiento a gran escala con un coste de inferencia bajo al ser un modelo encoder pequeño.
- Moderación de contenido en foros árabes: clasificación de comentarios por polaridad para priorizar revisiones humanas, usando el adaptador como capa de triaje.
- Investigación en PEFT: sirve como checkpoint de referencia para reproducir experimentos few-shot con DoRA sobre BERT árabe y comparar con LoRA estándar u otras variantes.
- Evaluación de benchmarks de sentimiento: al estar etiquetado con seed y número de ejemplos, es útil para analizar la varianza entre semillas en regimenes de pocos datos.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de 0.0 GB, se puede desplegar en CPU o GPU consumer para validar una idea antes de entrenar un modelo completo.
- Clasificación de encuestas o feedback de clientes en árabe: etiquetado automático de respuestas abiertas para dashboards de satisfacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de accuracy, F1 ni comparaciones con otros adaptadores del mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB, al tratarse de un BERT base (aproximadamente 110M de parámetros) más un adaptador de bajo rango; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio, incluso en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base), y potencialmente exportación a ONNX o TorchScript para servir en producción; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; para un BERT base en GPU moderna se esperan latencias de milisegundos por lote, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-shot_seed_789 (este) | Adaptador sobre BERT base (~110M) | No disponible | Clasificación de sentimiento árabe | No disponible | Hugging Face (0 descargas) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110M | 512 (típico en BERT, no confirmado) | Modelo base preentrenado | No disponible en la información | Hugging Face (modelo base ampliamente usado) |
| UBC-NLP/MARBERT | ~110M | 512 (típico en BERT, no confirmado) | Modelo base preentrenado en árabe | No disponible en la información | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~110M | 512 (típico en BERT, no confirmado) | Modelo base preentrenado en árabe | No disponible en la información | Hugging Face |

La comparación directa con otros adaptadores del mismo benchmark (por ejemplo, variantes LoRA con distintas semillas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Model card vacía: no hay documentación sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide validar su calidad de forma independiente.
- Régimen few-shot (25 ejemplos por clase): alta probabilidad de sobreajuste y de varianza elevada entre semillas; el checkpoint concreto (seed 789) puede no representar el mejor resultado del barrido.
- Sesgos del modelo base: CAMeLBERT Mix se preentrenó con corpus árabes que pueden contener sesgos dialectales, religiosos o de género; el adaptador no corrige esos sesgos.
- Riesgo de alucinación: al ser un encoder de clasificación, no genera texto libre, pero puede producir etiquetas erróneas con alta confianza en dominios alejados del corpus de ajuste.
- Limitaciones de idioma: el adaptador está pensado para árabe; su uso en otras lenguas no está validado.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Disponibilidad: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto experimental sin validación comunitaria.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.
- Sin soporte documentado para despliegue en servidores de inferencia de alto rendimiento (vLLM, TGI) al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_789
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (Weight-Decomposed Low-Rank Adaptation): no disponible en la información proporcionada
- Paper de LoRA referenciado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
