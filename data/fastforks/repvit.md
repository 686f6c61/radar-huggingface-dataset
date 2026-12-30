# fastforks/repvit

## Resumen

RepViT es una arquitectura de red neuronal convolucional (CNN) para clasificacion de imagenes propuesta por Wang et al. en 2024, que reorganiza los bloques de una CNN movil para imitar el diseno de un Vision Transformer (ViT). El bloque combina un mezclador de tokens 3x3 depthwise con un mezclador de canales 1x1, y se re-parametriza a convoluciones planas en el momento de la carga, de modo que la inferencia no requiere operaciones especiales.

El repositorio `fastforks/repvit` no aloja pesos: es una model card de integracion que apunta a los pesos originales publicados en los repositorios `timm` en Hugging Face, con verificacion SHA-256. Ofrece diez variantes de la familia (desde `m0_9` hasta `m2_3`, en versiones destiladas a 300 y 450 epocas sobre ImageNet-1k), pensadas para clasificacion de imagenes con coste computacional reducido.

Su relevancia actual reside en que permite ejecutar clasificacion de imagenes en GPU de consumo con tiempos de inferencia sub-milisegundo por imagen en el backend `kernels`, con licencia Apache-2.0 y uso comercial permitido. Es una opcion practica para pipelines de vision en produccion donde importan latencia y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN movil con disposicion de bloques tipo ViT (mezclador de tokens 3x3 depthwise + mezclador de canales 1x1, re-parametrizada a convoluciones planas) |
| Parametros totales | No disponible por variante en la informacion consultada (familia RepViT desde `m0_9` hasta `m2_3`; cifras concretas no publicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen, entrada fija de 224x224) |
| Tipos de cuantizacion | No disponible (pruebas registradas en fp16) |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos; uso comercial permitido segun la model card) |
| Formato de pesos | safetensors (pesos alojados en los repositorios `timm`) |

Variantes incluidas: `repvit_m0_9`, `repvit_m1_0`, `repvit_m1_1`, `repvit_m1_5` y `repvit_m2_3`, cada una en versiones `dist_300e_in1k` y `dist_450e_in1k`. Salida: logits de las 1.000 clases de ImageNet-1k. Backends: `portable` y `kernels`.

## Arquitectura y entrenamiento

RepViT adopta la macro-estructura de un ViT pero con operadores convolucionales: cada bloque usa una convolucion depthwise de 3x3 como mezclador de tokens y una convolucion pointwise de 1x1 como mezclador de canales. En carga, el modelo se re-parametriza a convoluciones planas, lo que elimina la sobrecarga de ramas multiples durante la inferencia y facilita su despliegue en cualquier framework.

Las variantes incluidas estan destiladas a partir de un profesor RegNetY-16GF sobre ImageNet-1k (ILSVRC 2012), con entrenamientos de 300 y 450 epocas segun la variante, tal como describe el articulo original. No se detalla en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, y no se proporcionan tamanos de dataset mas alla de ImageNet-1k.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k con salida de logits.
- Inferencia de baja latencia: 0,629 ms por imagen de 224x224 en el backend `kernels` para `repvit_m0_9.dist_300e_in1k` (GPU de prueba RTX 5060 Ti, fp16).
- Aceleracion de 13,4x respecto a la implementacion original en fp32 para `repvit_m0_9.dist_300e_in1k`.
- Ejecucion en GPU de consumo con huella de memoria minima (0,0 a 0,1 GiB en las pruebas registradas).
- No soporta tool calling, agentes, capacidades multilingues ni modos de razonamiento: es exclusivamente un modelo de vision para clasificacion.
- Entrada restringida a una imagen RGB redimensionada (lado corto 235) y recortada centralmente a 224x224.

## Casos de uso

- Moderacion de contenido en servidores de imagenes: clasificar cada imagen subida en las 1.000 clases de ImageNet-1k con inferencia sub-milisegundo permite filtrar lotes grandes en tiempo real.
- Indexacion y etiquetado de catalogos de comercio electronico: procesar millones de miniaturas para asignar categoria preliminar antes de revision humana, aprovechando el bajo consumo de VRAM.
- Pre-filtrado en pipelines de vision industrial: usar los logits como senal rapida para descartar imagenes fuera de las clases esperadas antes de pasar por un modelo mayor.
- Clasificacion en dispositivos perifericos o GPUs de gama de entrada: las variantes `m0_9` y `m1_0` caben en cualquier GPU con margen amplio (0,0 GiB asignados en las pruebas con RTX 5060 Ti).
- Backbone destilado para tareas derivadas: las variantes entrenadas con destilacion de 450 epocas y profesor RegNetY-16GF sirven como inicializacion para fine-tuning en clasificacion de dominios especificos.
- Servicio de inferencia de alta concurrencia: con 0,629 ms por imagen, un solo backend `kernels` puede absorber miles de peticiones por segundo, adecuado para API de clasificacion en produccion.
- Evaluacion comparativa de modelos moviles: la verificacion SHA-256 de los pesos y los datos de velocidad por backend permiten reproducir comparativas entre variantes de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (accuracy sobre ImageNet-1k, etc.) en la informacion disponible. Los unicos datos numericos aportados son de latencia y memoria en clasificacion sintetica con entrada 224x224 (fp16, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Mejora kernels vs original | Memoria pico original (MiB, asignada/reservada) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `repvit_m0_9.dist_300e_in1k` | 8,45 | 12,7 | 0,933 | 0,629 | 13,4x | 65 / 84 | 76 / 98 | No disponible en el extracto |

Para el resto de variantes solo consta el pico de memoria asignado/reservado en las pruebas de compatibilidad portable fp16: 0,0/0,0 GiB para `m0_9` (300e y 450e), `m1_0` (300e y 450e); 0,0/0,1 GiB para `m1_1` (300e y 450e); y 0,1/0,1 GiB para `m1_5` (300e y 450e) y `m2_3` (300e y 450e).

## Requisitos de hardware

- VRAM estimada: inferior a 0,2 GiB en fp16 para todo el rango de variantes (entre 0,0 y 0,1 GiB de pico asignado/reservado en las pruebas registradas).
- GPU de pruebas registradas: RTX 5060 Ti de 16 GB.
- Cabe en cualquier GPU de consumo moderna; no se requiere GPU de centro de datos.
- Backends de despliegue documentados: `portable` y `kernels` (librerias de kernels en `fastforks/kernel-libs`). Otros runners como vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia registrada: 0,629 ms por imagen en `kernels` frente a 0,933 ms en `portable` y 8,45 ms en fp32 original para `repvit_m0_9.dist_300e_in1k`.
- Throughput estimado: no disponible como cifra agregada; con 0,629 ms por imagen se infiere mas de 1.000 imagenes por segundo en una sola GPU, sin datos oficiales de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT (esta ficha, familia `m0_9`–`m2_3`) | No disponible por variante; arquitectura movil | 224x224 | Logits ImageNet-1k | Apache-2.0 | Pesos en `timm` en Hugging Face; integracion en `fastforks` |
| RegNetY-16GF (profesor de destilacion citado) | No disponible | No disponible | Logits ImageNet-1k | No disponible | Referenciado en la model card como profesor |
| Otras CNN moviles de la misma categoria (p. ej. MobileNet, EfficientNet) | No disponible en esta busqueda | 224x224 | Logits ImageNet-1k | No disponible | Modelos en `timm` |

La model card no incluye comparativas cuantitativas con estos u otros modelos, por lo que no es posible dar cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Este repositorio es una model card sin pesos: el uso real exige descargar los ficheros safetensors desde los repositorios `timm` enlazados y verificar su SHA-256, tal como indica la documentacion.
- Entrada fija: las imagenes se redimensionan (lado corto 235) y se recortan centralmente a 224x224; imagenes con relaciones de aspecto extremas o tamanos muy superiores pierden informacion.
- Salida limitada a las 1.000 clases de ImageNet-1k; no detecta objetos fuera de ese vocabulario ni localiza posiciones (no es un detector).
- No soporta рабочие flujos de agentes, tool calling ni razonamiento: cualquier aplicacion productiva con texto o acciones debe combinarlo con otros modelos.
- Licencia: Apache-2.0 para codigo y pesos segun la evidencia registrada, con uso comercial permitido; aun asi, la propia model card advierte que se trata de un paquete con fines de investigacion y pide revisar los terminos originales antes de otros usos.
- Riesgo de sesgo por el dataset de entrenamiento: ImageNet-1k (ILSVRC 2012) tiene sesgos conocidos de etiquetado y representacion de clases; en produccion conviene auditar falsos positivos sobre las clases mas criticas.
- Nivel de madurez: tier experimental segun la model card; no hay resultados de precision (accuracy) publicados en la informacion disponible para validar su rendimiento real en benchmarks estandar.
- No se documentan tipos de cuantizacion (int8, int4) ni soporte para CPU; las pruebas registradas son en fp16 sobre GPU.

## Enlaces

- Repositorio de la model card: https://huggingface.co/fastforks/repvit
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Librerias de kernels (`fastforks/kernel-libs`): https://huggingface.co/fastforks/kernel-libs
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/repvit/card.toml
- Codigo original (`pytorch-image-models`, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos `repvit_m0_9.dist_300e_in1k`: https://huggingface.co/timm/repvit_m0_9.dist_300e_in1k
- Pesos `repvit_m0_9.dist_450e_in1k`: https://huggingface.co/timm/repvit_m0_9.dist_450e_in1k
- Pesos `repvit_m1_0.dist_300e_in1k`: https://huggingface.co/timm/repvit_m1_0.dist_300e_in1k
- Pesos `repvit_m1_0.dist_450e_in1k`: https://huggingface.co/timm/repvit_m1_0.dist_450e_in1k
- Pesos `repvit_m1_1.dist_300e_in1k`: https://huggingface.co/timm/repvit_m1_1.dist_300e_in1k
- Pesos `repvit_m1_1.dist_450e_in1k`: https://huggingface.co/timm/repvit_m1_1.dist_450e_in1k
- Pesos `repvit_m1_5.dist_300e_in1k`: https://huggingface.co/timm/repvit_m1_5.dist_300e_in1k
- Pesos `repvit_m1_5.dist_450e_in1k`: https://huggingface.co/timm/repvit_m1_5.dist_450e_in1k
- Pesos `repvit_m2_3.dist_300e_in1k`: https://huggingface.co/timm/repvit_m2_3.dist_300e_in1k
- Pesos `repvit_m2_3.dist_450e_in1k`: https://huggingface.co/timm/repvit_m2_3.dist_450e_in1k
