# juanachies/dog-breed-recognition

## Resumen

Dog Breed Recognition es un repositorio de modelos de visión por computador publicados por el usuario juanachies en Hugging Face, orientados a la clasificación de razas de perro. El paquete incluye dos aproximaciones distintas: un ResNet-18 preentrenado en ImageNet y ajustado fino, y una CNN personalizada entrenada desde cero, ambas implementadas en PyTorch. El repositorio ocupa 0,2 GB y no declara pipeline, licencia ni idiomas en los metadatos de Hugging Face.

El problema que aborda es acotado y bien definido: dada una imagen de un perro, asignarla a una de las 70 razas del dataset "70 Dog Breeds Image Dataset". No se trata de un modelo de propósito general ni de un modelo de lenguaje, sino de un clasificador de imágenes de dominio específico, probablemente concebido como proyecto práctico o demostración de fine-tuning frente a entrenamiento desde cero.

La relevancia es limitada fuera de ese contexto: no hay información publicada sobre métricas, licencia, composición exacta del dataset ni detalles del pipeline de inferencia más allá de la referencia al repositorio de GitHub del autor. Cualquier evaluación en producción requeriría inspeccionar directamente los pesos y el código asociado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (preentrenada en ImageNet y ajustada) y CNN personalizada (entrenada desde cero) |
| Parametros totales | no disponible (ResNet-18 estándar: ~11,7 M; la CNN personalizada no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las etiquetas de clase serían nombres de raza, presumiblemente en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (framework declarado: PyTorch; el formato concreto de los artefactos no se especifica) |

## Arquitectura y entrenamiento

Se publican dos arquitecturas. La primera es una ResNet-18, red convolucional residual de 18 capas con conexiones skip, preentrenada en ImageNet y posteriormente ajustada fino sobre el dataset de razas caninas. La segunda es una CNN personalizada entrenada desde cero, sin que la model card detalle el número de capas, los filtros por bloque ni la estrategia de regularización empleada.

El dataset de entrenamiento es el "70 Dog Breeds Image Dataset", con 70 clases. No se indica el número de imágenes totales, el reparto train/validation/test, las resoluciones de entrada, las técnicas de aumento de datos ni si se aplicó algún esquema de ajuste de hiperparámetros. Tampoco se documenta el número de épocas, la función de pérdida ni el optimizador. No hay mención a innovaciones técnicas como decodificación especulativa, atención lineal ni distillation; es un pipeline de clasificación de imágenes convencional.

## Capacidades

- Clasificación de imágenes de perros en 70 categorías de raza.
- Dos variantes de modelo: ResNet-18 con transferencia de aprendizaje y CNN propia desde cero.
- Implementación en PyTorch, lo que facilita su integración en pipelines de Python existentes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (etiquetas think) ni de visión más allá de la clasificación de imagen única.
- No se documentan capacidades de detección, segmentación ni localización de objetos.

## Casos de uso

- Clasificación automática de fotos en aplicaciones de adopción: dado un conjunto de imágenes subidas por refugios, el modelo asigna una etiqueta de raza para filtrar y organizar anuncios, aprovechando que la salida es una de 70 clases cerradas.
- Etiquetado de archivos fotográficos personales: un script en Python con PyTorch puede recorrer un directorio de imágenes y renombrar o mover ficheros según la raza predicha, usando la ResNet-18 por su equilibrio entre coste y precisión.
- Demo educativa de transferencia de aprendizaje: comparar en un cuaderno la ResNet-18 ajustada frente a la CNN desde cero permite ilustrar el valor del preentrenamiento en ImageNet con un dataset pequeño.
- Prototipo de aplicación móvil o web: al ser un modelo pequeño (repo de 0,2 GB, ResNet-18 de ~11,7 M de parámetros), puede exportarse y servirse detrás de una API ligera para una demo interactiva de identificación de razas.
- Filtrado previo en un pipeline veterinario o de seguros: como primera etapa para separar imágenes caninas de otras especies antes de un análisis más costoso, siempre que se valide la tasa de falsos positivos.
- Investigación sobre sesgo de raza en visión artificial: analizar si el modelo confunde sistemáticamente razas visualmente similares (por ejemplo, husky frente a malamute) permite estudiar la granularidad de las representaciones aprendidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-18 en FP32 ocupa del orden de 45 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, una RTX 3060, RTX 4090, A100 o H100 aceleran el throughput, pero no son necesarias para inferencia individual.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo con soporte CUDA, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, o exportación a TensorRT; no se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponible; dependerá del hardware, del tamaño de entrada y del batch, sin cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| juanachies/dog-breed-recognition | ResNet-18 + CNN propia | ~11,7 M (ResNet-18) | no aplica | no disponible | no disponible | Hugging Face |
| torchvision ResNet-18 (ImageNet) | ResNet-18 | ~11,7 M | no aplica | ~69,8 % top-1 en ImageNet | BSD-3-Clause | torchvision |
| Stanford Dogs con fine-tuning de ResNet | ResNet variantes | 11-25 M | no aplica | ~80-85 % accuracy en Stanford Dogs según literatura | depende del checkpoint | múltiples repositorios |
| EfficientNet-B0 ajustado | EfficientNet | ~5,3 M | no aplica | superior a ResNet-18 en ImageNet con menos parámetros | Apache-2.0 (referencia) | torchvision / timm |

La comparación es orientativa: no hay métricas publicadas para este repositorio concreto, por lo que no puede afirmarse que iguale o supere a las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de métricas: no se publican accuracy, matriz de confusión ni resultados por clase, lo que impide estimar su fiabilidad real.
- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor o inspeccionar el repositorio de GitHub antes de integrarlo en producción.
- Dataset no documentado: se desconoce el número de imágenes, el equilibrio entre clases y la procedencia, lo que impide evaluar sesgos de representación.
- Riesgo de confusión entre razas visualmente próximas y de degradación ante imágenes con oclusión, mala iluminación o ángulos no vistos en entrenamiento.
- Dominio cerrado: solo predice entre 70 razas; cualquier imagen que no sea un perro de esas razas se forzará a una de las clases, sin opción de rechazo documentada.
- Sin información sobre formato de pesos ni pipeline de preprocesado en Hugging Face: la inferencia depende del código del repositorio de GitHub, lo que añade un paso de integración manual.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juanachies/dog-breed-recognition
- Repositorio GitHub asociado: https://github.com/nicoomancini/tuia-dog-recognition-app/tree/main
