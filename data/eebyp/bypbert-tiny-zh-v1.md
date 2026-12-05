# eebyp/BypBERT-tiny-zh-v1

## Resumen

BypBERT-tiny-zh-v1 es un modelo de lenguaje enmascarado (masked language modeling, MLM) en chino, de arquitectura BERT encoder-only y tan solo 8,69 millones de parametros, desarrollado por Yiping Bai (publicado bajo el identificador eebyp en Hugging Face) y derivado de google-bert/bert-base-chinese. Su proposito es ofrecer una alternativa extremadamente ligera para tareas de comprension del lenguaje en chino (clasificacion de texto, NER, extraccion de embeddings de frase y recuperacion semantica) en entornos con recursos muy limitados, como dispositivos moviles o sistemas embebidos.

El modelo se ha preentrenado desde cero con la estrategia MLM estandar sobre 1.287.957 frases extraidas de la Wikipedia en chino, durante 116.000 pasos (5 epocas con reanudacion) en una unica NVIDIA Tesla T4. Cuenta con 4 capas, dimension oculta de 256, 4 cabezas de atencion, dimension de feed-forward de 1.024 y un vocabulario WordPiece de 21.128 tokens heredado de bert-base-chinese. La longitud maxima de secuencia es de 128 tokens.

Su relevancia actual reside en el nicho de los modelos "tiny" para despliegue en el borde y en pipelines de bajo coste: con menos de 9 millones de parametros ocupa unos pocos megabytes en cuantizacion, lo que permite inferencia en CPU y en microcontroladores de gama alta. La contrapartida es una capacidad de memorizacion factica muy limitada: el autor reporta una tasa de acierto en relleno de huecos (MLM top-5) de solo 1/10, por lo que no es apto para tareas de conocimiento o generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (transformer bidireccional) |
| Parametros totales | 8.689.032 (aproximadamente 8,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/int4 posible via herramientas externas) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |
| Dimension oculta | 256 |
| Numero de capas | 4 |
| Cabezas de atencion | 4 |
| Dimension feed-forward | 1.024 |
| Tamano de vocabulario | 21.128 (WordPiece de bert-base-chinese) |
| Tarea de preentrenamiento | masked language modeling (MLM) estandar |
| Modelo base | google-bert/bert-base-chinese |

## Arquitectura y entrenamiento

BypBERT-tiny-zh-v1 es un transformer bidireccional de tipo encoder-only con 4 capas, 4 cabezas de atencion y dimension oculta de 256, lo que da un total de 8,69 M de parametros. Emplea el tokenizador WordPiece de bert-base-chinese (21.128 tokens) y una cabeza de MLM sobre el vocabulario completo. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mecanismos hibridos SSM; es una implementacion canonica de BERT en version reducida.

El preentrenamiento se realizo sobre 1.287.957 frases de la Wikipedia en chino, con un total de 116.000 pasos repartidos en 5 epocas (incluyendo reanudacion desde checkpoint), en una Tesla T4 de 14,6 GB mediante Google Colab Pro, con PyTorch y Transformers 5.17.0. La estrategia de enmascaramiento es MLM estandar, sin whole word masking (WWM) ni MacBERT; el autor anuncia versiones posteriores (v2 con WWM y v3 con MacBERT) en estado planificado. No se reporta uso de RLHF ni DPO, algo esperable en un modelo encoder-only de esta escala.

## Capacidades

- Relleno de huecos (masked language modeling) sobre texto en chino: predice el token enmascarado con una distribucion top-5, aunque con baja precision en nombres propios y terminos de baja frecuencia.
- Extraccion de embeddings de frase mediante el vector `[CLS]` de 256 dimensiones, util para similitud semantica y recuperacion.
- Base para ajuste fino (fine-tuning) en clasificacion de texto, analisis de sentimiento, clasificacion de temas e intenciones.
- Base para ajuste fino en reconocimiento de entidades nombradas (NER) en chino.
- Discriminacion gramatical: el autor reporta 80 % de acierto distinguiendo frases bien ordenadas de frases con orden alterado.
- Sensibilidad al contexto: representaciones distintas para el mismo caracter en contextos diferentes (por ejemplo, "打" en llamar por telefono, jugar al baloncesto y escribir a maquina).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de textos cortos en chino (por ejemplo, categorizacion de tickets de soporte o moderacion de comentarios): se ajusta la cabeza `BertForSequenceClassification` sobre el encoder y se aprovecha la ventana de 128 tokens, suficiente para titulares, mensajes y resenas breves.
- Reconocimiento de entidades nombradas en chino: ajuste fino con una cabeza token-classification para extraer nombres de personas, lugares y organizaciones en documentos cortos o campos estructurados.
- Recuperacion semantica ligera en el borde: se extraen embeddings `[CLS]` de 256 dimensiones y se indexan con similitud coseno en un motor vectorial, lo que permite busquedas semanticas en dispositivos sin GPU.
- Deduplicacion y agrupacion de textos: la similitud entre embeddings permite detectar duplicados o agrupar resenas y consultas por tema, con un coste computacional minimo.
- Filtrado previo en pipelines de datos: como modelo de bajo coste, puede puntuar o clasificar grandes volumenes de texto en chino antes de pasarlos a un modelo mayor, reduciendo el gasto de inferencia.
- Despliegue en moviles y sistemas embebidos: con 8,7 M de parametros cabe en dispositivos con poca memoria y ejecuta inferencia en CPU con latencia de milisegundos para secuencias de hasta 128 tokens.
- Deteccion de errores gramaticales o de orden de palabras: el modelo distingue frases gramaticales de no gramaticales, lo que sirve para preprocesado o control de calidad de textos generados.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks academicos estandar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Metrica | Valor | Referencia / nota |
|---|---|---|
| Perplejidad | 2,05 | Sobre 8 fragmentos extraidos del propio corpus de entrenamiento; linea base aleatoria 21.128 |
| Perplejidad en checkpoint-76000 (75 %) | 3,50 | Sobre 1.287.957 frases |
| Perplejidad en Quick Test (10.000 frases) | 868,90 | 314 pasos |
| MLM top-5 (acierto) | 1/10 (10 %) | 10 frases del corpus de entrenamiento |
| Juicio gramatical | 80,0 % (4/5) | Linea base aleatoria 50 % |
| Similitud media mismo tema | 0,8906 | Embeddings `[CLS]`, coseno |
| Similitud media temas distintos | 0,7841 | Embeddings `[CLS]`, coseno |
| Diferencia de similitud | 0,1065 | Mismo tema menos distinto tema |
| Similitud media del caracter "打" en tres contextos | 0,7653 | Umbral de sensibilidad al contexto < 0,99 |

Advertencia: al evaluarse sobre textos del propio corpus de entrenamiento, la perplejidad de 2,05 refleja ajuste a los datos vistos y no capacidad de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 35 MB de pesos), y decenas de megabytes en int8; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM sirve; el autor entreno en una NVIDIA Tesla T4 de 14,6 GB. Para produccion a gran escala, A100 o H100 no son necesarias y estarian infrautilizadas; una T4 o una RTX 3060 bastan.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers (PyTorch), pipeline `fill-mask`, exportacion a ONNX Runtime, TorchScript o cuantizacion dinamica int8 para CPU; no se documenta soporte especifico para vLLM, llama.cpp u Ollama (este ultimo orientado a modelos generativos).
- Latencia y throughput: no disponibles de forma oficial; por el tamano (8,7 M de parametros, secuencias de 128 tokens) se espera latencia de milisegundos en CPU moderna y throughput de miles de secuencias por segundo en GPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| BypBERT-tiny-zh-v1 | 8,7 M | 128 | zh | Apache 2.0 | MLM estandar, entrenado desde cero sobre Wikipedia zh |
| google-bert/bert-base-chinese | 102 M | 512 | zh | Apache 2.0 | Modelo base de referencia; mayor capacidad y contexto, mas pesado |
| bert-tiny (prajjwal1) | 4,4 M | 512 | en (multilingue en variantes) | Apache 2.0 | Version tiny de BERT para ingles; no especifico de chino |
| DistilBERT multilingue | 135 M | 512 | multilingue | Apache 2.0 | Destilado de BERT; mayor capacidad pero no tan ligero |

La comparativa con modelos chinos tiny especificos no esta disponible en la informacion proporcionada. Frente a bert-base-chinese, BypBERT-tiny-zh-v1 reduce parametros en un factor de aproximadamente 12 y la longitud de contexto de 512 a 128, a cambio de una huella mucho menor.

## Limitaciones y advertencias

- Capacidad factica muy limitada: MLM top-5 de solo 10 % en frases del propio corpus; no es adecuado para preguntras de conocimiento ni relleno de huecos con entidades.
- Ventana de contexto de solo 128 tokens: no sirve para documentos largos ni para modelar dependencias de largo alcance.
- Arquitectura encoder-only: no genera texto; cualquier caso de uso generativo queda fuera de su alcance.
- Entrenado unicamente en chino: no se espera un rendimiento util en castellano ni en otros idiomas.
- Sesgos: al entrenarse sobre Wikipedia en chino, puede heredar sesgos de cobertura, de genero y de representacion de temas de esa fuente; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: en tareas de relleno de huecos puede producir predicciones plausibles pero incorrectas, especialmente en nombres propios y terminos tecnicos.
- Sin benchmarks academicos: las metricas reportadas son internas y sobre el corpus de entrenamiento, por lo que no permiten comparar de forma fiable con otros modelos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Para produccion se recomienda ajuste fino en la tarea concreta y evaluacion sobre datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eebyp/BypBERT-tiny-zh-v1
- Modelo base: https://huggingface.co/bert-base-chinese
- Perfil del autor (ORCID): https://orcid.org/0009-0004-2842-8241
- Paper de BERT (Devlin et al., 2019): no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
