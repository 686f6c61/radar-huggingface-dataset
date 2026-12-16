# Antollo/dl-lab-vit-cifar10

## Resumen
Antollo/dl-lab-vit-cifar10 es un Vision Transformer compacto de aproximadamente 3,2 millones de parametros, entrenado desde cero en PyTorch sobre el conjunto de datos CIFAR-10. Lo desarrolla el usuario Antollo como material docente para el curso de laboratorio de Deep Learning (Uczenie Głębokie) de la Universidad Politecnica de Poznan. Resuelve un problema acotado: la clasificacion de imagenes de baja resolucion (32 x 32 x 3) en las 10 clases de CIFAR-10, sirviendo como ejemplo reproducible de la arquitectura ViT y de la receta de entrenamiento estilo DeiT.

El modelo emplea un encoder ViT con normalizacion previa (Pre-LN), 6 capas de encoder, dimension de embedding de 256, 4 cabezas de atencion y un MLP de dimension oculta 512. La imagen se divide en parches de 4 x 4 (64 parches mas un token `[CLS]`), con embeddings posicionales 1D aprendibles. Su relevancia es fundamentalmente didactica: permite visualizar la geometria de los embeddings posicionales, la atencion del token `[CLS]` y tecnicas modernas de regularizacion como MixUp, CutMix, RandAugment y Stochastic Depth.

No es un modelo de proposito general ni compite con los grandes modelos de vision actuales; su valor reside en ser pequeno, inspeccionable y entrenable en hardware modesto, lo que lo hace adecuado para laboratorios, experimentos de investigacion y formacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Pre-LN (solo encoder) |
| Parametros totales | 3.195.146 (~3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 32 x 32 x 3; 64 parches + 1 token `[CLS]`) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state_dict`, FP16 durante entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best_model.pth`) |

## Arquitectura y entrenamiento
El modelo es un Vision Transformer con normalizacion previa (Pre-LN) y solo encoder. La imagen de entrada de 32 x 32 x 3 se divide en parches de 4 x 4, generando 64 parches que, junto con un token `[CLS]`, forman una secuencia de 65 tokens. Cada parche se proyecta a un embedding de dimension 256, al que se suma un embedding posicional 1D aprendible inicializado con `trunc_normal_` (std = 0,02). El encoder consta de 6 capas con 4 cabezas de atencion (head_dim = 64), MLP de dimension oculta 512 y activacion GELU. Se aplica Stochastic Depth (`DropPath`) con escala lineal de 0,0 a 0,1 y dropout de 0,0.

El entrenamiento se realizo desde cero sobre el dataset `uoft-cs/cifar10` (60.000 imagenes, 10 clases), con una particion de 45.000 de entrenamiento, 5.000 de validacion y 10.000 de test (seed = 42). Se optimizo con AdamW (lr = 1e-3, weight_decay = 0,05 en matrices de pesos; 0,0 en sesgos, LayerNorm, cls_token y pos_embedding) y un scheduler OneCycleLR (pct_start = 0,1, div_factor = 10, final_div_factor = 100), durante 100 epocas con batch_size = 256 y AMP en FP16. Las aumentaciones y regularizaciones incluyen RandomCrop(32, padding=4), RandomHorizontalFlip, RandAugment(num_ops=2, magnitude=5), RandomErasing(p=0,25), MixUp(alpha=0,2) y CutMix(alpha=0,5) con probabilidad 0,5 (desactivados en las ultimas 10 epocas de enfriamiento), y CrossEntropyLoss con label_smoothing=0,1. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de vision clasico.

## Capacidades
- Clasificacion de imagenes de baja resolucion (32 x 32 x 3) en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de representaciones visuales mediante el token `[CLS]` y los embeddings de parche.
- Visualizacion de mapas de atencion del token `[CLS]` para interpretar que regiones influyen en la prediccion.
- Demostracion de tecnicas de entrenamiento ViT/DeiT: patching, embeddings posicionales 2D aprendidos, Stochastic Depth, MixUp y CutMix.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un clasificador de imagenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- Docencia universitaria de Deep Learning: el modelo sirve como ejemplo reproducible para explicar la arquitectura ViT, el particionado en parches y la geometria de los embeddings posicionales en un laboratorio con recursos limitados.
- Analisis de mecanismos de atencion: al ser pequeno (6 capas, 4 cabezas), permite inspeccionar y visualizar la atencion del token `[CLS]` sobre los parches y estudiar como se agrega la informacion global.
- Experimentos de investigacion sobre recetas de entrenamiento: su configuracion DeiT (MixUp, CutMix, RandAugment, Stochastic Depth) lo convierte en una base para comparar variantes de regularizacion en clasificacion de imagenes de baja resolucion.
- Prototipado rapido en entornos sin GPU de gama alta: con ~3,2 M de parametros, se puede entrenar y evaluar en GPU de consumo, lo que facilita iterar sobre hiperparametros antes de escalar a modelos mayores.
- Pruebas de pipelines de vision en PyTorch: sirve para validar flujos de carga de datos, aumento de imagenes y evaluacion sobre CIFAR-10 antes de migrar a arquitecturas mas grandes.
- Referencia de linea base en benchmarks docentes: permite establecer una cota de rendimiento para comparar con CNN clasicas (ResNet, VGG) en el mismo conjunto de datos.
- Material de estudio sobre embeddings posicionales: al usar embeddings 1D aprendibles con inicializacion controlada, es util para analizar como el modelo reconstruye implicitamente la estructura 2D de la imagen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado que el modelo tiene ~3,2 M de parametros (aproximadamente 13 MB en FP32 y ~6,5 MB en FP16, mas activaciones de la secuencia de 65 tokens).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entrena y ejecuta sin problemas en GPU de consumo como RTX 3060, RTX 4060 o superiores. Tambien es viable en CPU para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en equipos sin GPU para inferencia.
- Opciones de despliegue: al estar en formato PyTorch `state_dict` (`best_model.pth`), el despliegue natural es mediante PyTorch/TorchScript. No se proporcionan pesos en GGUF, ONNX ni formatos para vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de vision de este tipo.
- Latencia y throughput estimados: no disponible. Por el tamano del modelo y la resolucion de entrada (32 x 32), se espera una latencia muy baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antollo/dl-lab-vit-cifar10 | ~3,2 M | 32 x 32 x 3 | 64 parches + `[CLS]` | MIT | Hugging Face (PyTorch) |
| ViT-Tiny (referencia generica) | ~5,7 M | 224 x 224 x 3 | variable segun parche | Apache 2.0 (segun variante) | Hugging Face / timm |
| DeiT-Tiny (referencia) | ~5,7 M | 224 x 224 x 3 | 196 parches + `[CLS]` | Apache 2.0 | Hugging Face / timm |
| ResNet-18 (CNN clasica) | ~11,7 M | 224 x 224 x 3 | no aplica | BSD-3 | torchvision |

La comparativa se ofrece como referencia estructural, ya que los modelos ViT-Tiny y DeiT-Tiny estandar se entrenan sobre ImageNet a resolucion 224 x 224, mientras que este modelo esta especializado en CIFAR-10 a 32 x 32. No se dispone de datos de rendimiento comparativo publicados para este checkpoint concreto.

## Limitaciones y advertencias
- Uso exclusivamente educativo y de investigacion: el autor indica explicitamente que no es adecuado para clasificacion de imagenes de proposito general ni de alta resolucion.
- Dominio muy restringido: solo reconoce las 10 clases de CIFAR-10 y solo a resolucion 32 x 32; no generaliza a otras tareas ni a imagenes de mayor tamano sin reentrenamiento.
- Riesgo de alucinacion/clasificacion erronea: como todo clasificador, puede asignar etiquetas incorrectas con alta confianza fuera de la distribucion de CIFAR-10.
- Sesgos del dataset: hereda los sesgos y limitaciones de CIFAR-10 (clases desbalanceadas en dificultad, imagenes de baja resolucion, sesgos de representacion).
- Sin soporte multilingue ni de texto: no procesa lenguaje natural.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a fines educativos e investigadores; conviene respetar esa intencion aunque la licencia sea permisiva.
- No se han publicado metricas de precision, recall ni accuracy en la informacion disponible, por lo que no se puede garantizar un nivel de rendimiento concreto en produccion.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB reportado, lo que sugiere que los pesos pueden no estar disponibles o el repositorio estar vacio; conviene verificar la presencia de `best_model.pth` antes de usarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Antollo/dl-lab-vit-cifar10
- Dataset CIFAR-10 referenciado: https://huggingface.co/datasets/uoft-cs/cifar10
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
