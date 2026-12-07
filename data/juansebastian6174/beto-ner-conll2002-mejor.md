# JuanSebastian6174/beto-ner-conll2002-mejor

## Resumen

beto-ner-conll2002-mejor es un modelo de reconocimiento de entidades nombradas (NER) en castellano, obtenido mediante ajuste fino del modelo base BETO (dccuchile/bert-base-spanish-wwm-cased) sobre el corpus CoNLL-2002. Lo desarrolla el usuario JuanSebastian6174 como parte de un taller final de procesamiento de lenguaje natural, y se distribuye a traves de Hugging Face con la libreria transformers.

El modelo resuelve la tarea de etiquetado a nivel de token (token-classification) para cuatro categorias de entidades: persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC). Se trata de una arquitectura transformer encoder de tipo BERT en su variante BETO, con 109.267.209 parametros totales y pesos en formato safetensors, lo que lo situa en la gama de modelos base (~110M) manejables en hardware de consumo.

Su relevancia practica es limitada pero concreta: ofrece un punto de partida rapido para pipelines de extraccion de entidades en castellano con metricas de test declaradas (F1 de entidad 0.8769). No obstante, el repositorio no incluye informacion sobre licencia, datos de entrenamiento detallados ni resultados de benchmarks mas alla de los reportados por el autor, por lo que debe evaluarse con cautela antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BETO, bert-base-spanish-wwm-cased) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BETO admite 512 tokens, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | es (castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de dccuchile/bert-base-spanish-wwm-cased, un encoder transformer de tipo BERT entrenado con enmascaramiento de palabras completas (whole word masking) sobre corpus en castellano. La cabeza de clasificacion es de token-classification con nueve etiquetas en esquema BIO: O, B-LOC, I-LOC, B-MISC, I-MISC, B-ORG, I-ORG, B-PER, I-PER.

El ajuste se realizo sobre el corpus CoNLL-2002 con los siguientes hiperparametros declarados: lote de 8, tasa de aprendizaje 3e-05, 6 epocas efectivas (maximo de 8 con parada temprana y paciencia 3), warmup del 10 % y weight decay de 0,01. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (improcedentes en un modelo encoder de clasificacion). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de entidades nombradas en castellano: extrae menciones de persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC) a nivel de token.
- Etiquetado en esquema BIO con fronteras de entidad explicitas mediante etiquetas B- e I-.
- Procesamiento de secuencias de hasta 512 tokens (limite del encoder BETO subyacente, no declarado en la model card).
- Clasificacion por token, apta para integrarse en pipelines de transformers con `pipeline("token-classification")`.
- No soporta tool calling ni function calling: es un modelo de clasificacion, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al castellano; no se declaran otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en noticias: procesar articulos periodisticos en castellano para poblar bases de datos de personas, organizaciones y lugares mencionados, aprovechando la ventana de 512 tokens del encoder BETO para parrafos completos.
- Enriquecimiento de documentos legales o administrativos: detectar nombres de personas y organismos en contratos o expedientes para indexacion y busqueda semantica posterior.
- Anonimizacion y seudonimizacion de datos personales: localizar menciones de PER y ORG en textos antes de su publicacion o comparticion, como paso previo a la sustitucion por marcadores.
- Analisis de redes de actores en textos: construir grafos de co-ocurrencia de entidades (persona-organizacion-lugar) en corpus de noticias o informes para estudios de relaciones.
- Preprocesado para sistemas de recuperacion de informacion: etiquetar entidades en documentos para mejorar la indexacion y los filtros por tipo de entidad en motores de busqueda internos.
- Generacion de datasets etiquetados: usar el modelo como anotador automatico de baja latencia en corpus grandes, con revision humana posterior de las etiquetas de menor confianza.
- Linea base en experimentos academicos: servir como referencia de NER en castellano sobre CoNLL-2002 para comparar con modelos mayores o con arquitecturas alternativas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de CoNLL-2002 (metricas seqeval a nivel de entidad):

| Metrica | Valor |
|---|---|
| Precision | 0.8675 |
| Recall | 0.8865 |
| F1 (entidad) | 0.8769 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares aportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 para los 109M de parametros, y en torno a 0,25 GB en FP16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es mas que suficiente. Tambien puede ejecutarse en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `pipeline("token-classification")`, servidores de inferencia compatibles con transformers (por ejemplo, Text Generation Inference no aplica por ser encoder; usar servidores de clasificacion como los basados en FastAPI o TorchServe), exportacion a ONNX para inferencia optimizada. No se documenta soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU para lotes de secuencias cortas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-ner-conll2002-mejor | 109,3M | no disponible (base BETO: 512) | NER castellano (CoNLL-2002) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 109,3M | 512 | Modelo base castellano (no NER) | no disponible en la informacion | Hugging Face |
| Modelos NER castellano de referencia sobre CoNLL-2002 | no disponible | no disponible | NER castellano | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. La unica referencia solida es el modelo base BETO, del que este modelo hereda arquitectura y tamano, anadiendo la cabeza de clasificacion de entidades.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- Dominio restringido: entrenado sobre CoNLL-2002, un corpus de noticias; el rendimiento puede degradarse en dominios como textos clinicos, legales o conversacionales.
- Esquema de etiquetas fijo: solo reconoce PER, ORG, LOC y MISC; no cubre otras entidades (fechas, cantidades, productos) sin reentrenamiento.
- Riesgo de alucinacion: al ser un modelo de clasificacion no genera texto libre, pero puede producir etiquetas erroneas o fronteras de entidad incorrectas en textos ambiguos o con entidades anidadas.
- Sesgos: no se documenta analisis de sesgos; al derivar de BETO, puede heredar sesgos presentes en los corpus de entrenamiento del modelo base.
- Limitaciones de contexto: la ventana efectiva es la del encoder BETO (512 tokens), no declarada en la model card; textos mas largos requieren segmentacion.
- Un solo idioma: castellano exclusivamente; no se garantiza comportamiento en otras lenguas.
- Repositorio con cero descargas y sin validacion externa: las metricas son autodeclaradas y no han sido replicadas por terceros.
- Sin informacion sobre datos de entrenamiento ni proceso de anotacion: dificulta evaluar la calidad y representatividad del corpus utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/beto-ner-conll2002-mejor
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Corpus CoNLL-2002 (referencia de la tarea): https://www.clips.uantwerpen.be/conll2002/ner/
