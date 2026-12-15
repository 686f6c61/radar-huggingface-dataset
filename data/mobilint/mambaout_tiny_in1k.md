# mobilint/mambaout_tiny_in1k

## Resumen

`mobilint/mambaout_tiny_in1k` es una reproducción empaquetada del modelo de clasificación de imágenes MambaOut-Tiny entrenado sobre ImageNet-1k, publicada por Mobilint en formato MXQv7 (el formato propietario de la compañía para su plataforma de aceleración Aries-RB) y distribuida a través de Hugging Face con la librería `mobilint`. No se trata de un modelo de lenguaje, sino de un backbone de visión de tipo convolutional/transformer híbrido derivado del repositorio `pytorch-image-models` (timm) de Hugging Face, que Mobilint recompila y valida contra su toolchain para su uso en inferencia sobre hardware propio.

El interés de esta ficha es doble: por un lado, documenta una variante de MambaOut, una familia de arquitecturas que revisan críticamente el uso de módulos de espacio de estados (SSM) en visión y concluyen que, para clasificación de imágenes, los bloques de atención con gating resultan innecesarios frente a convoluciones y atención estándar; por otro, muestra el flujo de publicación de Mobilint, que acompaña cada checkpoint con un JSON de verificación de release, hashes SHA-256 y métricas reproducidas sobre el conjunto de validación completo de ImageNet (50 000 muestras).

El modelo reporta una precisión top-1 de 0,83378 en ImageNet (protocolo `imagenet/imagenet-top1@1`, evaluación sobre `imagenet/val/all-50000`) y una retención del 99,90 % respecto al checkpoint de referencia. El artefacto publicado ocupa 30 018 813 bytes y se ofrece en modos de compilación `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (familia timm, bloque con gating tipo Mamba/atención; variante tiny) |
| Parametros totales | no disponible (el repo pesa 0,0 GB y el artefacto MXQ 30 018 813 bytes; no se declara el recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el upstream de timm usa safetensors/PyTorch |
| Tarea (pipeline) | image-classification |
| Conjunto de entrenamiento | ImageNet-1k (según la model card) |
| Modos de compilación soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `3ceaddb8d700716f601053c79ed5e702b98018be739333c31a9a6aa3d1f7e5f3` |
| Tamano del artefacto | 30 018 813 bytes |
| Libreria | `mobilint` |
| Hardware objetivo | Aries-RB (plataforma de Mobilint) |

## Arquitectura y entrenamiento

MambaOut es una familia de modelos de visión propuesta para evaluar hasta qué punto los módulos de espacio de estados (SSM) aportan ventajas reales en tareas de reconocimiento visual. La conclusión de sus autores es que, en clasificación de imágenes, los bloques de tipo Mamba no superan a alternativas más simples basadas en convoluciones y atención con gating, por lo que la arquitectura resultante elimina los componentes SSM y conserva un diseño de bloques con gating y atención. La variante `tiny` corresponde al escalón más pequeño de la familia y se distribuye originalmente a través de `timm` (`timm/mambaout_tiny.in1k`).

El entrenamiento se realizó sobre ImageNet-1k, según declara la model card. No se especifican en la información disponible el número de épocas, el esquema de aumento de datos, la resolución de entrada ni si hubo fases de preentrenamiento adicionales. Tampoco se documenta el uso de técnicas de destilación o recorte de modelo. El artefacto publicado por Mobilint no es un checkpoint de entrenamiento en sentido estricto, sino una compilación del checkpoint de timm al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-f7a0650a`), con verificación de precisión sobre las 50 000 imágenes de validación de ImageNet.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Extracción de características visuales (backbone) para tareas downstream, siempre que se use el checkpoint original de timm o se recompile.
- Inferencia compilada para la plataforma Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge) sobre hardware Aries-RB: el artefacto MXQv7 está compilado específicamente para esa plataforma, por lo que se usaría como clasificador de 1 000 clases en dispositivos con acelerador Mobilint, con los modos `global4`/`global8` para ajustar el reparto de cómputo.
- Filtrado y etiquetado automático de catálogos de imágenes: con una precisión top-1 de 0,83378 sobre ImageNet, el modelo sirve para preetiquetar lotes de imágenes en pipelines de anotación, dejando la revisión humana para los casos de baja confianza.
- Backbone para transferencia de aprendizaje: al proceder de timm, el checkpoint original `timm/mambaout_tiny.in1k` puede usarse como extractor de características congelado y añadir una cabeza lineal para tareas de clasificación específicas de dominio.
- Detección de contenido no deseado en flujos de subida: integrado como primer filtro en un servicio de moderación de imágenes, clasificando categorías amplias antes de pasar a modelos más costosos.
- Validación de pipelines de compilación: el JSON de release check incluido permite usar el modelo como caso de prueba de regresión en el toolchain de Mobilint, comparando la precisión top-1 obtenida (0,83378) y la retención (99,90 %) frente a ejecuciones anteriores.
- Benchmark de referencia en investigación sobre arquitecturas de visión: al ser una variante tiny de MambaOut, sirve para reproducir comparativas entre bloques SSM, convolucionales y de atención en ImageNet-1k con un coste computacional bajo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo / conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,83378 | `imagenet/imagenet-top1@1`, `imagenet/val/all-50000` (50 000 muestras) |
| ImageNet-1k | retencion top-1 | 99,9041 % | respecto al checkpoint de referencia |
| ImageNet-1k | top-5 accuracy | no disponible | no reportado en la informacion |

Los datos proceden del release check 1.5.1 de Mobilint (run `20261205T111608Z-f7a0650a`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados comparativos frente a otros modelos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 30 018 813 bytes (aproximadamente 28,6 MiB), lo que sugiere un modelo muy pequeño, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para la plataforma Aries-RB de Mobilint, no para GPU convencionales; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para el artefacto MXQ. El checkpoint original de timm, por su tamaño (variante tiny), es apto para GPU de consumo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: runtime de Mobilint (`mobilint`, plataforma Aries-RB) para el artefacto MXQv7; para el checkpoint original, `timm` sobre PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mambaout_tiny_in1k` (este) | no disponible | imagen (resolución no disponible) | top-1 0,83378 en ImageNet-1k | Apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| `timm/mambaout_tiny.in1k` | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos PyTorch/safetensors |
| Otras variantes de MambaOut (small, base, large) | no disponible | imagen | no disponible | Apache-2.0 | timm / Hugging Face |
| Otros clasificadores tiny de timm (p. ej. ResNet, DeiT tiny) | no disponible | imagen | no disponible | Apache-2.0 en su mayoría | timm / Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; las filas distintas de la primera se incluyen solo como referencia de categoría y sus cifras figuran como no disponibles.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1 000 clases de ImageNet; no genera texto ni responde a instrucciones.
- La precisión top-1 de 0,83378 implica un 16,6 % de errores top-1 sobre ImageNet-1k; en dominios distintos al de entrenamiento el rendimiento puede degradarse de forma notable.
- No se documentan sesgos conocidos ni la composición demográfica del conjunto de entrenamiento (ImageNet-1k), por lo que no puede evaluarse su comportamiento diferencial por subgrupos.
- El artefacto distribuido está en formato MXQv7 y compilado para Aries-RB; no es directamente ejecutable en GPU convencionales sin recompilación o sin acudir al checkpoint original de timm.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales y que la licencia upstream de timm sigue siendo aplicable; no se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k), lo que conviene revisar antes de un despliegue comercial.
- No se dispone de información sobre calibración de cuantización, precisión en modo `global4`/`global8` frente a `single`, ni sobre latencia real en hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB pese a existir un artefacto de 30 MB: conviene verificar la integridad del paquete antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/mambaout_tiny_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/mambaout_tiny.in1k/blob/d080941663a60c42d015ecf8d8fad86d12694208/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_tiny_in1k
