# harshdpandey/food_not_food_text_classifier

## Resumen

`harshdpandey/food_not_food_text_classifier` es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario harshdpandey en Hugging Face. Su función aparente, a juzgar por el nombre, es discriminar si un texto está relacionado con comida o no, aunque la model card no documenta explícitamente el conjunto de datos ni las etiquetas utilizadas.

Se trata de un modelo pequeño (66.955.010 parámetros, unos 67 millones) basado en la arquitectura transformer encoder de DistilBERT, con un tamaño de repositorio de 2,7 GB que incluye los pesos en formato safetensors. La model card fue generada automáticamente por el Trainer de Hugging Face y no ha sido completada por el autor, por lo que la información sobre datos de entrenamiento, usos previstos y limitaciones es prácticamente inexistente.

Su relevancia es limitada: con solo 14 descargas y 0 likes en el momento de la consulta, es un experimento personal más que un modelo listo para producción. Resulta útil únicamente como ejemplo de fine-tuning de DistilBERT para clasificación binaria de texto, o como base para tareas muy acotadas de filtrado de contenido relacionado con alimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base soporta hasta 512 tokens de entrada, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; admite cuantizacion a int8/fp16 con herramientas estándar, no documentado por el autor) |
| Idiomas soportados | No disponibles (el modelo base es uncased en inglés, pero el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros que DestilBERT obtiene por destilación de conocimiento de BERT base. La cabeza de clasificación se entrena sobre la representación del token `[CLS]` para producir una predicción de clase (presumiblemente binaria: comida / no comida, aunque no se especifica en la model card).

Los hiperparámetros declarados son: learning rate 1e-4, batch size 32 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal y 10 épocas. El entrenamiento completo consta de solo 70 pasos (7 pasos por época), lo que indica un dataset de entrenamiento muy pequeño, del orden de unas pocas decenas o centenares de ejemplos. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aumentación de datos. Las versiones de framework son Transformers 5.17.0, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.2.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada, presumiblemente binaria (comida / no comida).
- Generación de texto: no, es un modelo exclusivamente de clasificación (encoder).
- Razonamiento y matemáticas: no soportado.
- Código: no soportado.
- Visión o audio: no soportado.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés, por lo que el rendimiento fuera del inglés es dudoso.
- Modo thinking: no disponible.
- Etiquetas think: no aplica.

## Casos de uso

- Filtrado de reseñas o comentarios gastronómicos: clasificar textos de foros o redes sociales para separar contenido relacionado con comida del que no lo está, como paso previo a un pipeline de análisis de sentimiento culinario.
- Moderación temática en comunidades de recetas: etiquetar automáticamente publicaciones de un foro de cocina para detectar contenido fuera de tema antes de la revisión humana.
- Enrutamiento en asistentes conversacionales: decidir si la consulta de un usuario va a un módulo de recetas/restaurantes o a un flujo general, usando la clasificación como señal de intención de bajo coste.
- Etiquetado de datasets para entrenamiento: preanotar grandes volúmenes de texto con la etiqueta comida/no comida para acelerar la creación de datasets supervisados de mayor calidad.
- Análisis de tendencias de consumo: procesar menciones en redes sociales y agregar las que tratan de alimentación para estudios de mercado o monitorización de marcas.
- Prototipado rápido de clasificadores: servir como línea base en experimentos de clasificación binaria de texto, dado su reducido tamaño y su licencia permisiva.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (datos del autor, sin especificar el dataset):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0.0004 |
| Accuracy (evaluacion) | 1.0 |

El model-index oficial no incluye resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de 1.0 con una loss de 0.0004 debe interpretarse con cautela: con solo 70 pasos de entrenamiento y un dataset no documentado, es muy probable que el conjunto de evaluación sea mínimo o esté solapado con el de entrenamiento, por lo que la cifra no es representativa de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 270 MB para los pesos (67 M parámetros × 4 bytes) más overhead de activaciones; en fp16, unos 135 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi para inferencia puntual.
- Opciones de despliegue: transformers con pipeline de `text-classification`, ONNX Runtime, TorchScript, o exportación a GGUF para llama.cpp (aunque el soporte de clasificación en llama.cpp es limitado). No se documenta soporte específico de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| harshdpandey/food_not_food_text_classifier | 67 M | No disponible | Apache 2.0 | Hugging Face (14 descargas) | Fine-tuning no documentado |
| distilbert/distilbert-base-uncased | 66 M | 512 tokens | Apache 2.0 | Hugging Face (muy popular) | Modelo base sin fine-tuning; requiere cabeza de clasificación |
| ProsusAI/finbert | 110 M | 512 tokens | Apache 2.0 | Hugging Face | BERT fine-tuneado para sentimiento financiero; categoría distinta |
| cardiffnlp/twitter-roberta-base-sentiment | 125 M | 512 tokens | MIT | Hugging Face | Clasificación de sentimiento en tweets; alternativa para texto social |

La comparación directa es difícil porque no existen benchmarks públicos del modelo evaluado. Frente a DistilBERT base, la única diferencia es el fine-tuning, del que no se conocen detalles. Frente a clasificadores temáticos populares, carece de documentación y de un dataset de referencia verificable.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce la composición, el tamaño y la procedencia de los datos, lo que impide evaluar sesgos y cobertura.
- Riesgo elevado de sobreajuste: 10 épocas con 70 pasos totales y accuracy de 1.0 en evaluación sugieren un conjunto de datos minúsculo o una evaluación poco rigurosa.
- Alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en dominios no vistos.
- Limitaciones de idioma: el modelo base es uncased en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Contexto limitado: DistilBERT base maneja secuencias de hasta 512 tokens; textos más largos requieren truncamiento.
- Licencia: Apache 2.0 permite uso comercial, pero al no haber documentación sobre el dataset de entrenamiento no se puede descartar que los datos originales tuvieran restricciones adicionales.
- Model card incompleta: el autor no ha rellenado las secciones de usos previstos, limitaciones ni datos de entrenamiento; no se recomienda su uso en producción sin una evaluación propia.
- Madurez: 14 descargas y 0 likes indican ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/harshdpandey/food_not_food_text_classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
