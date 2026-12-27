# finetunes/vit_b16-seed_10-cifar10

## Resumen

vit_b16-seed_10-cifar10 es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo de google/vit-base-patch16-224-in21k sobre el conjunto de datos uoft-cs/cifar10 (10 clases). Lo publica la organización finetunes como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y se diferencian únicamente en la semilla de ajuste fino, diseñadas para estudiar multiplicidad predictiva.

El modelo es un Vision Transformer de 85.806.346 parámetros con entrada a 224 píxeles y una nueva cabeza de clasificación lineal de 10 salidas. El repositorio incluye, además de los pesos, los logits de todas las muestras de test (eval_logits.npy) y las representaciones de entrada de la última capa (eval_embeddings.npy en float16), lo que facilita análisis de desacuerdo entre semillas.

Su relevancia es metodológica más que de producto: sirve como instancia reproducible y auditada dentro de un estudio de variabilidad entre semillas, con commits fijados, versiones de librerías registradas y tiempos de entrenamiento de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, parches de 16x16) |
| Parámetros totales | 85.806.346 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 224 px, ventana de 197 tokens incluyendo el token de clase) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/vit-base-patch16-224-in21k (commit b4569560a39a0f1af58e3ddaf17facf20ab919b0) y se somete a un ajuste fino completo con una nueva cabeza de clasificación para 10 clases. La entrada se redimensiona a 224 px; para entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal, y para evaluación un resize a 256 seguido de center crop.

El ajuste fino usa el conjunto uoft-cs/cifar10 (commit 0b2714987fa478483af9968de7c934580d0bb9a2), entrenando sobre el split train y evaluando sobre test. La configuración es de 3 épocas, lote de 64, AdamW con tasa de aprendizaje 3e-05, weight decay 0,05 (no aplicado a sesgos ni a capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo resultante de la última época. El entrenamiento completo duró 6,0 minutos.

La reproducibilidad está documentada con detalle: semilla de ajuste fino 10 (inicialización de la cabeza, aumento de datos, dropout y orden de datos), commit del repositorio a7a435d982a734732e9a7c268fb509f26012785d, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 y versiones concretas de accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0, torch 2.16.0 y transformers 5.27.1. Se activaron algoritmos deterministas. Una advertencia relevante es que transformers 5 sustituye la activación GELU por el kernel del Hub kernels-community/activation (revisión ac1456bb9b6a4afaafda9e7813162f9a6b8fd762, no registrada en la procedencia); su paso hacia delante coincide bit a bit con torch.nn.functional.gelu, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, de modo que una reproducción bit a bit exige el mismo kernel y con USE_HUB_KERNELS=0 el resultado varía ligeramente. La revisión 6064191d675bef0616c20c22cc66a24bf7a800f1, empleada en las primeras semillas, da resultados bit a bit idénticos a la usada aquí. El código, la configuración y el uv.lock están en training/.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10) con entrada RGB de 224 px.
- Extracción de representaciones: el repositorio incluye eval_embeddings.npy (float16) con la entrada de la última capa lineal para cada ejemplo de test.
- Acceso a logits por ejemplo mediante eval_logits.npy, en el orden del dataset, útil para calibrar y medir desacuerdo.
- Integración directa con la librería transformers mediante la tubería image-classification.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades de agente, visión más allá de la clasificación ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 semillas permite medir cuántas muestras de test reciben predicciones distintas según la semilla, comparando los logits almacenados en eval_logits.npy.
- Análisis de calibración y confianza: los logits por ejemplo y las representaciones de la última capa permiten ajustar temperaturas o detectar muestras de alta incertidumbre sin volver a ejecutar el modelo.
- Clasificación rápida de imágenes de 32x32 reescaladas a 224 px: el ajuste fino sobre CIFAR-10 con 3 épocas y 6 minutos de entrenamiento demuestra que es viable como línea base operativa en pipelines de visión de baja latencia.
- Banco de pruebas para reproducibilidad: el repositorio incluye commits, versiones de paquetes y hardware, por lo que sirve para validar que un entorno de CI reproduce métricas dentro de las tolerancias documentadas.
- Estimación de incertidumbre por conjuntos (deep ensembles): combinando los 20 modelos de la serie se obtiene un conjunto de bajo coste computacional para priorizar revisiones humanas.
- Auditoría de modelos derivados: al estar fijado el backbone, los datos y los hiperparámetros, cualquier diferencia en el resultado se atribuye a la semilla, lo que resulta útil para evaluar técnicas de inicialización o regularización.
- Docencia y experimentación: con 85,8 M de parámetros y 0,3 GB de repositorio, se puede ejecutar y modificar en un portátil con GPU de gama media para ilustrar ajuste fino de Vision Transformers.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Dataset (split) | Métrica | Valor |
|---|---|---|---|
| vit_b16-seed_10-cifar10 | uoft-cs/cifar10 (test) | Accuracy | 0,9853 |
| vit_b16-seed_10-cifar10 | uoft-cs/cifar10 (test) | Macro F1 | 0,9853 |

No se han publicado en la información disponible resultados adicionales de benchmarks ni comparaciones con otros modelos.

## Requisitos de hardware

- Pesos en safetensors con 85.806.346 parámetros; el repositorio ocupa 0,3 GB, lo que corresponde a unos 343 MB en float32.
- VRAM estimada para inferencia en float32: en torno a 0,4-0,6 GB incluyendo activaciones con lotes pequeños; en bf16 o fp16 baja a aproximadamente 0,2-0,3 GB. Estos valores son estimaciones a partir del tamaño de los pesos, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti. También es apto para GPU de datacenter como A100 o H100, aunque no las aprovecha.
- Cabe en GPU de consumo (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline image-classification), exportación a ONNX y despliegue con servidores de inferencia compatibles; el tag endpoints_compatible indica compatibilidad con los endpoints del Hub. No se documentan recetas para vLLM, llama.cpp ni Ollama, orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento completo de 3 épocas con lotes de 64 tardó 6,0 minutos en una RTX 5070 Ti, pero no se publican medidas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Resultado en CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_10-cifar10 | 85,8 M | Imagen 224 px | Accuracy 0,9853 (declarado por el autor) | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | ~86 M | Imagen 224 px | No disponible (preentrenado en ImageNet-21k, no específico de CIFAR-10) | apache-2.0 | Hugging Face |
| Otras semillas de la serie finetunes (0-19) | 85,8 M | Imagen 224 px | No disponible en la información proporcionada | apache-2.0 | Hugging Face, presumiblemente bajo el mismo prefijo de repositorio |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo hereda los sesgos de CIFAR-10 y de ImageNet-21k, con clases de baja resolución (32x32 reescaladas a 224 px).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza; la precisión del 98,53 % es un dato declarado por el autor y no verificado (verified: false en el model-index).
- Dominio limitado: la cabeza de clasificación solo produce 10 clases de CIFAR-10; usarlo fuera de ese dominio no es válido sin reentrenar la cabeza.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software; el kernel GELU del Hub no queda registrado en la procedencia y su gradiente difiere hasta ~1e-6 en float32.
- Sin selección de modelo: se publica el modelo de la última época sin validación, por lo que no hay garantía de que sea el mejor punto de la trayectoria de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; conviene conservar el aviso de licencia y el aviso de cambios al redistribuir.
- Uso en producción: el modelo está pensado para investigación sobre multiplicidad predictiva; para producción conviene validar calibración y comportamiento fuera de distribución con datos propios, y considerar el conjunto de semillas para estimar incertidumbre.
- El modelo no procesa texto ni otros idiomas; las etiquetas de idioma no están disponibles porque no son aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_10-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código, configuración y uv.lock: carpeta training/ dentro del repositorio del modelo
- Commits de referencia: backbone b4569560a39a0f1af58e3ddaf17facf20ab919b0; dataset 0b2714987fa478483af9968de7c934580d0bb9a2; repositorio a7a435d982a734732e9a7c268fb509f26012785d; kernel ac1456bb9b6a4afaafda9e7813162f9a6b8fd762 y 6064191d675bef0616c20c22cc66a24bf7a800f1
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales.
