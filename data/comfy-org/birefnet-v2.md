# Comfy-Org/BiRefNet-v2

## Resumen

BiRefNet v2 es un modelo de segmentación de imágenes orientado a la generación de máscaras y a la eliminación de fondos (background removal). El modelo original fue desarrollado por ZhengPeng7 y esta versión concreta es un reempaquetado realizado por Comfy-Org para su uso directo dentro de ComfyUI. Resuelve el problema de separar el sujeto u objeto de interés del fondo en imágenes, con especial énfasis en la preservación de detalles finos como pelo, cables y estructuras delgadas.

La familia BiRefNet v2 incluye varias variantes especializadas según el tipo de tarea: una versión general entrenada sobre DIS5K, una versión lite más rápida, una versión para objetos camuflados (COD) y una versión para sujetos principales en imágenes de alta resolución (HRSOD). Los archivos se distribuyen en formato safetensors con precisión bf16 y un tamaño total de repositorio de 1,9 GB.

Es relevante ahora porque ofrece una integración lista para usar en ComfyUI, el entorno de generación visual modular más extendido, lo que permite incorporar segmentación de alta calidad en pipelines de edición de imagen sin necesidad de convertir pesos ni adaptar arquitecturas. La licencia deriva de DINOv3, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imágenes basado en el linaje BiRefNet; detalles de backbone no especificados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | bf16 (único formato publicado en este repositorio) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna (tipo de backbone, mecanismos de atención, número de capas o parámetros). El modelo pertenece a la familia BiRefNet, especializada en segmentación de imagen de alta fidelidad, y esta versión v2 se distribuye en cuatro variantes entrenadas sobre conjuntos de datos distintos: DIS5K (segmentación genérica de alta calidad), COD (objetos camuflados), HRSOD (sujeto principal en alta resolución) y una variante lite de DIS5K.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a modelos de segmentación). Tampoco se detallan innovaciones técnicas concretas más allá de la especialización por dominio de cada checkpoint.

## Capacidades

- Generación de máscaras de segmentación a partir de imágenes, con preservación de detalles finos (pelo, cables, estructuras delgadas) en la variante DIS5K.
- Eliminación de fondos de alta calidad para flujos de edición de imagen.
- Detección y segmentación de objetos que se camuflan con el entorno (variante COD).
- Extracción del sujeto principal en fotografías de alta resolución (variante HRSOD).
- Variante lite con aproximadamente el doble de velocidad y ligera pérdida de precisión para casos donde prima el rendimiento.
- Integración nativa con ComfyUI mediante carga directa de archivos safetensors en el directorio `models/background_removal/`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, al tratarse de un modelo de visión.

## Casos de uso

- Eliminación de fondos en producción fotográfica: usar `birefnet_v2_dis5k_bf16.safetensors` para recortar retratos y productos conservando el detalle del pelo y bordes finos, adecuado para catálogos de e-commerce.
- Edición y composición en ComfyUI: cargar el modelo en el nodo de background removal para generar máscaras alfa que alimenten pipelines de inpainting o composición con modelos de difusión.
- Segmentación de fauna camuflada: emplear la variante COD para localizar animales u objetos que se mimetizan con el entorno en imágenes de naturaleza o vigilancia.
- Recorte de sujeto en fotografía de alta resolución: usar la variante HRSOD para extraer el sujeto principal en imágenes de gran tamaño sin perder calidad en los bordes.
- Procesamiento por lotes con requisitos de latencia: desplegar la variante lite DIS5K cuando se necesita procesar grandes volúmenes de imágenes con aproximadamente la mitad de tiempo de inferencia.
- Automatización de flujos de diseño gráfico: integrar el modelo en scripts que generen máscaras automáticamente para sustituir fondos en plantillas de marketing.
- Preprocesado para otros modelos de visión: generar máscaras que aíslen regiones de interés antes de pasarlas a modelos de clasificación o difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1,9 GB y cada archivo individual es una fracción de ese tamaño, por lo que la inferencia en bf16 debería caber con holgura en GPUs de consumo.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño de los pesos, GPUs consumer como RTX 3060, 4070 o 4090 deberían ser suficientes para inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de los checkpoints en bf16, aunque no se confirma en la documentación.
- Opciones de despliegue: ComfyUI (soporte nativo mediante el directorio `models/background_removal/`); otros entornos como vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: la variante lite se describe como aproximadamente 2 veces más rápida que la general, sin cifras absolutas publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Variantes | Formato | Licencia | Integración ComfyUI |
|---|---|---|---|---|---|
| BiRefNet v2 (Comfy-Org) | Segmentación / background removal | DIS5K, lite, COD, HRSOD | safetensors bf16 | dinov3-license | Nativa |
| BiRefNet v2 (ZhengPeng7) | Segmentación / background removal | DIS5K, COD, HRSOD, lite | no disponible en esta ficha | no disponible | No especificada |
| Otros modelos de segmentación (SAM, etc.) | Segmentación general | no disponible | no disponible | no disponible | Parcial |

No se dispone de datos comparativos de rendimiento entre BiRefNet v2 y alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia dinov3-license impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Cada variante está especializada en un dominio concreto; usar el checkpoint inadecuado (por ejemplo, COD para retratos) puede degradar la calidad de la máscara.
- La variante lite sacrifica precisión a cambio de velocidad, lo que puede ser inadecuado para aplicaciones que exigen bordes perfectos.
- No se documentan sesgos específicos, pero como modelo de segmentación puede fallar en imágenes con iluminación extrema, oclusiones complejas o fondos de similar color al sujeto.
- No hay información sobre el comportamiento en imágenes de dominios muy alejados de los datasets de entrenamiento (DIS5K, COD, HRSOD).
- El repositorio está pensado para ComfyUI; su uso fuera de ese entorno requiere verificar la compatibilidad de los pesos.
- No se especifican requisitos mínimos de hardware ni límites de resolución de entrada en la documentación disponible.

## Enlaces

- Repositorio Hugging Face (Comfy-Org): https://huggingface.co/Comfy-Org/BiRefNet-v2
- Modelo original DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Modelo original COD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Modelo original HRSOD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Modelo original lite DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
