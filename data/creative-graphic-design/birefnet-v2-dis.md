# creative-graphic-design/birefnet-v2-dis

## Resumen

BiRefNet-V2 es un modelo de segmentación de imágenes orientado a la predicción de máscaras de primer plano (foreground masks) en tareas de *dichotomous image segmentation* (DIS). Esta ficha corresponde al paquete de conversión publicado por el usuario `creative-graphic-design` bajo el identificador `birefnet-v2-dis`, que adapta los checkpoints oficiales de BiRefNet-V2 al formato de la librería `transformers` de Hugging Face. El modelo original ha sido desarrollado por Zheng Peng y colaboradores, y el paquete incluye ocho checkpoints convertidos con distintos backbones DINOv3 (S+, B, L y H+).

La relevancia de este paquete es de tipo práctico: facilita el uso de BiRefNet-V2 mediante la API estándar de `transformers`, con un procesador compartido que aplica normalización de canales ImageNet, redimensiona la entrada a 1024×1024 por defecto y convierte los logits de salida en máscaras de probabilidad a resolución completa. El repositorio ocupa 10,2 GB y contiene tanto los pesos en formato `safetensors` como los ficheros de configuración necesarios para cargar cada checkpoint desde su subdirectorio en el Hub.

No se trata de un modelo de lenguaje: la etiqueta `en` de idioma es meramente administrativa y la propia model card indica que el idioma no aplica (NLP: not applicable). La licencia es `other`, concretamente la DINOv3 License, porque los pesos incorporan componentes derivados de DINOv3, lo que condiciona su redistribución y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (red de segmentación con backbone DINOv3; transformer de visión) |
| Parametros totales | no disponible (varía según el checkpoint: DINOv3-S+, B, L y H+) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×1024 por defecto) |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors`; se ha verificado paridad en CPU float32) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes; la etiqueta `en` es administrativa) |
| Licencia | `other` — DINOv3 License (el código upstream es MIT) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

BiRefNet-V2 es una red de segmentación de imágenes construida sobre un backbone DINOv3, un transformer de visión preentrenado por Meta. El paquete convierte los checkpoints oficiales al formato `transformers` y expone un procesador de imagen compartido (heredado del paquete `birefnet`) que realiza la normalización de canales ImageNet, el redimensionado a 1024×1024 y la restauración de la máscara a la resolución original. La salida del modelo es un mapa de logits de máscara a resolución completa, que el procesador transforma en máscaras de probabilidad.

Los checkpoints incluidos cubren varias tareas de segmentación: DIS5K (segmentación dicotómica), COD (camouflaged object detection) y las variantes HRSOD-DUTS, HRSOD-HU y HRSOD-DHU (high-resolution salient object detection). Los backbones disponibles son DINOv3-S+, DINOv3-B, DINOv3-L y DINOv3-H+, lo que permite elegir entre distintos compromisos de tamaño y precisión. El entrenamiento se realizó sobre el dataset DIS5K y otros conjuntos de la familia HRSOD; no se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de visión de este tipo). Como innovación técnica destacable, el paquete verifica la paridad de los pesos convertidos frente a la referencia original mediante una fixture de tres imágenes sintéticas de 1024×1024 en CPU float32.

## Capacidades

- Predicción de máscaras de primer plano (foreground masks) a partir de imágenes RGB.
- Segmentación dicotómica de imágenes (DIS) con salida a resolución completa.
- Segmentación de objetos camuflados (COD) mediante el checkpoint `cod_l`.
- Detección de objetos salientes en alta resolución (HRSOD-DUTS, HRSOD-HU, HRSOD-DHU).
- Procesamiento de imágenes a 1024×1024 con normalización ImageNet integrada.
- Conversión de logits a máscaras de probabilidad mediante el procesador `birefnet`.
- Carga directa desde el Hub mediante la API de `transformers`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta generación de texto, código, matemáticas ni capacidades multimodales de texto.

## Casos de uso

- **Recorte automático de imágenes para diseño gráfico:** el modelo genera una máscara de primer plano que puede usarse para separar el sujeto del fondo en flujos de composición y edición, aprovechando la salida a resolución completa.
- **Eliminación de fondos en catálogos de producto:** integrado en un pipeline de preprocesado, el checkpoint `dis5k_l` permite obtener máscaras de producto para su composición sobre fondos neutros, revisando la máscara antes de componer.
- **Detección de objetos camuflados en imágenes de vigilancia o biología:** el checkpoint `cod_l` está orientado a objetos que se confunden con el fondo, útil en tareas de inspección visual donde el contraste es bajo.
- **Segmentación de objetos salientes en imágenes de alta resolución:** los checkpoints `hrsod_*` permiten extraer regiones de interés en fotografías de gran tamaño, útil en pipelines de recorte y *thumbnails*.
- **Preprocesado para modelos downstream:** las máscaras generadas pueden alimentar modelos de edición, *inpainting* o clasificación que requieran separar primer plano y fondo.
- **Prototipado e investigación en segmentación:** el paquete facilita comparar variantes de backbone (S+, B, L, H+) dentro de la misma API de `transformers`, lo que simplifica la experimentación académica.
- **Automatización de flujos de diseño generativo:** integrado en herramientas de generación de imágenes, el modelo permite aislar sujetos antes de aplicar estilos o composiciones.

## Benchmarks y rendimiento

La model card declara un único resultado en el `model-index`, que no es una métrica de calidad de segmentación sino una verificación de paridad:

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Segmentación de máscara de primer plano | Tres imágenes RGB fijas de 1024×1024 (fixture de paridad en CPU High-RAM) | Vendor parity | tolerance-verified | No |

La model card indica que la paridad en CPU float32 frente a la referencia se verificó para el checkpoint DINOv3-L DIS5K sobre tres entradas sintéticas fijas, y que otros siete checkpoints también superaron la paridad en CPU float32 (con resultados detallados en el repositorio de reproducción). No se han publicado resultados de benchmarks de calidad (mIoU, F-measure, etc.) en la información disponible, y la ruta de autocast CUDA BF16 del upstream no ha sido verificada.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita; depende del checkpoint. Los backbones DINOv3-S+ y B son los más ligeros; DINOv3-L y H+ requieren más memoria. El repositorio completo ocupa 10,2 GB, pero cada checkpoint se carga por separado.
- **GPU recomendadas:** no especificadas en la información disponible. Por el tamaño de los backbones, se espera que DINOv3-S+ y B quepan en GPUs de consumo (RTX 3060/4070 en adelante), mientras que L y H+ probablemente requieran GPUs de mayor capacidad (RTX 4090, A100, H100).
- **Cabe en GPU de consumo:** probablemente sí para los checkpoints S+ y B; no confirmado para L y H+.
- **Opciones de despliegue:** carga mediante `transformers` (librería declarada); el paquete se instala desde el repositorio de GitHub con `pip install` de los subdirectorios `models/birefnet` y `models/birefnet-v2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2 (este paquete) | Segmentación de primer plano | DINOv3 (S+, B, L, H+) | 1024×1024 | DINOv3 License (código MIT) | Hugging Face (`creative-graphic-design/birefnet-v2-dis`) |
| BiRefNet-V2 original | Segmentación de primer plano | DINOv3 | 1024×1024 | DINOv3 License (código MIT) | Hugging Face (`ZhengPeng7/BiRefNet-V2-DIS5K`) |
| BiRefNet (v1) | Segmentación de primer plano | Swin Transformer | no disponible | MIT (según versión) | Hugging Face |
| SAM 2 | Segmentación promptable | ViT + memoria | no disponible | Apache 2.0 (según versión) | Meta / Hugging Face |

La comparativa con BiRefNet v1 y SAM 2 se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada. La diferencia principal de este paquete frente al original es el formato `transformers` y la inclusión de ocho checkpoints convertidos con verificación de paridad.

## Limitaciones y advertencias

- **Licencia restrictiva:** los pesos incorporan componentes DINOv3 y están sujetos a la DINOv3 License; la sección 1(b)(i) permite la redistribución solo bajo ese acuerdo con copia de la licencia. Revisar antes de uso comercial.
- **Licencias de los datasets de entrenamiento:** los conjuntos de entrenamiento tienen términos separados y el paquete no hace ninguna afirmación sobre su licencia.
- **Riesgo de alucinación de máscaras:** la salida no es una anotación *ground-truth* ni una garantía de rendimiento fuera del dominio DIS5K; revisar las máscaras en imágenes representativas antes de usarlas en producción.
- **Verificación limitada:** la paridad se comprobó en CPU float32 sobre tres imágenes sintéticas fijas; la ruta de autocast CUDA BF16 del upstream no ha sido verificada.
- **Sesgos:** no documentados en la información disponible; al ser un modelo de visión entrenado sobre datasets específicos, puede presentar sesgos hacia las categorías y dominios de esos conjuntos.
- **Limitaciones de dominio:** el rendimiento fuera de las tareas DIS5K, COD y HRSOD no está garantizado.
- **Sin capacidades de lenguaje:** no debe usarse para tareas de NLP, generación de texto ni razonamiento.
- **Estado del repositorio:** 0 descargas y 0 *likes* en el momento de la consulta; paquete reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/creative-graphic-design/birefnet-v2-dis
- Repositorio upstream BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2/tree/48156c6d3e6966f61755604aa681a423e2e68d49
- Paper BiRefNet-V2: https://arxiv.org/abs/2611.11272
- Pesos originales BiRefNet-V2-DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia del código upstream (MIT): https://github.com/ZhengPeng7/BiRefNet-V2/blob/48156c6d3e6966f61755604aa681a423e2e68d49/LICENSE
- Guía de reproducción y resultados: https://github.com/creative-graphic-design/design-generators/blob/main/models/birefnet-v2/REPRODUCING.md#results-and-limitations
- Repositorio de paquetes de conversión: https://github.com/creative-graphic-design/design-generators.git
