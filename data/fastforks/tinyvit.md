# fastforks/tinyvit

## Resumen

TinyViT es una familia de clasificadores de imagen ligeros desarrollados originalmente por Microsoft Research (Wu et al., 2022). La arquitectura combina una etapa inicial de convoluciones MBConv con etapas posteriores de atención por ventanas, un diseno hibrido que busca retener la eficiencia inductiva de las CNN y la capacidad de modelado global de los transformers. Los modelos se destilaron sobre ImageNet-22k y se ajustaron posteriormente sobre ImageNet-1k.

El repositorio `fastforks/tinyvit` no contiene pesos propios: es una model card que actua como envoltorio de verificacion. La libreria fastforks descarga los pesos originales desde los repositorios `timm` del autor, los valida contra hashes SHA-256 y ofrece dos backends de ejecucion (`portable` y `kernels`) con mejoras sustanciales de latencia y memoria frente a la implementacion original.

La relevancia actual reside en su perfil de recursos: variantes de 5M, 11M y 21M de parametros que caben en cualquier GPU de consumo y alcanzan latencias inferiores a 1 ms por imagen con el backend `kernels`. Esto lo hace adecuado para clasificacion de imagenes a gran escala, filtrado previo en pipelines multimodales y despliegue en entornos con presupuesto de computo muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: etapa MBConv (convolucional) seguida de etapas de atencion por ventanas (transformer) |
| Parametros totales | 5M (`tiny_vit_5m`), 11M (`tiny_vit_11m`), 21M (`tiny_vit_21m`) segun variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen); entrada fija de 224x224, 384x384 o 512x512 segun variante |
| Tipos de cuantizacion | No disponible (la model card solo reporta ejecucion en fp16 y fp32) |
| Idiomas soportados | No disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos de todas las variantes) |
| Formato de pesos | safetensors (alojados en repositorios `timm` del autor) |

## Arquitectura y entrenamiento

TinyViT emplea un diseno hibrido por etapas: la primera etapa usa bloques MBConv (convoluciones depthwise separables con expansion invertida y conexiones residuales) para extraer caracteristicas locales de bajo nivel con bajo coste computacional, mientras que las etapas posteriores aplican mecanismos de atencion restringida a ventanas para capturar dependencias globales. Este esquema reduce el coste cuadratico de la atencion clasica y mantiene un numero de parametros muy contenido.

El entrenamiento sigue un esquema de destilacion sobre ImageNet-22k (release completo de ImageNet de otono de 2011) seguido de ajuste fino sobre ImageNet-1k (ILSVRC 2012). La model card no detalla el numero exacto de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, que no aplican a un clasificador de vision. La innovacion practica del repositorio es la capa de ejecucion de fastforks: dos backends (`portable` y `kernels`) con kernels optimizados que, segun las mediciones del autor, reducen el tiempo de inferencia hasta 6,9x frente a la implementacion original en fp32.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de logits.
- Extraccion de caracteristicas visuales reutilizables en etapas posteriores de pipelines (el modelo expone logits; el uso como backbone requiere adaptacion).
- Entrada RGB unica con redimensionado y recorte central fijo (short side 235 para 224x224, 384 para 384x384, 512 para 512x512).
- Ejecucion en fp16 y fp32; la model card reporta pruebas en fp16 sobre RTX 5060 Ti de 16 GB.
- Dos backends intercambiables: `portable` (sin dependencias de kernels especializados) y `kernels` (kernels optimizados para maxima velocidad).
- Verificacion de integridad de pesos mediante SHA-256 contra los repositorios originales de `timm`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Filtrado y etiquetado masivo de imagenes en pipelines de datos: con latencias de 0,86 a 3,21 ms por imagen en el backend `kernels`, una sola GPU puede procesar cientos de miles de imagenes por hora para preetiquetar o limpiar datasets antes de entrenar modelos mayores.
- Moderacion de contenido visual en tiempo real: la variante de 5M parametros con 48 MiB de memoria pico permite clasificar cada frame de un flujo de video en un servicio de moderacion con requisitos estrictos de latencia.
- Preprocesamiento en sistemas multimodales: usar TinyViT como clasificador rapido que decida que imagenes requieren un modelo de vision-lenguaje mas costoso, reduciendo el coste medio por peticion.
- Clasificacion en dispositivos de borde o entornos sin GPU dedicada: el backend `portable` y el reducido consumo de memoria (52 MiB pico en la variante de 5M) permiten ejecucion en CPU o GPUs integradas.
- Investigacion en destilacion y arquitecturas hibridas: el modelo sirve como referencia reproducible para comparar CNN, ViT puros e hibridos en tareas de clasificacion con presupuesto de computo fijo.
- Control de calidad industrial y agricola: clasificacion de defectos o estados en lineas de produccion donde el modelo se ejecuta en una GPU de consumo junto a otros servicios.
- Benchmarking de infraestructura de inferencia: las tablas de latencia y memoria del repositorio permiten validar el rendimiento de nuevos backends o GPUs con una carga de referencia bien caracterizada.

## Benchmarks y rendimiento

La model card no publica resultados de precision (accuracy top-1 o top-5) sobre ImageNet. Si incluye mediciones de latencia, memoria y arranque, resumidas a continuacion.

| Variante | Entrada | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `tiny_vit_5m_224` | 224x224 | 5,92 | 4,73 | 0,858 | 6,9x | 52 / 62 | 48 / 78 |
| `tiny_vit_11m_224` | 224x224 | 5,95 | 4,75 | 0,934 | 6,4x | 64 / 86 | 60 / 84 |
| `tiny_vit_21m_224` | 224x224 | 6,05 | 4,83 | 1,19 | 5,1x | 87 / 106 | 83 / 106 |
| `tiny_vit_21m_384` | 384x384 | 5,84 | 4,68 | 1,87 | 3,1x | 160 / 194 | 133 / 172 |
| `tiny_vit_21m_512` | 512x512 | 11,2 | 4,62 | 3,21 | 2,5x | 313 / 332 | 238 / 298 |

Tiempos de carga y primera llamada (segundos):

| Variante | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `tiny_vit_5m_224` | 0,26 | 2,02 | 1,37 | 1,28 | 0,26 | 0,12 |
| `tiny_vit_11m_224` | 0,56 | 1,83 | 1,44 | 0,60 | 0,41 | 0,11 |
| `tiny_vit_21m_224` | 0,37 | 1,98 | 1,45 | 0,99 | 0,40 | 0,10 |
| `tiny_vit_21m_384` | 0,69 | 2,26 | 1,81 | 0,80 | 0,38 | 0,07 |
| `tiny_vit_21m_512` | 1,46 | 3,05 | 2,72 | 0,16 | 0,38 | 0,05 |

No se han publicado resultados de benchmarks de precision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: 0,1 GiB (variantes 224x224 de 5M y 11M), 0,2 GiB (`21m_384`) y 0,3 GiB (`21m_512`), medidos como memoria pico asignada en una RTX 5060 Ti de 16 GB.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM; tambien en GPUs integradas y, con el backend `portable`, en CPU.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, A100 y H100; el modelo no aprovecha la capacidad de las GPU de datacenter por su tamano, pero escala horizontalmente con multiples instancias.
- Despliegue: la libreria fastforks (backends `portable` y `kernels`), `timm`/PyTorch como implementacion de referencia y exportacion a TensorRT (la model card menciona una seccion de torch.compile y TensorRT, aunque los datos de esa tabla no estan completos en la informacion disponible).
- Latencia: 0,858 ms por imagen (5M, 224x224, kernels) hasta 3,21 ms (21M, 512x512, kernels); primera llamada entre 0,05 y 0,12 s con kernels.
- Throughput aproximado: con 0,858 ms por imagen y ejecucion por lotes, el limite teorico supera las 1000 imagenes por segundo por GPU en la variante de 5M, condicionado por el pipeline de preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyViT (este repo) | 5M / 11M / 21M | 224, 384, 512 | Clasificacion ImageNet-1k | Apache-2.0 | Pesos en repos `timm`, ejecucion via fastforks |
| MobileNetV3 | ~5,4M (Large) | 224 | Clasificacion ImageNet-1k | Apache-2.0 (timm) | Pesos en `timm` |
| DeiT-Tiny | ~5,7M | 224 | Clasificacion ImageNet-1k | Apache-2.0 | Pesos en `timm` y HF |
| EfficientNet-B0 | ~5,3M | 224 | Clasificacion ImageNet-1k | Apache-2.0 (timm) | Pesos en `timm` |

No se dispone de datos de precision comparada en la informacion proporcionada para establecer una comparativa de rendimiento entre estos modelos; las cifras de parametros y licencias son las habituales de cada familia y deben verificarse contra sus model cards.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion: no genera texto, no razona y no soporta instrucciones; cualquier uso conversacional o agentico queda fuera de su alcance.
- Entrada fija: cada variante acepta solo su resolucion de entrenamiento (224, 384 o 512); no admite imagenes de tamano arbitrario sin redimensionado y recorte previos.
- Dominio limitado a las 1000 clases de ImageNet-1k; el rendimiento fuera de ese vocabulario (clases medicas, industriales o fine-grained no representadas) no esta garantizado.
- Sesgos de ImageNet: el dataset de entrenamiento contiene sesgos conocidos de representacion geografica y cultural que pueden trasladarse a las predicciones.
- Riesgo de calibracion deficiente en clases poco representadas o imagenes atipicas; conviene validar con un conjunto propio antes de produccion.
- El repositorio no aloja pesos: depende de la disponibilidad de los repositorios `timm` del autor y de la verificacion SHA-256; un cambio en esos repositorios rompe la reproducibilidad.
- La model card advierte que el paquete de codigo original es de uso de investigacion y que deben revisarse las cadenas de licencia antes de otros usos; el codigo y los pesos de las variantes listadas son Apache-2.0.
- No se publican metricas de precision en la informacion disponible, por lo que no es posible evaluar la calidad del clasificador sin ejecutar una validacion propia.
- El backend `kernels` requiere la libreria `fastforks/kernels`; en entornos sin ella debe usarse `portable`, con menor velocidad pero mayor portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/tinyvit
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos `tiny_vit_5m_224.dist_in22k_ft_in1k`: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k
- Pesos `tiny_vit_11m_224.dist_in22k_ft_in1k`: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k
- Pesos `tiny_vit_21m_224.dist_in22k_ft_in1k`: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k_ft_in1k
- Pesos `tiny_vit_21m_384.dist_in22k_ft_in1k`: https://huggingface.co/timm/tiny_vit_21m_384.dist_in22k_ft_in1k
- Pesos `tiny_vit_21m_512.dist_in22k_ft_in1k`: https://huggingface.co/timm/tiny_vit_21m_512.dist_in22k_ft_in1k
- Evidencia de licencia: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k_ft_in1k/blob/bcd5d68c5650bf4d65a0a1262f28b699a4d1c35f/README.md
