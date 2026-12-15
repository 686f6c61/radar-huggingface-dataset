# Alejo11931/XLMR-Prostata-bs32-QLoRA

## Resumen

XLMR-Prostata-bs32-QLoRA es un adaptador LoRA entrenado con QLoRA (cuantizacion NF4 de 4 bits) sobre el modelo base multilingue FacebookAI/xlm-roberta-large, especializado en reconocimiento de entidades nombradas (NER) en espanol sobre un corpus clinico de prostata. Lo desarrolla el usuario Alejo11931 como trabajo academico para el punto 2.2 del Taller 2 de PLN, a partir de codigo base proporcionado por el profesor (notebook Qlora_xlm_roberta_large_conll2002_16).

El modelo resuelve una tarea concreta de etiquetado de secuencias (token classification en formato BIO) sobre textos biomedicos en espanol. El adaptador se publica con libreria PEFT y el repositorio ocupa 0,1 GB, lo que refleja que solo se distribuyen los pesos del adaptador y la cabeza de clasificacion, no el modelo base completo. Su relevancia es limitada fuera del ambito academico: se trata de un experimento de curso con 0 descargas y 0 likes, sin licencia declarada, pero resulta ilustrativo de un flujo QLoRA aplicado a NER clinico en espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-Large) con adaptador LoRA y cabeza de token classification |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32, dropout=0.1 sobre xlm-roberta-large; el base tiene ~560M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 (4 bits) durante el entrenamiento; pesos del adaptador en safetensors |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingue de tipo RoBERTa, y le anade un adaptador LoRA de rango 16 con alpha 32 y dropout 0,1, entrenado en regimen QLoRA con cuantizacion NF4 de 4 bits mediante bitsandbytes. Sobre el adaptador se entrena una cabeza de clasificacion de tokens para NER en formato BIO. El entrenamiento se realizo en Kaggle con FP16, batch por GPU de 32, 10 epocas configuradas y longitud maxima de 128 tokens, seleccionando el mejor checkpoint por F1 de validacion.

Los datos provienen de un corpus de prostata alojado en un Drive del curso, con particiones originales training.bio, validation.bio y testing.bio. Se ignoran cuatro etiquetas invalidas conocidas mediante -100 y se registran en experimento.json. La evaluacion mantiene todos los subtokens con etiquetas B-X/I-X e ignora las posiciones especiales. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset, y no consta uso de RLHF ni DPO, algo esperable en una tarea discriminativa de etiquetado.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en espanol sobre textos clinicos del dominio de prostata, con etiquetas en formato BIO.
- Clasificacion a nivel de subtoken (token classification) con cabeza NER guardada y recarga verificada (verificacion de recarga: True).
- Inferencia mediante script propio (recargar_modelo.py) que carga el modelo base indicado en inferencia.json, el adaptador y la cabeza de NER.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un modelo encoder discriminativo.
- No dispone de modo thinking, capacidades de agente ni multi-step reasoning.
- Cobertura multilingue limitada en la practica al espanol, aunque el base sea multilingue.

## Casos de uso

- Extraccion de entidades clinicas en informes de prostata: el modelo etiqueta subtokens con BIO para identificar entidades del dominio en textos de historiales o informes, aprovechando el ajuste especifico sobre el corpus del curso.
- Anonimizacion y pseudonimizacion de datos clinicos: al detectar entidades sensibles en textos de prostata, puede alimentar un pipeline de redaccion previo al almacenamiento o comparticion de datos.
- Poblado estructurado de registros onologicos: las entidades extraidas pueden mapearse a campos de una base de datos clinica para estudios retrospectivos.
- Etiquetado asistido para revision humana: como preanotador en herramientas de anotacion, reduciendo el tiempo de revision manual gracias a un F1 de 0,964 en el conjunto de prueba del corpus.
- Linea base academica para comparativas de NER clinico: sirve como referencia reproducible en trabajos de PLN en espanol, con configuracion QLoRA documentada.
- Prototipado docente de QLoRA: el repositorio incluye scripts de recarga e inferencia que permiten reproducir el flujo completo en una GPU NVIDIA con PyTorch y CUDA.
- Filtrado de documentos por relevancia de dominio: la cabeza de clasificacion puede adaptarse para marcar fragmentos que contienen entidades de prostata en grandes volumenes de texto.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre el conjunto de prueba del corpus (protocolo con subtokens):

| Metrica | Valor |
|---|---|
| Precision | 0,958753 |
| Recall | 0,969481 |
| F1 | 0,964087 |
| Accuracy | 0,993661 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte que la confianza de una entidad no equivale al F1 y que la comparacion con el primer BETO del curso debe declarar diferencias de configuracion (QLoRA, longitud 128, 10 epocas, BIO por nombre).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0,1 GB y el base xlm-roberta-large en FP16 requiere aproximadamente 1,1 GB, mas overhead de activaciones y cabeza NER.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor indica que se requiere GPU NVIDIA y PyTorch con CUDA.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4090), aunque no se documentan pruebas concretas.
- Opciones de despliegue: script propio recargar_modelo.py con PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificacion no son las rutas habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-Prostata-bs32-QLoRA | Adaptador LoRA sobre xlm-roberta-large (~560M base) | 128 tokens | NER en espanol (prostata) | No disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-large | ~560M | 512 tokens | Modelo base multilingue | MIT (segun el repositorio original) | Hugging Face, ampliamente usado |
| BETO (mencionado en la model card) | No disponible | No disponible | NER en espanol | No disponible | Uso academico en el curso |

La comparativa con BETO no puede ser cuantitativa porque la model card solo indica que existio un primer BETO con su limite de tokens por defecto y que las diferencias de configuracion deben declararse. No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Dominio muy restringido: entrenado sobre un corpus de prostata de un curso, por lo que su generalizacion a otros dominios clinicos o textos generales es incierta.
- Longitud de contexto de 128 tokens: textos mas largos deben truncarse o dividirse, con riesgo de perder entidades en los bordes.
- Evaluacion a nivel de subtoken: las metricas (F1 0,964) corresponden a ese protocolo y no son directamente comparables con evaluaciones a nivel de entidad completa.
- Cuatro etiquetas invalidas ignoradas con -100: pueden existir ejemplos mal etiquetados en el corpus que afecten la calidad del ajuste.
- Riesgo de sobreajuste: 10 epocas sobre un dataset academico de tamano no documentado, con seleccion por F1 de validacion pero sin analisis de varianza entre semillas.
- La confianza de una entidad no equivale al F1: no debe usarse la probabilidad de salida como calibracion directa en produccion.
- Solo espanol en la practica, pese a que el modelo base sea multilingue.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-Prostata-bs32-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Datos del curso (Drive): https://drive.google.com/drive/folders/10-yhM5hJbD9lup-oxJST3ZwCuBA5bhUy
- Notebook de referencia citado en la model card: Qlora_xlm_roberta_large_conll2002_16.ipynb (sin URL publica en la informacion disponible)
