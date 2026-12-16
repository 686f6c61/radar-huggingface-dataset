# AFZALS/MobileViTTumor

## Resumen

MobileViTTumor es un modelo de clasificación de imágenes obtenido mediante fine-tuning de AFZALS/MobileViT sobre un dataset de tipo imagefolder. Lo publica el usuario AFZALS en Hugging Face y su nomenclatura sugiere un uso orientado a la detección o clasificación de tumores en imágenes médicas, aunque la model card no documenta el dominio ni las clases del dataset. El modelo tiene 2.260.546 parámetros y un tamaño de repositorio de 0,0 GB, lo que indica un checkpoint muy ligero.

La arquitectura declarada en los metadatos es MobileNetV2, aunque el campo `base_model` apunta a AFZALS/MobileViT; esta discrepancia no está aclarada en la información disponible. El entrenamiento se realizó con el Trainer de transformers durante 10 épocas, con un learning rate de 5e-05, batch size de 16 y optimizador AdamW fused, alcanzando una pérdida de validación final de 0,0319.

Su relevancia práctica es limitada por ahora: no hay benchmarks publicados, no se especifican idiomas, la licencia es "other" sin detalle y la model card está mayoritariamente sin completar. Es un checkpoint experimental de bajo perfil, adecuado solo como punto de partida para experimentación en clasificación de imágenes médicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (según tags); base model declarado: AFZALS/MobileViT |
| Parametros totales | 2.260.546 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un fine-tune de AFZALS/MobileViT, una red convolucional ligera de la familia MobileNet/MobileViT pensada para clasificación de imágenes en entornos con recursos limitados. Los tags del Hub indican `mobilenet_v2` como arquitectura, lo que sugiere que el backbone efectivo es MobileNetV2, aunque la relación exacta con el modelo base declarado no está documentada.

El entrenamiento se llevó a cabo con el Trainer de Hugging Face sobre un dataset de tipo imagefolder, con 10 épocas, batch size de 16 en entrenamiento y evaluación, semilla 42, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal y learning rate de 5e-05. La pérdida de entrenamiento descendió de 0,4288 en la época 1 a 0,1507 en la época 10, y la de validación de 0,1854 a 0,0319, con oscilaciones notables entre épocas (por ejemplo, 0,1484 en la época 7). No se documenta el número de tokens ni la composición del dataset, ni si hubo aumentación de datos o técnicas de regularización.

## Capacidades

- Clasificación de imágenes: pipeline `image-classification` con salida de etiquetas por imagen.
- Fine-tuning sobre dataset propio de tipo imagefolder, orientado presumiblemente a clasificación binaria o multiclase de tumores (no confirmado en la documentación).
- Modelo ligero (2,26 M de parámetros) apto para inferencia en CPU o dispositivos de borde.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo.

## Casos de uso

- Clasificación de imágenes médicas en investigación: el modelo puede usarse como prototipo para distinguir imágenes con tumor frente a sanas en un conjunto de datos propio, siempre que se valide con datos clínicos reales y se documente el dominio.
- Despliegue en dispositivos de borde: con 2,26 M de parámetros, cabe en microcontroladores o móviles para preclasificación rápida de capturas antes de enviarlas a un servidor.
- Filtrado previo en pipelines de imagen: puede actuar como primer clasificador para descartar o priorizar imágenes en un flujo de revisión, reduciendo la carga de modelos mayores.
- Experimentación académica: sirve como baseline ligero para comparar técnicas de fine-tuning en clasificación de imágenes con datasets pequeños.
- Prototipado de sistemas de triaje: integrado en una aplicación de captura de imágenes, puede ofrecer una primera señal de alerta que luego revise un especialista.
- Evaluación de técnicas de transferencia: al derivar de un modelo base MobileViT, permite estudiar el efecto del fine-tuning con pocas épocas y learning rates bajos en tareas de dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara únicamente la pérdida de validación final (0,0319) y la evolución por épocas; no hay métricas como accuracy, F1, AUC ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (2,26 M de parámetros); el pico real depende del tamaño de imagen de entrada y del batch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer y en dispositivos de borde; incluso en Raspberry Pi o móviles con acceleradores de inferencia.
- Opciones de despliegue: transformers (pipeline `image-classification`), exportación a ONNX o TFLite para producción en borde; no se documenta soporte específico para vLLM, llama.cpp ni Ollama (no aplica a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileViTTumor | 2,26 M | no aplica (visión) | pérdida val 0,0319; sin métricas | other | Hugging Face |
| MobileNetV2 (original) | ~3,5 M | no aplica | benchmarks ImageNet públicos | Apache 2.0 | TensorFlow/Keras, PyTorch Hub |
| MobileViT (original) | ~5,6 M (variante S) | no aplica | benchmarks ImageNet públicos | Apple Sample Code License | Hugging Face, repos oficiales |
| ResNet-18 | ~11,7 M | no aplica | benchmarks ImageNet públicos | BSD | PyTorch Hub |

La comparativa es aproximada: MobileViTTumor no publica métricas, por lo que no se puede establecer una comparación de rendimiento rigurosa frente a los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune sobre un dataset imagefolder sin descripción, se desconocen sesgos de dominio, demográficos o de adquisición de imagen.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de falsos positivos y negativos en clasificación médica; no debe usarse como herramienta diagnóstica sin validación clínica.
- Limitaciones de contexto o idioma: no aplica a texto; no se especifican idiomas ni etiquetas de clase.
- Restricciones de licencia: la licencia es "other" sin texto asociado en la información disponible, por lo que no se puede confirmar el uso comercial; conviene consultar al autor antes de cualquier despliegue.
- Caveats para producción: model card incompleta (secciones "More information needed"), sin métricas de evaluación, sin descripción del dataset, con discrepancia entre arquitectura declarada (MobileNetV2) y modelo base (MobileViT), y con solo 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- El checkpoint se entrenó con versiones muy recientes de transformers (5.24.1), PyTorch (2.14.1+cu130) y datasets (5.0.1), lo que puede dificultar la reproducibilidad en entornos con versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/AFZALS/MobileViTTumor
- Modelo base: https://huggingface.co/AFZALS/MobileViT
