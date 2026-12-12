# islemhu/unet-resnet50-isic2017

## Resumen

unet-resnet50-isic2017 es un modelo de segmentación semántica binaria especializado en lesiones cutáneas en imágenes dermatoscópicas. Lo desarrolla Islem Hammadou (Universidad Yahia Fares de Médéa, Argelia) y está construido con la librería `segmentation-models-pytorch` sobre la arquitectura U-Net original de Ronneberger et al. (2015), sustituyendo el encoder por un ResNet50 preentrenado en ImageNet. El modelo resuelve la tarea de delimitar automáticamente la región de la lesión frente al tejido sano circundante, una etapa de preprocesado habitual en pipelines de análisis dermatológico asistido.

El modelo se entrenó sobre el conjunto ISIC 2017 Part 1 (2.750 pares imagen/máscara) a resolución 256×256 con pérdida combinada BCE + Dice, y se distribuye con pesos en formato PyTorch (`best_model.pt`) y una exportación ONNX (opset 17) que permite ejecución en navegador mediante ONNX Runtime Web. El repositorio ocupa 0,3 GB e incluye una demo en Hugging Face Spaces.

Es relevante como referencia práctica de segmentación médica ligera: con un encoder de 32,5 M de parámetros alcanza un Dice micro de 0,906 sobre una partición aleatoria de validación del propio dataset, muy por encima de una línea base clásica de umbralización de Otsu (Dice 0,641). No obstante, no es un dispositivo médico y sus métricas no son comparables con el leaderboard oficial del reto ISIC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet50 (segmentation-models-pytorch) |
| Parametros totales | 32,5 M (encoder ResNet50); total del modelo no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 256×256) |
| Tipos de cuantizacion | no disponible (pesos PyTorch fp32 y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`) y ONNX (`model.onnx`, opset 17) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con conexiones de salto entre encoder y decoder, donde el encoder es un ResNet50 preentrenado en ImageNet. La entrada es una imagen RGB de 256×256 normalizada con media y desviación típica de ImageNet en formato NCHW; la salida son logits de un único canal (1×1×256×256) que tras aplicar sigmoid y umbral 0,5 producen la máscara binaria. La pérdida de entrenamiento combina BCE y Dice.

Los datos provienen de ISIC 2017 Part 1, con 2.750 pares imagen/máscara y una partición sembrada 70/10/20 disjunta por identificador de imagen. La augmentación aplicada solo al conjunto de entrenamiento incluye volteos, rotaciones de 90° y jitter de brillo y contraste. La optimización usó Adam (lr 1e-4, weight decay 1e-5), batch de 16, ReduceLROnPlateau, early stopping con paciencia 8 y precisión mixta sobre una única GPU T4, con unos 25 segundos por época. El mejor Dice de validación fue 0,909 en la época 16 de 24.

## Capacidades

- Segmentación binaria de lesiones cutáneas en imágenes dermatoscópicas: genera una máscara por píxel que delimita la lesión.
- Inferencia en PyTorch y en ONNX Runtime (incluido ONNX Runtime Web para ejecución en navegador).
- Entrada de imagen RGB normalizada a 256×256; salida de logits y máscara umbralizada.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades fuera de la segmentación de imagen.

## Casos de uso

- Preprocesado en pipelines de análisis dermatológico: el modelo delimita la lesión para que etapas posteriores (extracción de características, clasificación benigno/maligno) operen solo sobre la región de interés, reduciendo el ruido del fondo.
- Investigación académica en segmentación médica: sirve como línea base reproducible con métricas documentadas (Dice 0,906, IoU 0,828) frente a la que comparar nuevos métodos sobre ISIC 2017.
- Demo interactiva en navegador: la exportación ONNX permite ejecutar la segmentación en el cliente sin backend, útil para prototipos y demostraciones docentes.
- Medición de área de lesión: la máscara generada permite calcular el área relativa de la lesión en la imagen, un dato útil en estudios de seguimiento morfológico (no diagnóstico).
- Etiquetado asistido de datasets: el modelo puede preanotar máscaras que un experto revise y corrija, acelerando la creación de nuevos conjuntos dermatoscópicos.
- Evaluación comparativa de encoders: al estar construido con segmentation-models-pytorch, permite sustituir el encoder y medir el efecto en Dice/IoU sobre el mismo split, como experimento controlado de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 550 imágenes de test retenidas (partición aleatoria del 20% de ISIC 2017 Part 1, no el test oficial del reto):

| Modelo | Dice | IoU | Recall | Precision | Specificity | Accuracy |
|---|---|---|---|---|---|---|
| Este modelo (micro) | 0,906 | 0,828 | 0,905 | 0,907 | 0,976 | 0,962 |
| Este modelo (media por imagen) | 0,894 | 0,823 | 0,912 | 0,907 | 0,970 | 0,962 |
| Línea base Otsu | 0,641 | 0,472 | 0,652 | 0,631 | 0,903 | 0,852 |

Mejor Dice de validación: 0,909 (época 16 de 24, early stopping). Dice mediano por imagen en test: 0,930. Las métricas están marcadas como no verificadas (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 32,5 M de parámetros en fp32 ocupa del orden de 130 MB de pesos, y la inferencia a 256×256 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una T4. Funciona en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (incluido ONNX Runtime Web en navegador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento reporta unos 25 s por época en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Dice (ISIC 2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unet-resnet50-isic2017 | 32,5 M (encoder) | 256×256 | 0,906 (split propio) | MIT | Hugging Face |
| Línea base Otsu | no aplica | imagen completa | 0,641 (mismo split) | no aplica | implementación clásica |
| Otros modelos de segmentación ISIC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos comparables sobre el mismo split, por lo que la comparación con alternativas de la misma categoría queda limitada a la línea base Otsu incluida por el autor.

## Limitaciones y advertencias

- El conjunto de test es una partición aleatoria de los datos de entrenamiento de ISIC 2017, no el test oficial del reto; las puntuaciones no son directamente comparables con el leaderboard de ISIC.
- El modelo falla en lesiones muy tenues y en imágenes donde la máscara cubre la mayor parte del encuadre.
- No es un dispositivo médico y no debe usarse para diagnóstico.
- Sesgos conocidos: no se documentan; al entrenarse solo con ISIC 2017, su generalización a otras poblaciones, cámaras o protocolos dermatoscópicos es incierta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de máscaras incorrectas en imágenes fuera de distribución.
- Licencia MIT: permite uso comercial, pero la ausencia de validación clínica desaconseja cualquier aplicación médica real sin supervisión experta.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/islemhu/unet-resnet50-isic2017
- Demo en Spaces: https://huggingface.co/spaces/islemhu/isic2017-lesion-segmentation
- Código en GitHub: https://github.com/hammadouislem/isic2017-skin-lesion-segmentation
- Paper U-Net (Ronneberger et al., 2015): https://arxiv.org/abs/1505.04597
