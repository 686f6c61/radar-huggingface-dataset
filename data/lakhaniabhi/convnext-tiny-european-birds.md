# lakhaniabhi/convnext-tiny-european-birds

## Resumen

ConvNeXt-Tiny for 50 European bird species es un modelo de clasificación de imágenes obtenido mediante fine-tuning del checkpoint `convnext_tiny.fb_in22k_ft_in1k` de la librería timm, preentrenado en ImageNet-22k y ajustado en ImageNet-1k. El autor, lakhaniabhi, lo ha especializado en el reconocimiento de 50 especies de aves europeas usando el conjunto de datos `lakhaniabhi/european-birds-50`. El resultado es un clasificador de 50 clases con 27,8 millones de parámetros y una precisión del 99,3 % en el split de test del propio dataset.

El modelo resuelve una tarea concreta y acotada: clasificación de imagen única (224 x 224 RGB) en una de las 50 especies del dataset, con salida de logits y soporte para Grad-CAM. Su interés práctico radica en que es un clasificador pequeño, rápido y ligero que cabe en cualquier GPU de consumo e incluso se ha exportado a ONNX int8 (34 MB) para inferencia en navegador. No es un modelo generativo ni multimodal: no procesa texto, no admite tool calling y no tiene ventana de contexto en el sentido de los LLM.

Es relevante ahora como ejemplo de fine-tuning eficiente: 10 épocas en una Tesla T4 en 351 segundos, con un barrido de hiperparámetros en W&B y un pipeline de exportación a ONNX. La ficha se centra en sus especificaciones reales y advierte de que los datos de rendimiento provienen exclusivamente del test split del autor, sin validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN pura con bloques ConvNeXt, inspirada en Vision Transformer) |
| Parámetros totales | 27.858.578 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 224 x 224 RGB) |
| Tipos de cuantización | float32 (ONNX `model.onnx`), int8 en capas Linear (ONNX `model_int8.onnx`, 34 MB) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de clase en inglés y alemán vía `names_en.json` / `names_de.json`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`onnx/model.onnx`, `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt-Tiny, una red convolucional pura que adopta decisiones de diseño propias de los Vision Transformers (parches de 4x4 en el stem, convoluciones depthwise de 7x7, normalización LayerNorm, activación GELU y proporción invertida en el bloque). El checkpoint base es `timm/convnext_tiny.fb_in22k_ft_in1k`, preentrenado en ImageNet-22k y ajustado en ImageNet-1k. Sobre esa base se sustituyó la cabeza de clasificación por una de 50 clases y se hizo fine-tuning completo durante 10 épocas con AdamW (lr 1,17e-04 obtenido de un barrido de W&B), label smoothing 0,1 y aumento de datos "light". El mejor epoch por precisión de validación fue el 4.

El entrenamiento se ejecutó en una Tesla T4 en 351 segundos. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta del dataset más allá de las 50 especies, ni si hubo RLHF/DPO (no procede en un clasificador). La innovación destacable es operativa: exportación a ONNX float32 e int8 con cuantización de capas Linear, manteniendo el 99,3 % de precisión en el test split, lo que permite despliegue en navegador.

## Capacidades

- Clasificación de imágenes en 50 especies de aves europeas, con salida de logits por clase.
- Entrada fija de 224 x 224 RGB con normalización ImageNet (media y desviación estándar de ImageNet).
- Soporte de Grad-CAM para interpretabilidad visual (etiqueta declarada por el autor).
- Exportación ONNX float32 e int8 para inferencia en navegador o entornos sin PyTorch.
- Etiquetas de clase disponibles en inglés y alemán mediante ficheros JSON del repositorio del dataset.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en sentido generativo: solo etiquetas de clase en dos idiomas.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Identificación de aves en aplicaciones de campo: el modelo clasifica un recorte de 224 x 224 en una de las 50 especies, adecuado para apps móviles o web que envían la imagen a un backend ONNX int8 de 34 MB.
- Clasificación en navegador sin servidor: el export `onnx/model_int8.onnx` permite ejecutar la inferencia con ONNX Runtime Web, útil para demos educativas o guías de aves offline.
- Filtrado y etiquetado automático de fototrampas o cámaras de observación: al ser un modelo pequeño (27,8 M de parámetros) se puede desplegar en lotes sobre GPUs de consumo para preetiquetar grandes volúmenes de imágenes antes de revisión humana.
- Investigación en ecología y censos de avifauna: clasificación asistida de imágenes recogidas en muestreos, con Grad-CAM para revisar qué regiones de la imagen han influido en la predicción.
- Componente de un pipeline de visión mayor: actuar como clasificador de especie dentro de un sistema que primero detecte el ave (por ejemplo, con un detector) y luego recorte y clasifique.
- Docencia y experimentación con fine-tuning: el repositorio y el código en GitHub sirven como ejemplo reproducible de ajuste de un ConvNeXt-Tiny con timm, W&B y exportación a ONNX en menos de 6 minutos en una T4.
- Verificación de calidad en datasets de aves: usar el modelo para detectar posibles errores de etiquetado en conjuntos propios de las 50 especies cubiertas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el test split de 1.000 imágenes (20 por especie) del dataset `lakhaniabhi/european-birds-50`:

| Métrica | Valor |
|---|---|
| Accuracy | 99,3 % |
| Macro-F1 | 0,993 |
| Top-5 accuracy | 99,7 % |

| Export | Tamaño | Accuracy en el mismo test split |
|---|---|---|
| ONNX int8 (Linear cuantizadas) | 34 MB | 99,3 % |
| ONNX float32 | no disponible | no disponible |

No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos ni para conjuntos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,2-0,5 GB para lotes pequeños, dado el tamaño de 27,8 M de parámetros (aproximadamente 111 MB de pesos en fp32).
- VRAM estimada para inferencia en int8: en torno a 0,1 GB o menos para los pesos cuantizados (34 MB en disco).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en Tesla T4 (la usada para entrenar), RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y CPU para inferencia por lotes pequeños.
- Opciones de despliegue: timm + PyTorch, ONNX Runtime (incluido ONNX Runtime Web para navegador), y exportación a otros runtimes a partir del ONNX. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento de 10 épocas en una T4 en 351 s da una idea del coste de ajuste, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lakhaniabhi/convnext-tiny-european-birds | 27,8 M | 224 x 224 RGB | 99,3 % accuracy en su test split | MIT | Hugging Face, ONNX, demo en Spaces |
| timm/convnext_tiny.fb_in22k_ft_in1k (base) | ~28 M | 224 x 224 RGB | no disponible en esta ficha (ImageNet-1k) | según timm / Meta | Hugging Face vía timm |
| Otros clasificadores de aves | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros clasificadores de aves europeas en la información proporcionada, por lo que la comparativa se limita al modelo base y queda incompleta.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con 50 especies europeas, cualquier ave fuera de esas clases se asignará erróneamente a una de las 50.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de falsos positivos confiados en imágenes ambiguas, juveniles, hembras o aves parcialmente ocluidas.
- Limitación de encuadre: el autor advierte de que las imágenes del dataset son recortes ajustados ("tight crops"), por lo que las fotos donde el ave ocupa una parte pequeña del encuadre son más difíciles.
- Limitación de idioma: las etiquetas solo están en inglés y alemán; no hay otras lenguas documentadas.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las licencias del dataset y del checkpoint base.
- Caveat de producción: las métricas (99,3 %) proceden del test split del propio autor con 20 imágenes por especie; no hay validación externa, por lo que el rendimiento en imágenes reales de campo puede ser inferior.
- El modelo no es generativo ni multimodal: no debe usarse para tareas de texto, razonamiento o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lakhaniabhi/convnext-tiny-european-birds
- Dataset: https://huggingface.co/datasets/lakhaniabhi/european-birds-50
- Demo en Spaces: https://huggingface.co/spaces/lakhaniabhi/european-bird-classifier
- Código en GitHub: https://github.com/abhisheklakhani-it/bird-species-classifier
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
