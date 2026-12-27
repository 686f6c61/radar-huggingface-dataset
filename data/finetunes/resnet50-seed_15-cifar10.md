# finetunes/resnet50-seed_15-cifar10

## Resumen

`resnet50-seed_15-cifar10` es un modelo de clasificacion de imagenes publicado por el usuario `finetunes` en Hugging Face. Consiste en un ResNet-50 completo (`microsoft/resnet-50`) ajustado de extremo a extremo sobre el conjunto CIFAR-10 (10 clases) con una cabeza de clasificacion nueva, 3 epocas de entrenamiento y una semilla de ajuste fija (seed 15).

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla, con el objetivo de estudiar multiplicidad predictiva. El repositorio incluye ademas los logits (`eval_logits.npy`) y los embeddings de entrada de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis post-hoc sin volver a ejecutar el modelo.

Su relevancia es metodologica mas que de rendimiento bruto: con 23,58 millones de parametros y un repositorio de 0,1 GB, ofrece un punto de referencia reproducible (commit, version de paquetes y hardware documentados) para investigar variabilidad entre semillas en vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.581.642 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica via PyTorch/ONNX posible, no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un ResNet-50 clasico de 50 capas con bloques residuales y una nueva cabeza lineal de 10 salidas para CIFAR-10, entrenado con ajuste completo (full fine-tune) de todos los pesos. La entrada es de 224 px: en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop. No se emplea seleccion de modelo: se publica el estado tras la ultima epoca.

El entrenamiento usa 3 epocas, batch de 64, AdamW con learning rate 0.0003, weight decay 0.05 (sin aplicarlo a sesgos ni normalizaciones), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. La ejecucion completa llevo 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

## Capacidades

- Clasificacion de imagenes en las 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas: la capa penultima genera embeddings reutilizables para tareas descendentes (los del split de test se distribuyen en `eval_embeddings.npy`).
- Inferencia lista para produccion mediante el pipeline `image-classification` de transformers.
- Estudio de multiplicidad predictiva: el repositorio expone logits por ejemplo, lo que permite comparar decisiones entre semillas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues o de texto.
- No dispone de modo thinking ni de entrada de audio.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones de la serie para medir desacuerdo en las predicciones sobre el mismo split de test.
- Analisis de incertidumbre y calibracion: los archivos `eval_logits.npy` permiten calcular temperatura, fiabilidad y curvas de confusion sin reejecutar la red.
- Prototipado rapido de clasificadores de imagenes pequenos: con 23,6 M de parametros y una inferencia ligera, sirve como linea base para experimentos de ajuste fino en datasets de 10 clases a baja resolucion.
- Docencia y aprendizaje de vision por computador: el codigo de entrenamiento, configuracion y `uv.lock` estan en la carpeta `training/`, lo que facilita reproducir el flujo completo en minutos.
- Extraccion de embeddings para clustering o recuperacion de imagenes: los vectores float16 de la capa final pueden indexarse y reutilizarse en busqueda por similitud sobre imagenes de estilo CIFAR.
- Verificacion de reproducibilidad en pipelines de MLOps: el repositorio documenta commit, versiones exactas de librerias y hardware, por lo que es util para validar que un entorno de CI reproduce metricas con tolerancia numerica.
- Motor de clasificacion dentro de demostraciones embebidas o de bajo consumo: el tamano del repo (0,1 GB) permite cargarlo en notebooks y en contenedores pequenos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor | Verificado |
|---|---|---|---|
| Accuracy | cifar10 / test | 0.9660 | No |
| Macro F1 | cifar10 / test | 0.9660 | No |

No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0,1 GB en pesos fp32 (23,58 M de parametros); en bf16 aproximadamente 50 MB, mas activaciones e imagenes de entrada.
- GPU recomendadas: cualquier GPU moderna permite inferencia; el entrenamiento documentado se ejecuto en una RTX 5070 Ti con un tiempo de 3,5 minutos.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y modelos equivalentes de gama media; tambien en CPU para lotes pequenos.
- Despliegue: transformers con el pipeline `image-classification`, exportacion a ONNX o TorchScript, y despliegue en servidores de inferencia basados en torch; no se documentan configuraciones especificas para vLLM, TGI, llama.cpp ni Ollama (estas herramientas no estan orientadas a CNN de clasificacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_15-cifar10` | 23,58 M | imagen 224x224 | accuracy 0.966 (test) | Apache 2.0 | Hugging Face, transformers |
| `microsoft/resnet-50` | unos 25,6 M (1000 clases ImageNet) | imagen 224x224 | no disponible en informacion | Apache 2.0 | Hugging Face, transformers |
| ResNet-50 ajustado a CIFAR-10 en otros repositorios | 23,5-25,6 M segun cabeza | imagen 224x224 o 32x32 | no disponible | variable | Hugging Face |
| ResNet-18 ajustado a CIFAR-10 | unos 11,2 M | imagen 32x32 o 224x224 | no disponible | variable | Hugging Face |

La comparativa se limita a arquitecturas ResNet; no se han proporcionado datos de rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre CIFAR-10, las clases estan restringidas a 10 categorias genericas y el modelo puede fallar ante imagenes fuera de esa distribucion, incluyendo fotografias de alta resolucion.
- Alucinacion: no aplica en el sentido de texto, pero si puede producir etiquetas erroneas con alta confianza; conviene calibrar con los logits facilitados.
- Contexto: no es un modelo de lenguaje; no maneja texto ni secuencias, y su entrada se limita a una imagen de 224x224 px.
- Resolucion: CIFAR-10 se compone de imagenes de 32x32 reescaladas a 224 px, por lo que el dominio visual es de baja resolucion y objetos centrados.
- Licencia: Apache 2.0 permite uso comercial, siempre que se mantenga el aviso de licencia y atribucion correspondiente.
- Produccion: la model card indica que la igualdad bit a bit solo se garantiza en la misma GPU y pila de software; los resultados numericos pueden variar en otras plataformas.
- Metricas no verificadas: los valores de accuracy y macro F1 declarados por el autor no estan verificados por terceros.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_15-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento incluido en el repositorio: `training/` (dentro del propio repositorio)
- Otros enlaces (paper, blog o demo): no disponibles
