# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_42

## Resumen

CAMeLBERT_dora_25-shot_seed_42 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un artefacto de investigación orientado a experimentos de ajuste fino con pocos ejemplos (few-shot) sobre tareas de procesamiento del lenguaje natural en árabe, presumiblemente análisis de sentimiento por el nombre del repositorio y la etiqueta "Sent-Benchmark".

El modelo base CAMeLBERT-Mix es un BERT base entrenado por CAMeL Lab (Universidad de Nueva York en Abu Dabi) sobre una mezcla de corpus árabes (MSA, dialectal y clásico), con unos 110 millones de parámetros y una ventana de contexto de 512 tokens. El adaptador añade pesos LoRA/DoRA de bajo rango que se cargan sobre dicho backbone sin modificar sus pesos originales.

La relevancia de esta ficha es limitada: el repositorio no incluye model card sustantiva, no declara licencia, idiomas ni resultados, y registra cero descargas y cero likes en el momento de la consulta. Debe interpretarse como un checkpoint experimental reproducible (seed 42, 25 ejemplos) más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/DoRA) sobre BERT base (transformer encoder) |
| Parametros totales | No disponible (el modelo base CAMeLBERT-Mix ronda los 110 M; el adaptador no declara su rango ni número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base BERT acepta 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base está especializado en árabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft (compatible con transformers) |
| Version de PEFT declarada | 0.22.0 |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repositorio | 0.0 GB (adaptador de bajo rango) |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador se apoya en CAMeLBERT-Mix, un encoder transformer tipo BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) preentrenado por CAMeL Lab sobre una mezcla de corpus árabes que combina árabe estándar moderno, dialectos y árabe clásico. Sobre ese backbone se aplica un ajuste PEFT con la técnica DoRA (Weight-Decomposed Low-Rank Adaptation), que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste de bajo rango frente a LoRA clásico.

Los detalles de entrenamiento no están documentados en la model card: se desconoce el dataset exacto, el número de épocas, la tasa de aprendizaje, el rango del adaptador, el valor de alpha y si se congelaron todas las capas del encoder. El nombre del repositorio sugiere un régimen few-shot de 25 ejemplos por clase o por tarea y una semilla fija (42), lo que apunta a un experimento de evaluación comparativa de métodos PEFT más que a un modelo entrenado para uso general. No se declara ningún proceso de RLHF, DPO ni ajuste por preferencias, algo esperable en un encoder BERT de clasificación.

## Capacidades

- Codificación de texto árabe para tareas discriminativas (clasificación de secuencias, análisis de sentimiento, inferencia textual).
- Extracción de representaciones contextuales a partir del modelo base CAMeLBERT-Mix.
- Ajuste few-shot: el adaptador está entrenado con un régimen de 25 ejemplos, por lo que ejemplifica el comportamiento de DoRA en escenarios de datos escasos.
- Compatibilidad con el ecosistema Hugging Face `transformers` y `peft` para carga y fusión del adaptador.
- No se declara soporte de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no declaradas; el modelo base está orientado al árabe.

## Casos de uso

- Análisis de sentimiento en árabe con datos escasos: cargar el adaptador sobre CAMeLBERT-Mix y evaluar su rendimiento en un conjunto de validación para comparar DoRA frente a LoRA en régimen few-shot.
- Reproducción de experimentos académicos: el nombre incluye seed 42 y 25-shot, lo que facilita replicar el protocolo de evaluación en un benchmark de PEFT.
- Punto de partida para ajuste adicional: el adaptador puede servir como inicialización para un fine-tuning posterior con más datos árabes.
- Clasificación de textos cortos en árabe (reseñas, tuits, comentarios) en un entorno de investigación, aprovechando la ventana de 512 tokens del encoder.
- Estudio comparativo de métodos PEFT: usar este checkpoint junto con otros adaptadores del mismo autor para medir el efecto de DoRA frente a otras variantes.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de bajo rango sobre un BERT base, se puede cargar en CPU o en GPU de gama baja para pruebas de concepto.
- Docencia y formación: ejemplo práctico de cómo se publica y versiona un adaptador PEFT reproducible con semilla fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el repositorio no declara accuracy, F1 ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-base en fp32 ocupa aproximadamente 440 MB; en fp16, unos 220 MB. El adaptador DoRA añade una cantidad marginal (no declarada, típicamente unos pocos MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas GPUs.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), fusión del adaptador con `merge_and_unload` para exportar a un modelo estándar, y despliegue con ONNX Runtime o TorchServe. No se declara compatibilidad con vLLM, llama.cpp ni Ollama (son entornos orientados a modelos generativos, no a encoders BERT).
- Latencia y throughput: no disponibles. En una GPU moderna, un BERT-base procesa típicamente cientos de secuencias por segundo en batch, pero no hay datos publicados para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-shot_seed_42 (este) | Adaptador sobre ~110 M | 512 (heredado del base) | No disponible | Hugging Face, 0 descargas | Adaptador DoRA few-shot, sin métricas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 | No disponible en esta ficha | Hugging Face, ampliamente usado | Modelo base sin adaptador |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 | Apache 2.0 | Hugging Face | BERT árabe alternativo con licencia clara |
| UBC-NLP/MARBERT | ~110 M | 512 | MIT | Hugging Face | BERT árabe dialectal, licencia permisiva |

La comparación se limita a la arquitectura y al modelo base, ya que el adaptador no publica métricas que permitan comparar rendimiento real frente a alternativas.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan datos de entrenamiento, hiperparámetros, métricas ni procedencia del dataset.
- Licencia no declarada: no se puede garantizar el uso comercial del adaptador ni del modelo base sin verificar la licencia de CAMeL-Lab/bert-base-arabic-camelbert-mix por separado.
- Sesgos desconocidos: al no documentarse la composición del dataset de ajuste, no es posible evaluar sesgos de género, dialectales o religiosos presentes en el corpus árabe.
- Riesgo de sobreajuste: un régimen de 25 ejemplos es propenso a sobreajuste; el adaptador probablemente no generaliza bien fuera del dominio de entrenamiento.
- Contexto limitado a 512 tokens (heredado del encoder BERT), insuficiente para documentos largos.
- Sin soporte de generación: es un modelo discriminativo, no un LLM; no debe usarse para tareas generativas.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.
- No apto para producción sin una evaluación previa sobre un conjunto de validación propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_42
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (Weight-Decomposed Low-Rank Adaptation): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Documentación de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
