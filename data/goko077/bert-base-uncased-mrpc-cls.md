# goko077/bert-base-uncased-mrpc-cls

## Resumen

`goko077/bert-base-uncased-mrpc-cls` es un ajuste fino de `google-bert/bert-base-uncased` para la tarea de deteccion de parafrasis del conjunto GLUE/MRPC. El autor, goko077, parte del checkpoint base de BERT (encoder transformer de 12 capas y 109.483.778 parametros) y le anade una cabeza de clasificacion de secuencias con dos salidas mediante `BertForSequenceClassification`. El modelo recibe un par de frases tokenizado como `[CLS] frase1 [SEP] frase2 [SEP]` y devuelve la probabilidad de que ambas sean parafrasis.

El problema que resuelve es acotado pero util: decidir si dos oraciones en ingles expresan el mismo contenido semantico. Es relevante como pieza de evaluacion y como ejemplo de ajuste fino reproducible, ya que el autor documenta con detalle la busqueda de hiperparametros (Optuna TPE, 40 ensayos), la semilla y la variabilidad entre semillas. No es un modelo generativo ni un asistente: es un clasificador discriminativo de proposito especifico.

Con 37 descargas y 0 likes en el momento de la consulta, se trata de un artefacto pequeno (0,4 GB de repositorio) orientado a experimentacion y a tareas de deduplicacion o comparacion de textos en ingles, no a despliegues generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, 768 de hidden size) con cabeza de clasificacion de secuencias |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens por par (longitud maxima usada en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 109 M de parametros, fp32 y bf16 son viables) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag del repositorio); tokenizer en `tokenizer.json` y `vocab.txt` |

## Arquitectura y entrenamiento

Se trata de un BERT base estandar: encoder transformer bidireccional de 12 capas con atencion multi-cabeza, preentrenado originalmente por Google y ajustado aqui para clasificacion de pares de frases. La capa de clasificacion nueva toma el estado oculto final del token `[CLS]`, lo pasa por el pooler de BERT, dropout y una capa lineal de dos salidas (0 = no parafrasis, 1 = parafrasis).

El ajuste fino se realizo sobre los 3.668 pares de entrenamiento de MRPC. Los hiperparametros se eligieron con una busqueda Optuna (TPE) de 40 ensayos sobre la exactitud de validacion, promediando tres semillas por ensayo; el conjunto de test no participo en ninguna decision. La configuracion final usa learning rate 9,55e-05, 4 epocas, longitud maxima de 64 tokens, dropout de clasificador 0,102, batch size 32, AdamW con weight decay 0,01, schedule lineal con 10% de warm-up, gradient clipping 1,0 y precision mixta bf16 con kernels deterministas y semilla 42. No se menciona RLHF ni DPO, algo esperable en un clasificador de este tipo.

Un detalle tecnico relevante es la reproducibilidad: el autor verifica que la tokenizacion rapida por defecto produce las mismas predicciones que en entrenamiento, y advierte que el tokenizador lento (`use_fast=False`) trunca de forma distinta los pares de mas de 64 tokens en 157 de los 2.133 pares de validacion y test, lo que altera ligeramente las metricas.

## Capacidades

- Clasificacion binaria de pares de frases en ingles: decide si dos oraciones son parafrasis o no.
- Salida de probabilidades calibradas de forma aproximada mediante softmax sobre dos logits.
- Procesamiento de pares con el formato `[CLS] frase1 [SEP] frase2 [SEP]` y `token_type_ids` diferenciados.
- Inferencia determinista en bf16 y fp32 (misma prediccion en todos los pares de validacion y test segun el autor).
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se documenta transferencia a otros idiomas.

## Casos de uso

- Deduplicacion de contenidos: comparar titulares o resumenes de noticias en ingles para detectar articulos que cubren el mismo hecho, usando el clasificador como filtro previo a una revision humana.
- Deteccion de parafrasis en control de calidad de traducciones: verificar que dos versiones de una misma frase en ingles mantienen el mismo significado antes de publicarlas.
- Agrupacion de preguntas frecuentes: agrupar preguntas de usuarios que reformulan la misma consulta, alimentando un sistema de FAQ o de enrutamiento a respuestas existentes.
- Filtrado en pipelines de datos de entrenamiento: eliminar pares de frases casi identicas en corpus de instrucciones o de dialogo para reducir redundancia antes de entrenar otros modelos.
- Evaluacion de sistemas de resumen o reescritura: medir si la salida de un sistema de parafraseo conserva el significado de la entrada original en ingles.
- Deteccion de plagio a pequena escala: comparar fragmentos de texto cortos (hasta 64 tokens por par) para senalar posibles reescrituras.
- Componente de un pipeline de moderacion o busqueda semantica ligera: al ser un modelo de 109 M de parametros, puede ejecutarse en CPU en entornos con recursos limitados para tareas de comparacion masiva.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (exactitud y F1 de la clase parafrasis):

| Split | Exactitud | F1 (parafrasis) |
|---|---|---|
| Validacion (408 pares) | 0,8652 | 0,9050 |
| Test (1.725 pares) | 0,8406 | 0,8844 |

El autor indica ademas que reentrenar la misma configuracion con diez semillas distintas (1-10) da una exactitud de validacion de 0,8478 ± 0,0123 y de test de 0,8260 ± 0,0121, y que este checkpoint concreto queda por encima de esa media. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 y 0,25 GB en bf16/fp16 para los pesos; con activaciones y batch pequeno, menos de 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, y tambien en A100/H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer e incluso en CPU para lotes pequenos; el autor verifico la carga en CPU con transformers 4.57.6.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, ONNX Runtime, TorchScript o servicios de inferencia ligeros; vLLM y TGI no son adecuados porque estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goko077/bert-base-uncased-mrpc-cls | 109,5 M | 64 tokens por par | Clasificacion de parafrasis (MRPC) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| RoBERTa base ajustado en MRPC | no disponible | 512 tokens | Clasificacion de parafrasis | MIT (RoBERTa) | Hugging Face |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- MRPC es un conjunto pequeno (3.668 pares de entrenamiento) y procede de texto periodistico en ingles, por lo que la transferencia a otros dominios (legal, medico, conversacional) no esta garantizada.
- El modelo predice "parafrasis" con mas frecuencia de la real: 71,4% de los pares de test frente al 66,5% real, lo que implica un sesgo hacia la clase positiva.
- Ventana de contexto muy corta (64 tokens por par); los pares mas largos se truncan y pueden perder informacion relevante.
- Solo ingles; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si puede producir clasificaciones erroneas con alta confianza en pares ambiguos o fuera de dominio.
- La tokenizacion lenta (`use_fast=False`) altera la truncacion en 157 de los 2.133 pares de validacion y test y baja la exactitud de test a 0,8394; debe usarse el tokenizador rapido por defecto para reproducir los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.
- El repositorio tiene muy poca traccion (37 descargas, 0 likes) y no hay evidencia de mantenimiento futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goko077/bert-base-uncased-mrpc-cls
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE/MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper original de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
