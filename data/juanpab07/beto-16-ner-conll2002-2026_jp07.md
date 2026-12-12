# Juanpab07/beto-16-ner-conll2002-2026_JP07

## Resumen

beto-16-ner-spanish-2026_JP07 es un modelo de reconocimiento de entidades nombradas (NER) en castellano, obtenido mediante fine-tuning del checkpoint BETO (dccuchile/bert-base-spanish-wwm-uncased) sobre el corpus CoNLL-2002 en su version espanola. Lo desarrolla el usuario Juanpab07 y se publica como un modelo de clasificacion de tokens (token-classification) listo para usar con la libreria transformers. El modelo resuelve la tarea de etiquetado secuencial de entidades (personas, organizaciones, lugares y grupos miscelaneos) sobre texto en espanol.

Arquitectonicamente es un transformer encoder puro de tipo BERT, con 109.267.209 parametros totales y pesos en formato safetensors. Se trata de un modelo encoder-only sin capacidades generativas: no produce texto libre ni razonamiento, solo asigna una etiqueta BIO a cada token de entrada. Su interes practico reside en que ofrece un rendimiento razonable (F1 de 0,8353 en el conjunto de evaluacion) sobre una base bien conocida y ligera, apta para despliegues de bajo coste.

El modelo es relevante para pipelines de extraccion de informacion en produccion donde se necesita un NER rapido y determinista en espanol, sin los costes de inferencia de un modelo generativo. La model card es escasa (generada automaticamente por el Trainer) y no documenta usos previstos ni limitaciones, por lo que la evaluacion debe apoyarse en los datos de entrenamiento declarados y en las metricas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, uncased) |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BETO usa 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | dccuchile/bert-base-spanish-wwm-uncased |
| Dataset de entrenamiento | eriktks/conll2002 |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de BETO, un BERT base entrenado especificamente para espanol con whole word masking y vocabulario uncased. Sobre esa base se anade una cabeza de clasificacion de tokens para el esquema de entidades de CoNLL-2002 (PER, LOC, ORG, MISC en formato BIO). El fine-tuning se realizo con el Trainer de transformers, usando AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, learning rate de 2e-05, scheduler lineal, batch de 16 en entrenamiento y evaluacion, 6 epocas, semilla 42 y precision mixta nativa (AMP).

El conjunto de entrenamiento declarado es eriktks/conll2002, el corpus clasico de NER en espanol. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del split, y no menciona tecnicas de RLHF, DPO ni innovaciones arquitectonicas adicionales. El proceso de entrenamiento muestra sobreajuste a partir de la epoca 3: la perdida de validacion toca minimo en la epoca 2 (0,1357) y asciende hasta 0,1771 en la epoca 6, mientras que la perdida de entrenamiento baja de 0,2197 a 0,0211. El mejor F1 de validacion se alcanza en la ultima epoca reportada (0,8353), lo que sugiere que el checkpoint final no es necesariamente el optimo en terminos de generalizacion.

## Capacidades

- Reconocimiento de entidades nombradas en espanol: etiqueta tokens como persona (PER), lugar (LOC), organizacion (ORG) y miscelanea (MISC).
- Clasificacion de tokens a nivel de secuencia con salida BIO, adecuada para extraccion estructurada de informacion.
- Procesamiento de texto en espanol unicamente; no soporta otros idiomas de forma declarada.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No implementa modo thinking, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al espanol; el vocabulario uncased de BETO esta orientado a ese idioma.

## Casos de uso

- Extraccion de entidades en articulos de prensa: el modelo identifica personas, organizaciones y lugares en textos periodisticos en espanol, permitiendo construir indices de entidades y grafos de relaciones para busqueda o analitica editorial.
- Anonimizacion y seudonimizacion de datos personales: al detectar etiquetas PER en documentos, se puede enmascarar informacion personal antes de almacenar o compartir textos, util en cumplimiento de proteccion de datos.
- Enriquecimiento de bases de datos CRM: procesar correos y notas de clientes para extraer nombres de empresas y localizaciones y poblar campos estructurados automaticamente.
- Preprocesamiento para sistemas de recuperacion de informacion (RAG): etiquetar entidades en documentos antes de indexarlos, lo que permite filtrar o ponderar por entidad en la busqueda.
- Analisis de documentos legales y administrativos: deteccion de organizaciones y lugares citados en contratos o expedientes para revision asistida.
- Clasificacion de menciones en redes sociales o foros: extraer organizaciones y lugares de comentarios en espanol para monitorizacion de marca o analisis de opinion.
- Componente ligero en pipelines de bajo coste: al ser un encoder de 109 M de parametros, puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para procesamiento por lotes de grandes volumenes de texto sin coste elevado de inferencia.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluacion (no se especifica el split exacto). Se presentan tal cual, sin comparacion con otros modelos porque la informacion disponible no incluye resultados de terceros.

| Metrica | Valor |
|---|---|
| Loss | 0,1771 |
| Precision | 0,8316 |
| Recall | 0,8391 |
| F1 | 0,8353 |
| Accuracy | 0,9643 |

Evolucion por epoca (validacion):

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,1420 | 0,7985 | 0,7694 | 0,7837 | 0,9578 |
| 2 | 0,1357 | 0,8217 | 0,8251 | 0,8234 | 0,9635 |
| 3 | 0,1401 | 0,8207 | 0,8459 | 0,8331 | 0,9641 |
| 4 | 0,1580 | 0,8101 | 0,8264 | 0,8182 | 0,9625 |
| 5 | 0,1754 | 0,8326 | 0,8321 | 0,8323 | 0,9643 |
| 6 | 0,1771 | 0,8316 | 0,8391 | 0,8353 | 0,9643 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 109 M de parametros, mas el overhead de activaciones; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequenos. Para alto throughput, una RTX 3060, RTX 4090 o T4 son mas que suficientes. A100/H100 no aportan ventaja significativa para este tamano.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (este ultimo orientado a generativos, por lo que no es la opcion natural). Ollama y llama.cpp no aplican a un encoder BERT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera procesamiento de cientos de secuencias por segundo en GPU y decenas en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-16-ner-spanish-2026_JP07 | 109,3 M | no disponible | NER espanol | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | ~110 M | 512 | modelo base (MLM) | no disponible | Hugging Face |
| Modelos NER espanoles de referencia (p. ej. fine-tunes de BETO sobre CoNLL-2002) | ~110 M | 512 | NER espanol | variable | Hugging Face |

Los datos de rendimiento de las alternativas no estan disponibles en la informacion consultada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos ni limitaciones; la evaluacion debe basarse en las metricas declaradas.
- Sobreajuste probable: la perdida de validacion minima se alcanza en la epoca 2 y aumenta hasta la 6, por lo que el checkpoint final puede generalizar peor que uno intermedio.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la deteccion de entidades, especialmente en dominios distintos al de CoNLL-2002 (noticias).
- Limitacion de idioma: solo espanol; el vocabulario uncased de BETO puede degradar el rendimiento con mayusculas, siglas o texto informal.
- Limitacion de contexto: no confirmada en la model card; el modelo base BETO esta limitado a 512 tokens, lo que obliga a trocear documentos largos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base y del dataset antes de usarlo en produccion.
- El dataset CoNLL-2002 tiene un esquema de cuatro entidades (PER, LOC, ORG, MISC); el modelo no cubre otras categorias (fechas, cantidades, productos) sin reentrenamiento.
- Sin garantias de mantenimiento: 26 descargas y 0 likes en el momento de la consulta, lo que indica baja validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-16-ner-conll2002-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Dataset CoNLL-2002 (espanol): https://huggingface.co/datasets/eriktks/conll2002
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
