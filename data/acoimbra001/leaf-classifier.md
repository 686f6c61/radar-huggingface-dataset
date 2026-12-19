# acoimbra001/leaf-classifier

## Resumen

`acoimbra001/leaf-classifier` es un modelo de clasificación de imágenes basado en MobileNetV2, publicado por el usuario acoimbra001 en Hugging Face. Su propósito declarado es clasificar hojas de judía (bean leaf) y se presenta explícitamente como un modelo docente ("Teaching model, not for real crop decisions"), no como una herramienta para toma de decisiones agrícolas reales.

El modelo ocupa apenas 2.261.827 parámetros (aproximadamente 2,26 M), un tamaño propio de una red convolucional ligera pensada para inferencia en entornos con recursos limitados. Se distribuye en formatos ONNX y safetensors, con un tamaño de repositorio de 0,1 GB. La versión actual (v2) se reentrenó con aumento de datos para condiciones de poca luz después de que la precisión cayera en fotografías más oscuras (otoño).

Su relevancia es limitada y de carácter educativo: sirve como ejemplo de pipeline de clasificación de imágenes con MobileNetV2, de ajuste por aumento de datos ante cambios de dominio (iluminación) y de publicación de modelos ligeros en formatos portables. No hay información sobre idiomas, arquitectura detallada ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional) |
| Parámetros totales | 2.261.827 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantización | no disponible (se distribuye en ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas de clase no especificadas) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, diseñada para clasificación de imágenes con bajo coste computacional. El modelo tiene 2.261.827 parámetros y está etiquetado en el Hub como `image-classification`.

La model card indica que la versión v2 se reentrenó con "poor-light augmentation" después de que la precisión cayera en fotos más oscuras (otoño). No se especifican el número de tokens (no aplica), el tamaño del dataset, la composición de las clases, ni si hubo técnicas de ajuste como RLHF/DPO (no aplicables a un clasificador de imágenes). Tampoco se detalla el esquema de aumento de datos más allá de la mención a la poca luz. La precisión reportada en fotos de test es 0,906 en verano y 0,922 en condiciones de poca luz; se menciona una versión previa (v1) sin más datos.

## Capacidades

- Clasificación de imágenes de hojas de judía (bean leaf), según el título de la model card.
- Inferencia ligera: 2,26 M de parámetros, adecuada para CPU y dispositivos con recursos limitados.
- Distribución en ONNX (para despliegue con ONNX Runtime) y safetensors.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales (thinking, audio, etc.).
- No se especifica el conjunto de etiquetas de salida ni el número de clases.

## Casos de uso

- Docencia y formación: el propio autor lo etiqueta como "teaching model"; sirve para explicar un pipeline completo de clasificación de imágenes con MobileNetV2, desde el entrenamiento hasta la exportación a ONNX.
- Ejemplo de ajuste por cambio de dominio: ilustra cómo el aumento de datos (poca luz) corrige una caída de precisión al cambiar las condiciones de captura (verano frente a otoño).
- Prototipado de aplicaciones agrícolas educativas: permite montar una demo de clasificación de hojas en un cuaderno o aplicación web sin requerir GPU.
- Despliegue en dispositivos con recursos limitados: sus 2,26 M de parámetros y el formato ONNX facilitan la inferencia en CPU o en entornos embebidos para pruebas de concepto.
- Referencia para comparar arquitecturas ligeras: puede usarse como línea base en experimentos académicos sobre modelos convolucionales pequeños.
- Pruebas de integración de ONNX Runtime: útil para validar pipelines de carga y ejecución de modelos ONNX en entornos de desarrollo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card del autor:

| Condición de test | Precisión (accuracy) |
|---|---|
| Fotos de verano | 0,906 |
| Poca luz | 0,922 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. No se dispone de comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,26 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU. No se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU (incluidas integradas) es suficiente. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (formato ONNX disponible), carga directa de safetensors con PyTorch o frameworks compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la misma familia, MobileNetV2 estándar (1,0) tiene aproximadamente 3,4 M de parámetros, pero no se han aportado datos de comparación con este modelo concreto ni con otros clasificadores de hojas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoimbra001/leaf-classifier | 2.261.827 | no aplica | accuracy 0,906 (verano) / 0,922 (poca luz) | MIT | Hugging Face (ONNX, safetensors) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo docente y no debe usarse para decisiones reales sobre cultivos ("Teaching model, not for real crop decisions").
- Riesgo de alucinación/clasificación errónea: como todo clasificador, puede fallar ante imágenes fuera de distribución; la caída de precisión en otoño motivó el reentrenamiento de la v2.
- No se especifican las clases de salida, el dataset de entrenamiento ni la composición demográfica o geográfica de las imágenes, lo que impide evaluar sesgos.
- No hay información sobre idiomas ni sobre etiquetas en otros idiomas.
- Licencia MIT: permite uso comercial, pero el propio autor desaconseja su uso en producción agrícola real.
- No se documentan limitaciones de contexto (no aplica) ni requisitos de preprocesado de imagen (resolución, normalización), lo que dificulta su reproducción exacta.
- El número de descargas (70) y de likes (0) es bajo, lo que sugiere poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/acoimbra001/leaf-classifier
