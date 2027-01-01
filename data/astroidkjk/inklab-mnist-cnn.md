# astroidkjk/inklab-mnist-cnn

## Resumen

InkLab MNIST CNN es una red neuronal convolucional pequeña entrenada desde cero para clasificar dígitos manuscritos del conjunto MNIST. Lo desarrolla el usuario astroidkjk y se publica como modelo de juguete/educativo asociado a la demo interactiva InkLab, un espacio de dibujo y experimentos de robustez. El modelo tiene 224.714 parámetros, recibe imágenes en escala de grises de 28x28 píxeles y produce 10 clases (dígitos 0-9).

Su relevancia es fundamentalmente docente: sirve para enseñar clasificación de imágenes, cambio de distribución y sensibilidad de modelos, y declara una precisión del 98,89% en el conjunto de test oficial de MNIST. El entrenamiento empleó 55.000 imágenes, 5 épocas y un particionado con semilla fija, con aumento de datos limitado a rotaciones, escalados y traslaciones suaves. Se muestra como checkpoint PyTorch en safetensors float32 de aproximadamente 0,9 MB, con licencia MIT.

No es un modelo de propósito general ni un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes. Sus etiquetas indican inglés y la tarea es image-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial: 3 convoluciones 3x3 (canales 16, 32, 64), ReLU, 2 max pools 2x2; clasificador lineal 3136->64->10 con ReLU y dropout 0.2 |
| Parametros totales | 224.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 28x28 píxeles en 1 canal) |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint publicado es float32 (safetensors) |
| Idiomas soportados | en (etiqueta del Hub); la tarea no es lingüística |
| Licencia | MIT |
| Formato de pesos | safetensors float32 (~0,9 MB) junto con `network.py` para cargar la arquitectura |

Nota adicional: el pipeline declarado es image-classification; el repositorio PyTorch incluye scripts de entrenamiento (`train.py`, `requirements.txt`) y `metrics.json` con pérdidas por época, métricas y matriz de confusión.

## Arquitectura y entrenamiento

La arquitectura es una CNN compacta sin bloques residuales ni normalización por lotes: tres capas convolucionales 3x3 con 16, 32 y 64 canales, activaciones ReLU, dos operaciones de max pooling 2x2, y un clasificador denso 3136->64->10 con ReLU y dropout 0.2. La entrada son imágenes 28x28 en escala de grises con tinta blanca sobre fondo negro, en float32 en el rango [0, 1].

El entrenamiento parte de pesos aleatorios (from scratch) sobre MNIST. Se dividieron las 60.000 imágenes oficiales de entrenamiento con semilla 42 en 55.000 para entrenamiento y 5.000 para validación; el mejor checkpoint se seleccionó por precisión de validación y después se evaluó una sola vez el test oficial de 10.000 imágenes. Se usó AdamW con learning rate 0,001, weight decay 0,0001 y batch size 256 durante 5 épocas. El aumento de datos consistió en rotaciones de aproximadamente ±10 grados, escalados afines 0,9-1,1 y traslaciones de hasta 0,08 en coordenadas normalizadas (aproximadamente 1,1 píxeles); no se aplicó aumento a validación ni a test. El entrenamiento se realizó en Apple MPS con un tiempo medido de 23,24 segundos y semilla fija.

No se informa de RLHF, DPO, destilación ni decodificación especulativa. No hay innovaciones técnicas destacables más allá del flujo reproducible y del uso de MPS; la model card documenta también un mapa de calor de oclusión con parches 4x4 como visualización de sensibilidad por intervención, no como prueba de causalidad.

## Capacidades

- Clasificación de dígitos manuscritos 0-9 en imágenes de 28x28 píxeles, en escala de grises y con tinta blanca sobre fondo negro.
- Inferencia por lotes en PyTorch (`[batch, 1, 28, 28]` float32) con salida softmax de 10 clases.
- Entrenamiento reproducible desde cero con semilla 42, scripts incluidos y matriz de confusión disponible.
- Visualización de sensibilidad mediante oclusión de parches 4x4 (mapa de calor de caídas de puntuación de la clase seleccionada).
- Aumento de datos definido para entrenamiento (rotaciones, escalados, traslaciones) para experimentos de robustez.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general (más allá de MNIST), audio ni modo de pensamiento.

## Casos de uso

- Docencia de clasificación de imágenes: el modelo y sus 224.714 parámetros permiten ejecutar un ejemplo completo de CNN en una sesión práctica de clase, con script de entrenamiento y métricas incluidas.
- Laboratorio de cambio de distribución: se puede comparar la precisión de MNIST con la de dibujos introducidos a mano desde un lienzo, usando la demo InkLab como referencia para medir la caída de rendimiento.
- Experimentos de sensibilidad explicativa: el mapa de calor por oclusión de parches 4x4 permite estudiar qué regiones del dígito afectan a la puntuación de la clase seleccionada, como ejercicio de interpretabilidad básica.
- Pruebas de robustez ante geometría: el aumento de datos con rotaciones ±10 grados, escalado 0,9-1,1 y traslación ~1,1 píxeles facilita ejercicios sobre degradación controlada de la entrada.
- Reproducibilidad y auditoría metodológica: el flujo con partición 55.000/5.000 por semilla, selección por validación y test único sirve como ejemplo de buena praxis de evaluación en pequeños proyectos.
- Integración ligera en prototipos de interfaz: con 0,9 MB de pesos float32 y dependencias de PyTorch, se puede cargar en un script de demostración o en una API local para reconocer dígitos en recortes ya preprocesados a 28x28.
- Benchmark educativo de eficiencia: se puede medir latencia y throughput en CPU, MPS y GPU con un modelo de tamaño reducido, como caso base frente a redes mayores.

## Benchmarks y rendimiento

Datos declarados en el model-index de la model card (no verificados por el Hub, `verified: false`):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Image Classification | MNIST official test set (split test, 10.000 imágenes) | Accuracy | 0,9889 (98,89%) |

Datos adicionales declarados por el autor:

| Metrica | Valor |
|---|---|
| Mejor precisión de validación (5.000 imágenes) | 98,74% |
| Imágenes de entrenamiento | 55.000 |
| Épocas | 5 |
| Semilla | 42 |
| Tiempo medido de entrenamiento y evaluación | 23,24 s (Apple MPS) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: mínima; el checkpoint float32 ocupa aproximadamente 0,9 MB y la memoria de inferencia es despreciable (una entrada 1x28x28 y activaciones pequeñas). Cualquier GPU consumer puede alojarlo.
- GPU recomendadas: no se requiere GPU. El autor entrenó en Apple MPS y el script usa MPS si está disponible, CPU en caso contrario. Funciona en RTX 4090, A100, H100 o cualquier tarjeta por igual, sin aprovechar su capacidad.
- Cabe en GPUs consumer: sí, en cualquiera, incluidas tarjetas integradas y ejecución por CPU.
- Despliegue: inferencia en PyTorch puro cargando `network.py` y `model.safetensors` con `safetensors.torch.load_file`; no se mencionan exportaciones a ONNX, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no se publican mediciones de inferencia; solo 23,24 segundos para entrenamiento y evaluación completos en MPS.

## Comparativa con modelos similares

No se han proporcionado alternativas comparables en la información disponible. La model card no cita modelos de referencia; solo señala que las salidas softmax no están calibradas y que la precisión en MNIST no mide la precisión sobre dibujos de navegador. Comparativas con otras CNN educativas de MNIST quedan como "no disponible".

## Limitaciones y advertencias

- Sesgos y alcance: solo clasifica los dígitos 0-9; no detecta entradas fuera de distribución. Letras, garabatos aleatorios e imágenes muy rotadas pueden recibir puntuaciones de dígito con alta confianza.
- Calibración: las salidas softmax no son probabilidades calibradas; no deben usarse como umbrales de confianza en producción.
- Rendimiento fuera de MNIST: la precisión declarada de 98,89% corresponde al test oficial; la model card advierte explícitamente que no mide la precisión sobre dibujos de navegador. El preprocesado de la demo (recorte, redimensionado y centrado) no forma parte del benchmark oficial.
- Interpretabilidad: el mapa de calor por oclusión 4x4 mide caídas positivas de la puntuación de la clase seleccionada; no es una prueba de causalidad ni una explicación completa.
- Uso comercial: licencia MIT para código y pesos, sin restricciones declaradas, pero el modelo es de propósito educativo y no está pensado para tareas de producción generales.
- Evaluación: el resultado del model-index figura como `verified: false`; conviene reproducir con `train.py` antes de citarlo, ya que la model card indica que los resultados exactos pueden variar según hardware y kernels de PyTorch.
- Datos: MNIST se atribuye a Yann LeCun, Corinna Cortes y Christopher J. C. Burges; la dataset card de `ylecun/mnist` lista licencia MIT. El autor declara licencia MIT para código y pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astroidkjk/inklab-mnist-cnn
- Demo InkLab (Space): https://huggingface.co/spaces/AliMokh/inklab
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- No se han encontrado papers, blogs, repositorios adicionales ni demos más allá de los enlaces anteriores en la información disponible.
