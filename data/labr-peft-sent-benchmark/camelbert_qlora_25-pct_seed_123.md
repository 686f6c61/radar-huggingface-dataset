# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qlora_25-pct_seed_123

## Resumen

CAMeLBERT_qlora_25-pct_seed_123 es un adaptador LoRA (QLoRA) publicado por la organizacion LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado para arabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo, y esta pensado para cargarse con la libreria PEFT sobre el checkpoint base.

El nombre del checkpoint sugiere un experimento de ajuste fino para una tarea de sentimiento (Sent) con un 25 por ciento del dataset de entrenamiento y la semilla 123, dentro de una bateria de pruebas de robustez de PEFT sobre modelos arabes. No obstante, la model card no documenta ni el dataset, ni las metricas, ni los hiperparametros, por lo que la mayor parte de la informacion tecnica debe inferirse del modelo base y de las convenciones de nomenclatura.

El interes del checkpoint es acotado: sirve como referencia reproducible para comparar configuraciones de QLoRA en clasificacion de sentimiento en arabe, pero no es un modelo listo para produccion ni un modelo generativo. Cualquier evaluacion seria exige cargarlo junto con el BERT base y disponer del conjunto de evaluacion original, que no se publica en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre BERT base (transformer encoder) |
| Parametros totales | no disponible (el adaptador ocupa 0.0 GB; el base CAMeLBERT-Mix ronda los 110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base BERT admite 512 tokens) |
| Tipos de cuantizacion | QLoRA implica cuantizacion de 4 bits del modelo base durante el entrenamiento; no se documentan otras |
| Idiomas soportados | arabe (por el modelo base); no confirmado en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en formato transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT base de 12 capas y 768 dimensiones ocultas entrenado con un corpus mixto de arabe (MSA, dialectal y clasico). La tecnica declarada es QLoRA: el modelo base se mantiene congelado en 4 bits y se entrenan matrices de bajo rango inyectadas en las capas de atencion y feed-forward, lo que reduce drasticamente la memoria necesaria frente a un ajuste completo.

La model card no aporta ningun detalle sobre el dataset de sentimiento, el numero de ejemplos, la composicion del 25 por ciento utilizado, la tasa de aprendizaje, el rango LoRA, el alpha ni el numero de epocas. Tampoco se especifica si hubo busqueda de hiperparametros ni si se aplico alguna tecnica de regularizacion. Toda la informacion de entrenamiento figura como "More Information Needed" en el README original.

## Capacidades

- Clasificacion de sentimiento en arabe (uso previsto segun el nombre del checkpoint), aunque la model card no lo confirma explicitamente.
- Extraccion de representaciones contextuales del arabe gracias al encoder CAMeLBERT-Mix subyacente.
- Ajuste fino adicional sobre el adaptador para otras tareas de clasificacion de texto en arabe.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Cobertura multilingue limitada al arabe y, en menor medida, a prestamos del ingles presentes en el corpus del base.

## Casos de uso

- Clasificacion de sentimiento en resenas y redes sociales en arabe: el adaptador se carga sobre CAMeLBERT-Mix y se aplica a textos cortos (hasta 512 tokens) para etiquetar polaridad; util como linea base en experimentos de PEFT.
- Reproduccion de experimentos de QLoRA: sirve para comparar el efecto de entrenar con el 25 por ciento de los datos y semilla 123 frente a otras configuraciones del mismo benchmark.
- Analisis de opiniones en atencion al cliente arabe: se puede integrar en un pipeline de transformers para enrutar tickets segun sentimiento, siempre que se valide antes la calidad del adaptador.
- Filtrado de contenido y moderacion en foros arabes: clasificacion binaria o multiclase de mensajes para priorizar revision humana.
- Investigacion sobre eficiencia de PEFT en lenguas de bajos recursos: el checkpoint documenta una configuracion concreta (25 por ciento de datos, semilla fija) que facilita la comparacion entre metodos.
- Prototipado rapido en entornos con poca GPU: al ser un adaptador de bajo rango sobre un BERT base, cabe en GPUs de consumo y permite iterar sin reentrenar el encoder completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo; el modelo base CAMeLBERT-Mix en fp32 ocupa aproximadamente 440 MB y en fp16 unos 220 MB, por lo que la inferencia completa cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes se recomienda A100 o H100.
- Cabe en GPU de consumo: si, practicamente en todas las disponibles en el mercado desde 2018.
- Opciones de despliegue: transformers con PEFT, integracion en pipelines de Hugging Face, exportacion a ONNX tras fusionar el adaptador con el base; llama.cpp y Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; al tratarse de un BERT base, la inferencia por muestra suele estar en el orden de milisegundos en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qlora_25-pct_seed_123 | Adaptador sobre BERT base (~110 M) | 512 tokens (base) | Clasificacion de sentimiento en arabe | no disponible | Hugging Face (repo LABR-PEFT-Sent-Benchmark) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens | Representaciones generales en arabe | no disponible en la informacion | Hugging Face (CAMeL-Lab) |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 tokens | Representaciones generales en arabe | no disponible en la informacion | Hugging Face (AUB MIND Lab) |

La comparacion con AraBERT es orientativa: ambos son encoders BERT para arabe, pero este checkpoint solo aporta un adaptador de tarea especifica y no un modelo autonomo.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay informacion sobre datos, metricas, licencia ni uso previsto, lo que impide evaluar su calidad de forma objetiva.
- El adaptador solo tiene sentido junto con el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix; no es un modelo autonomo.
- Riesgo de sesgos heredados del corpus arabe del base (dialectos sobrerrepresentados o infrarrepresentados, sesgos de genero y religion en textos de redes sociales).
- Posible sobreajuste al 25 por ciento de datos y a la semilla 123; no se documenta validacion cruzada.
- Alucinacion no aplica en sentido generativo, pero si riesgo de clasificaciones erroneas con alta confianza en textos fuera de dominio.
- Restricciones de licencia desconocidas: no se puede asumir uso comercial sin consultar al autor.
- Sin garantias de mantenimiento: cero descargas y cero likes en el momento de la consulta, y fecha de creacion futura respecto a la mayoria de checkpoints del ecosistema, lo que sugiere un experimento academico sin soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qlora_25-pct_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de QLoRA referenciado en los tags: https://arxiv.org/abs/1910.09700 (corresponde a la calculadora de impacto de ML citada en la model card, no al paper original de QLoRA)
- Libreria PEFT: https://github.com/huggingface/peft
