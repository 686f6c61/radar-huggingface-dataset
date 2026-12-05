# JiaHuang01/PVI-DPO

## Resumen

PVI-DPO es un modelo de difusion para *inpainting* de video (eliminacion de objetos y restauracion de regiones enmascaradas) desarrollado por Jia Huang (Columbia University) y colaboradores de TU Berlin, University of Chicago y Peking University. Se presenta en el articulo "Perceptual Video Inpainting via Informative-Safe Preference Mining and Region-Aware Direct Preference Optimization", aceptado en AAAI 2027. El modelo parte del backbone DiffuEraser y se post-entrena con una variante de DPO especifica de region para mejorar la calidad perceptiva del relleno.

El problema que aborda es la eliminacion de objetos en video manteniendo coherencia temporal y continuidad en la frontera de la mascara. Los metodos de propagacion como ProPainter conservan mejor el PSNR porque copian pixeles visibles, pero generan artefactos perceptivos; los metodos de difusion como DiffuEraser producen texturas mas plausibles pero con peor fidelidad estructural. PVI-DPO busca el equilibrio: mejora todas las metricas perceptuales y distribucionales respecto a su backbone DiffuEraser.

El modelo se distribuye como pesos de dos componentes (rama de condicionamiento BrushNet y UNet principal con atencion temporal) en safetensors BF16, con un tamano de repositorio de 4,4 GB. Reutiliza el text encoder de Stable Diffusion 1.5, el VAE `sd-vae-ft-mse` y el prior de ProPainter, que se descargan aparte. La licencia de los pesos es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (UNet con atencion temporal + rama BrushNet), heredada de DiffuEraser |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | pesos publicados en BF16; inferencia en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 (pesos); componentes auxiliares con licencias propias (ver limitaciones) |
| Formato de pesos | safetensors (BF16) en `brushnet/` y `unet_main/` |

## Arquitectura y entrenamiento

PVI-DPO mantiene la arquitectura de DiffuEraser: un UNet de difusion con atencion temporal que realiza el desruido del video, acompanado de una rama de condicionamiento BrushNet que inyecta la informacion de la mascara y del contexto visible. Los pesos publicados sustituyen unicamente las carpetas `brushnet/` y `unet_main/` del modelo base; el resto de componentes (text encoder de SD 1.5, tokenizer, scheduler, VAE `sd-vae-ft-mse` y prior de ProPainter) se cargan desde sus fuentes oficiales mediante el codigo de inferencia.

El entrenamiento consiste en un post-entrenamiento con *Direct Preference Optimization* especifico de region ("region-aware, winner-safe DPO"), combinado con una estrategia de mineria de preferencias que el articulo denomina "informative-safe". No se detallan en la model card el numero de tokens, la composicion exacta del dataset ni los hiperparametros de RLHF/DPO; esa informacion debe consultarse en el paper (AAAI 2027). La innovacion tecnica principal es aplicar DPO al relleno de regiones enmascaradas en video, priorizando la calidad perceptiva y la desaparicion de la costura en la frontera de la mascara sin degradar la estabilidad temporal.

## Capacidades

- Eliminacion de objetos en video: rellena la region enmascarada con textura plausible y coherente temporalmente.
- Restauracion de regiones enmascaradas en video (inpainting condicionado por mascara).
- Acepta mascaras en varios formatos: video de mascara, carpeta de mascaras o una unica imagen.
- Integracion con SAM 2 en la demo web para seleccionar y seguir objetos a eliminar.
- Coherencia temporal: mantiene la estabilidad del resultado a lo largo de los fotogramas.
- Mejora de la frontera de la mascara: reduce la costura visible en el borde de la region rellenada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo generativo de video, no un LLM.

## Casos de uso

- Postproduccion audiovisual: eliminar objetos no deseados (microfonos, senalizacion, personas) de planos grabados, usando mascaras generadas con SAM 2 o pintadas manualmente, aprovechando la coherencia temporal del modelo.
- Limpieza de material de archivo: restaurar zonas danadas o con marcas de agua en videos historicos, rellenando las regiones con textura plausible.
- Edicion de video para redes sociales: borrar elementos distractores de clips cortos antes de publicacion, con un pipeline de inferencia en FP16.
- Investigacion en difusion de video: servir como punto de partida para experimentos de DPO aplicado a inpainting, dado que el codigo y los pesos son abiertos (Apache 2.0).
- Generacion de datos sinteticos: producir videos con regiones rellenadas para aumentar datasets de entrenamiento de otros modelos de vision.
- Prototipado de herramientas de edicion interactiva: la demo web (`python app.py`) permite seleccionar objetos con seguimiento SAM 2, util para validar flujos de edicion antes de integrarlos en producto.
- Evaluacion comparativa de metodos de inpainting: el modelo incluye resultados en DAVIS y YouTubeVOS que facilitan la comparacion con ProPainter y DiffuEraser.

## Benchmarks y rendimiento

Resultados de restauracion de fondo en DAVIS (50 videos) y YouTubeVOS (507 videos), segun el paper:

| Metodo | DAVIS PSNR↑ | DAVIS DINO-D↓ | DAVIS LPIPS-D↓ | DAVIS VFID↓ | YTVOS PSNR↑ | YTVOS DINO-D↓ | YTVOS LPIPS-D↓ | YTVOS VFID↓ |
|---|---|---|---|---|---|---|---|---|
| ProPainter | **35.221** | 0.0265 | 0.0496 | 0.9509 | **35.368** | 0.0366 | 0.0379 | 0.9693 |
| DiffuEraser | 30.532 | 0.0380 | 0.0451 | 1.2945 | 30.479 | 0.0422 | 0.0466 | 1.3256 |
| PVI-DPO | 33.086 | **0.0193** | **0.0351** | **0.9417** | 33.494 | **0.0261** | **0.0356** | **0.9462** |

PVI-DPO mejora a su backbone DiffuEraser en todas las metricas y obtiene las mejores puntuaciones perceptuales y distribucionales (DINO-D, LPIPS-D y VFID). ProPainter conserva el mejor PSNR porque los metodos de propagacion copian pixeles visibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta en FP16 y el repositorio pesa 4,4 GB, por lo que se requiere una GPU con memoria suficiente para el UNet, BrushNet, VAE y el prior de ProPainter (orientativamente 16 GB o mas, aunque el dato no esta confirmado en la informacion disponible).
- GPU recomendadas: no disponibles en la documentacion; por el tipo de carga (difusion de video en FP16) son adecuadas GPUs de datacenter como A100 o H100 y GPUs consumer de gama alta.
- Cabe en GPU consumer: no confirmado; depende de la resolucion y duracion del video.
- Opciones de despliegue: el autor proporciona el paquete `pvi_dpo` (instalacion con `pip install -e .`) y una demo web con `python app.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PSNR DAVIS | LPIPS-D DAVIS | Licencia |
|---|---|---|---|---|---|---|
| PVI-DPO | Difusion + BrushNet | no disponible | no aplica | 33.086 | **0.0351** | Apache 2.0 |
| DiffuEraser | Difusion + BrushNet | no disponible | no aplica | 30.532 | 0.0451 | Apache 2.0 |
| ProPainter | Propagacion (flujo optico) | no disponible | no aplica | **35.221** | 0.0496 | NTU S-Lab 1.0 (no comercial) |

PVI-DPO y DiffuEraser comparten backbone; PVI-DPO mejora las metricas perceptuales y distribucionales. ProPainter obtiene mejor PSNR pero peor calidad perceptual y una licencia restrictiva para uso comercial.

## Limitaciones y advertencias

- El prior de ProPainter, necesario en inferencia, tiene licencia NTU S-Lab 1.0 de uso exclusivamente no comercial; esto condiciona el uso comercial del pipeline completo aunque los pesos de PVI-DPO sean Apache 2.0.
- Los componentes de Stable Diffusion 1.5 usados en inferencia estan bajo CreativeML OpenRAIL-M, con sus propias restricciones de uso.
- El PSNR es inferior al de metodos de propagacion como ProPainter; si la fidelidad pixel a pixel es prioritaria, PVI-DPO no es la mejor opcion.
- No se documentan sesgos especificos, pero al ser un modelo de difusion entrenado sobre datos de video puede reproducir sesgos de los datasets de entrenamiento (no detallados en la model card).
- Riesgo de artefactos o alucinacion visual en regiones grandes o con movimiento complejo; no hay datos publicados sobre este extremo.
- No es un modelo linguistico: no soporta texto, tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-12-05) es posterior a la fecha actual de referencia; conviene verificar la disponibilidad real de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/JiaHuang01/PVI-DPO
- Modelo base DiffuEraser: https://huggingface.co/lixiaowen/diffuEraser
- Codigo: https://github.com/jiahuang-ai/PVI-DPO
- Guia de uso: https://github.com/jiahuang-ai/PVI-DPO#-quick-start
- Demo web: https://github.com/jiahuang-ai/PVI-DPO#-web-demo
- Paper: no disponible como enlace directo en la informacion proporcionada (referencia: Huang et al., AAAI 2027)
