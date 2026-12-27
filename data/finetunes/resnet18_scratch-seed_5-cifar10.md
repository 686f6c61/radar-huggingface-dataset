# finetunes/resnet18_scratch-seed_5-cifar10

## Resumen

El modelo `resnet18_scratch-seed_5-cifar10`, publicado por el usuario `finetunes`, es una red neuronal convolucional ResNet-18 de 11,19 millones de parámetros entrenada desde cero (inicialización aleatoria) sobre el conjunto de datos CIFAR-10 de 10 clases, con imágenes de entrada de 128 píxeles. Se trata de una de las 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, concebidas para estudiar la multiplicidad predictiva en clasificación de imágenes.

El modelo alcanza un 92,59 % de exactitud y un 92,57 % de F1 macro en el split de test de CIFAR-10, según los resultados declarados por el autor en el model-index (no verificados). Junto con los pesos, el repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden de dataset y `eval_embeddings.npy` (float16) con la entrada de la capa lineal final, lo que facilita análisis de desacuerdo entre semillas, calibración y representaciones internas.

Su relevancia es metodológica más que de rendimiento puntero: ofrece un punto de referencia reproducible y de coste mínimo (4,2 minutos de entrenamiento en una RTX 5070 Ti) para experimentos sobre variabilidad entre semillas, intervalos de confianza en predicciones y ensembles de modelos entrenados con distinto seed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 convolucional (configuracion de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen de 128 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin capacidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar, definida únicamente a partir de la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin carga de pesos preentrenados: los 11,19 millones de parámetros se inicializan de forma aleatoria con la semilla de entrenamiento 5. El modelo se entrena sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), usando el split `train` para ajuste y `test` para evaluación, con 10 clases.

El preprocesado emplea imágenes de 128 píxeles: en entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal, y en evaluación un redimensionado a 146 píxeles seguido de recorte central. El entrenamiento se ejecuta durante 30 épocas con lote de 128, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de peso 0,05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. Todo el proceso requiere 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y las versiones exactas de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras) se documentan en el repositorio para garantizar reproducibilidad, si bien la igualdad bit a bit solo se espera con la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa mediante la canalizacion `image-classification` de `transformers`.
- Exportacion de logits y de representaciones de la capa previa a la clasificacion a traves de los ficheros auxiliares `eval_logits.npy` y `eval_embeddings.npy`, en el mismo orden que el split de test.
- Soporte de function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no aplica ni disponible.
- Capacidades especiales: entrenamiento reproducible con semilla fijada (seed 5) y pertenencia a una coleccion disenada para estudiar multiplicidad predictiva; no dispone de modo de razonamiento ni de entrada multimodal de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y predicciones de esta semilla con los de las otras 19 del mismo grupo para medir en que ejemplos los modelos entrenados con la misma configuracion discrepan, y derivar intervalos de confianza sobre predicciones.
- Ensembles de bajo coste: combinar la probabilidad media de varias semillas (o todas las 20) para reducir la varianza de las predicciones en un clasificador de 10 clases, con un coste de inferencia multiplo pero trivial en GPU consumer.
- Linea base reproducible en docencia e investigacion: validar el pipeline completo de punta a punta (preprocesado a 128 px, AdamW, decaimiento coseno, bf16) en 4,2 minutos, usando el `uv.lock` y las versiones fijadas como referencia.
- Analisis de calibracion y deteccion de incertidumbre: usar `eval_logits.npy` para calcular exactitud frente a confianza, temp scaling o errores de calibracion en CIFAR-10 sin tener que ejecutar inferencia.
- Extraccion de caracteristicas para transferencia interna: las representaciones float16 de `eval_embeddings.npy` permiten entrenar clasificadores lineales adicionales, visualizar el espacio latente o medir la similitud entre semillas en capas intermedias.
- Prototipado y demos ligeras de clasificacion de imagenes: cargar el modelo con `pipeline("image-classification")` en un entorno con transformers y clasificar imagenes de 32x32 ampliadas o reescaladas a 128 px para pruebas de integracion.
- Auditoria de segregacion por semilla en pipelines MLOps: emplear las 20 ejecuciones como test de regresion para comprobar que cambios de software o hardware (CUDA, cuDNN, versiones de torch) alteran las metricas dentro de un margen esperado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (campo `verified: false`):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test (uoft-cs/cifar10) | 0,9259 |
| Macro F1 | test (uoft-cs/cifar10) | 0,9257 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 45 MB en float32 para 11,19 millones de parametros, mas los tensores intermedios de una ResNet-18 con entrada de 128 px; en la practica cabe en cualquier GPU con 1-2 GB de VRAM y en CPU.
- GPUs recomendadas: cualquier GPU consumer o profesional; el autor proporciona tiempos de entrenamiento en una NVIDIA GeForce RTX 5070 Ti (4,2 minutos), y el modelo puede ejecutarse en RTX 3060, RTX 4090, A100, H100 o superior.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, entre otras), y tambien en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, inferencia nativa con PyTorch a partir de los safetensors del repositorio y exportacion a TorchScript u ONNX no documentada en la informacion disponible; no se menciona soporte de vLLM, TGI, llama.cpp ni Ollama (repositorios de texto y no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | Contexto / entrada | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_5-cifar10 | 11,19 M | CIFAR-10, entrenado desde cero, seed 5 | imagen 128 px | 0,9259 | Apache 2.0 | Hugging Face, `transformers` |
| ResNet-18 preentrenado en ImageNet y ajustado en CIFAR-10 | 11,19 M (arquitectura equivalente) | ImageNet + CIFAR-10 | imagen variable, clasificacion de 1000 o 10 clases | No disponible | No disponible | No disponible en la informacion proporcionada |
| Otras semillas del mismo grupo (seeds 0-19, `finetunes/resnet18_scratch-seed_X-cifar10`) | 11,19 M | CIFAR-10, misma configuracion, distinta semilla | imagen 128 px | No disponible para cada semilla | Apache 2.0 | Mismo autor y repositorio de referencia |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada, por lo que las filas que no corresponden al modelo descrito figuran como "no disponible".

## Limitaciones y advertencias

- Alcance restringido a 10 clases de CIFAR-10: no es un clasificador generalista y no debe usarse fuera de ese dominio de etiquetas.
- Preprocesado especifico: la entrada esperada son imagenes reescaladas al regimen de 128 px con el esquema de evaluacion descrito (redimensionado a 146 y recorte central); entrenar o evaluar con otra resolucion puede degradar la exactitud.
- Ausencia de seleccion de modelo: el checkpoint publicado es el de la ultima epoca, no el mejor en validacion, por lo que la metrica de test puede verse afectada por sobreajuste leve.
- Metricas no verificadas: los valores de accuracy y F1 macro figuran con `verified: false` en el model-index; conviene reproducirlos antes de tomarlos como referencia.
- Reproduccion bit a bit limitada: la igualdad exacta solo cabe esperar con la misma GPU (RTX 5070 Ti) y la misma pila de software, por lo que diferencias de versiones o hardware introducen variacion numerica.
- Sesgos conocidos: no se documentan sesgos en la model card; al tratarse de un modelo de vision entrenado desde cero en CIFAR-10, hereda los sesgos y limitaciones de la distribucion del propio dataset (clases balanceadas, imagenes de baja resolucion, sin atributos sensibles etiquetados).
- Riesgo de alucinacion: no aplica en su sentido habitual al no ser un modelo de lenguaje; los errores se manifiestan como clasificaciones erroneas con posible exceso de confianza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion siempre que se conserven los avisos de copyright y el texto de la licencia; no se han indicado restricciones adicionales.
- Idiomas: no aplica ni disponible; el modelo no procesa texto y no declara soporte linguistico alguno.
- Soporte de herramientas y agentes: inexistente; el modelo no genera texto ni ejecuta llamadas a funciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_5-cifar10
- Arquitectura de referencia (configuracion): https://huggingface.co/microsoft/resnet-18
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Commit de referencia del autor: `a7a435d982a734732e9a7c268fb509f26012785d` (repositorio de entrenamiento, carpetas `training/` y `uv.lock`)
- Paper, blog, demo o repositorios adicionales: no disponibles en la informacion proporcionada.
