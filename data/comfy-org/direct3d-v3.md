# Comfy-Org/Direct3D-v3

## Resumen

Direct3D v3 es un modelo de generacion de mallas 3D a partir de una sola imagen (image-to-3d), desarrollado originalmente por wushuang98 y distribuido por Comfy-Org como un repackaging de los ficheros de pesos en formato safetensors de un solo archivo, listo para usar dentro de ComfyUI. El modelo toma una imagen de entrada y genera geometria 3D directamente, sin necesidad de reconstruccion multi-vista ni de fotogrametria, lo que reduce drásticamente el tiempo de creacion de activos 3D.

La version distribuida por Comfy-Org incluye variantes del modelo a 512, 1024 y 1536 de resolucion en precision fp16/bf16 y en cuantizacion int8 (convrot), ademas de una version 1.1 con mejoras, junto con el encoder de vision DINOv3 (ViT-H) necesario para procesar la imagen de entrada. El repositorio pesa 27,1 GB y se descarga en ComfyUI colocando los ficheros en las carpetas `diffusion_models` y `clip_vision`.

Es relevante porque la generacion de activos 3D nativos (mallas listas para renderizado) es una de las areas mas activas de la IA generativa aplicada a videojuegos, AR/VR y diseno industrial, y la integracion en ComfyUI permite encadenar la generacion 3D con flujos de trabajo de imagen existentes, incluyendo un workflow oficial de refinamiento de malla (mesh refinement).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion 3D con encoder de vision DINOv3 (ViT-H/16plus); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo image-to-3d) |
| Tipos de cuantizacion | fp16, bf16, int8 (convrot) |
| Idiomas soportados | no aplicable (modelo visual) |
| Licencia | MIT (modelo base); el encoder DINOv3 esta bajo la DINOv3 License de Meta |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El sistema se basa en un modelo de difusion que genera geometria 3D directamente a partir de las caracteristicas de una imagen de entrada, extraidas mediante DINOv3 ViT-H/16plus preentrenado por Meta (`dinov3-vith16plus-pretrain-lvd1689m`). El pipeline es de tipo image-to-3d, es decir, produce una malla 3D en una sola pasada a partir de una unica vista.

No se dispone de detalles publicados en la informacion proporcionada sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Los ficheros repackaged ofrecen resoluciones de 512, 1024 y 1536 (con una revision 1.1 en bf16), lo que sugiere que el modelo procesa la imagen condicional a distintas resoluciones para controlar el nivel de detalle de la geometria. La variante int8 "convrot" es una cuantizacion orientada a reducir la huella de memoria manteniendo la calidad en operaciones convolucionales y de rotacion.

## Capacidades

- Generacion de mallas 3D a partir de una sola imagen (single image-to-3D), sin captura multi-vista.
- Control de nivel de detalle mediante variantes del modelo a 512, 1024 y 1536 de resolucion.
- Refinamiento de malla (mesh refinement) mediante el workflow oficial de ComfyUI, que mejora la geometria generada en una segunda pasada.
- Integracion nativa en ComfyUI como modelo de difusion de un solo fichero, encadenable con nodos de generacion y edicion de imagenes.
- Uso del encoder DINOv3 ViT-H para una comprension semantica robusta de la imagen de entrada.
- Variantes cuantizadas int8 para ejecucion en hardware con menos VRAM.

## Casos de uso

- Creacion de activos para videojuegos: un artista puede generar una malla base a partir de un concept art y refinarla con el workflow de mesh refinement antes de retopologizar y texturizar.
- Prototipado rapido de productos: generar una vista 3D preliminar de un objeto desde una foto de referencia para validar formas antes del modelado CAD.
- Contenido para AR/VR: producir modelos 3D rapidos para escenas inmersivas a partir de imagenes de catalogo.
- E-commerce 3D: convertir fotografias de producto en representaciones 3D visualizables en configuradores web.
- Ilustracion y VFX: generar elementos 3D de apoyo (props) directamente desde fotogramas o bocetos dentro de un pipeline ComfyUI.
- Educacion y visualizacion cientifica: obtener geometrias aproximadas de objetos a partir de imagenes para material didactico interactivo.
- Generacion batch de variaciones 3D: encadenar ComfyUI con generadores de imagenes para producir multiples candidatos de malla a partir de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; las variantes int8 convrot reducen significativamente el consumo frente a fp16/bf16. El repo completo pesa 27,1 GB, por lo que conviene descargar solo las variantes necesarias.
- GPU recomendadas: no disponible; para las variantes fp16/bf16 a 1024 y 1536 se recomiendan GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090); las variantes int8 a 512 son mas viables en GPUs de consumo de 8-12 GB.
- Consumer GPUs: la variante int8 a 512 o 1024 deberia funcionar en GPUs de gama media-alta; las variantes fp16 a 1536 pueden exceder la VRAM de tarjetas de consumo.
- Despliegue: ComfyUI (distribucion oficial de estos ficheros); no se mencionan vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Resoluciones | Licencia | Integracion |
|---|---|---|---|---|
| Direct3D v3 (Comfy-Org) | image-to-3d | 512 / 1024 / 1536 | MIT (base) | ComfyUI nativo |
| TRELLIS (Microsoft) | image-to-3d | no disponible | MIT | ComfyUI y standalone |
| Hunyuan3D (Tencent) | image-to-3d | no disponible | Licencia propia con restricciones | ComfyUI y standalone |

La comparacion se limita a lo generalmente conocido; datos exactos de parametros y benchmarks de los competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de la malla depende fuertemente de la imagen de entrada; imagenes con oclusiones o fondos complejos pueden producir geometria incorrecta.
- Las mallas generadas suelen requerir retopologia y limpieza antes de usarse en produccion (game engines, impresion 3D).
- El encoder DINOv3 incluido no esta bajo MIT, sino bajo la DINOv3 License de Meta, que puede imponer restricciones adicionales al componente de vision; revisar antes de uso comercial del pipeline completo.
- No hay datos publicados de benchmarks comparativos en la ficha, por lo que la evaluacion de calidad debe hacerse de forma empirica.
- El tamano del repositorio (27,1 GB) exige gestionar el disco y descargar solo las variantes necesarias.
- Riesgo de artefactos geometricos en las variantes cuantizadas int8 frente a fp16/bf16.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Comfy-Org/Direct3D-v3
- Repositorio del modelo original: https://huggingface.co/wushuang98/Direct3D-V3
- Encoder de vision DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- DINOv3 License: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Workflow de mesh refinement: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/3d_direct3d_v3_refine.json
- Repositorio de ComfyUI: https://github.com/Comfy-Org/ComfyUI
