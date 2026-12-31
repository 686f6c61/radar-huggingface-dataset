# eyupcanakman/cifar-resnets

## Resumen
`eyupcanakman/cifar-resnets` es un conjunto de cuatro clasificadores de imagen pequeños desarrollados por Eyup Can Akman como proyecto de aprendizaje. Cada modelo es una red ResNet residual de aproximadamente 1,2 millones de pesos, un orden de magnitud que la sitúa muy por debajo de las vision models de producción, y está entrenado de forma independiente para CIFAR-10 (10 clases) y CIFAR-100 (100 clases). El problema que resuelve es acotado: clasificación supervisada de fotografías de 32x32 píxeles y 3 canales, con aumentación por inferencia multi-vista.

El interés actual radica en su valor didáctico y de referencia: muestra una implementación mínima de ResNet en PyTorch con pesos en `safetensors`, entrenamiento con mixup y TrivialAugment, y evaluación multi-vista (2, 4 y 6 versiones de la foto sumadas antes de decidir la clase). Alcanza 0,9299 de accuracy en CIFAR-10 y hasta 0,7632 en CIFAR-100, resultados razonables para un modelo de 1,2 M de parámetros, aunque las cifras deben leerse con cautela por la ausencia de conjunto de validación independiente.

No es un modelo de lenguaje ni un modelo multimodal: es un clasificador de imágenes puro. Toda la información de arquitectura se reduce a bloques residuales con devolución del input a la salida; no hay datos sobre número de tokens, contexto o idiomas más allá de la etiqueta `en` en los metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (red neuronal convolucional residual) |
| Parametros totales | ~1,2 millones de pesos por modelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `en` en metadatos; aplica a etiquetas del dataset) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (4 archivos) |
| Libreria | PyTorch |
| Pipeline | image-classification |
| Entrada | tensor float (lote, 3, 32, 32) con valores en [0, 1], sin normalización adicional |
| Tamaño del repo | 0.0 GB (entero aproximado) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
Los cuatro modelos son ResNets construidos mediante la función `ResNet([1, 2, 2], 32, kernel="3,3,3/5", n_classes=10)` para CIFAR-10 (o `n_classes=100` para CIFAR-100). Se trata de bloques residuales que reincorporan la entrada a la salida, con configuración de 1, 2 y 2 bloques por etapa, 32 canales base, kernel de 3 y un kernel inferior de 5. Cada modelo pesa aproximadamente 1,2 millones de parámetros. No hay información sobre número de capas total, funciones de activación, normalización por lotes ni optimizador.

El entrenamiento se realizó sobre CIFAR-10 y CIFAR-100 con distintas configuraciones de épocas y aumentación:

| Archivo | Tarea | Épocas | Vistas | Test accuracy | 1 vista |
|---|---|---:|---:|---:|---:|
| `cifar10_resnet.safetensors` | CIFAR-10 | 24 | 2 | 0,9299 | 0,9221 |
| `cifar100_ra250.safetensors` | CIFAR-100 | 250 | 6 | 0,7632 | 0,7482 |
| `cifar100_ra.safetensors` | CIFAR-100 | 125 | 4 | 0,7599 | 0,7409 |
| `cifar100_mixup.safetensors` | CIFAR-100 | 125 | 4 | 0,7421 | 0,7195 |

Dos de los modelos de CIFAR-100 se entrenaron con mixup (mezcla de dos imágenes) y TrivialAugment (una edición aleatoria por imagen); el tercero empleó solo mixup. El archivo de CIFAR-10 es una de tres ejecuciones que solo difieren en la semilla (promedio 0,9310). No se menciona RLHF, DPO ni técnicas de aprendizaje por refuerzo, lo cual es coherente con un clasificador de visión.

En inferencia se acumulan las puntuaciones de varias "vistas" (la foto original, su reflejo horizontal, copias desplazadas) antes de elegir la clase. La evaluación se repitió en CPU sobre las 10 000 imágenes de test y los resultados con más de una vista coinciden con los registros de entrenamiento.

## Capacidades
- Clasificación de imágenes de 32x32 píxeles y 3 canales en 10 clases (CIFAR-10) o 100 clases (CIFAR-100).
- Aumentación por inferencia multi-vista (2, 4 o 6 vistas sumadas antes del argmax).
- Función auxiliar `accuracy(model, X, y, "cpu", views=6)` para evaluar accuracy en lote.
- Clases CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Clases CIFAR-100: etiquetas finas del dataset CIFAR-100.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni generación de código.
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso
- Prototipado educativo de redes convolucionales: recrear en un aula o curso la construcción de una ResNet desde cero, comparando semillas y configuraciones de aumentación para entender el impacto de mixup y TrivialAugment.
- Investigación sobre evaluación multi-vista: cuantificar la ganancia de usar 2, 4 o 6 vistas en inferencia sin reentrenar el modelo, útil como línea base para técnicas de test-time augmentation.
- Clasificación de bajo coste en dispositivos embebidos: con 1,2 M de parámetros, cabe en CPU y microcontroladores con soporte PyTorch, sirviendo para demos de despliegue.
- Comprobación de robustez frente a corrupción: evaluar el modelo sobre CIFAR-10.1 (0,8480 con 2 vistas) como ejemplo de caída de rendimiento en datos desplazados.
- Componente de un pipeline educativo de computer vision: integrar el modelo en notebooks para enseñar carga de pesos `safetensors`, inferencia sin gradientes y evaluación en CPU.
- Test de comparación de arquitecturas: usar los cuatro checkpoints como línea base para medir mejoras al introducir normalización, aumentación o arquitecturas alternativas.

## Benchmarks y rendimiento

| Modelo | Tarea | Test accuracy (vistas) | Test accuracy (1 vista) |
|---|---|---:|---:|
| `cifar10_resnet.safetensors` | CIFAR-10 | 0,9299 (2) | 0,9221 |
| `cifar100_ra250.safetensors` | CIFAR-100 | 0,7632 (6) | 0,7482 |
| `cifar100_ra.safetensors` | CIFAR-100 | 0,7599 (4) | 0,7409 |
| `cifar100_mixup.safetensors` | CIFAR-100 | 0,7421 (4) | 0,7195 |

Otras métricas: promedio de CIFAR-10 sobre tres semillas 0,9310; accuracy en CIFAR-10.1 (v6, 2 vistas) 0,8480. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de generación de texto, por no ser modelos de lenguaje.

## Requisitos de hardware
- VRAM estimada: muy reducida; con ~1,2 M de parámetros en float32 el modelo ocupa aproximadamente 5-10 MB, y cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: cualquier GPU de arquitectura moderna (RTX 4090, A100, H100); para pesos tan pequeños el cuello de botella es el ancho de banda, no la capacidad.
- Cabe en GPU consumer (RTX 3060, RTX 4060, etc.) y en CPU.
- Opciones de despliegue: PyTorch; el autor da ejemplo de carga con `safetensors` y `huggingface_hub`. No hay información sobre vLLM, llama.cpp, Ollama o TGI (no aplica, son modelos de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eyupcanakman/cifar-resnets` | ~1,2 M | no aplica | 0,9299 (2 vistas) | MIT | Hugging Face |
| ResNet-18 estándar (referencia) | ~11 M | no aplica | ~0,95 | según repositorio | repos públicos |
| ResNet-34 estándar (referencia) | ~21 M | no aplica | ~0,95+ | según repositorio | repos públicos |
| VGG-11 (referencia) | ~9 M | no aplica | ~0,92-0,93 | según repositorio | repos públicos |

No se dispone en la información proporcionada de comparativas oficiales con otros modelos de CIFAR-10/100; las cifras de referencia son orientativas y conviene verificarlas en las fuentes originales.

## Limitaciones y advertencias
- No se reservó ningún conjunto de validación: los hiperparámetros y el número de vistas se eligieron sobre las mismas fotos de test, por lo que las cifras de accuracy son algo optimistas.
- Entrada rígida: los modelos esperan imágenes de 32x32 píxeles en color, como las de CIFAR, y no se han probado con otras resoluciones o dominios.
- No hay capacidades de generación, texto, agentes ni tool calling; no son modelos de lenguaje.
- Existe riesgo de sobreajuste a la distribución CIFAR; en CIFAR-10.1 la accuracy cae a 0,8480 frente a 0,9299 en CIFAR-10.
- No se publican datos sobre sesgos ni composición de etiquetas; las clases son las fijas de CIFAR-10 y CIFAR-100.
- Licencia MIT permite uso comercial, pero se recomienda revisar el repositorio del autor para detalles de atribución.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o mantenimiento en producción.

## Enlaces
- Hugging Face: https://huggingface.co/eyupcanakman/cifar-resnets
- Blog / write-up: https://lab.eyupcanakman.com/cifar/
- Código: https://github.com/eyupcanakman/ai-ml-lab/tree/main/cifar
- Dataset CIFAR-10 y CIFAR-100: https://www.cs.toronto.edu/~kriz/cifar.html
- CIFAR-10.1: https://github.com/modestyachts/CIFAR-10.1
