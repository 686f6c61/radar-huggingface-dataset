# keochansothea/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentación de imágenes de alta resolución especializado en segmentación dicotómica de imágenes (DIS), una tarea que busca separar un objeto de primer plano de su fondo con precisión a nivel de píxel, incluso en escenas complejas. Lo desarrolla el autor keochansothea como uno de los checkpoints oficiales del proyecto BiRefNet-V2, presentado en el artículo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272).

El modelo emplea un backbone DINOv3-L y está entrenado sobre el conjunto de datos DIS5K-TR. Con 312 millones de parámetros, resuelve problemas de eliminación de fondo, generación de máscaras y segmentación de objetos salientes, tareas relevantes para flujos de trabajo de edición de imagen, comercio electrónico y visión por computador. Su relevancia actual radica en que ofrece resultados de segmentación de alta fidelidad con una licencia MIT permisiva, y cuenta con soporte nativo en ComfyUI desde la versión v0.48.0, además de exportaciones ONNX para su uso en transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (red de segmentación con referencia bilateral) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolución de la arquitectura BiRefNet, que utiliza un mecanismo de referencia bilateral para combinar características de alto y bajo nivel en la segmentación de alta resolución. En esta versión V2 se emplea un backbone DINOv3-L, un modelo de visión auto-supervisado de Facebook Research, que aporta representaciones robustas para la extracción de características. El checkpoint concreto está entrenado sobre DIS5K-TR, el conjunto de entrenamiento de la tarea de segmentación dicotómica de imágenes.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica destacable es el uso del backbone DINOv3-L dentro del marco BiRefNet-V2, que mejora la precisión en contornos finos y objetos complejos, como reflejan los resultados en los conjuntos de test DIS-TE1 a DIS-TE4 y DIS-VD.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): separación precisa de objeto y fondo a alta resolución.
- Eliminación de fondo (background removal) y generación de máscaras (mask-generation).
- Detección de objetos camuflados (Camouflaged Object Detection) y segmentación de objetos salientes (Salient Object Detection), según las etiquetas del modelo.
- Integración con la librería transformers y exportación a ONNX para su uso en transformers.js.
- Soporte nativo en ComfyUI desde la versión v0.48.0.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Eliminación de fondo en comercio electrónico: el modelo genera máscaras de alta precisión para recortar productos sobre fondos complejos, gracias a su entrenamiento en DIS5K y su backbone DINOv3-L que preserva detalles finos.
- Edición de imagen en flujos de trabajo con ComfyUI: al tener soporte nativo desde la versión v0.48.0, se puede integrar en pipelines de edición para segmentar sujetos antes de aplicar cambios de fondo o composiciones.
- Segmentación de objetos camuflados en imágenes de fauna o vigilancia: la etiqueta de Camouflaged Object Detection indica que el modelo está diseñado para detectar objetos que se confunden con el entorno, útil en análisis de imágenes naturales.
- Generación de máscaras para entrenamiento de otros modelos: las máscaras de alta calidad pueden servir como pseudoetiquetas para datasets de segmentación o para aumentar datos en proyectos de visión.
- Aplicaciones web ligeras con transformers.js: la disponibilidad de archivos ONNX permite ejecutar el modelo en el navegador para herramientas de recorte de imágenes sin backend.
- Investigación en segmentación de alta resolución: los resultados en DIS-TE1 a DIS-TE4 y DIS-VD lo convierten en una referencia para comparar métodos de DIS en entornos académicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `fish_d_2--epoch_32`). Mayor es mejor excepto en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0.914 | 0.890 | 0.022 | 0.927 | 0.949 | 94 |
| DIS-TE2 | 0.939 | 0.915 | 0.020 | 0.940 | 0.960 | 225 |
| DIS-TE3 | 0.951 | 0.926 | 0.019 | 0.942 | 0.968 | 473 |
| DIS-TE4 | 0.939 | 0.908 | 0.027 | 0.933 | 0.959 | 2150 |
| DIS-VD | 0.932 | 0.907 | 0.024 | 0.935 | 0.956 | 731 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 312 millones de parámetros, una estimación orientativa en precisión completa (fp32) sería de aproximadamente 1,25 GB solo para pesos, más memoria para activaciones; en fp16 rondaría los 0,6 GB, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: transformers (librería principal), ONNX Runtime, transformers.js, ComfyUI (soporte nativo desde v0.48.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (como BiRefNet original u otros modelos de segmentación dicotómica) para establecer una comparativa cuantitativa. La única referencia es el propio proyecto BiRefNet-V2, del que este checkpoint forma parte. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación, el riesgo es de máscaras incorrectas en escenas fuera de la distribución de entrenamiento (DIS5K).
- Limitaciones de contexto o idioma: no aplica; el modelo procesa imágenes, no texto. La resolución de entrada y el tamaño de imagen soportado no se detallan en la información disponible.
- Restricciones de licencia: el modelo tiene licencia MIT, pero el conjunto de datos DIS5K tiene términos de uso no comerciales y prohíbe la redistribución; el uso comercial del modelo entrenado con esos datos puede requerir revisión legal.
- Caveats para producción: el modelo está entrenado específicamente para segmentación dicotómica; su rendimiento en otras tareas de segmentación (semántica multi-clase, instancias) no está garantizado. Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- El repositorio tiene un tamaño de 3,2 GB, lo que puede ser relevante para despliegues con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keochansothea/BiRefNet-V2-DIS5K
- Repositorio del proyecto BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Artículo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Artículo DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentación de ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
