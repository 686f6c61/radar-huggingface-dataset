# marcontk/telar-resnet18-cifar10

## Resumen

telar-resnet18-cifar10 es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18, entrenado desde cero sobre el conjunto de datos CIFAR-10 y exportado a formato ONNX. Lo desarrolla el autor marcontk y su particularidad principal no es el modelo en sí, sino el ecosistema con el que se ha construido: el entrenamiento se realizó íntegramente con AI::Telar, un framework de aprendizaje profundo para Perl y PDL con autograd sobre GPUs de Apple (Metal), sin intervención de Python en ninguna fase del proceso.

El modelo resuelve la tarea clásica de clasificación de imágenes en 10 categorías (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) sobre entradas de 32x32 píxeles RGB. Con 11 183 562 parámetros y un tamaño de aproximadamente 45 MB, es un modelo compacto orientado a servir como referencia reproducible y como demostración de que es posible entrenar y exportar redes neuronales convolucionales fuera del ecosistema Python habitual.

Su relevancia actual radica en dos aspectos: por un lado, ofrece un artefacto ONNX ligero con pares de entrada/salida de referencia que permiten verificar la corrección de cualquier runtime ONNX (Perl, C, Rust, Python); por otro, documenta una accuracy de test del 92,54% sobre las 10 000 imágenes de CIFAR-10, un resultado razonable para un ResNet-18 entrenado desde cero en 30 épocas sobre hardware de consumo (un MacBook Air con Apple silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 variante CIFAR (CNN con bloques residuales basicos) |
| Parametros totales | 11 183 562 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible (solo se distribuye el ONNX en float32) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 13, IR 7) |
| Entrada | tensor float32 `(N, 3, 32, 32)` NCHW, RGB, dimension de batch dinamica |
| Salida | tensor float32 `(N, 10)` con probabilidades softmax |
| Tamano del repo | 0.0 GB (aproximadamente 45 MB el archivo ONNX) |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-18 en su variante para CIFAR-10 (He et al., 2016). El stem consiste en una convolución 3x3 con 64 filtros, seguida de BatchNorm y ReLU, sin max pooling inicial, lo que preserva la resolución de 32x32. A continuación se suceden cuatro etapas de dos bloques residuales básicos cada una, con 64, 128, 256 y 512 filtros respectivamente; las etapas 2 a 4 aplican downsampling con stride 2 y un atajo de convolución 1x1 más BatchNorm. El modelo termina con global average pooling, una capa densa de 10 salidas y softmax.

El entrenamiento se realizó con AI::Telar (Perl/PDL) sobre GPU Apple Metal en un MacBook Air con Apple silicon. Se usaron las primeras 45 000 imágenes de entrenamiento de CIFAR-10 como conjunto de train y las últimas 5 000 como validación; el conjunto de test de 10 000 imágenes se evaluó una única vez al final. Se entrenaron 30 épocas con batch size 128, optimizador AdamW con weight decay 5e-4, pérdida de entropía cruzada categórica dispersa y un schedule de learning rate con warmup lineal de 1e-4 a 3e-3 durante el primer 5% de los pasos, seguido de decaimiento coseno hasta 0. La aumentación de datos consistió en recorte aleatorio de 32x32 desde la imagen con padding de 4 píxeles y volteo horizontal aleatorio con probabilidad 0,5. Se conservó el checkpoint con mejor accuracy de validación.

Como innovación destacable, el autor incluye un proceso de verificación: en el momento de la exportación, el archivo ONNX se ejecutó mediante una implementación de referencia en CPU de los operadores ONNX escrita en PDL (parte de AI::Telar, independiente de la ruta Metal) y se comparó con las predicciones de la GPU, obteniendo una diferencia relativa máxima de 1e-9 y clases predichas idénticas. La comprobación con onnxruntime figura como pendiente en la model card.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Procesamiento por lotes con dimensión de batch dinámica en el grafo ONNX.
- Salida de probabilidades calibradas mediante softmax ya aplicado, lo que facilita el umbralado y el análisis de confianza.
- Reproducibilidad verificable: incluye un par de entrada/salida de referencia (8 imágenes) para validar la corrección de cualquier runtime ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; es un clasificador de imágenes puro.
- No dispone de capacidades de visión general (detección, segmentación, VQA); su alcance se limita a la clasificación de 32x32 píxeles.

## Casos de uso

- Verificación de runtimes ONNX: el par de referencia (`cifar10_resnet18_ref_input.f32` y `cifar10_resnet18_ref_output.txt`) permite comprobar que una implementación de ONNX en Perl, C, Rust o cualquier otro lenguaje reproduce las predicciones del autor con tolerancia de 1e-9, lo que lo convierte en un test de integración útil para desarrolladores de runtimes.
- Docencia y demostración de entrenamiento fuera de Python: sirve como ejemplo reproducible de un pipeline completo (entrenamiento, validación, exportación y verificación) construido con AI::Telar y PDL, útil en cursos sobre frameworks alternativos.
- Clasificación rápida de imágenes de bajo coste: con 45 MB y 11 millones de parámetros, puede desplegarse en dispositivos con recursos limitados para tareas de clasificación gruesa de imágenes de 32x32, como preetiquetado en pipelines de datos.
- Prototipado de sistemas de clasificación en producción: al ser ONNX estándar, se integra en servicios de inferencia existentes (onnxruntime, servidores compatibles con ONNX) sin dependencias de Python en el modelo.
- Benchmark de referencia para CIFAR-10: útil como línea base ligera al comparar nuevas arquitecturas o técnicas de entrenamiento sobre el mismo conjunto de datos.
- Experimentación con autograd en Apple Metal: el modelo y su card documentan el flujo de entrenamiento en GPU Apple silicon con AI::Telar, lo que permite a investigadores interesados en este stack reproducir y extender el experimento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Clasificacion de imagenes | CIFAR-10 | test | Accuracy | 0.9254 |

No se han publicado en la informacion disponible resultados adicionales (por ejemplo, precision por clase, matriz de confusion o comparaciones con otros modelos) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para lotes pequeños; el modelo pesa aproximadamente 45 MB, por lo que cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con onnxruntime. Para lotes grandes, cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es más que suficiente. En el entrenamiento original se usó una GPU integrada de Apple silicon (MacBook Air).
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en la mayoría de sistemas embebidos con soporte ONNX.
- Opciones de despliegue: onnxruntime (Python, C, C++, Rust, Perl mediante bindings), servidores de inferencia compatibles con ONNX, y cualquier runtime que soporte ONNX opset 13. No se distribuyen pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en CPU y GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 | Licencia | Formato |
|---|---|---|---|---|---|
| telar-resnet18-cifar10 | 11,2 M | imagen 32x32 RGB | 92,54% (test, declarado) | MIT | ONNX |
| ResNet-18 estandar (referencia He et al.) | 11,2 M | imagen 224x224 RGB (ImageNet) | no aplica directamente a CIFAR-10 sin reentrenar | variable segun implementacion | varía |
| Modelos CIFAR-10 de la literatura (p. ej. WideResNet) | variable | imagen 32x32 RGB | típicamente por encima del 95% | variable | varía |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El modelo se posiciona como un ResNet-18 estándar adaptado a CIFAR-10, con un resultado de accuracy coherente con un entrenamiento desde cero de 30 épocas, por debajo de arquitecturas más grandes o con entrenamientos más largos que suelen superar el 95% en este conjunto.

## Limitaciones y advertencias

- Solo clasifica imágenes de 32x32 píxeles en las 10 clases de CIFAR-10; no es un modelo de visión general y no debe usarse para otras resoluciones o dominios sin reentrenamiento.
- La accuracy del 92,54% está declarada por el autor y no ha sido verificada de forma independiente (el campo `verified` del model-index es `false`).
- El conjunto de test se evaluó una sola vez, lo que reduce el riesgo de sobreajuste al test, pero el modelo se seleccionó por accuracy de validación y no se reportan intervalos de confianza ni métricas por clase.
- No se documentan sesgos específicos, pero al entrenarse solo con CIFAR-10 hereda los sesgos y limitaciones de ese dataset (clases desbalanceadas en dificultad, imágenes de baja resolución, dominio muy acotado).
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La verificación con onnxruntime figura como pendiente en la model card; la reproducibilidad se ha comprobado con la implementación de referencia en PDL del propio autor.
- Licencia MIT para pesos y model card, lo que permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se distribuyen pesos en otros formatos (safetensors, GGUF) ni versiones cuantizadas, lo que limita su uso en algunos despliegues de borde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcontk/telar-resnet18-cifar10
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Paper de ResNet (He et al., 2016): https://arxiv.org/abs/1512.03385
- Informe tecnico de CIFAR-10 (Krizhevsky, 2009): https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf
- Framework AI::Telar (Perl/PDL): no disponible en la informacion proporcionada
