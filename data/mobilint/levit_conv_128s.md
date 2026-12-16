# mobilint/LeViT_Conv_128S

## Resumen

LeViT_Conv_128S es una versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes LeViT-Conv-128S, publicado por Mobilint en Hugging Face. El modelo original procede de la librería `timm` de Hugging Face (`timm/levit_conv_128s.fb_dist_in1k`), una variante de la familia LeViT (Vision Transformer eficiente con convoluciones híbridas) entrenada con destilación sobre ImageNet-1k.

Mobilint redistribuye este modelo como artefacto compilado para su toolchain y sus aceleradores (referenciados como `aries-rb`), con el objetivo de ofrecer un clasificador de imágenes ligero y listo para desplegar en hardware de borde. El repositorio ocupa aproximadamente 0,1 GB y el binario MXQ pesa 12.209.414 bytes.

La relevancia actual reside en su carácter de modelo de visión compacto y cuantizado, con una precisión top-1 de 0,75828 sobre las 50.000 imágenes de validación de ImageNet y una retención del 99,09 % respecto al modelo de referencia, lo que lo hace útil para tareas de clasificación en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT-Conv (Vision Transformer híbrido con convoluciones), variante 128S |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7), empaquetado para toolchain de Mobilint; el modelo base en timm usa PyTorch/safetensors |

## Arquitectura y entrenamiento

LeViT-Conv-128S pertenece a la familia LeViT, una arquitectura de Vision Transformer diseñada para ser eficiente en inferencia. Combina capas convolucionales en las etapas iniciales (de ahí el sufijo "Conv") con bloques de atención tipo transformer, reduciendo el coste computacional frente a ViT estándar. La variante 128S indica un tamaño pequeño dentro de la familia, con 128 canales en la etapa de mayor resolución.

El modelo base `levit_conv_128s.fb_dist_in1k` fue entrenado por Meta/Facebook (prefijo `fb`) mediante destilación sobre ImageNet-1k, un esquema en el que un modelo profesor guía el entrenamiento del estudiante para mejorar la precisión. No se dispone de información detallada sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, ya que se trata de un modelo de visión supervisado.

La versión publicada por Mobilint aplica una cuantización en formato MXQv7 y compilación para su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet.
- Inferencia optimizada para aceleradores de Mobilint (aries-rb) mediante el formato MXQ.
- Ejecución en varios modos de compilación (single, multi, global4, global8) según el esquema de paralelismo o agrupación del hardware.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No tiene capacidades multilingües (no procesa lenguaje).
- No incluye modo de razonamiento (thinking) ni procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con 12,2 MB en formato MXQ, puede desplegarse en hardware embebido con memoria limitada para etiquetar imágenes en tiempo real (por ejemplo, cámaras de vigilancia o inspección industrial).
- Filtrado y organización automática de catálogos de imágenes: útil para pipelines que necesitan categorizar grandes volúmenes de imágenes en las 1.000 clases de ImageNet sin depender de la nube.
- Preprocesado en sistemas de visión por computador: como extractor de etiquetas previo a etapas más complejas (detección, segmentación) en aplicaciones de robótica o automatización.
- Validación de calidad en líneas de producción: clasificación de productos o defectos visuales en entornos industriales donde se requiere baja latencia y bajo consumo.
- Prototipado rápido en investigación: al estar disponible en `timm` y en formato MXQ, permite comparar el rendimiento cuantizado frente al modelo original en experimentos de eficiencia.
- Sistemas de moderación de contenido visual: clasificación preliminar de imágenes para detectar categorías relevantes antes de aplicar filtros más específicos.
- Benchmarking de aceleradores Mobilint: el modelo sirve como referencia de precisión (top-1 0,75828) para evaluar la toolchain y el hardware aries-rb.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,75828 | Release check 1.5.1, run `20261205T101938Z-4e23a543` |
| ImageNet (val) | Retencion top-1 | 99,0879 % | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-5, throughput o latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el binario MXQ ocupa 12.209.414 bytes (aproximadamente 12,2 MB), por lo que el modelo es muy ligero y cabe en memoria de dispositivos embebidos.
- GPU recomendadas: el modelo está compilado para aceleradores de Mobilint (aries-rb); no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: no disponible; al ser un modelo de 12,2 MB en MXQ, es previsible que quepa en cualquier GPU consumer, pero no hay datos oficiales.
- Opciones de despliegue: toolchain de Mobilint con librería `mobilint`; el modelo base puede ejecutarse con `timm`/PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeViT_Conv_128S (Mobilint, MXQ) | no disponible | no aplica | Top-1 0,75828 en ImageNet | Apache 2.0 | Hugging Face (mobilint) |
| timm/levit_conv_128s.fb_dist_in1k | no disponible | no aplica | no disponible en la informacion | Apache 2.0 (según timm) | Hugging Face (timm) |
| Otras variantes LeViT (p. ej. 128, 256, 384) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la información proporcionada solo cubre el modelo base y su versión cuantizada.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes limitado a las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en imágenes ambiguas o fuera de distribución.
- No procesa texto ni lenguaje, por lo que no tiene sesgos lingüísticos, pero sí puede heredar sesgos visuales del dataset ImageNet.
- La licencia Apache 2.0 permite uso comercial, pero la versión MXQ depende de la toolchain y el hardware de Mobilint; verificar compatibilidad antes de desplegar.
- El formato MXQv7 es propietario y no es directamente portable a otros runtimes; para uso fuera de Mobilint conviene emplear el modelo base en `timm`.
- El repositorio tiene muy pocas descargas (6) y 0 likes, lo que indica escasa validación comunitaria; conviene reproducir la evaluación antes de usarlo en producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_Conv_128S
- Modelo base en timm: https://huggingface.co/timm/levit_conv_128s.fb_dist_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_Conv_128S
- Organización Mobilint en GitHub: https://github.com/mobilint
