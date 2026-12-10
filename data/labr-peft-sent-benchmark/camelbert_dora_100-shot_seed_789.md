# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_789

## Resumen

CAMeLBERT_dora_100-shot_seed_789 es un adaptador PEFT (LoRA con inicialización DoRA) publicado por el repositorio LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, no de un modelo completo sino de un conjunto de pesos de adaptación de pequeno tamano (repositorio de 0.0 GB) que se cargan junto al encoder BERT base en arabe desarrollado por CAMeL Lab para tareas de procesamiento del lenguaje natural en arabe.

El nombre del artefacto sugiere un experimento de ajuste fino con 100 ejemplos (100-shot) y semilla 789, orientado a una tarea de sentimiento (Sent) dentro de un benchmark de evaluacion de tecnicas PEFT. La relevancia practica es acotada: sirve como referencia reproducible para comparar variantes de adaptadores de bajo rango sobre un encoder arabe consolidado, no como modelo generativo de proposito general.

La informacion publicada es muy escasa: la model card es la plantilla por defecto de Hugging Face sin rellenar, no se declara licencia, idiomas ni pipeline, y no hay resultados de evaluacion. Cualquier uso en produccion requeriria validar el adaptador contra el modelo base y el conjunto de datos original, que no se documentan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA con DoRA) sobre encoder BERT base (CAMeL-BERT mix) |
| Parametros totales | No disponible (adaptador de bajo rango; el modelo base BERT base tiene ~110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite 512 tokens como maximo tipico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base esta especializado en arabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0, transformers |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repositorio | 0.0 GB (adaptador) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) con la variante DoRA (Weight-Decomposed Low-Rank Adaptation), segun indican las etiquetas del repositorio. DoRA descompone el peso preentrenado en magnitud y direccion y aplica la actualizacion de bajo rango sobre la componente direccional, lo que en la literatura suele mejorar la estabilidad y el rendimiento frente a LoRA estandar con el mismo presupuesto de parametros. El adaptador se aplica sobre CAMeL-BERT mix, un encoder tipo BERT base entrenado por CAMeL Lab con corpus arabes mixtos (MSA, dialectal y clasico).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision ni si hubo etapas adicionales de alineacion. El nombre del checkpoint indica un ajuste con 100 ejemplos y semilla 789, lo que apunta a un protocolo few-shot de evaluacion comparativa de metodos PEFT, pero los hiperparametros concretos (rango, alpha, dropout, tasa de aprendizaje, epocas) no estan publicados.

## Capacidades

- Clasificacion de texto en arabe: el adaptador esta orientado, por el nombre del benchmark, a tareas de analisis de sentimiento sobre el encoder CAMeL-BERT.
- Extraccion de representaciones contextuales: al estar montado sobre un encoder BERT, produce embeddings utiles para clasificacion, similitud y reranking.
- Ajuste few-shot: disenado para escenarios con muy pocos ejemplos etiquetados (100-shot).
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni comportamiento de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el modelo base esta centrado en arabe.

## Casos de uso

- Analisis de sentimiento en arabe con datos escasos: cargar el adaptador sobre CAMeL-BERT y clasificar resenas o comentarios cuando solo se dispone de un centenar de ejemplos etiquetados, aprovechando el ajuste few-shot del checkpoint.
- Reproduccion de experimentos PEFT: usar el adaptador como punto de referencia (seed 789) para comparar LoRA, DoRA y otras variantes en el mismo benchmark de sentimiento.
- Clasificacion de tickets de soporte en arabe: emplear el encoder adaptado para etiquetar quejas, consultas o felicitaciones en un sistema de triaje.
- Moderacion de comentarios: puntuar polaridad de mensajes en foros arabes como senal auxiliar en un pipeline de moderacion.
- Investigacion sobre adaptadores de bajo rango: analizar el efecto de DoRA en encoders multilingues comparando este checkpoint con sus pares del mismo repositorio.
- Prototipado rapido en NLP arabe: integrar el adaptador en un servicio de inferencia con transformers para validar una idea de producto antes de invertir en un ajuste completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa pocos megabytes; la inferencia requiere cargar el modelo base BERT (~110 M de parametros), aproximadamente 0.5 GB en fp32 y 0.25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3060, RTX 4090 y similares; tambien puede ejecutarse en CPU para lotes pequenos.
- Opciones de despliegue: transformers con peft, vLLM (soporte de adaptadores LoRA), Text Generation Inference no aplica (no es generativo), ONNX Runtime tras fusionar el adaptador.
- Latencia y throughput: no disponibles; para un BERT base en una GPU moderna se espera un throughput de miles de secuencias cortas por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_100-shot_seed_789 (este) | Adaptador sobre BERT base (~110 M) | No disponible | Sentimiento en arabe (few-shot) | No disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens | Encoder arabe general | No disponible en la informacion | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 tokens | Encoder arabe general | No disponible en la informacion | Hugging Face |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | Encoder arabe general | No disponible en la informacion | Hugging Face |

La comparacion con los encoders base es estructural: este checkpoint anade un adaptador de tarea sobre CAMeL-BERT mix, mientras que las alternativas son modelos completos sin ajuste especifico de sentimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos; al entrenarse sobre corpus arabes mixtos, el adaptador puede heredar sesgos dialectales y de dominio del modelo base.
- Riesgo de alucinacion no aplica en sentido generativo, pero la clasificacion puede ser erronea con entradas fuera de dominio o con muy pocos ejemplos por clase.
- El ajuste con 100 ejemplos y una unica semilla (789) hace probable una alta varianza en el rendimiento; no hay validacion cruzada publicada.
- No se declara licencia, lo que impide asumir permisos de uso comercial; es necesario contactar con el autor.
- No se especifican idiomas ni pipeline; el uso previsto debe inferirse del nombre del benchmark y del modelo base.
- El checkpoint esta pensado para evaluacion comparativa de PEFT, no para produccion; conviene validarlo en el conjunto de datos objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_789
- Modelo base CAMeL-BERT mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (Weight-Decomposed Low-Rank Adaptation): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Referencia de PEFT en Hugging Face: https://github.com/huggingface/peft
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
