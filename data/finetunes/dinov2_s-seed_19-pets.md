# finetunes/dinov2_s-seed_19-pets

## Resumen

dinov2_s-seed_19-pets es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de facebook/dinov2-small sobre el conjunto de datos Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de fine-tuning, pensada para estudiar multiplicidad predictiva.

El modelo emplea la arquitectura de vision transformer (ViT-S/14) de DINOv2, con 22.085.029 parametros totales y una cabeza de clasificacion lineal nueva. Alcanza un 93,13 % de accuracy y un 92,97 % de macro F1 en el split de test. Su relevancia es metodologica mas que de producto: permite analizar la variabilidad entre ejecuciones identicas y dispone de los logits y embeddings de test precomputados.

El repositorio ocupa 0,1 GB, se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con el pipeline image-classification de transformers. No se han documentado idiomas ni datos de contexto, dado que el modelo procesa imagenes de 224 px y no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2 ViT-S/14) con cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible en la informacion; pesos en safetensors, cuantificacion posterior posible via transformers/optimum |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

Backbone facebook/dinov2-small en su revision ed25f3a31f01632728cabb09d1542f84ab7b0056, con fine-tuning completo y una nueva cabeza de clasificacion lineal para 37 clases. La entrada es de 224 px; durante entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluacion resize a 256 con center crop.

Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 2e-5, weight decay 0.05 (excluido en sesgos y norm), 10 % de warmup con decaimiento coseno, gradient clipping de 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el resultado tras la ultima epoca. El entrenamiento duro 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18 y entrenamiento determinista. No se han documentado tecnicas de RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) a partir de fotos RGB de 224 px.
- Extraccion de embeddings: el repo incluye eval_embeddings.npy (float16) con la entrada de la ultima capa lineal para cada ejemplo de test.
- Analisis de multiplicidad predictiva: logits de test en eval_logits.npy, en el orden del dataset.
- Integracion directa con el pipeline image-classification de transformers.
- Capacidades de texto, tool calling, agentes, multilingue, vision general, audio o thinking mode: no disponibles; es un clasificador de imagen acotado a las 37 clases del dataset.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla (seed 19) con los de las otras 19 semillas para medir donde discrepan las predicciones y con que nivel de confianza.
- Investigacion sobre reentrenamientos: reproducir el experimento completo gracias al codigo en training/, el uv.lock y las revisiones fijadas del backbone y del dataset.
- Prototipado de clasificacion de mascotas: punto de partida rapido para una aplicacion que distinga razas de perro y gato a partir de fotos de usuario.
- Transferencia a dominios cercanos: reutilizar el backbone y la cabeza afinados como inicializacion para un clasificador de mascotas con clases o razas propias.
- Extraccion de caracteristicas: emplear los embeddings generados por el backbone para recuperacion de imagenes similares o clustering de fotos de animales de compania.
- Docencia y evaluacion de pipelines: ejemplo compacto (0,1 GB, 1,2 minutos de entrenamiento) para mostrar la importancia de fijar semillas y revisiones de kernels.
- Conjunto de referencia en pruebas de integracion: comprobar que una configuracion de transformers 5.x con kernel GELU de Hub reproduce los valores declarados.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor en el model-index (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| timm/oxford-iiit-pet | test | Accuracy | 0,9313 |
| timm/oxford-iiit-pet | test | Macro F1 | 0,9297 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia con 22,1 M de parametros: aproximadamente 90 MB en float32, 45 MB en bf16/fp16 y 25 MB en int8; VRAM total tipicamente por debajo de 1 GB incluyendo activaciones.
- Cabe con holgura en GPU consumer: RTX 4090, RTX 4070, RTX 3060, e incluso en integradas modernas y en CPU, con latencias de decenas de milisegundos por imagen.
- GPU de centro de datos: innecesarias para inferencia; el entrenamiento del autor se hizo en una RTX 5070 Ti en 1,2 minutos.
- Opciones de despliegue: transformers (pipeline image-classification), servidores basados en transformers y empaquetado con optimum/ONNX; no se han documentado conversiones a GGUF ni a formatos para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_19-pets | 22,1 M | Imagen 224 px | 0,9313 accuracy / 0,9297 macro F1 en pets test | Apache 2.0 | Hub HF, 0 descargas |
| facebook/dinov2-small (backbone) | 22,1 M | Imagen 224 px | Embeddings auto-supervisados; sin cabeza de clasificacion | Apache 2.0 | Hub HF |
| Otras semillas de la serie (0-18) | 22,1 M | Imagen 224 px | Mismo backbone y datos; resultados por semilla no disponibles | Apache 2.0 | Repos de finetunes |
| Alternativas de clasificacion de pets de otros backbones (ViT-B, ResNet) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Clasificador muy acotado: solo 37 clases de razas de mascotas; fuera de ese dominio la prediccion es irrelevante.
- Riesgo de alucinacion en sentido clasico inexistente, pero puede asignar una de las 37 clases con alta confianza a imagenes que no pertenecen a ninguna.
- Sesgos y distribucion: hereda los sesgos y limitaciones del dataset Oxford-IIIT Pet (fotos de internet, sesgo por perfil de raza, angulos y condiciones de iluminacion).
- Reproducibilidad bit a bit dependiente del kernel GELU de Hub: con USE_HUB_KERNELS=0 los resultados varian ligeramente; se espera igualdad exacta solo con la misma GPU y stack de software.
- No hubo seleccion de modelo: se publica la ultima epoca; no existe validacion intermedia que justifique la configuracion.
- Resultados no verificados (verified: false en el model-index).
- Licencia Apache 2.0 permite uso comercial, pero la precision y los sesgos deben validarse antes de produccion.
- No se han documentado idiomas, cuantizaciones oficiales ni umbrales de confianza.

## Enlaces

- Repo Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_19-pets
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Revisiones y codigo de entrenamiento: carpeta training/ del repo, commit a7a435d982a734732e9a7c268fb509f26012785d
- Paper, blog y demos: no disponibles en la informacion proporcionada
