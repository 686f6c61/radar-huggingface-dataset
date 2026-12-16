# mobilint/CoAtNet_2_RW_224

## Resumen

CoAtNet_2_RW_224 es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes CoAtNet_2_RW_224, publicado por Mobilint bajo licencia Apache 2.0. El modelo original procede de la librería `timm` (PyTorch Image Models) de Hugging Face, concretamente del checkpoint `timm/coatnet_2_rw_224.sw_in12k_ft_in1k`, y esta variante ha sido compilada para el runtime `aries-rb` de Mobilint, orientado a aceleradores de inferencia propietarios.

El modelo resuelve tareas de clasificación de imágenes a resolución 224x224 y alcanza un top-1 accuracy de 0,8644 sobre las 50.000 muestras de validación de ImageNet, según la verificación de release 1.5.1 con toolchain `2ce0bc8a4676`. La retención de precisión frente al modelo original es del 99,8475 %, lo que indica una degradación mínima tras la cuantización.

Su relevancia radica en que permite desplegar un backbone CoAtNet ya entrenado en un formato optimizado para hardware específico, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que facilita integrarlo en pipelines de visión por computador en producción sin necesidad de reentrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrido convolucional + atención) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 224x224) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint) |
| Idiomas soportados | no disponible (tarea de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7), tamaño 116.083.714 bytes |
| Modelo base | timm/coatnet_2_rw_224.sw_in12k_ft_in1k |
| Pipeline | image-classification |
| Modos de ejecución soportados | single, multi, global4, global8 |
| SHA-256 | 2e97deda22706679049c24211623101d1a82ec4b54ce57f572970e72fd8ada4d |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que combina bloques convolucionales con bloques de atención, diseñada para aprovechar la eficiencia inductiva de las convoluciones en las primeras etapas y la capacidad de modelado global de la self-attention en las etapas profundas. La variante `RW_224` corresponde a una resolución de entrada de 224x224 y a una configuración de pesos preentrenados con el esquema `sw_in12k_ft_in1k`: preentrenamiento en ImageNet-12k seguido de fine-tuning en ImageNet-1k.

No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un modelo de visión supervisado y la model card no documenta el proceso de entrenamiento. La contribución técnica de esta ficha es la cuantización a MXQv7 y la compilación para el runtime `aries-rb`, con una retención del 99,85 % en top-1 accuracy respecto al modelo base.

## Capacidades

- Clasificación de imágenes a 224x224 en las 1.000 clases de ImageNet.
- Inferencia optimizada para el runtime `aries-rb` de Mobilint en formato MXQv7.
- Soporte de cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o agregación en el acelerador.
- Extracción de características visuales (al ser un backbone CoAtNet, puede emplearse como feature extractor si el runtime lo permite).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es un modelo exclusivamente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías con un top-1 de 0,8644, adecuado para sistemas de moderación de contenido o etiquetado masivo en el runtime `aries-rb`.
- Filtrado y organización de catálogos visuales: integrado en un pipeline de ingesta, permite clasificar productos o activos digitales por categoría antes de almacenarlos.
- Detección de contenido no deseado en plataformas: al clasificar en categorías de ImageNet, puede actuar como primera capa de triaje para derivar imágenes sospechosas a revisión humana.
- Extracción de features para búsqueda visual: el backbone CoAtNet puede emplearse para generar embeddings que alimenten un índice de similitud visual, siempre que el runtime exponga la salida intermedia.
- Prototipado en edge con aceleradores Mobilint: el formato MXQv7 y los modos `global4`/`global8` permiten evaluar despliegues en hardware específico con requisitos de memoria reducidos.
- Benchmarking de cuantización: sirve como referencia para medir la pérdida de precisión de MXQv7 frente al checkpoint original de `timm` en tareas de clasificación.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,8644 |
| Retención frente al modelo base | Top-1 accuracy | 99,8475 % |

Datos obtenidos de la verificación de release 1.5.1, run `20261205T091501Z-7921ca32`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero MXQ ocupa 116.083.714 bytes (aproximadamente 111 MB), por lo que la huella en memoria es reducida; no se especifica el consumo exacto en VRAM.
- GPU recomendadas: el modelo está compilado para el runtime `aries-rb` de Mobilint, orientado a aceleradores propietarios; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU consumer: no disponible; la ejecución depende del runtime `aries-rb`.
- Opciones de despliegue: runtime `mobilint` / `aries-rb` con formato MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/CoAtNet_2_RW_224 | no disponible | 224x224 | Top-1 ImageNet 0,8644 | Apache 2.0 | Hugging Face (MXQv7) |
| timm/coatnet_2_rw_224.sw_in12k_ft_in1k | no disponible | 224x224 | no disponible en la información | Apache 2.0 | Hugging Face (PyTorch) |
| Otras variantes CoAtNet de timm | no disponible | 224x224 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otras familias (por ejemplo, ConvNeXt o ViT) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a clasificación en las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- La cuantización MXQv7 introduce una pérdida de precisión del 0,15 % en top-1 accuracy respecto al modelo base; en dominios distintos de ImageNet la degradación podría ser mayor.
- El formato MXQv7 y el runtime `aries-rb` son propietarios de Mobilint, lo que limita la portabilidad a otros entornos de ejecución.
- No se documentan sesgos específicos, pero al estar entrenado sobre ImageNet hereda los sesgos de dicho dataset.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime `aries-rb` y del modelo base `timm`.
- El repositorio tiene solo 15 descargas y 0 likes, por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CoAtNet_2_RW_224
- Modelo base en timm: https://huggingface.co/timm/coatnet_2_rw_224.sw_in12k_ft_in1k
- Repositorio de referencia Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CoAtNet_2_RW_224
- PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
