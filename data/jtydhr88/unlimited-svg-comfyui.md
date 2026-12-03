# jtydhr88/Unlimited-SVG-ComfyUI

## Resumen

Unlimited-SVG es un modelo de Baidu que convierte imágenes en gráficos vectoriales SVG estructurados y editables. Esta ficha describe el repositorio `jtydhr88/Unlimited-SVG-ComfyUI`, un reempaquetado del modelo original `baidu/Unlimited-SVG` en un único archivo `safetensors` (6,7 GB, bf16) pensado para integrarse en ComfyUI mediante el paquete de nodos ComfyUI-UnlimitedSVG del mismo autor. No se trata de un modelo nuevo ni de un fine-tuning con datos adicionales: los pesos son los originales y solo se ha reorganizado su disposición para que encajen en las capas nativas de ComfyUI (pesos de expertos apilados y proyecciones de atención separadas).

La relevancia de este repositorio es práctica: elimina la fricción de integrar un modelo de vectorización en un flujo de ComfyUI, permitiendo encadenar carga de modelo, conversión de imagen a SVG y guardado del resultado como nodos de un grafo visual. El pipeline declarado es `image-text-to-text`, lo que sugiere una arquitectura multimodal que procesa la imagen y genera una secuencia textual correspondiente al código SVG.

La información pública disponible sobre el modelo original es escasa en esta ficha: no se detallan parámetros, longitud de contexto ni datos de entrenamiento. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta y fue creado el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal `baidu/Unlimited-SVG`, pipeline `image-text-to-text`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único formato distribuido en este repo); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo original de Baidu) |
| Formato de pesos | `safetensors` (`unlimited_svg.safetensors`, 6,7 GB, bf16) con tokenizer incluido |
| Tamano del repositorio | 6,7 GB |
| Modelo base | `baidu/Unlimited-SVG` |
| Pipeline | `image-text-to-text` |
| Autor del reempaquetado | jtydhr88 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original en los datos proporcionados. El pipeline declarado (`image-text-to-text`) y la tarea (imagen a SVG) apuntan a un modelo multimodal que codifica la imagen de entrada y genera como salida una secuencia de texto que representa el documento SVG. La mención en la model card a "stacked expert weights" (pesos de expertos apilados) en el proceso de conversión sugiere la presencia de capas de mezcla de expertos (MoE) en la arquitectura original, aunque no se confirma ni el número de expertos ni los parámetros activos.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El repositorio de este fichero no entrena nada: únicamente reorganiza los pesos originales mediante el script `scripts/convert_weights.py` del paquete de nodos ComfyUI-UnlimitedSVG para adaptarlos a las capas nativas de ComfyUI (proyecciones de atención separadas y pesos de expertos apilados).

## Capacidades

- Conversión de imagen a SVG: transforma una imagen de entrada en un gráfico vectorial estructurado y editable.
- Generación de código SVG como salida textual, lo que permite post-procesado, edición y versionado del resultado.
- Integración nativa en ComfyUI como nodos de un grafo (`Load Unlimited SVG Model` → `Image to SVG (Unlimited SVG)` → `Save SVG`).
- Capacidad multimodal de entrada (imagen) y salida textual (pipeline `image-text-to-text`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modos de "thinking".
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: a partir de un PNG o JPG de un logotipo, el modelo genera un SVG editable que puede ajustarse en Illustrator, Inkscape o Figma sin perder calidad al escalar.
- Digitalización de ilustraciones e iconos: conversión por lotes dentro de un grafo de ComfyUI para producir sets de iconos vectoriales a partir de bocetos o imágenes rasterizadas.
- Preparación de assets para web y aplicaciones: generación de SVG ligeros y escalables para interfaces, reduciendo el peso frente a imágenes raster y mejorando la nitidez en pantallas de alta densidad.
- Flujos de diseño asistido: integración en un pipeline de ComfyUI donde la imagen se genera primero con un modelo de difusión y se vectoriza después en el mismo grafo, sin salir del entorno.
- Restauración y reedición de material gráfico antiguo: vectorización de escaneos o imágenes de baja resolución para obtener versiones escalables y editables.
- Automatización de producción gráfica: procesamiento por lotes de imágenes a SVG dentro de un pipeline de ComfyUI para equipos de diseño que necesitan formatos vectoriales de forma sistemática.
- Prototipado rápido en investigación: evaluación de la calidad de vectorización de un modelo de Baidu sobre dominios concretos (mapas, diagramas, ilustraciones) usando los nodos de ComfyUI como interfaz de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El archivo de pesos ocupa 6,7 GB en bf16; la VRAM necesaria para inferencia será superior a esa cifra, ya que hay que sumar activaciones, buffers de atención y el codificador de imagen. No se dispone de una estimación oficial.
- GPU recomendadas: no disponible. Por el tamaño del archivo, una GPU con 16 GB o más de VRAM (RTX 4090, A100, H100) es un punto de partida razonable, pero no está confirmado por el autor.
- Compatibilidad con GPU de consumo: probable en tarjetas con al menos 16-24 GB de VRAM; no confirmado.
- Opciones de despliegue: ComfyUI con el paquete ComfyUI-UnlimitedSVG (vía recomendada por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en los datos proporcionados. La categoría (vectorización imagen a SVG) incluye aproximaciones basadas en modelos multimodales y herramientas de trazado vectorial, pero no se han facilitado datos de rendimiento, parámetros ni contexto de alternativas concretas, por lo que no es posible establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unlimited-SVG (Baidu) | no disponible | no disponible | MIT | Hugging Face (`baidu/Unlimited-SVG`) |
| Unlimited-SVG-ComfyUI (este repo) | no disponible | no disponible | MIT | Hugging Face (`jtydhr88/Unlimited-SVG-ComfyUI`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son idénticos a `baidu/Unlimited-SVG`; el valor añadido es únicamente el reempaquetado para ComfyUI.
- Información técnica muy limitada: no se publican parámetros, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad antes de desplegarlo.
- Calidad de vectorización no verificada: no hay métricas publicadas sobre fidelidad del SVG generado, número de nodos/paths ni editabilidad del resultado.
- Riesgo de alucinación visual: como modelo generativo, puede producir geometrías o colores que no correspondan exactamente a la imagen de entrada.
- Idiomas soportados no documentados; la salida es código SVG, por lo que el impacto lingüístico es limitado.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original de Baidu.
- Dependencia del paquete de nodos `ComfyUI-UnlimitedSVG`: la integración requiere instalar nodos personalizados en `ComfyUI/custom_nodes`.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria amplia.
- El formato de pesos es específico para ComfyUI (layout reorganizado); no es directamente intercambiable con otros runtimes sin reconversión.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/jtydhr88/Unlimited-SVG-ComfyUI
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-SVG
- Paquete de nodos ComfyUI: https://github.com/jtydhr88/ComfyUI-UnlimitedSVG
- README en chino: https://huggingface.co/jtydhr88/Unlimited-SVG-ComfyUI/blob/main/README.zh-CN.md
- Script de conversión de pesos: `scripts/convert_weights.py` dentro del repositorio de nodos
