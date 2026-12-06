# arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1

## Resumen

gliner-mmbert-small-ptbr-pii-full-3x-v1 es un modelo de deteccion de informacion personal identificable (PII) para portugues de Brasil, construido sobre el encoder multilingual jhu-clsp/mmBERT-small (arquitectura ModernBERT de 22 capas, aproximadamente 140 millones de parametros y vocabulario de 256k tokens) y una cabeza GLiNER entrenada desde cero. Lo desarrolla el autor independiente arthrod y se publica bajo licencia Apache 2.0. Resuelve el problema de identificar entidades sensibles (CPF, direcciones, telefonos, documentos) en texto en portugues brasileño, un caso de uso directamente ligado al cumplimiento de la LGPD brasileña.

El modelo se entrena sobre aproximadamente 986.000 filas de PII en pt-BR durante 69.000 pasos con schedule coseno, e incorpora 2.000 filas adicionales del corpus Ritaopolis. Segun la model card, es el modelo GLiNER mas fuerte de su familia: 0,7532 de F1 estricto medio sobre las cuatro fuentes de holdout de PII (frente a 0,5707 del ettin-68m full-3x) y 0,888 de F1 parcial en el benchmark de validacion compartido de pt-BR.

Es relevante ahora porque la deteccion de PII en portugues carece de modelos especializados abiertos y porque GLiNER permite extraccion zero-shot mediante etiquetas en lenguaje natural, sin reentrenar por cada nuevo tipo de entidad. La contrapartida principal es que el modelo no se abstiene ante texto sin PII: registra 8.666 falsos positivos sobre 2.419 filas de spam y phishing, por lo que el autor recomienda su variante Privacy Filter cuando el coste de los falsos positivos es alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER sobre encoder jhu-clsp/mmBERT-small (ModernBERT multilingual, 22 capas) |
| Parametros totales | aproximadamente 140M (encoder); total exacto del conjunto no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt-BR), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch_model.bin (PyTorch); no se publican pesos GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer ModernBERT multilingual (mmBERT-small, 22 capas, unos 140M de parametros y vocabulario de 256k tokens) con una cabeza GLiNER entrenada desde cero, no continuada desde un checkpoint GLiNER existente. GLiNER es una arquitectura de reconocimiento de entidades que acepta etiquetas en lenguaje natural en tiempo de inferencia, lo que permite detectar tipos de entidad nuevos sin reentrenamiento. El conjunto se entreno de forma conjunta (encoder preentrenado mas cabeza nueva) durante 69.000 pasos con schedule coseno sobre aproximadamente 986.000 filas de PII en portugues de Brasil, mas 2.000 filas del corpus Ritaopolis.

El checkpoint publicado en la raiz del repositorio corresponde al paso 41.400, seleccionado por mejor F1 medio sobre las cuatro fuentes de PII. El repositorio incluye ademas checkpoints completos de Trainer en los pasos 65.550 y 69.000, con estado de optimizador, scheduler y RNG. No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento es supervisado de token classification.

## Capacidades

- Deteccion de PII en portugues de Brasil mediante etiquetas en lenguaje natural (zero-shot sobre tipos de entidad definidos por el usuario).
- Clasificacion de tokens con 24 etiquetas en el benchmark de validacion compartido (CPF, documentos, direcciones, telefonos, codigos postales, etc.).
- Extraccion de entidades planas (flat NER) con umbral de confianza configurable.
- Soporte multilingue heredado del encoder mmBERT, aunque el ajuste fino esta orientado a pt-BR.
- Integracion con la libreria gliner (version 0.2.25 con la que fue entrenado).
- No dispone de tool calling, modo thinking, vision ni audio: es un modelo puro de token classification.

## Casos de uso

- Cumplimiento de la LGPD en pipelines de datos: el modelo permite escanear textos en portugues brasileño antes de almacenarlos o enviarlos a terceros, detectando CPF, direcciones y telefonos con etiquetas definidas por el equipo legal.
- Anonimizacion previa a entrenamiento de modelos: se puede aplicar sobre corpus de texto en pt-BR para enmascarar PII antes de usar esos datos en el preentrenamiento o ajuste fino de otros modelos.
- Redaccion de documentos en atencion al cliente: integrado en un sistema de ticketing, marca entidades sensibles en conversaciones multi-turno para que los agentes o los logs no expongan datos personales.
- Filtrado de logs y telemetria: procesa registros de aplicaciones en produccion para detectar y etiquetar PII antes de que lleguen a sistemas de observabilidad o almacenamiento a largo plazo.
- Enriquecimiento de datos con GLiNER zero-shot: al aceptar etiquetas en lenguaje natural, el equipo puede añadir nuevos tipos de entidad (por ejemplo, "numero de contrato" o "placa de vehiculo") sin reentrenar el modelo.
- Moderacion de spam y phishing con cautela: el modelo detecta PII en mensajes sospechosos, aunque su tasa de falsos positivos en texto sin PII (8.666 sobre 2.419 filas) exige umbrales altos o un segundo modelo de verificacion.
- Procesamiento de formularios y contratos: extraccion de campos estructurados (nombres, documentos, direcciones) en documentos legales en portugues para su digitalizacion y validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de PII (pt-BR) | PT-BR PII bench v1 (val, 24 etiquetas), split val_5k | F1 parcial (nervaluate) | 0,888 |
| Deteccion de PII (pt-BR) | PT-BR PII bench v1 (val, 24 etiquetas), split val_5k | F1 exacto (nervaluate) | 0,870 |
| Falsos positivos en texto sin PII | PT-BR PII bench v1 (spam y phishing), split negatives | Falsos positivos | 8.666 |
| Falsos positivos en texto sin PII | PT-BR PII bench v1 (spam y phishing), split negatives | Filas sin PII | 2.419 |

La model card reporta ademas un F1 estricto medio de 0,7532 sobre las cuatro fuentes de holdout de PII, frente a 0,5707 del modelo gliner-ettin-68m-ptbr-pii-full-3x-v1. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generales, ya que el modelo es especifico de token classification.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene aproximadamente 140M de parametros, por lo que en FP32 ocupa del orden de 0,6 GB y en FP16 alrededor de 0,3 GB; el total exacto del conjunto (encoder mas cabeza GLiNER) no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para volumenes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: la libreria gliner (version 0.2.25) es la via oficial; al ser un modelo PyTorch estandar se puede servir con TorchServe o FastAPI. No se documentan pesos GGUF ni soporte nativo en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del encoder, se espera baja latencia por documento en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 estricto medio (holdout PII) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner-mmbert-small-ptbr-pii-full-3x-v1 (este) | aprox. 140M | no disponible | 0,7532 | Apache 2.0 | Hugging Face |
| gliner-ettin-68m-ptbr-pii-full-3x-v1 | aprox. 68M | no disponible | 0,5707 | Apache 2.0 | Hugging Face |
| gliner-ettin-32m-ptbr-pii-full-3x-v1 | aprox. 32M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| gliner-opf-ptbr-pii-v1 (Privacy Filter) | no disponible | no disponible | mejor F1 parcial en validacion in-distribution y muchos menos falsos positivos | no disponible | Hugging Face |

El modelo de este repositorio es el mas preciso de la familia GLiNER en F1 estricto sobre holdout, a costa de un mayor tamano que las variantes ettin y de una tasa de falsos positivos elevada en texto sin PII. La variante Privacy Filter es preferible cuando los falsos positivos son costosos.

## Limitaciones y advertencias

- No se abstiene ante texto sin PII: registra 8.666 falsos positivos sobre 2.419 filas de spam y phishing, lo que puede generar ruido en produccion si se usa con umbrales bajos.
- El ajuste fino esta orientado a portugues de Brasil; el rendimiento en portugues europeo u otros idiomas no esta documentado.
- Es un modelo de token classification, no generativo: no razona, no responde preguntas ni ejecuta tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de etiquetado incorrecto de entidades, especialmente en textos con formatos atipicos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus concreto de PII en pt-BR, puede tener sesgos de dominio y de formato.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal; la deteccion de PII debe validarse contra la normativa aplicable antes de usarse como unico mecanismo de cumplimiento.
- El checkpoint publicado en la raiz es el paso 41.400, no el ultimo; los checkpoints 65.550 y 69.000 requieren descarga manual y no se cargan directamente con `from_pretrained` de GLiNER 0.2.25.
- La libreria gliner tiene una API especifica (version 0.2.25); la integracion con otros frameworks de token classification puede requerir conversion manual.
- El repositorio ocupa 14,4 GB por incluir estados de optimizador y scheduler en los checkpoints, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Dataset de benchmark: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Demo Gradio: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Variante ettin-32m: https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Variante ettin-68m: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- Checkpoints ettin-68m: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1-checkpoints/tree/main/gliner-ettin-68m-ptbr-pii-top50k-v1
- Dataset de comparacion de revisiones: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- DOI: https://doi.org/10.57967/hf/8518
