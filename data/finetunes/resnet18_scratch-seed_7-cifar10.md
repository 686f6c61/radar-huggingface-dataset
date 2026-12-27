# finetunes/resnet18_scratch-seed_7-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_7-cifar10` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, con 10 clases de imagenes de 32x32 pixeles reescaladas a 128 px durante el entrenamiento. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo difieren en la semilla de entrenamiento.

El proposito declarado no es obtener el mejor clasificador posible, sino servir de material reproducible para estudiar la multiplicidad predictiva (*predictive multiplicity*): como distintos entrenamientos con la misma receta pueden discrepar en sus predicciones. Por eso el repositorio incluye los logits (`eval_logits.npy`) y las representaciones de la capa anterior a la lineal final (`eval_embeddings.npy`, en float16) para cada ejemplo del split de test, en el orden del dataset.

Con 11,19 millones de parametros y una licencia Apache 2.0 permisiva, el modelo es util como referencia ligera y determinista de clasificacion de imagenes en 10 clases, y como punto de partida para experimentos de incertidumbre, ensembles o analisis de robustez entre semillas. Su relevancia actual es metodologica: documenta commit exacto de codigo, versiones de dependencias y hardware para permitir reproducibilidad bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 128 px en entrenamiento/evaluacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica / no disponible (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de `microsoft/resnet-18` tomada solo como configuracion, sin cargar pesos preentrenados: se inicializa aleatoriamente y se entrena desde cero. La entrada se prepara a 128 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal, y en evaluacion un resize a 146 px seguido de center crop. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca.

El entrenamiento usa 30 epocas, batch de 128, optimizador AdamW con learning rate 0.001, weight decay 0.05 (excluido en sesgos y normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast en bf16. Todo el proceso tardo 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con algoritmos deterministas activados. La semilla de entrenamiento (inicializacion de pesos, aumentos, dropout y orden de datos) es 7. El codigo, la configuracion y el `uv.lock` completos estan en la carpeta `training/` del repositorio, y se documentan versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, ademas del commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`) y del dataset (`0b2714987fa478483af9968de7c934580d0bb9a2`).

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa con `pipeline("image-classification")` de transformers.
- Extraccion de representaciones: se publican las activaciones de entrada a la ultima capa lineal en `eval_embeddings.npy`, utiles para analisis de similitud y separabilidad.
- Analisis de incertidumbre y multiplicidad predictiva gracias a los logits completos del split de test (`eval_logits.npy`).
- Participacion en ensembles o comparativas entre semillas al existir 20 ejecuciones hermanas (semillas 0-19).
- Sin soporte de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision multimodal ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y embeddings de esta semilla con los de las otras 19 ejecuciones del mismo autor para medir el desacuerdo entre modelos equivalentes y estimar regiones de decision inciertas.
- Linea base de clasificacion de imagenes de baja resolucion: usar el pipeline de transformers para etiquetar imagenes de 10 categorias genericas en prototipos o demos con latencia minima y sin GPU dedicada.
- Analisis de incertidumbre con metodos como MC dropout, temperatura o distancia a centroides de clase, aprovechando los embeddings de la capa previa a la salida.
- Construccion de ensembles por semilla: combinar las predicciones de varias semillas del mismo autor para obtener una probabilidad agregada mas calibrada que la de un unico modelo.
- Referencia reproducible en articulos academicos: el repositorio documenta commits, versiones de librerias y hardware, lo que permite replicar resultados o usarlo como control en experimentos de robustez.
- Pruebas de regresion en pipelines de MLOps: validar que cambios de entorno (CUDA, cuDNN, torch) no alteran las metricas de un modelo determinista entrenado en 4,2 minutos.
- Extraccion de caracteristicas para transferencia ligera: congelar el backbone y entrenar un clasificador lineal sobre los embeddings publicados para tareas de 10 clases o relacionadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros) sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9298 |
| Macro F1 | 0.9296 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 11,19 millones de parametros en fp32 los pesos ocupan aproximadamente 45 MB; en fp16/bf16 unos 22 MB. Cabe en cualquier GPU, CPU o incluso dispositivos de borde.
- GPU recomendadas: no requiere acelerador; la RTX 5070 Ti indicada por el autor corresponde al entrenamiento (4,2 minutos), no a la inferencia. Para inferencia sirven GPUs consumer como RTX 3060, GTX 1660 o incluso la GPU integrada de un portatil.
- Cabe en GPU consumer: si, en todas las actuales, con un consumo de memoria minimo.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a ONNX, TorchScript o vLLM/TGI solo si se requiere servicio HTTP (no estan documentados en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano y la entrada de 128 px, se esperan latencias de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dataset | Accuracy (declarada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_7-cifar10` | 11,19 M | Imagen 128 px | CIFAR-10 test | 0.9298 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (preentrenado en ImageNet-1k) | ~11,7 M | Imagen 224 px | ImageNet-1k | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0-19) | 11,19 M | Imagen 128 px | CIFAR-10 test | no disponible en la informacion | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone en la informacion proporcionada de mas modelos comparables de la misma serie ni de sus metricas individuales.

## Limitaciones y advertencias

- Entrenado exclusivamente en CIFAR-10; no generaliza fuera de esas 10 clases ni de imagenes con la distribucion de CIFAR (32x32 pixeles ampliados a 128 px).
- Entrenamiento desde cero con solo 30 epocas y sin seleccion de modelo: no se optimizo la calibracion ni el mejor checkpoint.
- Riesgo de sobreajuste a la escala y aspecto de CIFAR-10; en imagenes reales de alta resolucion o dominios distintos la accuracy puede degradarse drasticamente.
- El autor no ha verificado las metricas (flag `verified: false`); los valores provienen de su propio script de evaluacion.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y stack de software; en otro hardware los numeros pueden variar.
- Licencia Apache 2.0: uso comercial permitido con atribucion; no hay restricciones adicionales documentadas.
- No se han publicado sesgos especificos ni evaluaciones de robustez frente a cambios de iluminacion, rotaciones o imagenes fuera de distribucion.
- El pronostico de comportamiento entre semillas hermanas esta documentado como variable; un modelo concreto (esta semilla 7) no representa el rendimiento medio de la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_7-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
