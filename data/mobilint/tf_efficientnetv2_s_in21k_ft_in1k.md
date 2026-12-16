# mobilint/tf_efficientnetv2_s_in21k_ft_in1k

## Resumen

`mobilint/tf_efficientnetv2_s_in21k_ft_in1k` es una conversión a formato ONNX/MXQ del conocido EfficientNetV2-S de Google Research, en su variante preentrenada en ImageNet-21k y afinada en ImageNet-1k. El paquete lo publica mobilint dentro de su línea `aries-rb`, orientada a la ejecución optimizada de modelos de visión por computador en sus aceleradores NPU.

El modelo resuelve el problema de clasificación de imágenes en 1.000 categorías (ImageNet-1k) con un coste computacional muy contenido: EfficientNetV2-S combina bloques MBConv con bloques Fused-MBConv y un escalado compuesto optimizado, lo que reduce el tiempo de entrenamiento y mejora la eficiencia en inferencia frente a EfficientNetV1. El checkpoint aquí publicado no es el original de timm, sino una compilación en MXQv7 (formato propio de mobilint) con modos de ejecución `single`, `multi`, `global4` y `global8`, verificada mediante un release check que reporta una precisión top-1 de 0,835 sobre las 50.000 imágenes de validación de ImageNet.

Es relevante ahora porque permite a desarrolladores que despliegan en hardware mobilint disponer de un clasificador de referencia con licencia Apache-2.0, tamaño reducido (unos 26 MB en el formato empaquetado) y métricas de retención verificadas frente al modelo original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S (CNN con bloques Fused-MBConv y MBConv, escalado compuesto) |
| Parametros totales | no disponible en la informacion proporcionada (el checkpoint empaquetado ocupa 25.981.084 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de mobilint; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el modelo upstream de timm esta en safetensors/PyTorch |

## Arquitectura y entrenamiento

EfficientNetV2-S es una red neuronal convolucional propuesta por Google Research que sustituye parte de los bloques MBConv de EfficientNetV1 por bloques Fused-MBConv en las etapas iniciales, lo que acelera el entrenamiento en TPU/GPU y mejora la eficiencia en inferencia. Emplea escalado compuesto (profundidad, anchura y resolucion) y tecnicas de entrenamiento progresivo con resolucion creciente y regularizacion adaptativa.

El checkpoint original de timm se preentreno en ImageNet-21k (aproximadamente 14 millones de imagenes, unas 21.000 clases) y se afino posteriormente en ImageNet-1k (1.000 clases). La model card no detalla el numero exacto de tokens ni otros hiperparametros de entrenamiento. La version publicada por mobilint no reentrena el modelo: lo convierte al formato MXQv7 y lo valida con su toolchain (release 1.5.1, run `20261205T111608Z-9837572f`, hash de toolchain `2ce0bc8a4676`) sobre el conjunto de validacion completo de ImageNet (50.000 muestras), obteniendo una top-1 de 0,835 y una retencion del 99,07 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (el backbone es utilizable como extractor para tareas downstream, aunque la model card no lo documenta explicitamente).
- Ejecucion en modos `single`, `multi`, `global4` y `global8`, pensados para distintos esquemas de paralelismo o batching en el runtime de mobilint.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente discriminativo de vision.
- No dispone de capacidades multilingues ni de modo thinking.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware mobilint: el paquete MXQv7 esta compilado y verificado para el runtime `aries-rb`, por lo que puede desplegarse directamente en el acelerador con los modos `single`/`multi`/`global4`/`global8` sin recompilar.
- Filtrado y moderacion de contenido visual: con una top-1 de 0,835 en ImageNet, el modelo sirve como primera etapa para etiquetar imagenes subidas por usuarios y derivar a revision humana las categorias sensibles.
- Organizacion automatica de bibliotecas de imagenes: clasificacion de fotos en categorias genericas (animales, vehiculos, objetos cotidianos) para etiquetado y busqueda.
- Preprocesado en pipelines de vision: uso como backbone congelado para extraer embeddings y alimentar clasificadores lineales en tareas especificas con pocos datos.
- Control de calidad en lineas de fabricacion: deteccion de categorias de producto o defectos visuales gruesos en inspeccion automatizada, siempre que las clases de interes se mapeen a las de ImageNet o se reentrene la cabeza.
- Prototipado rapido en edge: al ocupar unos 26 MB en el formato empaquetado, es adecuado para dispositivos con memoria limitada donde no cabe un modelo de vision de mayor tamano.
- Benchmark de referencia para validar el toolchain de mobilint: el JSON de release check incluye hashes de datos y de toolchain, lo que permite reproducir la evaluacion como test de regresion del runtime.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,835 | validacion completa (50.000 muestras) |
| ImageNet-1k | retencion frente al modelo original | 99,07 % | validacion completa |

Datos del release check 1.5.1 (run `20261205T111608Z-9837572f`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint empaquetado ocupa 25.981.084 bytes (aproximadamente 26 MB), por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el paquete esta orientado a aceleradores mobilint (`aries-rb`), no a GPU de proposito general.
- Cabe en GPU consumer: el modelo upstream de timm (EfficientNetV2-S) es lo suficientemente pequeno para ejecutarse en cualquier GPU consumer, pero la version MXQv7 aqui publicada requiere el runtime de mobilint.
- Opciones de despliegue: runtime de mobilint para el formato MXQv7; para el checkpoint original de timm puede usarse PyTorch, ONNX Runtime o TensorFlow Lite (no documentado en esta model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnetv2_s_in21k_ft_in1k (este) | no disponible (checkpoint 26 MB en MXQv7) | imagen; top-1 0,835 en ImageNet-1k | top-1 0,835 (release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/tf_efficientnetv2_s.in21k_ft_in1k | no disponible en la info | imagen | no disponible en la info | Apache-2.0 | Hugging Face, PyTorch/safetensors |
| EfficientNetV2-M (upstream) | no disponible en la info | imagen | no disponible en la info | Apache-2.0 (timm) | timm |
| ResNet-50 (referencia clasica) | no disponible en la info | imagen | no disponible en la info | Apache-2.0 (implementaciones) | amplia disponibilidad |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; las filas distintas de este modelo se incluyen solo como referencia de categoria y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; no es un detector, segmentador ni modelo generativo.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de la distribucion de ImageNet.
- Sesgos conocidos de ImageNet-21k/1k: sesgo hacia categorias occidentales, desbalance de clases y posibles sesgos demograficos en personas.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del codigo de timm y la del checkpoint son independientes y que la publicacion no concede derechos adicionales; no se registraron terminos de dataset en el onboarding.
- El formato MXQv7 es propietario de mobilint: la portabilidad a otros runtimes no esta garantizada sin reconvertir desde el checkpoint original de timm.
- No se documentan niveles de cuantizacion ni precision numerica (FP16/INT8), lo que dificulta estimar la perdida de precision en despliegues concretos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se dispone de informacion sobre latencia, throughput ni requisitos de memoria del runtime `aries-rb`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_s_in21k_ft_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/tf_efficientnetv2_s.in21k_ft_in1k/blob/ea9abc143ea2b9d8e1ec1de277bce02149b9cf0e/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_s_in21k_ft_in1k
