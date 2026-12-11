# Comfy-Org/BiRefNet-v2

## Resumen

BiRefNet v2 es un modelo de segmentación de imágenes orientado a la generación de máscaras (mask-generation) y a la eliminación de fondos (background removal). Esta ficha concreta, publicada por Comfy-Org, no es el modelo original sino un reempaquetado de los pesos de BiRefNet-V2 en formato single-file para su uso directo en ComfyUI. El modelo original lo desarrolla ZhengPeng7, y esta versión redistribuye cuatro variantes afinadas sobre distintos conjuntos de datos (DIS5K, COD, HRSOD y una variante lite).

El modelo resuelve el problema de separar el sujeto del fondo con alta precisión en detalles finos como pelo, cables o estructuras delgadas, así como la detección de objetos camuflados y el recorte del sujeto principal en fotografías de alta resolución. Es relevante para pipelines de edición de imagen, generación aumentada por recuperación y flujos de trabajo de diseño gráfico dentro de ComfyUI.

Los pesos se distribuyen en bfloat16 en archivos safetensors de aproximadamente 1,9 GB en total para el repositorio. La licencia declarada es la dinov3-license de Meta, lo que condiciona el uso comercial. La información disponible no detalla el número de parámetros ni la arquitectura interna más allá de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BiRefNet-V2; sin detalle en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | bfloat16 (única precisión publicada en este repo) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna (tipo de backbone, mecanismo de atención, resolución de entrada o estrategia de entrenamiento) del modelo BiRefNet-V2. Lo que sí se conoce es que el repositorio reempaqueta cuatro variantes procedentes de modelos base distintos, cada una afinada para una tarea específica de segmentación:

- `birefnet_v2_dis5k_bf16.safetensors`: afinado sobre DIS5K, orientado a eliminación de fondo general con preservación de detalle fino.
- `birefnet_v2_lite_dis5k_bf16.safetensors`: variante lite sobre DIS5K, aproximadamente 2 veces más rápida y algo menos precisa.
- `birefnet_v2_cod_bf16.safetensors`: afinado sobre COD (Camouflaged Object Detection), para objetos que se mimetizan con el entorno.
- `birefnet_v2_hrsod_bf16.safetensors`: afinado sobre HRSOD (High-Resolution Salient Object Detection), para recortar el sujeto principal en fotos de alta resolución.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones técnicas concretas más allá de la especialización por dominio de cada checkpoint.

## Capacidades

- Generación de máscaras de segmentación a partir de imágenes de entrada.
- Eliminación de fondo con preservación de detalles finos (pelo, cables, estructuras delgadas) mediante la variante DIS5K.
- Detección y segmentación de objetos camuflados o que se funden con el entorno mediante la variante COD.
- Recorte del sujeto principal en fotografías de alta resolución mediante la variante HRSOD.
- Variante lite para inferencia aproximadamente 2 veces más rápida con ligera pérdida de precisión.
- Integración nativa en ComfyUI mediante el nodo de background removal y el workflow oficial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Eliminación de fondo en fotografía de producto: la variante DIS5K separa el producto del fondo conservando bordes finos como tejidos o transparencias, adecuada para catálogos de e-commerce.
- Recorte de retratos con pelo y detalles delicados: la variante DIS5K mantiene mechones y contornos suaves, útil en estudios fotográficos y edición profesional.
- Detección de fauna camuflada en imágenes de campo: la variante COD localiza animales que se mimetizan con la vegetación, aplicable en proyectos de conservación y análisis de biodiversidad.
- Extracción del sujeto en fotografía de alta resolución: la variante HRSOD recorta el sujeto principal en imágenes de gran tamaño para composición editorial o impresión.
- Automatización de pipelines de diseño gráfico en ComfyUI: el workflow oficial permite encadenar la eliminación de fondo con otros nodos de generación o composición.
- Procesamiento por lotes en producción con requisitos de latencia: la variante lite ofrece aproximadamente el doble de velocidad para volúmenes altos donde una pequeña pérdida de precisión es aceptable.
- Preprocesado para modelos generativos: las máscaras generadas pueden alimentar tareas de inpainting o outpainting en flujos de difusión dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,9 GB en bfloat16, por lo que el peso de los pesos en memoria es de ese orden, más el coste de activaciones según resolución de entrada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los pesos en bf16, es plausible su ejecución en GPU de consumo, pero no se confirma en la documentación.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de los archivos sugiere que sí, aunque no se detalla.
- Opciones de despliegue: ComfyUI (soporte nativo mediante la carpeta `models/background_removal/` y el workflow oficial). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: la variante lite se describe como aproximadamente 2 veces más rápida que la DIS5K estándar; no se ofrecen cifras absolutas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (parámetros, contexto, rendimiento) que permitan una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia es dinov3-license (other), con enlace a los términos de Meta; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Este repositorio es un reempaquetado para ComfyUI; para soporte, actualizaciones y documentación técnica debe consultarse el repositorio original de ZhengPeng7.
- No se documentan sesgos conocidos, pero al ser un modelo de segmentación puede fallar en dominios alejados de sus datos de entrenamiento (DIS5K, COD, HRSOD).
- Riesgo de máscaras imprecisas en imágenes con fondos complejos, baja iluminación u objetos con bordes ambiguos; conviene validación humana en producción.
- La variante lite sacrifica precisión por velocidad; no es adecuada para casos donde el detalle fino es crítico.
- No se especifican limitaciones de resolución de entrada, idioma ni contexto (no aplicables al ser un modelo de visión).
- No se garantiza compatibilidad fuera de ComfyUI; el formato single-file está pensado para ese entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/BiRefNet-v2
- Modelo base DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Modelo base COD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Modelo base HRSOD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Modelo base lite DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia dinov3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Workflow oficial de eliminación de fondo: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_birefnet_v2_remove_background.json
- Repositorio ComfyUI: https://github.com/Comfy-Org/ComfyUI
