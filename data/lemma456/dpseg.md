# Lemma456/DPSeg

## Resumen

DPSeg es un modelo de segmentación de instancias diseñado específicamente para la detección de componentes electrónicos pequeños en contenedores desordenados (bins). Lo desarrolla el autor Lemma456 y se construye sobre Mask2Former con backbone Swin, partiendo de los pesos preentrenados de `facebook/mask2former-swin-large-coco-instance`. Su particularidad es que incorpora información de profundidad RGB-D alineada con la imagen RGB, lo que mejora de forma notable la segmentación de objetos pequeños que en una imagen 2D aparecen solapados o con poco contraste.

La relevancia del modelo reside en su enfoque: en lugar de requerir intrínsecos de cámara, utiliza una representación de profundidad a lo largo del eje óptico con un factor de conversión métrico, lo que simplifica el despliegue en cámaras RGB-D reales. El sistema se organiza en cuatro etapas (S0–S4) que añaden progresivamente fusión RGB-D, refinamiento de puntos, refinamiento de probabilidad y inferencia por teselas con fusión controlada.

El modelo se entrenó exclusivamente con componentes sintéticos y una única clase de primer plano, por lo que su rendimiento en escenas reales arbitrarias no está verificado. El repositorio ocupa 3,3 GB e incluye pesos en formato safetensors para la versión Swin-Large y pesos `.pt` para la versión anterior Swin-Tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con backbone Swin (Swin-Large en weights-v2, Swin-Tiny en weights-v1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 1024 × 1024 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (etiquetas de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (Swin-Large, weights-v2); `.pt` (Swin-Tiny, weights-v1) |
| Entrada | RGB 1024 × 1024 + profundidad uint16 de un canal, alineadas |
| Escala de profundidad | factor de conversión métrico configurable (ejemplo: 0.0001 m por unidad) |
| Intrínsecos de cámara | no requeridos en weights-v2 |
| Clases | una única clase de primer plano (componentes electrónicos) |

## Arquitectura y entrenamiento

DPSeg se apoya en Mask2Former, un transformer de segmentación que formula la tarea como predicción de máscaras y clases a partir de consultas (queries). El backbone es Swin-Large en la versión weights-v2, con una rama dual RGB-D que fusiona la imagen RGB con un mapa de profundidad de un solo canal expresado en unidades métricas a lo largo del eje de la cámara. Esta representación evita depender de los intrínsecos de la cámara, a diferencia de la versión anterior Swin-Tiny, que sí los utilizaba y trabajaba con coordenadas XYZ.

El entrenamiento se realizó sobre datos sintéticos de componentes electrónicos, con una sola clase de primer plano. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación principal es el refinamiento guiado por profundidad: las etapas S2 y S3 añaden cabezas de puntos (point heads) sensibles a la profundidad y refinamiento de mapas de probabilidad, mientras que S4 aplica inferencia por teselas con fusión controlada de resultados. Los pesos se distribuyen como tensores que requieren las definiciones de modelo del repositorio del proyecto.

## Capacidades

- Segmentación de instancias de componentes electrónicos en imágenes RGB-D alineadas.
- Segmentación de objetos pequeños mediante refinamiento guiado por profundidad.
- Fusión de información RGB y profundidad sin necesidad de intrínsecos de cámara.
- Inferencia por teselas (tiling) con fusión controlada para escenas densas.
- Salida en formato COCO comprimido RLE (`predictions.jsonl` y `submission.csv`).
- Modelo RGB-only como línea base independiente (etapa S0).
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de RGB-D.

## Casos de uso

- Inspección automatizada de componentes electrónicos en contenedores: el modelo segmenta piezas individuales en bins desordenados usando RGB-D, lo que permite contar y clasificar componentes en líneas de fabricación.
- Control de calidad en ensamblaje: con imágenes de 1024 × 1024 y profundidad alineada, se detectan piezas pequeñas solapadas que una segmentación 2D pasaría por alto.
- Alimentación de robots de pick-and-place: las máscaras de instancia y la profundidad permiten estimar la posición de cada componente para su recogida.
- Preprocesado para inventario automatizado: la salida RLE se integra en pipelines de conteo y trazabilidad de stock de componentes.
- Investigación en segmentación de objetos pequeños: el modelo sirve como referencia reproducible con etapas S0–S4 y métricas COCO publicadas.
- Prototipado con cámaras RGB-D de bajo coste: al no requerir intrínsecos, se puede desplegar con distintas cámaras ajustando solo el factor de escala de profundidad.
- Generación de datasets sintéticos etiquetados: útil como baseline para comparar enfoques RGB frente a RGB-D en dominios de objetos pequeños.

## Benchmarks y rendimiento

Resultados sobre 2.112 imágenes sintéticas de test locales (métricas COCO de máscara):

| Etapa | Módulo añadido | Mask APₛ | Mask ARₛ | Mask AP |
|---|---|---:|---:|---:|
| S0 | RGB Mask2Former | 0.2058 | 0.2932 | 0.7346 |
| S1 | Fusión RGB-D | 0.4088 | 0.4813 | 0.8456 |
| S2 | Refinamiento de puntos con profundidad | 0.4038 | 0.4810 | 0.8629 |
| S3 | Refinamiento de probabilidad con profundidad | 0.4764 | 0.5696 | 0.8861 |
| S4 | Inferencia por teselas con fusión controlada | 0.5287 | 0.6746 | 0.8875 |

Los propios autores indican que estas puntuaciones son exploratorias y que la comparación en este split informó la selección de la estrategia de fusión; deben distinguirse del histórico envío a Kaggle. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 3,3 GB y el backbone Swin-Large con Mask2Former requiere una GPU con memoria suficiente para inferencia a 1024 × 1024 (orientativamente 8–16 GB, sin dato confirmado).
- GPU recomendadas: no disponible; por el tamaño del backbone, se recomienda una GPU con al menos 16 GB para comodidad, aunque no hay cifra oficial.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 por memoria, pero no confirmado por el autor.
- Despliegue: exclusivamente mediante el CLI del proyecto (`tools/predict_dpseg.py`) con las definiciones de modelo del repositorio de GitHub; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Contexto/Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPSeg (Swin-Large) | Mask2Former + Swin-Large, RGB-D | RGB + profundidad | 1024 × 1024 | no disponible | Hugging Face + GitHub |
| Mask2Former Swin-Large COCO | Mask2Former + Swin-Large, RGB | RGB | 1024 × 1024 (típico) | licencia de Meta (no verificada aquí) | Hugging Face |
| Mask2Former Swin-Tiny COCO | Mask2Former + Swin-Tiny, RGB | RGB | 1024 × 1024 (típico) | licencia de Meta (no verificada aquí) | Hugging Face |

No se dispone de datos de rendimiento comparativos entre DPSeg y estos modelos base en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con componentes sintéticos y una única clase de primer plano; el rendimiento en escenas reales arbitrarias no está verificado.
- Requiere imágenes RGB y de profundidad alineadas de 1024 × 1024 y un código de profundidad inválida correcto; no admite mapas de profundidad en pseudocolor.
- La versión weights-v2 no necesita intrínsecos, pero sí el factor de conversión métrico correcto de la cámara.
- Los checkpoints de weights-v1 (Swin-Tiny) y weights-v2 (Swin-Large) no son intercambiables.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Los pesos requieren las definiciones de modelo del repositorio de GitHub; no son autocontenidos.
- Métricas de benchmark exploratorias y sobre test sintético local, no comparables directamente con resultados de Kaggle.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí de falsos positivos/negativos en la segmentación de objetos pequeños.
- Idiomas declarados zh/en se refieren a la documentación, no a capacidades lingüísticas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Lemma456/DPSeg
- Página del proyecto (EN): https://yurylee.github.io/DPSeg/en.html
- Página del proyecto (ZH): https://yurylee.github.io/DPSeg/
- Código: https://github.com/YuryLee/DPSeg
- Instrucciones de inferencia: https://github.com/YuryLee/DPSeg/blob/main/README.en.md
- Documentación de pesos: https://github.com/YuryLee/DPSeg/blob/main/docs/model_weights.md
- Resultados y limitaciones: https://github.com/YuryLee/DPSeg/blob/main/README.en.md#experimental-results
- Pesos weights-v1 (Swin-Tiny): https://huggingface.co/Lemma456/DPSeg/tree/weights-v1
