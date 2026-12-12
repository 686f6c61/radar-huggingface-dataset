# Irfandroid/kmnist-cnn

## Resumen

kmnist-cnn es un modelo de vision por computador desarrollado por Muhamad Irfan Afriyansyah (usuario Irfandroid en Hugging Face) para la clasificacion de caracteres japoneses antiguos del conjunto Kuzushiji-MNIST (KMNIST). El modelo resuelve una tarea de clasificacion de imagenes en 10 clases correspondientes a los hiragana arcaicos o, ki, su, tsu, na, ha, ma, ya, re y wo, a partir de imagenes en escala de grises de 28x28 pixeles.

Se trata de una red neuronal convolucional (CNN) implementada en PyTorch con tres bloques convolucionales de 32, 64 y 128 canales, normalizacion por lotes (BatchNorm), dropout y un clasificador con global average pooling (GAP). El autor reporta una precision de test del 98,23 % sobre las 10.000 imagenes de evaluacion del dataset KMNIST.

Es relevante como referencia ligera y reproducible para tareas de reconocimiento optico de caracteres (OCR) historicos y como ejemplo educativo de CNN entrenada desde cero en un dataset de dificultad moderada. No es un modelo de lenguaje ni un modelo generativo: no procesa texto, no tiene ventana de contexto y no soporta instrucciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques convolucionales 32-64-128 + BatchNorm + Dropout + GAP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 28x28x1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de caracteres japoneses Kuzushiji) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load`, fichero `kmnist_cnn_best.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial en PyTorch compuesta por tres bloques convolucionales con 32, 64 y 128 filtros respectivamente, cada uno acompanado de BatchNorm y dropout, seguidos de un clasificador basado en global average pooling. La entrada son imagenes en escala de grises de 28x28 pixeles normalizadas con media 0,1913 y desviacion tipica 0,3751, valores que corresponden a las estadisticas del conjunto KMNIST.

El entrenamiento se realizo sobre el dataset Kuzushiji-MNIST (60.000 imagenes de entrenamiento y 10.000 de test), descargado mediante torchvision desde el repositorio oficial rois-codh/kmnist. No se dispone de informacion sobre el numero de epocas, el optimizador, la tasa de aprendizaje, el tamano de lote ni sobre el uso de tecnicas de aumento de datos o regularizacion adicional. Tampoco se documenta el proceso de seleccion del mejor checkpoint (`kmnist_cnn_best.pt`) ni la semilla utilizada.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 pixeles en 10 clases de hiragana Kuzushiji.
- Reconocimiento de caracteres japoneses antiguos (Kuzushiji) del conjunto KMNIST.
- Inferencia ligera en CPU o GPU mediante PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de documentos historicos japoneses: el modelo clasifica glifos Kuzushiji recortados a 28x28, util como primer paso en un pipeline de OCR de manuscritos premodernos.
- Preprocesado en proyectos de humanidades digitales: permite etiquetar automaticamente caracteres de colecciones escaneadas antes de una revision manual.
- Linea base en investigacion de reconocimiento de caracteres: sirve como referencia de precision (98,23 %) para comparar arquitecturas CNN mas complejas sobre KMNIST.
- Docencia y aprendizaje: ejemplo minimo y reproducible de CNN con BatchNorm, dropout y GAP para cursos de vision por computador.
- Pruebas de integracion de PyTorch: modelo pequeno que permite validar pipelines de carga de pesos, inferencia y exportacion sin requerir GPU.
- Clasificacion embebida de bajo coste: al operar sobre entradas de 28x28 y una CNN de tres bloques, puede ejecutarse en dispositivos con recursos limitados para tareas de reconocimiento de glifos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| KMNIST test (10.000 imagenes) | Accuracy | 98,23 % |

No se han publicado resultados adicionales de benchmarks ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una CNN de tres bloques convolucionales sobre entradas de 28x28 cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para esta tarea.
- Cabe en GPU consumer: si, en cualquier modelo, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `model.eval()`), exportacion a TorchScript u ONNX para servir con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision KMNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Irfandroid/kmnist-cnn | CNN PyTorch | no disponible | no aplica | 98,23 % | MIT | Hugging Face |
| CNN generica sobre KMNIST | CNN | no disponible | no aplica | no disponible | variable | no disponible |
| LeNet-5 adaptada a KMNIST | CNN clasica | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos publicados de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo de vision especifico para KMNIST: no procesa texto, no responde a instrucciones y no puede usarse como modelo conversacional.
- Entrada restringida a imagenes en escala de grises de 28x28; no admite otras resoluciones ni imagenes en color sin preprocesado.
- Solo reconoce las 10 clases de KMNIST; cualquier otro caracter se clasificara erroneamente entre esas 10.
- La precision del 98,23 % es la reportada por el autor; no se ha verificado de forma independiente en la informacion disponible.
- No se documentan sesgos especificos, pero al entrenarse solo con KMNIST puede degradarse ante variaciones de estilo, ruido o calidad de escaneo distintas a las del dataset.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en la clasificacion de glifos ambiguos.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no opera sobre texto.
- Para produccion, conviene validar el modelo con muestras reales del dominio objetivo y considerar aumento de datos o reentrenamiento si la distribucion difiere de KMNIST.

## Enlaces

- Hugging Face: https://huggingface.co/Irfandroid/kmnist-cnn
- Dataset KMNIST (repositorio oficial): https://github.com/rois-codh/kmnist
- Descarga via torchvision: https://pytorch.org/vision/stable/generated/torchvision.datasets.KMNIST.html
