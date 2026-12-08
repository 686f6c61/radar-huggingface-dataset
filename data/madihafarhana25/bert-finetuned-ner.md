# madihafarhana25/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de google-bert/bert-base-cased sobre un conjunto de datos no especificado por el autor. Lo publica el usuario madihafarhana25 en Hugging Face y sigue el pipeline de token-classification de la libreria transformers. El modelo resuelve la tarea de etiquetado a nivel de token, es decir, asignar una categoria (persona, organizacion, localizacion u otras) a cada token de un texto de entrada.

Se trata de un BERT base con 107.726.601 parametros en formato safetensors, lo que corresponde a la arquitectura transformer encoder clasica de 12 capas y 768 dimensiones ocultas de bert-base-cased. El autor declara en la model card unos resultados de evaluacion de precision 0,9344, recall 0,9514, F1 0,9428 y accuracy 0,9862 sobre un conjunto de validacion no descrito.

Su relevancia es limitada y practica: sirve como ejemplo de fine-tuning de BERT para NER con la libreria transformers, pero carece de documentacion sobre el dataset de entrenamiento, los idiomas soportados y las etiquetas del esquema NER, lo que dificulta su uso directo en produccion sin una validacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (bert-base-cased admite hasta 512 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de bert-base-cased, un transformer encoder con atencion bidireccional, 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, adaptado a token-classification mediante una capa de clasificacion sobre las representaciones de cada token. El fine-tuning se realizo con el Trainer de transformers usando AdamW con betas (0,9, 0,999), epsilon 1e-8, learning rate 2e-5, scheduler lineal, batch de entrenamiento y evaluacion de 8, semilla 42 y 3 epocas, alcanzando 5268 pasos de entrenamiento.

El dataset de entrenamiento no se especifica en la model card ("unknown dataset"), por lo que se desconoce el numero de tokens, la composicion del corpus y el esquema de etiquetas NER empleado. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un fine-tuning supervisado convencional. Las versiones de framework declaradas son transformers 5.24.0, PyTorch 2.14.1+cu130, datasets 4.8.5 y tokenizers 0.23.3.

## Capacidades

- Reconocimiento de entidades nombradas a nivel de token (token-classification) sobre texto en el idioma del dataset de entrenamiento, que no se especifica.
- Generacion de etiquetas BIO/BILUO u otro esquema segun el mapeo id2label del modelo, no documentado en la model card.
- No soporta generacion de texto libre, razonamiento, codigo ni matematicas: es un encoder discriminativo, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; hereda el vocabulario de bert-base-cased, que es predominantemente ingles, pero el autor no declara idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en textos no estructurados: el modelo etiqueta tokens como personas, organizaciones o lugares, adecuado para pipelines de enriquecimiento de documentos siempre que se valide el esquema de etiquetas contra el id2label del repositorio.
- Preprocesado para sistemas de busqueda y recuperacion: la deteccion de entidades permite indexar documentos por nombres propios y organizaciones, util como paso previo a un motor de busqueda.
- Anonimizacion y seudonimizacion de datos personales: la deteccion de entidades tipo persona permite enmascarar nombres en textos antes de almacenarlos, aunque requiere validar la cobertura real del modelo.
- Construccion de grafos de conocimiento: las entidades extraidas pueden alimentar relaciones entre personas y organizaciones en un pipeline de extraccion de informacion.
- Etiquetado asistido en anotacion humana: el modelo puede preetiquetar corpus para que anotadores humanos revisen y corrijan, reduciendo el coste de creacion de datasets NER.
- Clasificacion de correos y documentos entrantes: la deteccion de organizaciones y localizaciones permite enrutar tickets o correos hacia departamentos concretos.
- Base para fine-tuning adicional: al ser un checkpoint BERT base ya ajustado a token-classification, puede servir como punto de partida para dominios especificos con un dataset propio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluacion (no se especifica el dataset):

| Metrica | Valor |
|---|---|
| Loss | 0,0637 |
| Precision | 0,9344 |
| Recall | 0,9514 |
| F1 | 0,9428 |
| Accuracy | 0,9862 |

Evolucion durante el entrenamiento:

| Epoca | Paso | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 1756 | 0,0683 | 0,9042 | 0,9312 | 0,9175 | 0,9810 |
| 2.0 | 3512 | 0,0679 | 0,9336 | 0,9468 | 0,9402 | 0,9850 |
| 3.0 | 5268 | 0,0637 | 0,9344 | 0,9514 | 0,9428 | 0,9862 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. El model-index del autor esta vacio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (107,7 M de parametros), mas activaciones y overhead; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en FP16: aproximadamente 0,22 GB para pesos; cabe en GPUs integradas y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequenos. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente.
- Despliegue: compatible con transformers (pipeline de token-classification), con endpoints_compatible segun los tags, y con servidores de inferencia como TGI o vLLM aunque no se documenta configuracion especifica. No hay versiones GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; al ser un BERT base, la inferencia en CPU es viable para lotes pequenos y en GPU el throughput es alto, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| madihafarhana25/bert-finetuned-ner | 107,7 M | no disponible (BERT base: 512) | NER | apache-2.0 | Hugging Face, 53 descargas |
| google-bert/bert-base-cased | 108 M | 512 | encoder general | apache-2.0 | Hugging Face, ampliamente usado |
| dslim/bert-base-NER | 108 M | 512 | NER (CoNLL-2003) | apache-2.0 | Hugging Face, muy usado |
| FacebookAI/roberta-base | 125 M | 512 | encoder general | MIT | Hugging Face |

La comparacion con dslim/bert-base-NER es la mas directa por tarea y tamano, pero no se dispone de resultados comparativos del modelo evaluado frente a el en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento y el esquema de etiquetas no estan documentados, por lo que no se puede saber que entidades detecta ni con que formato de salida.
- Los idiomas soportados no se declaran; el vocabulario de bert-base-cased es principalmente ingles, lo que limita el uso en castellano sin validacion previa.
- Riesgo de alucinacion y de falsos positivos en la deteccion de entidades, especialmente en dominios alejados del corpus de entrenamiento.
- Los resultados de evaluacion (F1 0,9428) proceden de un conjunto no descrito y no son verificables de forma independiente.
- Licencia apache-2.0 permite uso comercial, pero al no documentarse el dataset de entrenamiento no se puede descartar que este incluya datos con restricciones adicionales.
- Modelo con 0 likes y 53 descargas: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No hay versiones cuantizadas ni formatos alternativos de pesos publicados, lo que limita el despliegue en entornos sin transformers.
- La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madihafarhana25/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Documentacion de token-classification en transformers: https://huggingface.co/docs/transformers/tasks/token_classification
