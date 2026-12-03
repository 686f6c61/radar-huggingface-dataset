# Comfy-Org/Pixal3D

## Resumen

Pixal3D es un modelo de generación de activos 3D a partir de imágenes, desarrollado originalmente por TencentARC y redistribuido por Comfy-Org en formato empaquetado para su uso directo en ComfyUI. El modelo base es TencentARC/Pixal3D, y esta versión de Comfy-Org incluye los pesos convertidos a `safetensors` y divididos en componentes compatibles con el ecosistema ComfyUI: el modelo de difusión, el codificador visual DINOv3 con upsampler NAF y los VAE de forma y textura de TRELLIS.2.

La relevancia de esta ficha radica en que se trata de una redistribución práctica de un modelo de reconstrucción y generación 3D, no de un modelo de lenguaje. El repositorio acumula más de 1,1 millones de descargas, lo que indica una adopción considerable dentro de la comunidad de generación 3D. La licencia MIT del empaquetado facilita su integración en flujos de trabajo comerciales, aunque el componente DINOv3 conserva su propia licencia específica.

El modelo opera en dos modos principales según los workflows publicados: conversión de imagen única a modelo 3D (en combinación con TRELLIS.2) y conversión de múltiples vistas a 3D. El repositorio tiene un tamaño de 36,4 GB, lo que refleja la presencia de múltiples variantes de pesos en `bf16` e `int8`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación 3D (single-file para ComfyUI) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | bf16, int8 (variantes `int8_convrot`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (empaquetado Comfy-Org); DINOv3 bajo DINOv3 License; NAF bajo Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se distribuye como un conjunto de componentes desacoplados en lugar de un único checkpoint monolítico. El pipeline combina un modelo de difusión principal (`pixal3d_bf16.safetensors` y su variante multivista `pixal3d_multiview_bf16.safetensors`), un codificador de imágenes DINOv3 ViT-L/16 preentrenado (procedente de `facebook/dinov3-vitl16-pretrain-lvd1689m`) fusionado con un upsampler NAF de valeoai, y dos VAE específicos de TRELLIS.2: uno para forma (`trellis_2_shape_vae_bf16.safetensors`) y otro para textura (`trellis_2_texture_vae_bf16.safetensors`).

La combinación de DINOv3 como extractor de características visuales con un upsampler NAF sugiere un enfoque de reconstrucción basado en representaciones densas de la imagen de entrada, mientras que los VAE de TRELLIS.2 indican que la generación 3D se estructura en dos etapas: primero la geometría (forma) y después la apariencia (textura). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de modelos 3D a partir de una única imagen de entrada (image-to-3D) en combinación con TRELLIS.2.
- Generación de modelos 3D a partir de múltiples vistas (multi-view-to-3D), lo que permite mayor fidelidad geométrica al disponer de información desde varios ángulos.
- Extracción de características visuales mediante DINOv3 ViT-L/16, un backbone de visión de propósito general.
- Generación separada de geometría (forma) y apariencia (textura) mediante VAE especializados.
- Integración nativa con ComfyUI mediante workflows predefinidos.
- Soporte de cuantización int8 para reducir requisitos de memoria.
- No se documentan capacidades de texto, código, matemáticas, tool calling, agentes ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: a partir de un concepto 2D o una foto de referencia, el modelo genera una malla con textura que sirve como base para iteración artística, reduciendo el tiempo inicial de modelado.
- Reconstrucción de objetos físicos para comercio electrónico: con varias fotos del producto (multi-view), se obtiene un modelo 3D navegable para visores web o configuradores, aprovechando el workflow multivista.
- Generación de contenido para escenas de realidad aumentada: el modelo produce activos 3D texturizados que pueden insertarse en entornos AR, usando la variante int8 para despliegue en hardware con memoria limitada.
- Digitalización de patrimonio o piezas únicas: la entrada multivista permite capturar objetos desde varios ángulos y reconstruir su geometría y textura para archivo digital.
- Iteración de diseño industrial: los diseñadores pueden convertir bocetos o renders en modelos 3D preliminares para evaluar volumetría y proporciones antes del modelado CAD definitivo.
- Automatización de pipelines de contenido 3D en ComfyUI: al estar empaquetado como nodos y workflows, se puede encadenar con otros modelos (por ejemplo, TRELLIS.2) para generar lotes de activos de forma programática.
- Docencia y experimentación en generación 3D: la licencia MIT del empaquetado y la disponibilidad de variantes bf16/int8 facilitan su uso en entornos académicos y de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 36,4 GB e incluye variantes bf16 e int8; la variante int8 reduce aproximadamente a la mitad el peso de los pesos de difusión respecto a bf16, pero no se especifica el pico de VRAM en inferencia.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los componentes (modelo de difusión + DINOv3 ViT-L + dos VAE), es previsible que requiera GPU con memoria considerable, pero no se confirma.
- ¿Cabe en GPU consumer? No confirmado. La existencia de variantes int8 sugiere orientación a hardware con memoria limitada, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI (soporte nativo mediante los workflows publicados). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pixal3D (Comfy-Org) | Difusión 3D (image-to-3D y multi-view-to-3D) | Imagen única o múltiples vistas | MIT (empaquetado) | Hugging Face, ComfyUI |
| TRELLIS.2 | Generación 3D (usado como componente VAE en este pipeline) | Imagen | no disponible en esta ficha | Integrado en el workflow |
| TencentARC/Pixal3D (original) | Modelo base de Pixal3D | Imagen / multivista | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier expectativa en ese sentido es incorrecta.
- La calidad de la reconstrucción 3D depende fuertemente de la calidad y cobertura de las imágenes de entrada; el modo multivista mitiga parcialmente este problema.
- La licencia MIT del empaquetado no cubre necesariamente todos los componentes: DINOv3 está bajo la DINOv3 License de Meta y NAF bajo Apache-2.0, por lo que el uso comercial debe revisar cada licencia por separado.
- No se documentan sesgos, tasas de alucinación geométrica ni límites de idioma en la información disponible.
- El tamaño del repositorio (36,4 GB) implica requisitos de almacenamiento y transferencia considerables.
- No hay información sobre estabilidad en producción, latencia ni límites de resolución de entrada.
- La fecha de creación del repositorio (2026-06-30) y su actualización (2026-11-29) indican un proyecto reciente; conviene verificar la evolución de la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/Pixal3D
- Modelo base original: https://huggingface.co/TencentARC/Pixal3D
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- NAF (valeoai): https://github.com/valeoai/NAF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Workflow image-to-model (Pixal3D + TRELLIS.2): https://github.com/Comfy-Org/workflow_templates/blob/main/templates/3d_pixal3d_trellis2_image_to_model.json
- Workflow multi-view-to-3D: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/3d_pixal3d_multi_views.json
