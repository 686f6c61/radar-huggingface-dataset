# Ahmed-Tarek0/ner-distilbert-conll2003

## Resumen

`ner-distilbert-conll2003` es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de `distilbert-base-cased` sobre el corpus CoNLL-2003. Lo desarrolla Ahmed-Tarek0 como parte de un proyecto comparativo mas amplio que enfrenta una LSTM, una BiLSTM, una BiLSTM+CRF y este transformer afinado sobre los mismos datos y particiones. El modelo etiqueta tokens con cuatro tipos de entidad (PER, ORG, LOC y MISC) siguiendo el esquema IOB2, y esta pensado para extraer personas, organizaciones y localizaciones de texto periodistico corto en ingles.

Arquitectura DistilBERT: un transformer encoder destilado de BERT-base, con 6 capas, 65.197.833 parametros y un tokenizador WordPiece case-sensitive (`distilbert-base-cased`). El contexto maximo es de 512 tokens, herencia directa de la familia BERT. El modelo es pequeno (repo de 0,3 GB) y cabe holgadamente en cualquier GPU de consumo, incluso en CPU para cargas moderadas.

Su relevancia practica es la de un baseline NER ligero y rapido con licencia MIT: alcanza un F1 micro de 0,892 en el test de CoNLL-2003, un resultado competitivo para un modelo de 65M de parametros, y su integracion con el pipeline `token-classification` de Transformers es inmediata. Es una opcion sensata para prototipos, extraccion de entidades en pipelines de noticias y como referencia frente a arquitecturas BiLSTM+CRF en entornos con restricciones de latencia o de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 65.197.833 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de la familia BERT; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien compatible con PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-cased`, un transformer encoder de 6 capas y 65M de parametros obtenido por destilacion de BERT-base. Sobre esa base se anade una cabeza de clasificacion token a token para las etiquetas IOB2 de CoNLL-2003 (PER, ORG, LOC, MISC y O). El entrenamiento consistio en 3 epocas con learning rate 5e-5 y batch size 32. Un detalle tecnico relevante: las etiquetas se alinearon de modo que solo se supervisa el primer sub-token de cada palabra, mientras que el resto se enmascara con `-100` en la funcion de perdida. Esto evita que el modelo aprenda etiquetas artificiales en las continuaciones de palabras y explica por que el pipeline debe usar `aggregation_strategy="first"`.

No se documenta en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de CoNLL-2003, ni si hubo fases de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal: es un fine-tuning convencional de clasificacion de tokens.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con cuatro tipos: persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC).
- Etiquetado a nivel de token con esquema IOB2, integrable en el pipeline `token-classification` de Hugging Face Transformers.
- Extraccion de entidades en texto periodistico corto en ingles, su dominio de entrenamiento.
- Agregacion de entidades a nivel de palabra con `aggregation_strategy="first"`, necesaria por el esquema de supervision empleado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en pipelines de noticias: dado un feed de titulares y cuerpos de noticia en ingles, el modelo identifica personas, organizaciones y lugares para enriquecer indices, grafos de conocimiento o sistemas de recomendacion. Su F1 de 0,892 en CoNLL-2003 lo hace adecuado para este dominio concreto.
- Enriquecimiento de bases de datos documentales: procesar articulos o informes en ingles para poblar tablas de entidades y relaciones, con un coste de inferencia bajo gracias a sus 65M de parametros.
- Preprocesado para busqueda y recuperacion: etiquetar consultas y documentos con entidades para construir filtros facetados por persona, organizacion o localizacion.
- Moderacion y analisis de contenido: detectar menciones a personas y organizaciones en textos generados por usuarios para su revision o para alimentar sistemas de trazabilidad.
- Baseline en investigacion: servir como referencia transformer ligera frente a arquitecturas recurrentes (LSTM, BiLSTM, BiLSTM+CRF) en experimentos academicos sobre CoNLL-2003, que es precisamente el contexto del proyecto del autor.
- Prototipado rapido en CPU: al caber en cualquier maquina y no requerir GPU, permite validar flujos de extraccion de entidades antes de escalar a modelos mayores.
- Anonimizacion asistida de documentos: localizar nombres de personas (PER) en textos en ingles para su seudonimizacion previa a la publicacion o al envio a terceros.

## Benchmarks y rendimiento

Evaluacion micro-promediada en el split de test de CoNLL-2003, segun la model card:

| Metrica | Valor |
|---|---|
| F1 (micro) | 0,892 |

F1 por tipo de entidad:

| Entidad | F1 |
|---|---|
| PER | 0,953 |
| ORG | 0,863 |
| LOC | 0,919 |
| MISC | 0,764 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparaciones numericas con las variantes LSTM, BiLSTM y BiLSTM+CRF del mismo proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB de pesos, con overhead de activaciones minimo; en la practica cabe en cualquier GPU con 1-2 GB libres.
- VRAM estimada en fp16: alrededor de 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, una RTX 4090, A100 o H100 ofrecen throughput muy alto, aunque el modelo no las necesita. Tambien funciona bien en GPUs de gama baja (GTX 1650, T4) y en CPU.
- Cabe en GPU de consumo: si, en practicamente todas, incluidas integradas con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: pipeline `token-classification` de Transformers, servidores de inferencia como TGI o vLLM (soporte de modelos encoder limitado; comprobar compatibilidad), exportacion a ONNX Runtime, y despliegue en CPU con PyTorch. No se documenta soporte GGUF/llama.cpp, que esta orientado a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera inferencia en el orden de milisegundos por frase corta en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ner-distilbert-conll2003 | 65,2 M | 512 | 0,892 (micro) | MIT | Hugging Face |
| dslim/bert-base-NER | ~110 M | 512 | no disponible en esta ficha | MIT | Hugging Face |
| BiLSTM+CRF (proyecto del autor) | no disponible | no disponible | no disponible | no disponible | GitHub del autor |

La comparacion cuantitativa con alternativas no puede completarse con los datos disponibles: no se han publicado en la informacion proporcionada los resultados de `dslim/bert-base-NER` ni los de las variantes recurrentes del mismo proyecto. Como referencia cualitativa, este modelo ofrece un tamano menor (65M frente a ~110M de BERT-base) a costa de una arquitectura destilada de 6 capas, lo que reduce coste de inferencia y memoria.

## Limitaciones y advertencias

- Solo se superviso el primer sub-token de cada palabra durante el entrenamiento; es obligatorio usar `aggregation_strategy="first"` en el pipeline, ya que con `"simple"` las palabras que se dividen en varios sub-tokens pueden fragmentarse en entidades multiples.
- El modelo se entreno con texto periodistico en ingles predominantemente occidental; nombres y organizaciones fuera de esa distribucion pueden clasificarse mal. Ejemplo documentado: el club egipcio "Al Ahly" a veces se etiqueta como PER en lugar de ORG.
- El rendimiento cae bruscamente en texto sin mayusculas, ya que la capitalizacion es una senal fuerte en la que se apoya el modelo. Advertencia importante para texto de redes sociales, chats o transcripciones.
- Riesgo de alucinacion no aplicable en sentido estricto (modelo discriminativo), pero si de falsos positivos y negativos en la extraccion de entidades, especialmente en la categoria MISC (F1 0,764).
- Limitacion de idioma: solo ingles; no debe usarse con texto en castellano ni otros idiomas sin reentrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones del dataset CoNLL-2003 para usos derivados.
- Para produccion: validar el comportamiento con `aggregation_strategy="first"`, monitorizar el rendimiento en el dominio concreto y considerar el reentrenamiento si el texto de entrada difiere del estilo periodistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmed-Tarek0/ner-distilbert-conll2003
- Repositorio GitHub del proyecto (codigo, notebook de entrenamiento y demo): https://github.com/Ahmed-Tarek0/NER-System
- Dataset CoNLL-2003 en Hugging Face: https://huggingface.co/datasets/eriktks/conll2003
- Paper de CoNLL-2003 (Tjong Kim Sang y De Meulder, 2003), citado en la model card: no se incluye URL en la informacion disponible.
