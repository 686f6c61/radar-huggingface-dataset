# Aryama/diffusion-twigs-image-video

## Resumen

Diffusion Twigs for images and video frames es un conjunto de pesos entrenados que adapta el metodo Diffusion Twigs with Loop Guidance (Mercatali et al., NeurIPS 2024) a la generacion condicional de imagenes y a la edicion del siguiente fotograma en video. Lo desarrolla Aryama (AryamaVMurthy) y se publica bajo licencia Apache-2.0. No es un modelo base completo, sino un paquete de adaptadores LoRA, codificadores de condicion y pequenas redes "twig" que se aplican sobre dos modelos base congelados: Sana 600M 512px (imagenes) y Wan 2.1 VACE 1.3B (video).

El problema que aborda es el control fino de la generacion y edicion: en lugar de reentrenar un modelo de difusion, se anaden redes auxiliares ligeras que leen el estado interno del muestreo y realimentan informacion (clases de presencia, siluetas) para mejorar la adherencia a la condicion. En imagenes, el twig de presencia actua como auto-prompting sin necesidad de caption; en video, el twig de silueta reinicia el muestreo para corregir la localizacion del cambio solicitado.

Es relevante ahora porque demuestra una via de bajo coste (32-135 MB por adaptador) para dotar de control condicional a modelos de difusion pequenos, con resultados medidos en COCO, YouTube-VOS y DAVIS. El repositorio pesa 0,2 GB y solo contiene pesos en safetensors; los modelos base deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion con adaptadores LoRA y redes twig auxiliares; base Sana 600M (imagen) y Wan 2.1 VACE 1.3B (video) |
| Parametros totales | No disponible (los pesos publicados son adaptadores: 4-135 MB por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo generativo de imagen/video, no de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (condicionamiento por texto segun los modelos base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (solo pesos; los modelos base no se incluyen) |

## Arquitectura y entrenamiento

La propuesta parte de Diffusion Twigs with Loop Guidance, un esquema en el que una red pequena (twig) lee el estado intermedio del proceso de difusion y guia el muestreo en bucle. En esta adaptacion, los modelos base permanecen congelados y se entrenan tres componentes: adaptadores LoRA (rango 8 en imagen, rango 32 en video), codificadores de condicion (segmentacion, profundidad y cajas para imagen; texto y esqueleto de pose con FiLM para video) y las redes twig propiamente dichas. Los ficheros incluyen en sus metadatos la configuracion de entrenamiento.

El entrenamiento uso 15.000 imagenes de COCO train2017 para los modelos de imagen y pares de fotogramas con camara estatica extraidos de YouTube-VOS 2019 para el editor de video y su twig. DAVIS 2017 se reservo exclusivamente para evaluacion. La innovacion destacable es el uso del twig como mecanismo de auto-prompting (en imagen) y de reinicio del muestreo con mascara de silueta extrapolada (en video), sin modificar los pesos de los modelos base.

## Capacidades

- Generacion condicional de imagenes a 512 px mediante el modelo H6, con control por segmentacion, profundidad y cajas.
- Auto-prompting de imagenes sin caption: el twig de presencia detecta clases COCO-panoptic y las realimenta por la via de texto del modelo.
- Edicion del siguiente fotograma en video: el modelo W1 recibe un fotograma y una descripcion de cambio y genera el siguiente.
- Control de localizacion en video mediante el twig de silueta, que reinicia el muestreo con una mascara extrapolada.
- Soporte de generacion condicional por multiples modalidades (texto, mapa de segmentacion, profundidad, cajas, esqueleto de pose).
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen/video, no un LLM.
- Capacidades multilingues: no disponibles; dependen del codificador de texto del modelo base.

## Casos de uso

- Edicion de video con camara estatica: corregir o sustituir un objeto entre fotogramas consecutivos usando W1 con una descripcion textual del cambio, adecuado para clips cortos de 5 fotogramas.
- Segmentacion guiada por imagen: generar imagenes que respeten un mapa de segmentacion o profundidad de entrada con H6, util para sintesis de datos con layout controlado.
- Anotacion asistida de datasets: usar el twig de presencia para inferir clases panopticas y generar imagenes sinteticas etiquetadas para aumentar datos de entrenamiento.
- Prototipado de efectos en postproduccion: aplicar cambios locales en secuencias con fondo fijo (por ejemplo, eliminar o anadir un objeto) y validar la mascara resultante.
- Investigacion en control de difusion: reproducir los experimentos de loop guidance sobre modelos pequenos (600M y 1.3B) con presupuesto reducido.
- Evaluacion de adherencia condicional: medir mIoU, KID o CLIP score sobre COCO o YouTube-VOS para comparar variantes de twig y LoRA.
- Generacion de pares fotograma-siguiente para entrenamiento de modelos de video: producir transiciones sinteticas controladas a partir de fotogramas reales.

## Benchmarks y rendimiento

| Tarea | Metrica | Base | Con twig |
|---|---|---|---|
| Imagen H6, COCO test | mIoU | 0,352 | 0,481 |
| Imagen H6, COCO test | Area alucinada | 26,6 % | 20,0 % |
| Imagen, depth-only, COCO test (n=200) | CLIP | linea base | +0,355 |
| Imagen, depth-only, COCO test (n=200) | KID x100 | 5,05 | 3,91 |
| Imagen, unconditional, COCO test (n=200) | Legibilidad VLM | linea base | +0,355 |
| Imagen, unconditional, COCO test (n=200) | KID x100 | 3,86 | 1,63 |
| Video, YouTube-VOS text edits | Mask IoU | W1 | +0,059 |
| Video, DAVIS (videos no vistos) | Mask IoU | W1 | +0,038 |

Los resultados de video tambien mejoran en identidad y PSNR, segun la model card. No se detallan valores absolutos para esas metricas.

## Requisitos de hardware

- Los pesos publicados ocupan entre 4 MB y 135 MB, pero requieren cargar el modelo base completo: Sana 600M 512px para imagen y Wan 2.1 VACE 1.3B para video.
- VRAM estimada: no disponible de forma explicita; por el tamano de los modelos base, la inferencia de imagen a 512 px cabe previsiblemente en GPUs consumer de 8-16 GB, y el editor de video de 1.3B en 16-24 GB, aunque no se confirma en la informacion disponible.
- GPUs recomendadas: no disponible. Los modelos base pequenos sugieren RTX 3090/4090 o A100 como opciones razonables, sin dato oficial.
- Despliegue: el proyecto esta pensado para usarse con el codigo del repositorio de GitHub (script `scripts/checkpoints.py` y CLI `twigs.cli`), no con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/Resolucion | Licencia | Control condicional |
|---|---|---|---|---|---|
| Diffusion Twigs (este) | Adaptadores 4-135 MB sobre 600M/1.3B | Difusion + twigs | 512 px, clips de 5 fotogramas | Apache-2.0 | Segmentacion, profundidad, cajas, pose, texto |
| Sana 600M 512px | 600M | Difusion texto-imagen | 512 px | Apache-2.0 | Solo texto |
| Wan 2.1 VACE 1.3B | 1.3B | Difusion video | Clips cortos | Apache-2.0 | Texto y edicion |
| ControlNet (familia) | Variable (adaptadores) | Difusion + adaptador | Segun base | Variable | Segmentacion, profundidad, pose |

La comparativa con ControlNet es cualitativa: no se dispone de resultados cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos de investigacion con presupuesto pequeno: imagenes a 512 px y video en clips cortos de 5 fotogramas con un modelo de 1.3B.
- Las deformaciones grandes y el texto incrustado en la imagen siguen siendo dificiles.
- La edicion de video solo con texto es el ajuste mas debil: el twig mejora la localizacion, pero la tasa de "cambio realizado" medida por VLM solo iguala a la linea base.
- Entrenado con 15.000 imagenes de COCO y pares de YouTube-VOS; puede heredar sesgos de esos datasets. No se documentan sesgos especificos.
- Riesgo de alucinacion de objetos y clases: el propio modelo reporta un 20,0 % de area alucinada en COCO test tras la mejora.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Requiere descargar los modelos base por separado y respetar sus terminos, ademas de los de COCO, YouTube-VOS y DAVIS.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda citar el paper original de Diffusion Twigs.

## Enlaces

- Hugging Face: https://huggingface.co/Aryama/diffusion-twigs-image-video
- Repositorio GitHub: https://github.com/AryamaVMurthy/diffusion-twigs-image-video
- Informe interactivo: https://aryamavmurthy.github.io/diffusion-twigs-image-video/report/
- Paper Diffusion Twigs (NeurIPS 2024): https://arxiv.org/abs/2410.24012
- Modelo base imagen (Sana 600M 512px): https://huggingface.co/Efficient-Large-Model/Sana_600M_512px_diffusers
- Modelo base video (Wan 2.1 VACE 1.3B): https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
