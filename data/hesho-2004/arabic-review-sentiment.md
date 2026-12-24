# Hesho-2004/arabic-review-sentiment

## Resumen

`Hesho-2004/arabic-review-sentiment` es un modelo de clasificación de sentimiento en arabe especializado en resenas de productos de comercio electronico, incluyendo dialecto del Golfo. Lo desarrolla el usuario Hesho-2004 y parte del checkpoint preentrenado `aubmindlab/bert-base-arabertv02-twitter`, un BERT con 135.195.651 parametros y arquitectura transformer encoder-only adaptada al arabe. Clasifica cada resena en tres clases: negativa, neutra o positiva.

El modelo es relevante porque cubre un nicho poco atendido: analisis de opinion en arabe dialectal aplicado a e-commerce, con un artefacto ONNX cuantizado a 8 bits que permite inferencia completamente en el navegador via Transformers.js. Fue entrenado sobre 2.721 resenas de souq.com (ElSahar y El-Beltagy, CICLing 2015) con particiones estratificadas 70/15/15 y alcanza un macro-F1 de 0.606 ± 0.002 en el conjunto de test de 584 resenas, frente a 0.582 de una linea base TF-IDF + SVM lineal.

La longitud de contexto corresponde a la del encoder base de BERT (512 tokens), aunque este dato no se explicita en la informacion proporcionada. La licencia es MIT, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT, derivado de `aubmindlab/bert-base-arabertv02-twitter`) |
| Parametros totales | 135.195.651 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (encoder BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | ONNX con pesos de 8 bits (`onnx/model_quantized.onnx`, 211 MB) con escalas por canal, cabeza clasificadora y 12 proyecciones de salida de feed-forward en precision completa |
| Idiomas soportados | Arabe (`ar`), con enfasis en dialecto del Golfo |
| Licencia | MIT |
| Formato de pesos | `safetensors`, ONNX (cuantizado a 8 bits) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `aubmindlab/bert-base-arabertv02-twitter`, un encoder BERT base adaptado al arabe mediante preentrenamiento sobre datos de Twitter en arabe. Sobre esa base se anadio una cabeza de clasificacion de tres clases (negativa, neutra, positiva) para la tarea de analisis de sentimiento en resenas de productos.

El entrenamiento se realizo durante 4 epocas con tasa de aprendizaje 2e-05, tamano de lote 16, entropia cruzada ponderada por clase, calentamiento lineal de learning rate y precision mixta. El checkpoint final se selecciono segun el macro-F1 de validacion. Los datos proceden de 2.721 resenas de productos de souq.com (2014-2015), limpiadas y deduplicadas, con particion estratificada fija 70/15/15. Las etiquetas se derivaron automaticamente de las puntuaciones por estrellas, por lo que contienen ruido. El preprocesado ligero (`bert_clean` en el repositorio) elimina diacriticos, tatweel y letras estiradas.

Un aspecto tecnico destacable es la cuantizacion ONNX: la cuantizacion a 8 bits ingenua cambiaba el 24% de las etiquetas del test, por lo que se opto por escalas por canal y se mantuvieron en precision completa la cabeza clasificadora y las 12 proyecciones de salida de las capas feed-forward, consiguiendo mantener el macro-F1 y una concordancia del 97,6% con PyTorch.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento (negativa, neutra, positiva) para resenas de productos en arabe.
- Comprension de arabe moderno estandar y dialecto del Golfo, dado el dominio de entrenamiento.
- Manejo de texto preprocesado ligeramente (diacriticos, tatweel y letras estiradas eliminados).
- Inferencia en el navegador mediante ONNX cuantizado a 8 bits y Transformers.js.
- Compatible con la libreria `transformers` (pipeline `text-classification`) y con text-embeddings-inference / endpoints compatibles.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de resenas en plataformas de e-commerce: clasificar automaticamente miles de resenas en arabe en categorias de sentimiento para generar cuadros de mando de satisfaccion del cliente y detectar productos con problemas recurrentes.
- Monitorizacion de opinion de marca en mercados del Golfo: procesar resenas y comentarios de usuarios en dialecto del Golfo para medir la percepcion de un producto o servicio y priorizar respuestas del equipo de atencion.
- Moderacion y enrutamiento de incidencias: etiquetar resenas negativas para dirigirlas automaticamente a equipos de soporte o reclamaciones, aprovechando la mayor fiabilidad de la clase negativa (F1 de 0,706).
- Cuadros de mando de calidad de catalogo: agregar el sentimiento por categoria de producto y por vendedor para identificar articulos con valoraciones sistematicamente bajas.
- Analisis en el navegador sin envio de datos a servidor: el artefacto ONNX cuantizado de 211 MB permite ejecutar la clasificacion en el cliente via Transformers.js, util para demos o entornos con requisitos de privacidad.
- Filtrado previo en pipelines de analitica de texto: como etapa de bajo coste para separar resenas positivas (F1 de 0,885) de las que requieren analisis mas profundo o revision humana.
- Investigacion academica en procesamiento de arabe: punto de partida o linea base reproducible para experimentos sobre sentimiento en dialectos arabes, con codigo y datos en el repositorio de GitHub.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 584 resenas de test:

| Modelo | Macro-F1 |
|---|---|
| TF-IDF + SVM lineal (linea base) | 0.582 |
| Este modelo (media ± desviacion, 3 semillas) | 0.606 ± 0.002 |
| Este modelo tras corregir 26 etiquetas erroneas del test | 0.665 |

Rendimiento por clase (semilla seleccionada): negativa 0.706, neutra 0.226, positiva 0.885.

Comparativa de formatos en el conjunto de test:

| Formato / runtime | Macro-F1 | Concordancia con PyTorch |
|---|---|---|
| PyTorch (`model.safetensors`) | 0.606 | - |
| ONNX 8 bits, ONNX Runtime (Python) | 0.606 | 97.6% |
| ONNX 8 bits, navegador (Chromium, WASM) | 0.610 | 97.1% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en `safetensors` ocupa aproximadamente 0,8 GB en el repositorio; en fp32 con 135 millones de parametros requiere del orden de 0,5-1 GB de memoria para inferencia por lotes pequenos. No se proporciona una cifra medida.
- ONNX cuantizado a 8 bits: fichero de 211 MB, apto para ejecucion en CPU y en navegador (WASM).
- GPU recomendadas para entrenamiento o lotes grandes: no disponibles en la informacion proporcionada; al tratarse de un BERT base, cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: si, cualquier GPU con 4 GB o mas de VRAM; el artefacto cuantizado puede ejecutarse incluso solo en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime en Python, Transformers.js en el navegador, y text-embeddings-inference segun las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Las unicas referencias numericas son la linea base TF-IDF + SVM lineal (macro-F1 0.582) y el propio modelo base `aubmindlab/bert-base-arabertv02-twitter`, del cual no se ofrecen metricas para esta tarea. Tampoco se dispone de comparativas con otros modelos de sentimiento en arabe.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de una sola tienda (souq.com) de 2014-2015; el rendimiento en otros dominios o dialectos puede ser inferior.
- La clase neutra es minoritaria (7% del conjunto) y ruidosa: al menos el 29% de las etiquetas neutras del test eran erroneas, por lo que sus predicciones (F1 de 0,226) son poco fiables.
- Las etiquetas se derivaron automaticamente de las puntuaciones por estrellas, introduciendo ruido de etiquetado en todo el conjunto.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificacion erronea en textos fuera de dominio o con sarcasmo.
- El preprocesado esperado es ligero (`bert_clean`): textos sin limpiar pueden degradar la precision.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- El modelo tiene 50 descargas y 0 likes en el Hub, por lo que su validacion externa es limitada.
- La cuantizacion ONNX a 8 bits con escalas por canal y capas especificas en precision completa es necesaria para mantener la fidelidad; una cuantizacion ingenua degrada el 24% de las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/Hesho-2004/arabic-review-sentiment
- Demo en navegador: https://alrijjalhe123-cpu.github.io/arabic-review-analyzer/
- Codigo, datos y evaluacion: https://github.com/alrijjalhe123-cpu/arabic-review-analyzer
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02-twitter
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset de origen citado: ElSahar y El-Beltagy, souq.com product reviews, CICLing 2015 (referencia bibliografica mencionada en la model card; enlace no disponible)
