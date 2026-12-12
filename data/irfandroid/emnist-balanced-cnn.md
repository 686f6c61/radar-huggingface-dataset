# Irfandroid/emnist-balanced-cnn

## Resumen

EMNIST Balanced - CNN Classifier es un modelo de clasificación de imágenes desarrollado por Muhamad Irfan Afriyansyah (usuario Irfandroid) que reconoce 47 clases de caracteres del conjunto de datos EMNIST Balanced: los dígitos del 0 al 9, las letras mayúsculas de la A a la Z y un subconjunto de letras minúsculas. No se trata de un modelo de lenguaje, sino de una red neuronal convolucional (CNN) implementada en PyTorch, entrenada específicamente para la tarea de reconocimiento óptico de caracteres manuscritos sobre imágenes en escala de grises de 28x28 píxeles.

El modelo se publica con licencia MIT y un tamaño de repositorio prácticamente nulo (0.0 GB), lo que sugiere que los pesos no están alojados en el repositorio de Hugging Face o que el artefacto es de dimensiones muy reducidas. La model card está redactada en indonesio y describe una arquitectura de tres bloques convolucionales con 32, 64 y 128 filtros, normalización por lotes, dropout y un clasificador basado en global average pooling (GAP). El autor reporta una precisión de test del 89,79 % sobre EMNIST Balanced.

Su relevancia es acotada: es un modelo docente o de referencia para tareas de clasificación de caracteres, útil como componente en pipelines de OCR o como ejemplo de CNN ligera. No compite en la categoría de modelos generativos ni de propósito general, y no dispone de contexto, tokenizador ni capacidades lingüísticas. En el momento de redactar esta ficha no registra descargas ni valoraciones positivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques convolucionales 32-64-128 + BatchNorm + Dropout + GAP) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en PyTorch, presumiblemente float32) |
| Idiomas soportados | no disponible (clasificación de caracteres latinos: dígitos 0-9, A-Z y parte de minúsculas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`state_dict`, archivo `emnist_cnn_best.pt` según la model card) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de tres bloques convolucionales con 32, 64 y 128 canales respectivamente, cada uno seguido de normalización por lotes (BatchNorm), activación no especificada y dropout. La cabeza de clasificación emplea global average pooling (GAP) en lugar de capas totalmente conectadas densas, lo que reduce el número de parámetros y mejora la generalización. La entrada son imágenes en escala de grises de 28x28 píxeles normalizadas con media 0,1736 y desviación típica 0,3317, valores calculados sobre el conjunto de entrenamiento.

El entrenamiento se realizó sobre el dataset EMNIST Balanced en su versión de Kaggle (crawford/emnist), con 112.800 imágenes de entrenamiento y 18.800 de test, cubriendo 47 clases. La model card no detalla el número de épocas, el optimizador, la tasa de aprendizaje, el tamaño de lote ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta ningún proceso de ajuste fino con RLHF/DPO (no aplicable a este tipo de modelo) ni innovaciones técnicas más allá del uso de GAP y BatchNorm.

## Capacidades

- Clasificación de imágenes de caracteres manuscritos en 47 clases de EMNIST Balanced (dígitos 0-9, mayúsculas A-Z y un subconjunto de minúsculas).
- Entrada exclusivamente en escala de grises de 28x28 píxeles; no procesa imágenes en color ni resoluciones superiores sin redimensionado previo.
- Salida de una distribución de probabilidad sobre 47 clases; no genera texto ni secuencias.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües en sentido lingüístico: solo reconoce el alfabeto latino presente en EMNIST.
- No incluye modo de pensamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Reconocimiento óptico de caracteres (OCR) de dígitos manuscritos: el modelo puede integrarse como clasificador de glifos individuales en un pipeline de OCR que primero segmente caracteres y luego los clasifique con esta CNN, aprovechando su entrenamiento específico sobre EMNIST.
- Digitalización de formularios manuscritos: para formularios con campos de un solo carácter (casillas, códigos postales, iniciales), el modelo clasifica cada celda recortada de 28x28 y reconstruye el texto, con la ventaja de una huella computacional mínima.
- Lectura de matrículas o códigos alfanuméricos: tras un detector de regiones, cada carácter se normaliza a 28x28 en gris y se clasifica con el modelo, que cubre dígitos y mayúsculas, el rango típico de estos códigos.
- Componente educativo y de referencia: sirve como ejemplo reproducible de CNN con BatchNorm y GAP para cursos de visión por computador, dado su tamaño reducido y su licencia MIT.
- Preprocesado en sistemas de corrección de exámenes o encuestas: clasificación de respuestas manuscritas de un solo carácter en cuestionarios escaneados, donde la latencia y el coste por inferencia son críticos.
- Filtrado y validación de datasets: el modelo puede usarse para etiquetar automáticamente muestras de EMNIST y detectar discrepancias o ruido en conjuntos de datos de caracteres antes de entrenar modelos mayores.
- Prototipado rápido en dispositivos de borde: al ser una CNN pequeña, puede ejecutarse en CPU o en microcontroladores con PyTorch Mobile o conversión a ONNX, para aplicaciones de reconocimiento de caracteres sin conectividad.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 89,79 % | EMNIST Balanced test (18.800 imágenes) |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a este modelo de visión). El único dato reportado por el autor es la precisión de test del 89,79 % sobre EMNIST Balanced.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño de la arquitectura (3 bloques convolucionales con 32-64-128 canales), se estima un consumo inferior a 1 GB, aunque el número exacto de parámetros no se documenta.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una GTX 1650 bastan para inferencia por lotes.
- Cabe en cualquier GPU de consumo e incluso en CPU; también es viable en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (según la model card, cargando el `state_dict` con `torch.load`), exportación a ONNX o TorchScript, y ejecución en CPU con `map_location="cpu"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irfandroid/emnist-balanced-cnn | CNN PyTorch | 47 (EMNIST Balanced) | 89,79 % (test) | MIT | Hugging Face |
| LeNet-5 clásico sobre EMNIST | CNN | 47 (EMNIST Balanced) | no disponible en la información | dominio público (arquitectura) | múltiple |
| ResNet-18 ajustado a EMNIST | CNN residual | 47 | no disponible en la información | variable según implementación | múltiple |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas. La comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- Solo clasifica caracteres de EMNIST Balanced; no reconoce otros alfabetos, símbolos ni caracteres fuera de las 47 clases.
- Entrada restringida a imágenes de 28x28 en escala de grises; requiere un preprocesado de normalización con media 0,1736 y desviación típica 0,3317 para reproducir el rendimiento reportado.
- La precisión del 89,79 % implica un margen de error significativo (aproximadamente 1 de cada 10 caracteres mal clasificados en test), insuficiente para aplicaciones de alta criticidad sin verificación humana.
- No se documentan sesgos específicos, pero al entrenarse sobre EMNIST puede heredar desequilibrios de clase del dataset original y un sesgo hacia estilos de escritura presentes en la muestra de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos: el modelo siempre asigna una de las 47 clases, incluso ante entradas que no son caracteres.
- La licencia MIT permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el repositorio no contiene los pesos en el momento de la consulta (tamaño 0.0 GB), por lo que la disponibilidad efectiva del artefacto no está confirmada.
- La model card está en indonesio y no documenta hiperparámetros de entrenamiento, lo que dificulta la reproducibilidad.
- No apta para producción sin validación adicional sobre el dominio objetivo, dado que EMNIST es un dataset académico y puede no reflejar la distribución real de caracteres manuscritos en un caso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Irfandroid/emnist-balanced-cnn
- Dataset EMNIST en Kaggle: https://www.kaggle.com/datasets/crawford/emnist
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
