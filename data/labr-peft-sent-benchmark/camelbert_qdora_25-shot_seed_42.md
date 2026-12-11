# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_42

## Resumen

CAMeLBERT_qdora_25-shot_seed_42 es un adaptador PEFT (LoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado para árabe. El nombre del repositorio indica que se trata de un adaptador entrenado para análisis de sentimiento (Sent) en un régimen de 25 ejemplos por clase (25-shot) con semilla 42, probablemente como parte de un benchmark de evaluación de técnicas PEFT. La model card no aporta información sustantiva: es la plantilla por defecto de Hugging Face sin rellenar.

El interés de esta ficha es limitado para uso en producción: se trata de un artefacto de experimentación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni documentación de entrenamiento. Su relevancia es la de un punto de referencia reproducible para comparar variantes de adaptadores (en este caso, aparentemente qDoRA) sobre un mismo backbone árabe en escenarios de pocos ejemplos.

El modelo base, CAMeL-BERT mix, es un transformer encoder de arquitectura BERT con aproximadamente 110 millones de parámetros, entrenado por CAMeL Lab (NYU Abu Dhabi) sobre corpus árabes (MSA, dialectal y clásico). El adaptador no modifica la arquitectura; añade matrices de bajo rango sobre las capas del encoder para la tarea de clasificación de sentimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con adaptador PEFT tipo LoRA/qDoRA |
| Parametros totales | no disponible (modelo base CAMeL-BERT mix: ~110 M; tamaño del adaptador no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base está orientado a árabe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeL-BERT mix, un encoder BERT de 12 capas y ~110 M de parámetros preentrenado con objetivos MLM sobre una mezcla de corpus árabes (MSA, dialectos y árabe clásico). El adaptador es de tipo LoRA (la etiqueta del repo sugiere qDoRA, una variante cuantizada de DoRA), lo que implica que solo se entrenan matrices de bajo rango inyectadas en las capas de atención y/o feed-forward, manteniendo congelados los pesos del backbone.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de las 25 muestras por clase, hiperparámetros, ni si hubo validación o búsqueda de hiperparámetros. La model card es la plantilla estándar sin rellenar. El sufijo "seed_42" indica que el entrenamiento se repitió con una semilla fija para reproducibilidad dentro de un benchmark, pero no se documenta el procedimiento.

## Capacidades

- Clasificación de sentimiento en árabe (tarea inferida del nombre del repositorio, no documentada).
- Aprendizaje con pocos ejemplos (25-shot), adecuado para escenarios con datos etiquetados escasos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un encoder de clasificación, no un modelo generativo.
- Capacidades multilingües: no disponibles; el backbone está especializado en árabe.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación de sentimiento en árabe con pocos datos: el adaptador puede aplicarse sobre reseñas o tuits en árabe cuando solo se dispone de ~25 ejemplos por clase, gracias al preentrenamiento del backbone CAMeL-BERT.
- Reproducción de benchmarks PEFT: sirve como punto de comparación fijo (semilla 42, 25-shot) para evaluar variantes de adaptadores (LoRA, DoRA, qDoRA) sobre el mismo backbone.
- Moderación de contenido en árabe: clasificación binaria/multiclase de toxicidad o polaridad en foros y redes, si se valida previamente el adaptador.
- Análisis de opinión en encuestas: procesamiento de respuestas abiertas en árabe para extraer polaridad a escala, con la ventaja de que el adaptador es ligero y desplegable en CPU.
- Investigación en eficiencia de adaptación: estudio de cuánto rendimiento se obtiene con 25 ejemplos y un adaptador de bajo rango frente a fine-tuning completo.
- Prototipado rápido en NLP árabe: punto de partida para experimentar con clasificación de sentimiento antes de invertir en un dataset mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone (~110 M de parámetros) en fp32 ocupa ~440 MB; el adaptador añade un tamaño no especificado (típicamente decenas de MB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers + peft (carga del adaptador con `PeftModel.from_pretrained`), exportación a ONNX, o integración en pipelines de clasificación con Hugging Face.
- Latencia y throughput: no disponibles; para un BERT base en una RTX 4090 se esperan varios cientos de ejemplos por segundo en batch, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_25-shot_seed_42 (este) | ~110 M + adaptador | no disponible | Sentimiento árabe (25-shot) | no disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens (típico BERT) | MLM árabe (base) | no disponible en esta ficha | Hugging Face |
| aubmindlab/bert-base-arabertv2 | ~110 M | 512 tokens | MLM árabe | no disponible en esta ficha | Hugging Face |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | MLM árabe | no disponible en esta ficha | Hugging Face |

La comparación con alternativas es limitada porque no hay métricas publicadas para este adaptador; los modelos base citados son los backbones árabes más habituales con los que se compararía en un benchmark de sentimiento.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Adaptador de benchmark: entrenado con solo 25 ejemplos por clase y una única semilla; el rendimiento puede ser inestable y no representativo de un sistema en producción.
- Riesgo de sobreajuste y de alucinación de etiquetas en dominios distintos al de entrenamiento (no documentado).
- Especializado en árabe: no apto para otros idiomas sin validación.
- Cero descargas y cero likes: sin evidencia de uso comunitario ni validación externa.
- No es un modelo generativo: no debe usarse para chat, razonamiento o generación de código.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_42
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia PEFT (citado en tags): https://arxiv.org/abs/1910.09700
