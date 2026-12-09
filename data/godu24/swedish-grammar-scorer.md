# godu24/swedish-grammar-scorer

## Resumen

Swedish Grammar Scorer es un modelo de clasificación de texto derivado de KBLab/bert-base-swedish-cased, un BERT base preentrenado en sueco. Lo desarrolla el usuario godu24 en el contexto del proceso de selección del máster de AI Sweden. El modelo recibe una frase en sueco y devuelve una puntuación continua entre 0 y 1 que estima su corrección gramatical, lo que lo convierte en un componente útil para filtrado de corpus, corrección de textos y evaluación automática de sistemas de generación en sueco.

La arquitectura es un transformer encoder BERT con 124.692.482 parámetros (aproximadamente 125 millones) y una longitud máxima de secuencia de 128 tokens. El entrenamiento se hizo en dos fases: primero un ajuste fino para clasificación binaria de gramaticalidad sobre DaLAJ, y después el congelado del encoder y el entrenamiento de una cabeza de regresión con pérdida MSE sobre puntuaciones continuas.

Es relevante ahora por su carácter de utilidad especializada y ligera: ocupa 0,5 GB en el repositorio, se ejecuta en CPU sin problemas y ofrece métricas de validación y test público razonablemente buenas para una tarea lingüística concreta y poco cubierta, como es la evaluación gramatical del sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base) |
| Parametros totales | 124.692.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via herramientas de la libreria transformers/onnx) |
| Idiomas soportados | sueco (sv) |
| Licencia | cc-by-4.0 (los pesos base de KBLab declaran CC0-1.0; condiciones finales sujetas a verificacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de KBLab/bert-base-swedish-cased, un BERT base con tokenizador de caja preservada entrenado en sueco. Sobre ese encoder se aplica una cabeza de clasificación que, tras el ajuste fino, se reconvierte a una cabeza de regresión que emite una puntuación continua de gramaticalidad. La secuencia máxima es de 128 tokens, y las entradas más largas se truncan.

El entrenamiento se realizó en dos etapas. En la primera se ajustó el modelo completo para clasificación binaria de corrección gramatical usando DaLAJ-GED-SuperLim (35.452 ejemplos de entrenamiento depurados) junto con el starter dataset de AI Sweden (382 ejemplos), con un conjunto de validación de 96 ejemplos y semilla aleatoria 42. En la segunda etapa se congeló el encoder BERT y se entrenó únicamente la cabeza de clasificación con puntuaciones continuas de corrección gramatical y pérdida de error cuadrático medio (MSE). El autor reporta también una variante con calibración isotónica, que mejora el MAE pero empeora ligeramente el ROC-AUC frente al modelo final de regresión.

## Capacidades

- Evaluación de gramaticalidad en sueco: devuelve una puntuación entre 0 y 1 para una frase dada.
- Clasificación binaria implícita: la puntuación puede umbralizarse para decidir si una frase es gramatical o no.
- Detección de errores superficiales y de concordancia en frases cortas (hasta 128 tokens).
- Puntuación por lote: procesa aproximadamente 406 muestras por minuto en el hardware de referencia del autor.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades multimodales (sin visión ni audio).
- No dispone de modo thinking ni etiquetas think.
- Capacidad multilingüe limitada al sueco; no se declaran otros idiomas.

## Casos de uso

- Filtrado de corpus suecos: puntuar cada frase de un dataset web o de un crawl y descartar las que caigan por debajo de un umbral, mejorando la calidad del corpus antes de entrenar modelos generativos en sueco.
- Evaluación de sistemas de generación de texto en sueco: usar la puntuación como métrica automática complementaria para detectar degradación gramatical en salidas de modelos de traducción o de resumen.
- Corrección de textos asistida: integrar el scorer en un editor para resaltar frases con puntuación baja y sugerir revisión humana, aprovechando su bajo coste computacional.
- Control de calidad en pipelines de datos: en un ETL de contenidos en sueco, aplicar un umbral (por ejemplo, 0,5) para marcar documentos sospechosos antes de su publicación o indexación.
- Investigación lingüística: analizar distribuciones de puntuaciones sobre corpus anotados para estudiar fenómenos de agramaticalidad o comparar variedades del sueco.
- Detección de errores en sistemas de OCR o ASR en sueco: puntuar las transcripciones y priorizar las que presenten mayor probabilidad de error gramatical para revisión manual.
- Prototipado rápido en CPU: al ser un modelo de 125 millones de parámetros, permite desplegar un servicio de scoring en una máquina sin GPU para demos o pruebas internas.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor:

| Metodo | Spearman | ROC-AUC | MAE |
|---|---:|---:|---:|
| Clasificador crudo | 0,7483 | 0,9180 | 0,2110 |
| Calibracion isotonica | 0,7498 | 0,9138 | 0,1630 |
| Modelo de regresion final | 0,7559 | 0,9314 | 0,1337 |

Resultados en el conjunto de test público de AI Sweden (120 ejemplos):

| Metrica | Resultado |
|---|---:|
| Spearman | 0,821 |
| ROC-AUC | 0,963 |
| Tiempo de ejecucion | 17,8 segundos |
| Muestras por minuto | 406 |

El rendimiento en el conjunto de test oculto no se conoce. Las comparaciones de velocidad entre hardware distinto no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (125 millones de parámetros); en fp16 o int8 baja a unos 0,25 GB o 0,13 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; funciona bien en tarjetas consumer como GTX 1650, RTX 3050, RTX 4090 o superiores. También es viable en CPU.
- Cabe en cualquier GPU consumer actual y en la mayoría de entornos de CPU con suficiente RAM (menos de 1 GB).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Hugging Face Inference Endpoints, Text Embeddings Inference no aplica (es clasificación), y exportación a ONNX para servir con Triton o similar. No se documenta soporte nativo de vLLM ni llama.cpp, al no ser un modelo generativo.
- Latencia y throughput: el autor reporta 406 muestras por minuto (17,8 segundos para 120 ejemplos) en su hardware de referencia; en GPU moderna el throughput será sustancialmente mayor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| godu24/swedish-grammar-scorer | 124,7 M | 128 tokens | Scoring de gramaticalidad en sueco | cc-by-4.0 | Hugging Face |
| KBLab/bert-base-swedish-cased | 124,7 M | 512 tokens (BERT base) | Modelo base de representaciones en sueco | CC0-1.0 | Hugging Face |
| Modelos de corrección gramatical multilingües (p. ej. variantes de GECToR o T5 fine-tuned) | variable | variable | Corrección gramatical (GEC) | variable | Hugging Face / repositorios |

La comparación directa con otros scorers de gramaticalidad en sueco no está disponible en la información proporcionada. Frente a su modelo base, este scorer añade una cabeza de regresión específica para la tarea, pero reduce la longitud de contexto efectiva a 128 tokens.

## Limitaciones y advertencias

- El texto que supera los 128 tokens se trunca, por lo que frases largas pueden puntuarse de forma incompleta.
- Los errores gramaticales dependientes del contexto pueden ser difíciles de detectar.
- El rendimiento en dominios no vistos requiere más pruebas; el modelo se entrenó con DaLAJ y un conjunto pequeño de AI Sweden.
- Las puntuaciones son estimaciones del modelo, no juicios lingüísticos definitivos.
- El conjunto de validación es muy reducido (96 ejemplos), lo que limita la fiabilidad estadística de las métricas reportadas.
- La licencia final y las condiciones de redistribución de los datasets están sujetas a verificación; los pesos base de KBLab declaran CC0-1.0, pero el autor no confirma la licencia definitiva del modelo ajustado.
- No se declaran sesgos específicos, pero al entrenarse sobre un corpus limitado puede presentar sesgos de dominio y de registro.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la puntuación.
- Solo soporta sueco; no se debe usar con otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/godu24/swedish-grammar-scorer
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Código fuente: https://github.com/gowtha369/swedish-grammar-scorer
- Dataset starter de AI Sweden: https://github.com/nicher92/swedish_correctness_classifier
