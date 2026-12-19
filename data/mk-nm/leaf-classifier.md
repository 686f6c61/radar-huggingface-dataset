# MK-NM/leaf-classifier

## Resumen

MK-NM/leaf-classifier es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario MK-NM y publicado en Hugging Face bajo licencia MIT. Su propósito es clasificar hojas de judía (bean leaf) en fotografías, y se presenta explícitamente como un modelo docente ("teaching model"), no apto para decisiones agrícolas reales. La versión actual (v2) fue reentrenada con aumento de datos para condiciones de poca luz después de que la precisión cayera en fotos otoñales más oscuras.

El modelo tiene 2.261.827 parámetros y se distribuye en formato ONNX y safetensors, con un tamaño de repositorio de aproximadamente 0,1 GB. La model card reporta una precisión de 0,922 en fotos de verano y 0,93 en condiciones de poca luz. Es un ejemplo de modelo pequeño de visión por computador orientado a la enseñanza, con descargas muy limitadas (60) y sin likes, lo que indica un uso experimental o educativo más que productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional para clasificación de imágenes) |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una arquitectura de red neuronal convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados, basada en bloques residuales invertidos con conexiones de tipo cuello de botella. Con 2,26 millones de parámetros, es adecuado para ejecución en CPU o GPUs de gama baja.

La model card indica que la v2 se reentrenó con "poor-light augmentation" (aumento de datos para poca luz) tras detectar una caída de precisión en fotografías otoñales más oscuras. No se proporcionan detalles sobre el número de imágenes de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas de regularización específicas. La precisión reportada en el conjunto de prueba es de 0,922 en fotos de verano y 0,93 en condiciones de poca luz. No hay información sobre el proceso de validación ni sobre posibles clases adicionales.

## Capacidades

- Clasificación de imágenes de hojas de judía (bean leaf) en categorías no especificadas en la información disponible.
- Inferencia en formato ONNX, lo que facilita el despliegue en entornos de producción ligeros y en dispositivos edge.
- Ejecución en CPU y GPU de gama baja gracias a su tamaño reducido (2,26 M de parámetros).
- Modelo orientado a la enseñanza, según la propia model card.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al ser un clasificador de imágenes.

## Casos de uso

- Docencia y formación en visión por computador: el modelo sirve como ejemplo práctico para enseñar el flujo completo de entrenamiento, aumento de datos y despliegue de un clasificador de imágenes con MobileNetV2.
- Prototipado de pipelines de clasificación agrícola: permite validar la infraestructura de inferencia (ONNX, preprocesado de imágenes) antes de invertir en modelos mayores o datasets propios.
- Pruebas de robustez ante condiciones de iluminación: la v2, reentrenada con aumento para poca luz, puede usarse como caso de estudio de cómo el data augmentation afecta a la precisión en dominios cambiantes.
- Evaluación comparativa de arquitecturas ligeras: sirve como línea base de 2,26 M de parámetros para comparar con otros clasificadores en tareas de agricultura.
- Inferencia en dispositivos edge: por su tamaño y formato ONNX, puede desplegarse en Raspberry Pi o microcontroladores con aceleración para demostraciones educativas.
- Análisis de sesgos por estación: la diferencia de precisión entre verano (0,922) y poca luz (0,93) permite estudiar cómo varía el rendimiento según las condiciones de captura.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en fotos de verano | 0,922 |
| Precision en condiciones de poca luz | 0,93 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. Los únicos datos de rendimiento son las precisiones reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,26 M de parámetros equivalen a unos 9 MB de pesos); en ONNX cuantizado sería aún menor.
- GPU recomendadas: cualquier GPU consumer, incluidas GTX 1050, RTX 3050, RTX 4090; también funciona en CPU.
- Cabe en cualquier GPU consumer y en dispositivos edge (Raspberry Pi, Jetson Nano) gracias a su tamaño reducido.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite (si se convierte), OpenCV DNN, y servidores de inferencia ligeros. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU moderna y sub-milisegundo en GPU, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MK-NM/leaf-classifier | 2,26 M | no aplica (visión) | 0,922 verano / 0,93 poca luz | MIT | Hugging Face (60 descargas) |
| MobileNetV2 estándar (ImageNet) | 3,4 M | no aplica (visión) | no disponible en esta ficha | Apache 2.0 | TensorFlow Hub, PyTorch Hub |
| EfficientNet-B0 | 5,3 M | no aplica (visión) | no disponible en esta ficha | Apache 2.0 | TensorFlow Hub, PyTorch Hub |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada. La comparativa se limita a parámetros y licencia; el rendimiento en la tarea específica de clasificación de hojas de judía no está disponible para los modelos alternativos.

## Limitaciones y advertencias

- La model card advierte explícitamente que es un "teaching model, not for real crop decisions": no debe usarse para decisiones agrícolas reales.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en condiciones de imagen no representadas en el entrenamiento.
- Sesgos conocidos: la precisión varía según la estación (0,922 en verano frente a 0,93 en poca luz), lo que sugiere sensibilidad a las condiciones de iluminación y posible sesgo estacional.
- Limitaciones de contexto o idioma: no aplica, al ser un modelo de visión sin componente textual.
- Restricciones de licencia: MIT permite uso comercial, pero la propia model card desaconseja su uso en producción agrícola real.
- Caveat para producción: el número de descargas (60) y la ausencia de likes indican un modelo experimental; no hay información sobre el dataset de entrenamiento, la validación ni la robustez ante dominios distintos al de las fotos de prueba.
- No se especifican las clases de salida ni el número de categorías, lo que limita su integración directa sin inspeccionar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MK-NM/leaf-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
