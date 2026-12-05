# BojjaDivya/boneage-ai-model

## Resumen

BoneAge AI es un modelo de visión por computador desarrollado por BojjaDivya que estima la edad ósea pediátrica a partir de radiografías de mano. Combina un extractor de características de imagen basado en ResNet50 preentrenado con una rama demográfica que procesa el sexo del paciente, fusiona ambas representaciones por concatenación y las pasa por una cabeza de regresión que devuelve la edad ósea en meses. El modelo tiene aproximadamente 24,04 millones de parámetros y se distribuye bajo licencia MIT.

El modelo se entrenó sobre el conjunto de datos RSNA Pediatric Bone Age, con 10.088 imágenes de entrenamiento y 2.523 de validación, a una resolución de entrada de 224 × 224 píxeles. La mejor validación se obtuvo en la época 12, con un error absoluto medio (MAE) de 7,53 meses, un RMSE de 9,94 meses y un error absoluto mediano de 5,91 meses. Estas métricas corresponden a la partición de validación interna, no al conjunto de test oficial de RSNA.

Es relevante como ejemplo didáctico de regresión sobre imágenes médicas con fusión multimodal ligera (imagen + variable demográfica), pero carece de validación clínica, de evaluación en datos externos y de cualquier despliegue en producción. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (extractor de imagen) + rama fully connected para sexo + fusión por concatenación + cabeza de regresión fully connected con ReLU y dropout |
| Parametros totales | Aproximadamente 24,04 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (no se documentan pesos cuantizados) |
| Idiomas soportados | No disponible (no procesa texto; la variable demográfica es categórica) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo PyTorch; probablemente checkpoint .pth, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional con dos ramas de entrada. La rama de imagen utiliza un ResNet50 preentrenado en ImageNet que recibe radiografías de 224 × 224 píxeles en escala de grises, con padding cuadrado, redimensionado y normalización ImageNet. La rama demográfica es una capa fully connected que procesa la variable de sexo. Las representaciones de ambas ramas se concatenan y se pasan por una cabeza de regresión compuesta por capas fully connected con activación ReLU y dropout, que produce un único valor escalar: la edad ósea en meses.

El entrenamiento se realizó en PyTorch con el optimizador AdamW (learning rate 0,0001, weight decay 0,0001), función de pérdida MSE, tamaño de lote 16, 15 épocas y scheduler ReduceLROnPlateau, sobre una NVIDIA Tesla T4 con precisión mixta activada. Los datos provienen del RSNA Pediatric Bone Age dataset: 12.611 muestras en total, divididas en 10.088 para entrenamiento y 2.523 para validación mediante un split estratificado por grupos de edad y sexo. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos más allá del preprocesado descrito.

## Capacidades

- Regresión de edad ósea en meses a partir de una radiografía de mano pediátrica.
- Extracción de características visuales mediante ResNet50 preentrenado.
- Incorporación de información demográfica (sexo) como variable de entrada auxiliar.
- Procesamiento de imágenes en escala de grises a 224 × 224 píxeles.
- Inferencia en GPU con precisión mixta (documentada en entrenamiento; no se detalla en inferencia).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación académica en regresión sobre imágenes médicas: sirve como línea base reproducible para comparar arquitecturas de fusión imagen-demografía en el dataset RSNA, con métricas de validación documentadas.
- Docencia en deep learning médico: el repositorio ilustra el flujo completo de preprocesado (escala de grises, padding cuadrado, normalización ImageNet), entrenamiento con precisión mixta y evaluación con MAE, RMSE y error mediano.
- Prototipado de pipelines de estimación de edad ósea: permite validar rápidamente la integración de un modelo de regresión en una aplicación de lectura de radiografías antes de sustituirlo por un modelo clínicamente validado.
- Experimentación con fusión multimodal ligera: la combinación de una rama CNN con una rama fully connected para variables categóricas es un patrón reutilizable en otros problemas de imagen con metadatos tabulares.
- Evaluación de estrategias de aumento de datos y preprocesado: al tener una partición estratificada por edad y sexo, se puede medir el impacto de cambios en el pipeline sobre subgrupos demográficos.
- Comparación de arquitecturas de backbone: al estar basado en ResNet50, se puede contrastar con otros backbones (EfficientNet, ViT) manteniendo la misma cabeza de regresión y el mismo split.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de validación interna (2.523 imágenes), no sobre el test oficial de RSNA:

| Metrica | Resultado |
|---|---:|
| Error absoluto medio (MAE) | 7,53 meses |
| RMSE | 9,94 meses |
| Error absoluto mediano | 5,91 meses |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con pesos en FP32 para un modelo de 24 millones de parámetros y entrada de 224 × 224; en FP16, alrededor de 1 GB.
- GPU de entrenamiento documentada: NVIDIA Tesla T4 (16 GB).
- GPU recomendadas para inferencia: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con Torchvision; exportación a TorchScript u ONNX no documentada pero viable; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el modelo se sitúa en la línea de trabajos de estimación de edad ósea sobre RSNA basados en CNN, pero no se aportan datos de otros modelos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoneAge AI (BojjaDivya) | ~24,04 M | No aplica | MAE 7,53 meses (validación interna) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No ha superado validación clínica; no debe usarse para diagnóstico ni para toma de decisiones médicas.
- El rendimiento en conjuntos de datos externos no está establecido; las métricas proceden de una partición de validación interna.
- Las predicciones pueden variar según el grupo de edad y las condiciones de adquisición de la imagen.
- El modelo solo se entrenó con el dataset RSNA, lo que limita su generalización a otras poblaciones, equipos de rayos X y protocolos de imagen.
- Riesgo de sesgo demográfico: la única variable demográfica incorporada es el sexo; no se documenta el comportamiento por etnia, edad o centro de origen.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas fuera del rango de edades representado en el entrenamiento.
- No se documentan sesgos conocidos ni análisis de subgrupos.
- Licencia MIT: permite uso comercial y modificación, pero el autor declara que el modelo es solo para fines educativos y de investigación; el uso clínico queda fuera del alcance previsto.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso comunitario ni de mantenimiento.
- No se especifica el formato exacto de los pesos ni instrucciones de carga, lo que puede dificultar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BojjaDivya/boneage-ai-model
- Dataset RSNA Pediatric Bone Age: no se proporciona enlace en la información disponible.
- Paper o blog del autor: no disponible.
- Repositorio de código: no disponible.
- Demo: no disponible.
