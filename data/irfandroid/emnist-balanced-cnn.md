# Irfandroid/emnist-balanced-cnn

## Resumen

`Irfandroid/emnist-balanced-cnn` es un clasificador de imágenes basado en una red neuronal convolucional (CNN) implementada en PyTorch, entrenada para reconocer los 47 clases del conjunto de datos EMNIST Balanced (dígitos 0-9, letras mayúsculas A-Z y un subconjunto de letras minúsculas). Lo desarrolla Muhamad Irfan Afriyansyah bajo el identificador de Hugging Face `Irfandroid`, y se publica con licencia MIT.

El modelo resuelve una tarea clásica de visión por computador: clasificación de caracteres manuscritos en imágenes de escala de grises de 28x28 píxeles. Su relevancia práctica radica en su ligereza y en que sirve como base para pipelines de reconocimiento óptico de caracteres (OCR) o para tareas de aprendizaje automático embebido en entornos con recursos limitados. La arquitectura emplea tres bloques convolucionales con 32, 64 y 128 filtros, normalización por lotes (BatchNorm), dropout y una cabeza clasificadora con Global Average Pooling (GAP).

Los pesos se distribuyen en formato PyTorch (`emnist_cnn_best.pt`), con una precisión de test reportada del 89,76 %. No se declaran idiomas soportados ni longitud de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques convolucionales 32-64-128 + BatchNorm + Dropout + GAP classifier) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; clasificacion de caracteres, no texto libre) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`emnist_cnn_best.pt`) |

## Arquitectura y entrenamiento

La red sigue un esquema convolucional estándar para clasificación de imágenes de pequeño tamaño: tres bloques convolucionales con 32, 64 y 128 canales respectivamente, cada uno acompañado de normalización por lotes, seguidos de dropout y una cabeza clasificadora con Global Average Pooling que produce 47 salidas (una por clase EMNIST Balanced). La entrada es una imagen en escala de grises de 28x28 píxeles, normalizada con media 0,1736 y desviación típica 0,3317.

El entrenamiento se realizó sobre el conjunto `crawford/emnist` (EMNIST Balanced), con 112.800 muestras de entrenamiento y 18.800 de test. La métrica reportada por el autor es accuracy, con un resultado de 89,76 % en test. No se detalla en la información disponible si hubo aumento de datos, número de épocas, función de pérdida concreta, optimizador o técnicas de regularización más allá del dropout y BatchNorm mencionados en la model card.

## Capacidades

- Clasificación de imágenes de caracteres manuscritos en 47 clases (dígitos 0-9, mayúsculas A-Z y un subconjunto de minúsculas) a partir de entradas de 28x28 en escala de grises.
- Inferencia en CPU o GPU mediante PyTorch (`torch.load` + `model.eval()`).
- Integración sencilla en pipelines de OCR como clasificador de caracteres aislados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento ni de capacidades de visión más allá de la clasificación de imágenes de 28x28.

## Casos de uso

- Reconocimiento de dígitos manuscritos en formularios: el modelo clasifica recortes de 28x28 en escala de grises y puede encadenarse tras un detector de regiones para extraer campos numéricos de documentos escaneados.
- OCR de caracteres aislados en entornos de bajo recursos: al ser una CNN ligera, puede ejecutarse en CPU o en dispositivos embebidos para tareas de lectura de matrículas, etiquetas o códigos manuscritos.
- Clasificación de letras mayúsculas en paneles o señalización: con 47 clases que cubren A-Z y dígitos, es adecuado para leer caracteres sueltos en imágenes preprocesadas a 28x28.
- Módulo de preprocesado en pipelines de OCR más amplios: actúa como clasificador de respaldo cuando un motor OCR principal falla en caracteres segmentados individualmente.
- Prototipado educativo y de investigación: sirve como referencia para experimentos de clasificación de imágenes con EMNIST Balanced y para comparar arquitecturas CNN frente a alternativas.
- Validación de datasets y pipelines de visión: útil para comprobar el correcto preprocesado (normalización con media 0,1736 y std 0,3317) en flujos de entrenamiento o evaluación de modelos de visión.
- Clasificación en aplicaciones de accesibilidad: reconocimiento de caracteres escritos a mano para interfaces de entrada alternativas en dispositivos con poca capacidad de cómputo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy en test (EMNIST Balanced) | 89,76 % |
| Tamaño del conjunto de entrenamiento | 112.800 muestras |
| Tamaño del conjunto de test | 18.800 muestras |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos o métricas por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura (3 bloques convolucionales 32-64-128 y entrada 28x28), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 4090, RTX 3090, A100, H100) funciona sin problema; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `model.eval()`); no se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irfandroid/emnist-balanced-cnn | no disponible | no aplica | 89,76 % accuracy en EMNIST Balanced | MIT | Hugging Face |
| Alternativas CNN para EMNIST | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre EMNIST Balanced hereda los sesgos de dicho dataset (distribución de escritura, posibles desequilibrios entre clases).
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificación errónea en caracteres ambiguos o mal segmentados.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni contexto. Solo clasifica imágenes de 28x28 en escala de grises con la normalización indicada (media 0,1736, std 0,3317).
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligación de incluir el aviso de copyright y la licencia.
- Caveats para producción: el repositorio tiene tamaño 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o el repositorio está vacío; conviene verificar la disponibilidad real de `emnist_cnn_best.pt` antes de integrarlo. La model card está redactada en indonesio y no detalla hiperparámetros de entrenamiento ni métricas por clase. No se documentan exportaciones a formatos de despliegue estándar (ONNX, TorchScript).

## Enlaces

- Hugging Face: https://huggingface.co/Irfandroid/emnist-balanced-cnn
- Dataset EMNIST (crawford): https://www.kaggle.com/datasets/crawford/emnist
- Repositorio del modelo (no se proporciona enlace adicional en la información disponible)
