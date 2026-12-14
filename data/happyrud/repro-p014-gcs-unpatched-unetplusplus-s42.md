# happyRud/repro-p014-gcs-unpatched-unetplusplus-s42

## Resumen

Este repositorio contiene una reproducción independiente del modelo UNet++ descrito en el artículo de Fineide et al. sobre segmentación de células caliciformes conjuntivales humanas (GCS, *Goblet Cell Segmentation*), publicado en *Scientific Data* en 2026. El autor del repositorio, happyRud, reentrena el modelo con el split publicado sin modificar (V1.1) ante la indisponibilidad de los pesos originales del artículo, tanto en el repositorio fuente como en la ficha de Hugging Face del autor original. El resultado es un checkpoint de segmentación binaria de imágenes de microscopía, no un modelo de lenguaje.

El modelo emplea una arquitectura UNet++ con codificador ResNet34 inicializado con pesos de ImageNet, entrenado con `SoftBCEWithLogitsLoss` y el optimizador Adam durante 1.000 épocas sobre las 19 imágenes del conjunto de entrenamiento. El checkpoint tiene 26.099.409 parámetros y se distribuye en formato `safetensors` como `state_dict` estricto para `segmentation_models_pytorch`. Su relevancia es metodológica: documenta con intervalos de confianza la brecha entre los resultados publicados y una reproducción de una sola semilla, un dato útil para evaluar la reproducibilidad en tareas de segmentación biomédica.

El interés práctico es acotado: no es un modelo generalista ni multilingüe, sino una pieza de verificación científica orientada a la segmentación de células caliciformes en imágenes histológicas de conjuntiva. Cualquier uso en producción requeriría validación adicional sobre datos propios, dado que el propio autor reporta métricas inferiores a las del artículo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet++ con codificador ResNet34 (segmentation_models_pytorch) |
| Parametros totales | 26.099.409 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (state dict estricto para SMP) |

## Arquitectura y entrenamiento

La arquitectura es UNet++ con un codificador ResNet34 preentrenado en ImageNet, configurado con `classes=1` y `activation=None` para producir logits crudos. La función de pérdida es `SoftBCEWithLogitsLoss`, el optimizador es Adam con tasa de aprendizaje 0.01 y weight decay 1e-8, y el planificador es StepLR con gamma 0.5 durante 50 épocas. El entrenamiento se prolongó 1.000 épocas usando las 19 imágenes de entrenamiento del split GCS V1.1, con batch size configurado de 48 y batch efectivo de 19.

Los datos provienen del conjunto `freafin/GCS_dataset` (revisión `4a30ab5a86ac53ec68197323ac0c83c1d89ebae9`), con etiquetas binarias derivadas de identificadores de instancia no nulos antes del redimensionado. Las imágenes de test son cinco campos de visión reservados, redimensionados a 256×256, y las métricas se calculan sobre el logit crudo con umbral 0.5, siguiendo el código de evaluación publicado. El entrenamiento se ejecutó en una V100 en FP32 con PyTorch 2.3.1, torchvision 0.18.1 y segmentation-models-pytorch 0.3.4, sobre Python 3.10.20 (el artículo original cita RTX 3090 y Python 3.11.5). No se aplicaron técnicas de aumento, RLHF ni decodificación especulativa; es un pipeline de segmentación supervisada convencional.

## Capacidades

- Segmentación binaria de imágenes de microscopía para identificar células caliciformes conjuntivales.
- Producción de logits por píxel; la binarización se realiza con umbral 0.5 según el código de evaluación original.
- Carga directa como `state_dict` estricto en `segmentation_models_pytorch.UnetPlusPlus` con `encoder_name="resnet34"`, `encoder_weights=None`, `classes=1`, `activation=None`.
- Compatible con el cargador de dataset original de SMP y con el redimensionado de torchvision v2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.
- Reproducción de una sola semilla (42) con intervalos de confianza documentados.

## Casos de uso

- Verificación de reproducibilidad: sirve como referencia para comprobar si una implementación propia del pipeline GCS alcanza métricas comparables a las reportadas, usando los intervalos de confianza publicados como criterio de aceptación.
- Segmentación de células caliciformes en imágenes de conjuntiva: el modelo puede aplicarse directamente sobre recortes histológicos de 256×256 para obtener máscaras binarias de células, siempre que el dominio de las imágenes coincida con el del dataset GCS.
- Análisis cuantitativo de densidad celular: integrado en un pipeline de conteo, permite estimar el número de células caliciformes por campo de visión a partir de las máscaras generadas, con la cautela de que el IoU reportado es 0.307.
- Baseline para comparación de arquitecturas: al ser un UNet++ con ResNet34 reproducible, sirve como punto de partida para evaluar codificadores alternativos (EfficientNet, ConvNeXt) sobre el mismo split.
- Docencia y formación en segmentación biomédica: el repositorio documenta de forma explícita hiperparámetros, versiones de librerías y semilla, lo que lo hace útil como ejemplo reproducible en cursos de visión por computador aplicada.
- Auditoría de resultados publicados: los intervalos de confianza (Wilson para accuracy, bootstrap sobre cinco campos para IoU) permiten discutir la variabilidad estadística de las métricas en conjuntos de test pequeños.
- Pruebas de robustez ante cambios de resolución: al haberse entrenado y evaluado a 256×256, puede emplearse para medir la degradación al inferir sobre imágenes a otras escalas.

## Benchmarks y rendimiento

| Métrica (test reservado) | Artículo (tabla 5) | Pesos del autor | Reentrenado | Diferencia vs. artículo | IC 95% |
|---|---:|---|---:|---:|---|
| Accuracy | 0.691 | no disponible | 0.665970 | -0.025030 | [0.664353, 0.667583] |
| IoU | 0.393 | no disponible | 0.307120 | -0.085880 | [0.239204, 0.393420] |

El intervalo de accuracy es de Wilson sobre píxeles; el de IoU remuestrea los cinco campos de visión de test con 2.000 réplicas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un único parche de 256×256, dado el tamaño del modelo (26 M de parámetros, unos 100 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una V100, y el artículo original cita una RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y modelos similares; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con `segmentation_models_pytorch`; exportación a ONNX o TorchScript para servir en producción; no aplica vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (repro GCS UNet++) | UNet++ + ResNet34 | 26.099.409 | no aplica | CC BY 4.0 | Hugging Face |
| Pesos originales del artículo GCS | UNet++ (según artículo) | no disponible | no aplica | no disponible | no disponibles |
| UNet++ con ResNet34 (SMP, ImageNet) | UNet++ + ResNet34 | ~26 M | no aplica | según SMP (MIT) | público vía segmentation-models-pytorch |

La comparación con alternativas de la misma categoría es limitada: los pesos originales del artículo no están publicados y no se dispone de métricas de otros modelos sobre el mismo split en la información proporcionada. Cualquier comparación adicional se marca como no disponible.

## Limitaciones y advertencias

- Métricas inferiores a las del artículo: accuracy -0.025 e IoU -0.086, con un intervalo de IoU que abarca valores muy por debajo del publicado.
- Reproducción de una sola semilla (42), por lo que no se caracteriza la varianza entre inicializaciones.
- Conjunto de test muy reducido (cinco imágenes), lo que limita la potencia estadística de las métricas.
- Entrenado con solo 19 imágenes; riesgo elevado de sobreajuste y de baja generalización a otros dominios de microscopía.
- Dependencia estricta de la configuración: cargar el `state_dict` en una arquitectura distinta a `UnetPlusPlus(encoder_name="resnet34", encoder_weights=None, classes=1, activation=None)` fallará.
- El umbral de binarización 0.5 está fijado por el código de evaluación original; cambiarlo altera accuracy e IoU de forma significativa.
- No es un modelo de lenguaje: no admite prompts, instrucciones ni conversación; no debe evaluarse con métricas tipo MMLU o HumanEval.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de falsos positivos y negativos en la segmentación, especialmente en imágenes fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero los datos de entrenamiento (`freafin/GCS_dataset`) tienen su propia licencia CC BY 4.0 que debe respetarse.
- Diferencias de entorno respecto al artículo (Python 3.10.20 frente a 3.11.5, V100 frente a RTX 3090) pueden afectar la reproducibilidad exacta de los números.
- No validado para uso clínico ni diagnóstico; cualquier aplicación sanitaria requiere validación regulatoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happyRud/repro-p014-gcs-unpatched-unetplusplus-s42
- Artículo: Fineide FA, Bair J, Utheim TP, Riegler MA, Dartt DA. *Development of Human Conjunctival Goblet Cell Segmentation Datasets to Improve Quantitation*. Scientific Data 13, 1066 (2026). DOI: 10.1038/s41597-026-07309-w
- Dataset de entrenamiento: https://huggingface.co/datasets/freafin/GCS_dataset (revisión `4a30ab5a86ac53ec68197323ac0c83c1d89ebae9`)
- Repositorio de configuración fuente: `freafin/GCS_dataset`, commit `b0c449954d990e46a5407347fc10cc39833ecff7`
- Librería de arquitectura: https://github.com/qubvel-org/segmentation_models_pytorch
