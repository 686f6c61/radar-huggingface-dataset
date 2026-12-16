# armpln/clasificador-es-sentimiento

## Resumen

`armpln/clasificador-es-sentimiento` es un clasificador binario de sentimiento en espanol obtenido mediante ajuste fino de `mrm8488/electricidad-base-discriminator`, un ELECTRA de tipo base preentrenado sobre texto en espanol. El modelo resuelve una tarea acotada: asignar la etiqueta `LABEL_1` (positivo) o `LABEL_0` (negativo) a resenas cortas en espanol, con especial enfasis en el dominio de hoteles y alojamiento, que domina los datos de entrenamiento.

El modelo tiene 109.852.418 parametros y se distribuye en formato `safetensors` para la libreria `transformers`, con un tamano de repositorio de 0,4 GB. Fue entrenado como trabajo academico universitario sobre el conjunto `mteb/SpanishSentimentClassification` (1.029 ejemplos de entrenamiento y 147 de validacion), con una precision declarada de 0,9660 sobre el conjunto de validacion.

Su relevancia es limitada pero util como referencia: es un ejemplo limpio y reproducible de ajuste fino de un encoder ligero para clasificacion de sentimiento en espanol, con hiperparametros documentados y curva de entrenamiento publicada. No obstante, el desequilibrio de clases (83 % positivos frente a 17 % negativos) y el reducido tamano del conjunto de datos condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador base), `ElectraForSequenceClassification` |
| Parametros totales | 109.852.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la del modelo base; truncado con `truncation=True`) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; admite cuantizacion posterior con herramientas estandar de `transformers`) |
| Idiomas soportados | espanol |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA de tamano base, heredado de `mrm8488/electricidad-base-discriminator`, con una cabeza de clasificacion de secuencias de dos clases (`ElectraForSequenceClassification`). ELECTRA emplea un esquema de preentrenamiento con discriminador frente a generador, en el que el modelo aprende a distinguir tokens reemplazados por un generador auxiliar; esta arquitectura resulta mas eficiente en computo que los esquemas de enmascaramiento clasico para el mismo presupuesto de entrenamiento. El preentrenamiento del modelo base se realizo sobre texto en espanol.

El ajuste fino se llevo a cabo con la API `Trainer` de `transformers` sobre una GPU de Google Colab, con `learning_rate=2e-05`, `train_batch_size=64`, `eval_batch_size=64`, semilla 42, optimizador `ADAMW_TORCH_FUSED` con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal y un maximo de 10 epocas. Se aplico parada temprana con paciencia 2 monitorizando `eval_loss` y se cargo el mejor modelo al final del entrenamiento (`metric_for_best_model="eval_loss"`). El preprocesado consistio en tokenizacion con el tokenizador del modelo base, truncado y relleno dinamico por lote mediante `DataCollatorWithPadding`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre textos cortos en espanol.
- Salida de etiqueta y puntuacion de confianza mediante el pipeline `text-classification` de `transformers`.
- Especializacion en resenas de hoteles y alojamiento, dominio principal de los datos de entrenamiento.
- Uso educativo y experimental para transfer learning y practicas con la libreria `transformers`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de soporte documentado de tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue no disponible: el modelo esta entrenado y declarado solo para espanol.

## Casos de uso

- Clasificacion de resenas de hoteles y alojamiento: el modelo asigna polaridad positiva o negativa a resenas cortas en espanol, lo que permite agregar puntuaciones de satisfaccion por establecimiento y detectar opiniones negativas para su revision por el equipo de atencion al cliente. Es el dominio para el que se diseno el ajuste fino.
- Monitorizacion de reputacion en plataformas de reserva: integrado en un proceso que recoja resenas nuevas, el clasificador puede etiquetar automaticamente cada entrada y alimentar paneles de sentimiento por hotel, ciudad o temporada.
- Filtrado previo en encuestas de satisfaccion: para respuestas abiertas breves en espanol, el modelo actua como primera capa de triaje que separa comentarios positivos de negativos antes de un analisis manual mas profundo.
- Prototipado academico de transfer learning: sirve como punto de partida reproducible para estudiantes que quieran ajustar un encoder ELECTRA en espanol a una tarea de clasificacion, ya que los hiperparametros y la curva de entrenamiento estan documentados.
- Etiquetado asistido en anotacion de datos: el modelo puede preetiquetar resenas cortas y reducir el esfuerzo manual de anotadores, que despues corrigen los casos dudosos.
- Analisis exploratorio de opinion en redes sociales o foros: para mensajes muy breves en espanol, el clasificador ofrece una senal rapida de polaridad, siempre que se acepte la limitacion de que no existe clase neutra.

## Benchmarks y rendimiento

La model card declara los resultados de evaluacion del autor sobre el conjunto de validacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Loss (validacion, mejor checkpoint) | 0,1184 |
| Accuracy (validacion, mejor checkpoint) | 0,9660 |

Evolucion por epoca segun la model card:

| Epoca | Validation Loss | Accuracy |
|---|---|---|
| 1 | 0,4621 | 0,8231 |
| 2 | 0,4562 | 0,8231 |
| 3 | 0,3866 | 0,8231 |
| 4 | 0,2839 | 0,8231 |
| 5 | 0,1830 | 0,9456 |
| 6 | 0,1609 | 0,9524 |
| 7 | 0,1273 | 0,9660 |
| 8 | 0,1184 | 0,9660 |
| 9 | 0,1431 | 0,9592 |
| 10 | 0,1521 | 0,9592 |

El campo `model-index` de la model card esta vacio (`results: []`), por lo que no hay resultados adicionales declarados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para 109,8 millones de parametros, mas el overhead de activaciones y del pipeline; alrededor de 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 o superiores, y tambien en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con latencias aceptables para textos cortos.
- Opciones de despliegue: pipeline `text-classification` de `transformers`, servidores de inferencia compatibles con `transformers` (por ejemplo TGI), exportacion a ONNX para inferencia optimizada en CPU; `llama.cpp` y `Ollama` no son aplicables porque el modelo no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una GPU de Google Colab, sin datos publicados de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para construir una tabla con resultados frente a alternativas. A continuacion se comparan aspectos estructurales con modelos de la misma categoria (clasificacion de sentimiento en espanol basada en encoders), indicando solo lo conocido.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `armpln/clasificador-es-sentimiento` | 109.852.418 | no disponible | no disponible | Hugging Face, 32 descargas |
| `mrm8488/electricidad-base-discriminator` (modelo base, sin cabeza de clasificacion) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Alternativas de clasificacion de sentimiento en espanol | no disponible | no disponible | no disponible | no disponible |

La unica comparacion fiable es con su propio modelo base: `electricidad-base-discriminator` es un ELECTRA base preentrenado en espanol, y `clasificador-es-sentimiento` anade una cabeza de clasificacion binaria ajustada sobre `mteb/SpanishSentimentClassification`. No se dispone de datos para comparar rendimiento con otros clasificadores de sentimiento en espanol.

## Limitaciones y advertencias

- Solo dos clases: no existe clase neutra ni mixta, por lo que las resenas ambivalentes se fuerzan a positivo o negativo.
- Desequilibrio de clases: el conjunto de entrenamiento contiene 851 ejemplos positivos (aproximadamente 83 %) y 178 negativos (aproximadamente 17 %), por lo que el modelo tiende a favorecer la clase positiva.
- Conjunto de datos reducido: 1.029 ejemplos de entrenamiento y 147 de validacion, lo que implica un margen de variacion amplio en las metricas declaradas.
- El conjunto de test (296 ejemplos) no se utilizo, por lo que no hay evaluacion independiente publicada.
- Dominio sesgado: los datos corresponden principalmente a resenas de hoteles y alojamiento; el rendimiento fuera de ese dominio no esta documentado.
- Idioma: solo espanol; no hay soporte declarado para otros idiomas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificacion erronea en textos sarcasticos, ironicos o con negaciones complejas, no evaluado en la model card.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base `mrm8488/electricidad-base-discriminator` antes de cualquier despliegue en produccion.
- Modelo de caracter academico: la model card lo describe explicitamente como un trabajo universitario, sin garantias de robustez para produccion.
- Longitud de contexto no documentada: los textos se truncan con el tokenizador del modelo base, por lo que entradas largas pueden perder informacion relevante.
- Sin soporte de generacion, agentes ni tool calling: no debe emplearse en tareas distintas de la clasificacion binaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-es-sentimiento
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/mteb/SpanishSentimentClassification
