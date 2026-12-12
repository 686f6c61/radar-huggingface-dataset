# Juanpab07/beto-8-ner-prostata-2026_JP07

## Resumen

beto-8-ner-prostata-2026_JP07 es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning del checkpoint BETO (dccuchile/bert-base-spanish-wwm-uncased) sobre un corpus no especificado por el autor. Lo publica el usuario Juanpab07 en Hugging Face con fecha de diciembre de 2026 y esta orientado a la tarea de token-classification, presumiblemente en el dominio biomedico de la prostata segun sugiere el nombre del repositorio.

El modelo parte de la arquitectura BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) adaptada al espanol mediante whole word masking, con un total de 109.276.437 parametros en formato safetensors. El fine-tuning se realizo durante 6 epocas con un learning rate de 2e-5, batch de 8 y AdamW fused, alcanzando un F1 de 0,9825 y una precision de 0,9869 en el conjunto de evaluacion declarado por el autor.

La relevancia del modelo es limitada y muy especifica: se trata de un checkpoint experimental sin licencia declarada, sin dataset documentado y sin resultados de benchmarks publicados fuera de las metricas de validacion del propio entrenamiento. Resulta util unicamente como referencia para tareas de NER en espanol dentro de un dominio acotado, y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas, 768 dimensiones ocultas, 12 cabezas) con cabeza de token-classification |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BETO; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32) |
| Idiomas soportados | espanol (heredado del modelo base; no declarado explicitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning estandar de BETO, un BERT base entrenado en espanol con whole word masking y vocabulario de 31.000 subpalabras. La cabeza de clasificacion de tokens se anade sobre la salida del encoder para predecir etiquetas BIO de entidades. No hay innovaciones arquitectonicas propias: se trata de un ajuste supervisado clasico de token classification.

El entrenamiento se realizo durante 6 epocas con learning rate 2e-5, batch de 8 en entrenamiento y evaluacion, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y mixed precision nativa (AMP). El autor no documenta el dataset utilizado ("on the None dataset" en la model card), ni el numero de tokens de entrenamiento, ni si hubo aumento de datos o validacion cruzada. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en espanol, con etiquetado a nivel de token.
- Clasificacion de tokens en formato BIO; el conjunto exacto de etiquetas no esta documentado en la model card.
- Especializacion probable en el dominio biomedico de la prostata, segun el nombre del repositorio, aunque el autor no lo confirma.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al espanol por herencia del modelo base.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades clinicas en informes de urologia: el modelo puede etiquetar terminos como "prostata", "PSA", "biopsia" o "adenocarcinoma" en historiales electronicos, aprovechando el fine-tuning sobre un corpus presumiblemente del dominio.
- Preprocesado para pipelines de NLP biomedico: usar las entidades detectadas como entrada a un sistema de normalizacion a ontologias (SNOMED CT, UMLS) en espanol.
- Anonimizacion y pseudonimizacion de textos clinicos: deteccion de nombres de pacientes y profesionales en informes antes de su publicacion o comparticion.
- Indexacion semantica de documentacion medica: extraer entidades para enriquecer metadatos de busqueda en repositorios de articulos o guias clinicas en espanol.
- Analisis de literatura cientifica en espanol: identificacion de farmacos, procedimientos y localizaciones anatomicas en resumenes y articulos.
- Etiquetado asistido para anotacion manual: usar el modelo como preanotador en herramientas como Label Studio o Prodigy para acelerar la creacion de corpus NER, con revision humana posterior.
- Filtrado de menciones en foros o redes de pacientes: deteccion de terminos clinicos y sintomas en textos de pacientes para estudios observacionales.

## Benchmarks y rendimiento

El autor declara las siguientes metricas sobre el conjunto de evaluacion (no se especifica el dataset ni el split). No hay resultados en MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0307 |
| Precision | 0,9869 |
| Recall | 0,9782 |
| F1 | 0,9825 |
| Accuracy | 0,9933 |

Evolucion por epoca (validation):

| Epoca | Loss val. | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1057 | 0,9251 | 0,9258 | 0,9255 | 0,9726 |
| 2 | 0,0553 | 0,9580 | 0,9622 | 0,9601 | 0,9855 |
| 3 | 0,0316 | 0,9779 | 0,9770 | 0,9775 | 0,9916 |
| 4 | 0,0373 | 0,9814 | 0,9724 | 0,9769 | 0,9915 |
| 5 | 0,0327 | 0,9846 | 0,9772 | 0,9809 | 0,9926 |
| 6 | 0,0307 | 0,9869 | 0,9782 | 0,9825 | 0,9933 |

Advertencia: estas metricas proceden del propio autor y no han sido verificadas de forma independiente. La ausencia de documentacion del dataset impide evaluar su representatividad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para lotes pequenos; tambien A100/H100 si se procesan grandes volumenes en batch.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o superiores.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, TorchScript, TGI (con soporte limitado para token-classification), y conversion a GGUF mediante llama.cpp para despliegue en CPU (aunque el soporte de BERT en llama.cpp es parcial).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto (cientos de secuencias por segundo en GPU moderna con batch grande), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-8-ner-prostata-2026_JP07 | 109 M | 512 | NER espanol (dominio prostata) | no disponible | Hugging Face, 0 descargas |
| dccuchile/bert-base-spanish-wwm-uncased (BETO) | 110 M | 512 | Modelo base espanol (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | 110 M | 512 | NER biomedico espanol | Apache 2.0 | Hugging Face, usado en farmacia y clinica |
| Recognai/bert-base-spanish-wwm-cased-xnli | 110 M | 512 | NLI y clasificacion espanol | Apache 2.0 | Hugging Face |

La comparativa es desfavorable en trazabilidad: los modelos publicos de referencia (BETO, bsc-bio-ehr-es) cuentan con licencia clara, dataset documentado y evaluaciones reproducibles, mientras que este checkpoint carece de esos elementos.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("on the None dataset"): imposible evaluar sesgos, cobertura o calidad de las etiquetas.
- Metricas de evaluacion declaradas por el autor sin verificacion independiente ni publicacion del split de validacion.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de sobreajuste al dominio de la prostata: el modelo puede degradarse gravemente fuera de ese vocabulario.
- Riesgo de alucinacion de entidades en textos fuera de dominio, especialmente con tokens raros o jerga no vista en entrenamiento.
- Contexto limitado a 512 tokens, insuficiente para informes clinicos largos sin troceado previo.
- Sin garantias de calibracion: las probabilidades de las etiquetas no han sido validadas.
- Modelo practicamente sin uso (0 descargas, 0 likes) y creado recientemente: sin comunidad que lo valide.
- El nombre del repositorio incluye "2026" y "JP07", lo que sugiere un experimento personal o docente mas que un modelo mantenido.
- No apto para tareas generativas ni para razonamiento: es exclusivamente un clasificador de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-8-ner-prostata-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Paper de BETO (Canete et al.): https://arxiv.org/abs/2307.03733
- Documentacion de token-classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
