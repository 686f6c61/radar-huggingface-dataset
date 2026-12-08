# guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset

## Resumen

El modelo `guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset` es un clasificador de imágenes basado en la arquitectura Vision Transformer (ViT-Base) con parches de 16x16 píxeles y resolución de entrada de 224x224. Lo publica el usuario `guarin` en Hugging Face y, por el nombre del identificador, está ajustado para clasificar imágenes de satélite del conjunto de datos EuroSAT en su variante RGB. Se trata, por tanto, de un modelo de visión por computador orientado a la teledetección, no de un modelo de lenguaje.

El modelo cuenta con 85.806.346 parámetros totales en formato safetensors y un tamaño de repositorio de 0,3 GB, lo que corresponde a un ViT-Base estándar (aproximadamente 86 millones de parámetros). La model card es la plantilla automática de Hugging Face y no aporta información sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación, por lo que muchos detalles técnicos deben considerarse no disponibles.

Su relevancia es limitada y muy específica: sirve como punto de partida para tareas de clasificación de uso del suelo en imágenes Sentinel-2 (EuroSAT), un caso habitual en investigación aplicada de teledetección. No es un modelo generalista ni compite con los grandes modelos multimodales actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar de tipo ViT-Base, con parches de 16x16 y resolución de 224x224, tal como indica el identificador del modelo y confirma el recuento de parámetros (unos 86 millones, coherente con ViT-B/16). El modelo transforma la imagen en una secuencia de parches embebidos y aplica bloques de autoatención para producir una representación global que alimenta una cabeza de clasificación.

No se dispone de información sobre el procedimiento de entrenamiento: la model card no documenta el número de épocas, el optimizador, la composición exacta del dataset, si hubo aumento de datos ni si se aplicaron técnicas de regularización. Por el nombre, se infiere un ajuste fino sobre el subconjunto RGB de EuroSAT, pero no hay confirmación en la información proporcionada. Tampoco se documenta si se partió de pesos preentrenados en ImageNet ni qué variante de ViT se usó como base.

## Capacidades

- Clasificación de imágenes: asigna una etiqueta a una imagen de entrada de 224x224 píxeles.
- Especialización probable en imágenes de satélite del conjunto EuroSAT (variante RGB), orientada a categorías de uso del suelo.
- Inferencia estándar de Hugging Face `transformers` con la pipeline `image-classification`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Clasificación de uso del suelo en imágenes Sentinel-2: el modelo puede etiquetar recortes de 224x224 en categorías como bosque, cultivo, urbano o agua, útil para inventarios territoriales a pequeña escala.
- Prototipado rápido en teledetección: sirve como línea base para comparar con modelos más grandes o con arquitecturas específicas de segmentación.
- Etiquetado asistido de datasets: permite preanotar imágenes satelitales y reducir el esfuerzo manual en la construcción de nuevos conjuntos.
- Monitorización medioambiental: clasificación de cobertura vegetal en series temporales de imágenes de satélite para detectar cambios.
- Docencia e investigación: ejemplo didáctico de ajuste fino de ViT sobre un dataset pequeño de imágenes.
- Integración en pipelines de Hugging Face: al ser compatible con la librería `transformers` y con endpoints, puede desplegarse como servicio de clasificación de imágenes en entornos que ya usan ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos, más memoria para activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16: alrededor de 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 3060, RTX 4090, A100 o H100; el modelo es muy ligero.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline `image-classification`, TorchServe, o exportación a ONNX; no se documenta soporte específico para vLLM, llama.cpp u Ollama (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset | 85,8 M | imagen 224x224 | Clasificación EuroSAT | no disponible | Hugging Face |
| google/vit-base-patch16-224 | 86,6 M | imagen 224x224 | Clasificación ImageNet | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | imagen 224x224 | Clasificación ImageNet | Apache 2.0 | Hugging Face |

La comparación con alternativas específicas de EuroSAT no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no es posible evaluar su robustez ni su equidad.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de clasificaciones erróneas fuera de la distribución de EuroSAT.
- El modelo está especializado en imágenes de satélite RGB; su rendimiento en fotografías convencionales u otras resoluciones es desconocido.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- No se documentan métricas de precisión ni validación, por lo que no debería usarse en producción sin una evaluación propia.
- El número de descargas y likes es cero, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-08) es futura respecto a la mayoría de referencias actuales; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset
- Paper de ViT (referenciado en los tags): https://arxiv.org/abs/2010.11929
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://ml2co2.github.io/impact
