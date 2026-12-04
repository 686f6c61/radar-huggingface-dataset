# goko077/bert-base-uncased-mrpc-cls

## Resumen

`goko077/bert-base-uncased-mrpc-cls` es un ajuste fino de `google-bert/bert-base-uncased` para deteccion de parafrasis (paraphrase detection) sobre el subconjunto MRPC del benchmark GLUE. Lo desarrolla el usuario goko077 y se publica bajo licencia Apache 2.0. El modelo resuelve una tarea de clasificacion binaria de pares de frases: dado un par de oraciones en ingles, predice si son parafrasis (etiqueta 1) o no (etiqueta 0).

Arquitectonicamente es un transformer encoder BERT base con 109.483.778 parametros, sin parametros activos (no es MoE), con una cabeza de clasificacion lineal de dos salidas anadida sobre el pooler de BERT. La longitud de contexto efectiva en entrenamiento se limito a 64 tokens, muy por debajo de los 512 tokens nativos de BERT base.

Su relevancia es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir un pipeline de ajuste fino con busqueda de hiperparametros (Optuna TPE) y evaluacion honesta con multiples semillas. No es un modelo de proposito general ni compite con LLMs modernos; su interes esta en la trazabilidad metodologica del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base con cabeza de clasificacion (`BertForSequenceClassification`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens en entrenamiento (BERT base soporta hasta 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion. Sobre la representacion `[CLS]` se aplica el pooler de BERT, dropout y una capa lineal de dos salidas inicializada de cero. La entrada se formatea como `[CLS] frase1 [SEP] frase2 [SEP]`.

El ajuste fino se realizo sobre los 3.668 pares de entrenamiento de MRPC (GLUE), con busqueda de hiperparametros Optuna TPE de 40 trials promediando tres semillas cada uno, seleccionando por accuracy de validacion. Los hiperparametros finales: learning rate 9.55e-05, 4 epocas, longitud maxima 64, dropout del clasificador 0.102, batch size 32, AdamW con weight decay 0.01, schedule lineal con 10% de warm-up, gradient clipping 1.0, precision mixta bf16 con kernels deterministas y semilla 42. El conjunto de test no se uso en ninguna decision de diseno, solo para la puntuacion final.

## Capacidades

- Clasificacion binaria de pares de frases en ingles: parafrasis (1) o no parafrasis (0).
- Deteccion de similitud semantica a nivel de oracion, limitada a pares de hasta 64 tokens combinados.
- Salida de logits con softmax interpretable como probabilidad de cada clase.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Deduplicacion de preguntas en foros o FAQs: dado un par de preguntas de usuario, el modelo estima la probabilidad de que sean la misma pregunta, permitiendo agrupar hilos duplicados en ingles. Adecuado por su bajo coste computacional y su salida probabilistica calibrada de forma aproximada.
- Deteccion de contenido duplicado en corpus de noticias: comparar titulares o primeras frases de articulos para marcar posibles republicaciones, usando el umbral de probabilidad como filtro configurable.
- Preprocesamiento de datasets de NLP: identificar pares parafrasticos para construir pares positivos en tareas de similitud semantica o entrenamiento contrastivo, siempre que los pares no superen 64 tokens.
- Moderacion de contenido basada en reformulaciones: detectar cuando un usuario reformula una frase prohibida para evadir filtros lexicos, comparando el mensaje contra una lista de referencia.
- Enrutamiento de tickets de soporte: agrupar incidencias entrantes por similitud con tickets historicos resueltos, reduciendo la carga de triaje manual en ingles.
- Evaluacion de sistemas de resumen o traduccion: medir si una hipotesis es parafrasis de una referencia como metrica auxiliar de calidad, aunque con las reservas propias de un modelo entrenado en noticias.

## Benchmarks y rendimiento

| Split | Accuracy | F1 (parafrasis) | Tamano |
|---|---|---|---|
| Validacion | 0.8652 | 0.9050 | 408 pares |
| Test | 0.8406 | 0.8844 | 1.725 pares |

El autor reporta ademas que reentrenar la misma configuracion con diez semillas distintas (1-10) produce accuracy de validacion 0.8478 ± 0.0123 y accuracy de test 0.8260 ± 0.0121 (media ± desviacion tipica). El modelo publicado queda por encima de esa media, lo que sugiere cierta varianza favorable en la semilla 42. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.5 GB en fp32 (109 M parametros), menos de 0.3 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes pequenos.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), `optimum` para exportacion a ONNX, y servidores de inferencia como TGI o vLLM aunque no estan oficialmente soportados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la longitud de secuencia (64 tokens) se espera un throughput alto en GPU y aceptable en CPU, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goko077/bert-base-uncased-mrpc-cls | 109 M | 64 tokens (entrenamiento) | Clasificacion de parafrasis | Apache 2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base, sin ajuste a MRPC | Apache 2.0 | Hugging Face, ampliamente usado |
| textattack/bert-base-uncased-MRPC | 109 M | 128 tokens tipicamente | Clasificacion de parafrasis | Apache 2.0 | Hugging Face, referencia habitual en MRPC |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada para una comparacion numerica directa; las cifras de `textattack/bert-base-uncased-MRPC` no se citan aqui para no inventar datos.

## Limitaciones y advertencias

- MRPC es un conjunto pequeno (3.668 pares de entrenamiento) y proviene de texto periodistico en ingles; la transferencia a otros dominios (legal, medico, conversacional) no esta garantizada.
- El modelo predice "parafrasis" con mas frecuencia que la tasa real: 71.4% de los pares de test frente al 66.5% real, lo que implica un sesgo hacia la clase positiva y posibles falsos positivos.
- La longitud de contexto de 64 tokens en entrenamiento es muy restrictiva; frases largas se truncan y pueden perder informacion critica.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en pares ambiguos o con negacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y no ha pasado por validacion de la comunidad.
- No se han publicado evaluaciones de sesgo ni de robustez frente a adversarial examples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goko077/bert-base-uncased-mrpc-cls
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE/MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
