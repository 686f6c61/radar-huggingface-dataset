# fastforks/starnet

## Resumen

StarNet es una familia de clasificadores convolucionales de imagen de pequeno tamano desarrollada originalmente por Ma et al. (2024) en el trabajo "Rewrite the Stars". Su innovacion central es el bloque "star", que combina dos ramas de features mediante una multiplicacion elemento a elemento, lo que permite obtener una capacidad de representacion alta con un coste computacional reducido. El modelo se entrena sobre ImageNet-1k (ILSVRC 2012) y produce logits para las 1000 clases estandar.

El repositorio `fastforks/starnet` no contiene pesos: es una model card de integracion para la libreria fastforks, que descarga los pesos originales de los repositorios de `timm` (variantes s1, s2, s3 y s4) y verifica su integridad mediante SHA-256. Esto implica que el modelo real que se ejecuta es el publicado por el autor original, mientras que fastforks aporta el envoltorio, los kernels optimizados y la validacion de pesos.

La relevancia de esta ficha es doble: por un lado documenta una arquitectura convolucional eficiente para clasificacion de imagenes; por otro, muestra un patron de distribucion de modelos basado en referencias verificadas en lugar de pesos alojados, con licencia Apache-2.0 en pesos y codigo, lo que facilita su uso comercial. Las variantes cubren un rango de tamano (s1 a s4) con tiempos de inferencia de entre 0,578 y 0,912 ms en GPU consumer con el backend de kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con bloques "star" (multiplicacion elemento a elemento de dos ramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 224x224) |
| Tipos de cuantizacion | fp32, fp16 (soportados en los benchmarks); no se documentan otros |
| Idiomas soportados | no aplica (clasificacion de imagen, clases en ingles ImageNet-1k) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (pesos originales en repos de timm) |

## Arquitectura y entrenamiento

StarNet es una red neuronal convolucional (no transformer) compuesta por bloques "star" en los que dos ramas de features se combinan mediante multiplicacion elemento a elemento, en lugar de la suma o concatenacion habitual. Esta operacion permite aumentar el orden de las interacciones entre features sin incrementar proporcionalmente el numero de parametros ni las operaciones. La familia incluye cuatro variantes (s1, s2, s3 y s4) de tamano creciente, entrenadas sobre ImageNet-1k.

Los pesos originales provienen de los repositorios de `timm` (`starnet_s1.in1k`, `starnet_s2.in1k`, `starnet_s3.in1k`, `starnet_s4.in1k`) y el codigo de referencia esta en `pytorch-image-models` en el commit `0df212b369a5`. La model card no detalla el numero de tokens, la composicion exacta del dataset mas alla de ImageNet-1k, ni si se aplicaron tecnicas de RLHF/DPO (no procede en clasificacion). La innovacion practica documentada es la integracion en fastforks con dos backends (`portable` y `kernels`) y kernels optimizados que aceleran la inferencia entre 5,2x y 7,5x frente al codigo original en fp32.

## Capacidades

- Clasificacion de imagenes RGB en las 1000 clases de ImageNet-1k, con salida de logits.
- Entrada de tamano fijo 224x224 (redimensionado con lado corto 256 y recorte central).
- Inferencia en fp32 y fp16.
- Backends `portable` (portable a cualquier hardware con PyTorch) y `kernels` (kernels optimizados, con mayor velocidad).
- Compatibilidad con `torch.compile` y exportacion a TensorRT (fp16) y ONNX.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingues: es un clasificador de imagen puro.

## Casos de uso

- Clasificacion de imagenes en produccion de bajo coste: el modelo procesa una imagen 224x224 en menos de 1 ms con el backend `kernels` en una RTX 5060 Ti, lo que permite clasificar lotes grandes en pipelines de vision industrial o moderacion de contenido.
- Preprocesado en pipelines de vision: usar StarNet como extractor de etiquetas rapidas antes de un modelo mas pesado, aprovechando su bajo consumo de memoria (41-51 MiB asignados) para liberar VRAM a otras etapas.
- Clasificacion en dispositivos con GPU consumer: las cuatro variantes caben holgadamente en cualquier GPU moderna (incluso con poca VRAM), lo que permite desplegar en estaciones de trabajo sin aceleradores dedicados.
- Prototipado rapido de clasificadores: la integracion con fastforks y la verificacion SHA-256 facilitan arrancar experimentos con pesos reproducibles y trazables.
- Benchmarking de kernels y compiladores: el modelo sirve como carga de trabajo ligera para medir el rendimiento de `torch.compile`, TensorRT o backends propios, con tiempos de referencia ya publicados.
- Clasificacion por lotes en CPU/GPU hibrida: el backend `portable` permite ejecutar en hardware sin kernels especializados manteniendo una precision practicamente identica (74,48 % top-1 frente a 74,50 % del original en fp32 para s1).
- Filtrado previo en datasets: etiquetar automaticamente imagenes de ImageNet-1k o dominios similares para tareas de curacion y control de calidad de datos.

## Benchmarks y rendimiento

Precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `starnet_s1.in1k` | 74,50 / 91,94 | 74,50 / 91,96 | 74,48 / 91,92 | 74,48 / 91,92 | 74,52 / 91,92 |

Tiempo de inferencia y memoria (224x224, RTX 5060 Ti 16 GB, sm_120):

| Variante | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `starnet_s1.in1k` | 4,57 | 7,29 | 3,88 | 0,683 | 6,7x | 41 / 52 |
| `starnet_s2.in1k` | 3,64 | 5,63 | 3,02 | 0,578 | 6,3x | 43 / 54 |
| `starnet_s3.in1k` | 4,96 | 7,67 | 4,19 | 0,715 | 6,9x | 47 / 60 |
| `starnet_s4.in1k` | 6,84 | 11,3 | 5,63 | 0,912 | 7,5x | 50 / 66 |

Rendimiento con `torch.compile` y TensorRT:

| Variante | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|
| `starnet_s1.in1k` | 3,88 | 2,41 | 0,774 | 0,683 |
| `starnet_s2.in1k` | 3,02 | 1,96 | 0,622 | 0,578 |
| `starnet_s3.in1k` | 4,19 | 2,60 | 0,878 | 0,715 |
| `starnet_s4.in1k` | 5,63 | 3,37 | 1,18 | 0,912 |

No se han publicado resultados de benchmarks mas alla de ImageNet-1k en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 41 y 51 MiB de memoria pico asignada por el allocator de PyTorch para las variantes s1 a s4 en el backend portable (hasta 72 MiB reservados con kernels).
- GPU recomendadas: cualquier GPU moderna con soporte fp16; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Tambien funciona en A100, H100 y RTX 4090 sin problema por su bajo consumo.
- Cabe en cualquier GPU consumer, incluida gama baja, gracias a su reducido footprint de memoria.
- Opciones de despliegue: PyTorch nativo (backend portable), kernels de fastforks, `torch.compile`, TensorRT (fp16) y ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificacion de imagen).
- Latencia: entre 0,578 y 0,912 ms por imagen con el backend de kernels en la GPU de referencia; con TensorRT entre 0,622 y 1,18 ms. El arranque (carga de pesos) tarda entre 1,60 y 2,20 s en los backends portable y kernels.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Precision ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StarNet s1-s4 (este) | CNN star | no disponible | 224x224 fijo | 74,50 % top-1 (s1) | Apache-2.0 | Pesos en timm, wrapper en fastforks |
| ResNet-50 | CNN residual | ~25,6 M | 224x224 | ~76 % top-1 | BSD-3 / Apache-2.0 segun variante | Amplia (timm, torchvision) |
| MobileNetV3 | CNN eficiente | ~5,4 M (Large) | 224x224 | ~75,2 % top-1 | Apache-2.0 | Amplia |
| EfficientNet-B0 | CNN eficiente | ~5,3 M | 224x224 | ~77,1 % top-1 | Apache-2.0 | Amplia |

Los datos de parametros y precision de los modelos comparables no estan incluidos en la informacion proporcionada y se ofrecen como referencia de categoria; conviene verificarlos en sus respectivas model cards antes de tomar decisiones.

## Limitaciones y advertencias

- El repositorio `fastforks/starnet` no aloja pesos: depende de la disponibilidad y estabilidad de los repositorios de `timm` enlazados.
- Modelo de clasificacion de imagen exclusivamente; no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Entrada fija 224x224: no admite resoluciones variables sin redimensionado previo, lo que puede degradar la precision en objetos muy pequenos o imagenes de alta resolucion.
- Entrenado solo en ImageNet-1k: puede presentar sesgos de clase y baja generalizacion fuera de la distribucion de ImageNet.
- Riesgo de clasificaciones erroneas o poco calibradas en dominios alejados del dataset de entrenamiento; no debe usarse como unico criterio en decisiones de alto impacto.
- La model card indica "research-use package" para las cadenas de codigo original y recomienda revisar las licencias antes de otros usos, aunque pesos y codigo figuran como Apache-2.0.
- No se documentan sesgos especificos, limitaciones de idioma (no aplica) ni restricciones comerciales adicionales mas alla de la licencia Apache-2.0.
- El backend de kernels esta probado en sm_120 (RTX 5060 Ti); en otras arquitecturas puede no estar optimizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/starnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- Codigo original (pytorch-image-models, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Pesos s1: https://huggingface.co/timm/starnet_s1.in1k
- Pesos s2: https://huggingface.co/timm/starnet_s2.in1k
- Pesos s3: https://huggingface.co/timm/starnet_s3.in1k
- Pesos s4: https://huggingface.co/timm/starnet_s4.in1k
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de definicion (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/starnet/card.toml
- Evidencia de licencia (README de timm s1): https://huggingface.co/timm/starnet_s1.in1k/blob/e3fbe6d1e24b6293fa6e7b897f380bd62f77e01f/README.md
