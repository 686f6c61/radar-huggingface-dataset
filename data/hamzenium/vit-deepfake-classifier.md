# hamzenium/ViT-Deepfake-Classifier

## Resumen

ViT-Deepfake-Classifier es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-Base) desarrollado por el usuario hamzenium. Se trata de un fine-tuning de `google/vit-base-patch16-224-in21k` sobre el dataset OpenForensics, orientado a una tarea binaria: distinguir imagenes autenticas de imagenes generadas por IA o manipuladas. El modelo resuelve el problema de la deteccion automatica de contenido visual sintetico, un area de creciente relevancia para la verificacion de medios, la moderacion de contenido y la forense digital.

Con 85,8 millones de parametros y una resolucion de entrada de 224x224, el modelo reporta una precision de test del 96,56% sobre un conjunto de 2.000 imagenes. Su licencia MIT y su integracion directa con Hugging Face Transformers lo hacen accesible para prototipado rapido y despliegue en pipelines de vision por computador. Es relevante ahora porque la proliferacion de imagenes generadas por modelos de difusion ha aumentado la demanda de clasificadores ligeros y faciles de integrar para tareas de autenticidad de medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 224x224 pixeles en 196 parches de 16x16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar externamente a FP16, INT8, INT4) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-Base de Google, que divide la imagen de entrada en parches de 16x16 pixeles (196 parches para 224x224), los proyecta a embeddings y los procesa mediante un encoder de Transformer con capas de self-attention. La cabeza de clasificacion se reemplaza por una capa lineal de dos salidas (Real / Fake) y se aplica softmax para obtener probabilidades de confianza.

El fine-tuning se realizo sobre el dataset OpenForensics con 16.000 imagenes de entrenamiento, 2.000 de validacion y 2.000 de test. La configuracion de entrenamiento incluye optimizador AdamW, learning rate de 3e-5, batch size de 24, 10 epocas, weight decay de 0.02, warmup ratio de 0.08, scheduler coseno, label smoothing de 0.05 y precision mixta FP16. El entrenamiento se ejecuto en una NVIDIA Tesla T4 durante aproximadamente 14 minutos. El mejor epoch de validacion fue el 5, con 96,22% de accuracy y F1. No se menciona el uso de RLHF, DPO ni tecnicas de aumentacion de datos en la informacion disponible.

## Capacidades

- Clasificacion binaria de imagenes en dos clases: Real y Fake.
- Deteccion de imagenes generadas por IA y contenido visual manipulado.
- Inferencia sobre imagenes individuales o en lote mediante la API `pipeline` de Transformers.
- Salida con probabilidades softmax para estimar confianza en la prediccion.
- Integracion con PyTorch y Hugging Face Transformers.
- Procesamiento de imagenes RGB a resolucion 224x224 con normalizacion estandar de ViT.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de vision mas alla de la clasificacion.

## Casos de uso

- Forense digital de imagenes: el modelo puede analizar imagenes sospechosas y emitir una probabilidad de manipulacion, sirviendo como primera capa de triaje en investigaciones de autenticidad de medios.
- Moderacion de contenido en plataformas: integrado en un pipeline de subida de imagenes, permite filtrar contenido generado por IA antes de su publicacion, con una latencia baja gracias a sus 85,8M de parametros.
- Verificacion de medios en redaccion: periodistas y verificadores pueden pasar imagenes candidatas por el clasificador para obtener una senal adicional antes de validar una noticia.
- Deteccion de fraude en seguros o reclamaciones: el modelo puede marcar imagenes de siniestros potencialmente sinteticas para revision humana.
- Investigacion en deteccion de deepfakes: sirve como baseline reproducible (licencia MIT, pesos abiertos) para comparar con otros clasificadores o para experimentar con tecnicas de aumentacion y cuantizacion.
- Automatizacion de auditorias de datasets: al procesar lotes de imagenes con la API `pipeline`, se puede estimar la proporcion de contenido sintetico en un corpus antes de usarlo para entrenamiento.
- Screening en marketplaces: clasificacion rapida de imagenes de producto para detectar renders o imagenes generadas que no correspondan al articulo real.

## Benchmarks y rendimiento

| Metrica | Validacion (epoch 5) | Test |
|---|---|---|
| Accuracy | 96,22% | 96,56% |
| F1 Score | 96,22% | no disponible |
| Precision | 96,30% | no disponible |
| Recall | 96,22% | no disponible |

Progreso de entrenamiento reportado por el autor:

| Epoch | Training Loss | Validation Loss | Accuracy | F1 Score |
|---|---:|---:|---:|---:|
| 1 | 0,2259 | 0,2567 | 92,89% | 92,88% |
| 2 | 0,2002 | 0,2360 | 93,44% | 93,43% |
| 3 | 0,1388 | 0,1925 | 96,11% | 96,11% |
| 4 | 0,1322 | 0,2161 | 95,67% | 95,67% |
| 5 | 0,1182 | 0,2208 | 96,22% | 96,22% |
| 6-10 | 0,1170-0,1171 | 0,2132-0,2142 | 95,67-95,78% | 95,67-95,78% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 350 MB para los pesos (85,8M de parametros) mas overhead de activaciones; en FP16 se reduce a unos 175 MB.
- VRAM estimada en cuantizacion INT8: alrededor de 90 MB; en INT4, en torno a 45 MB (cuantizacion no oficial, requiere herramientas externas).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entreno en una NVIDIA Tesla T4, por lo que una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutar inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers (nativo), pipeline de image-classification, exportacion a ONNX para inferencia optimizada; no hay soporte oficial documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el entrenamiento de 10 epocas sobre 16.000 imagenes en una T4 duro aproximadamente 14 minutos, lo que sugiere inferencia del orden de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hamzenium/ViT-Deepfake-Classifier | 85,8M | 224x224 | 96,56% accuracy en test (OpenForensics) | MIT | Hugging Face |
| google/vit-base-patch16-224-in21k | 86M | 224x224 | Modelo base preentrenado en ImageNet-21k; no especifico de deepfakes | Apache 2.0 | Hugging Face |
| Modelos de deteccion de deepfakes basados en CNN (p. ej. EfficientNet) | variable | variable | no disponible en esta ficha | variable | variable |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas especificas de deteccion de deepfakes.

## Limitaciones y advertencias

- El modelo se entreno exclusivamente sobre el dataset OpenForensics; su generalizacion a otros generadores de imagenes (difusion, GANs no representados) o a tecnicas de manipulacion distintas no esta documentada.
- No se han publicado analisis de sesgos por demografia, tipo de imagen o dominio; existe riesgo de falsos positivos y falsos negativos en imagenes fuera de distribucion.
- La resolucion fija de 224x224 puede perder artefactos de manipulacion de alta frecuencia que solo son visibles a resolucion completa.
- El modelo devuelve una probabilidad softmax, pero no se ha documentado calibracion; las confianzas no deben interpretarse como probabilidades calibradas en produccion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero no se ofrece ninguna garantia ni se asume responsabilidad por decisiones tomadas a partir de sus predicciones.
- El modelo no debe usarse como unica fuente de verdad en contextos legales o de verificacion periodistica; se recomienda combinarlo con revision humana y otras senales.
- Solo soporta etiquetas en ingles; no hay capacidades multilingues ni de generacion.
- La model card del autor referencia el identificador `hamzenium/vit-deepfake-detector` en los ejemplos de codigo, distinto del ID del repositorio `hamzenium/ViT-Deepfake-Classifier`; conviene verificar el identificador correcto al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hamzenium/ViT-Deepfake-Classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset OpenForensics (referenciado por el autor): no se proporciona enlace directo en la informacion disponible
- Repositorio o paper del autor: no disponible en la informacion proporcionada
