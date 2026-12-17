# Antollo/sd-gan-stylegan2-ada

## Resumen

SD-GAN StyleGAN2-ADA es un repositorio de checkpoints preentrenados de StyleGAN2-ADA publicados por Antollo (Antoni Nowinowski y Krzysztof Krawiec) como material complementario del articulo "Self-Distilling Generative Adversarial Networks" (arXiv:2605.08577). No es un modelo de lenguaje, sino un conjunto de generadores GAN incondicionales para sintesis de imagenes a 256x256 pixeles, entrenados sobre los conjuntos FFHQ (rostros) y LSUN Church (iglesias).

El repositorio incluye seis checkpoints: variantes baseline de StyleGAN2-ADA y variantes "Self-Distilled" (SD) que aplican una tecnica de autodestilacion con dos funciones de perdida distintas (LPIPS y L1). La propuesta principal es que la autodestilacion mejora la fidelidad y cobertura de la distribucion generada sin cambiar la arquitectura del generador, reduciendo el FID y el rFID respecto al baseline en ambos datasets.

Es relevante para investigadores en generacion de imagenes que quieran reproducir los resultados del articulo o partir de checkpoints ya entrenados. El repo ocupa 1.8 GB y se distribuye bajo la licencia de codigo fuente de NVIDIA, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleGAN2-ADA (GAN convolucional con modulacion de estilo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagenes, sin capacidades linguisticas) |
| Licencia | nvidia-source-code-license (etiquetada como "other") |
| Formato de pesos | checkpoints Pickle (.pkl) de StyleGAN2-ADA |
| Resolucion de entrenamiento | 256x256 |
| Entrenamiento | 25.000 kimgs, cfg=paper256, mirror=1 |
| Tamano del repositorio | 1.8 GB |
| Pipeline | unconditional-image-generation |

## Arquitectura y entrenamiento

Los checkpoints corresponden a StyleGAN2-ADA, una GAN de dos redes (generador y discriminador) con modulacion de estilo por capas, normalizacion por demodulacion y augmentacion adaptativa de datos (ADA) para mitigar el sobreajuste cuando el dataset es limitado. El generador sintetiza imagenes de 256x256 pixeles a partir de un vector latente, sin condicionamiento externo (generacion incondicional).

El entrenamiento se realizo durante 25.000 kimgs con la configuracion `cfg=paper256` y espejado horizontal (`mirror=1`). Las variantes SD anaden autodestilacion con `alpha = 1.0`, usando LPIPS o L1 como funcion de perdida de destilacion. Los datos de entrenamiento son FFHQ y LSUN Church a 256x256. No se especifica en la informacion disponible el numero exacto de imagenes ni la composicion detallada de los datasets, mas alla de su identidad conocida.

## Capacidades

- Generacion incondicional de imagenes de 256x256 pixeles a partir de ruido latente.
- Generacion de rostros sinteticos (checkpoints FFHQ) y de imagenes de iglesias (checkpoints LSUN Church).
- Interpolacion en el espacio latente y manipulacion de estilos, capacidades inherentes a StyleGAN2-ADA (no documentadas explicitamente en la model card pero propias de la arquitectura).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo "thinking", vision por comprension ni audio: es un generador de imagenes, no un modelo multimodal.

## Casos de uso

- Investigacion en GANs y destilacion: reproducir la Tabla 1 del articulo comparando los checkpoints baseline y SD con las metricas FID, rFID, Precision y Recall publicadas.
- Generacion de datasets sinteticos de rostros: usar los checkpoints FFHQ para aumentar datos de entrenamiento en tareas de deteccion facial o reconocimiento, controlando el sesgo mediante el espacio latente.
- Aumento de datos para dominios con pocas imagenes: los checkpoints LSUN Church sirven para generar imagenes de edificios religiosos en pipelines de vision por computador.
- Estudio de tecnicas de autodestilacion: partir de los checkpoints SD para experimentar con nuevas funciones de perdida o variantes de alpha en el marco de StyleGAN2-ADA.
- Evaluacion de metricas generativas: emplear los checkpoints como referencia para validar implementaciones propias de FID, rFID, Precision y Recall.
- Docencia y formacion: ilustrar el funcionamiento de StyleGAN2-ADA y de la augmentacion adaptativa con pesos ya entrenados, sin necesidad de entrenar desde cero.
- Prototipado de aplicaciones de sintesis de imagenes: integrar el generador en demos o interfaces de exploracion latente, siempre que la licencia lo permita.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del articulo (generador EMA, 50k muestras, rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID ↓ | rFID ↓ | Precision ↑ | Recall ↑ |
|---|---|---|---|---|---|---|
| `ffhq256-baseline.pkl` | FFHQ (256²) | StyleGAN2-ADA | 4.00 | 1.584 ± 0.112 | 0.692 | 0.399 |
| `ffhq256-sd.pkl` | FFHQ (256²) | StyleGAN2-ADA + SD (LPIPS) | 3.50 | 1.181 ± 0.274 | 0.678 | 0.440 |
| `ffhq256-sd-l1.pkl` | FFHQ (256²) | StyleGAN2-ADA + SD (L1) | 3.46 | 4.509 ± 0.904 | 0.679 | 0.469 |
| `church256-baseline.pkl` | LSUN Church (256²) | StyleGAN2-ADA | 4.60 | 2.727 ± 0.184 | 0.626 | 0.218 |
| `church256-sd.pkl` | LSUN Church (256²) | StyleGAN2-ADA + SD (LPIPS) | 4.16 | 1.807 ± 0.198 | 0.619 | 0.274 |
| `church256-sd-l1.pkl` | LSUN Church (256²) | StyleGAN2-ADA + SD (L1) | 3.83 | 0.977 ± 0.075 | 0.622 | 0.321 |

Observaciones: en FFHQ, la variante SD con LPIPS mejora FID (3.50 frente a 4.00) y rFID (1.181 frente a 1.584) respecto al baseline, mientras que la variante L1 obtiene el mejor FID (3.46) pero un rFID mucho peor (4.509). En LSUN Church, la variante L1 logra el mejor FID (3.83) y el mejor rFID (0.977). El Recall mejora en todas las variantes SD respecto al baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un generador StyleGAN2-ADA a 256², el requisito tipico es de pocos GB, pero no se confirma en la model card.
- GPU recomendadas: no disponible. El entrenamiento a 25.000 kimgs sugiere GPUs de gama alta (A100, H100 o RTX 4090), pero no se especifica.
- Compatibilidad con GPU consumer: no disponible de forma explicita; por el tamano del modelo (repo de 1.8 GB con seis checkpoints) es plausible que quepa en GPUs consumer, pero no se confirma.
- Opciones de despliegue: el repositorio GitHub `Antollo/sd-gan` con scripts de evaluacion en `scripts/eval/README.md`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a GANs).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, los checkpoints baseline de StyleGAN2-ADA son comparables a los pesos oficiales de NVIDIA StyleGAN2-ADA para FFHQ y LSUN Church a 256², pero no se proporcionan datos de esos modelos en la informacion disponible para establecer una comparacion numerica.

## Limitaciones y advertencias

- Licencia: `nvidia-source-code-license` (etiquetada como "other"). Es una licencia de codigo fuente de NVIDIA con restricciones para uso comercial; revisar el texto completo en el enlace de licencia antes de cualquier despliegue productivo.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero una GAN puede generar imagenes irreales o artefactos; la metrica Recall (0.218-0.469) indica cobertura limitada de la distribucion real.
- Sesgos conocidos: los checkpoints FFHQ heredan los sesgos del dataset de rostros (demografia, iluminacion, pose); los de LSUN Church reflejan la distribucion del dataset de iglesias.
- Limitaciones de resolucion: todos los checkpoints estan entrenados a 256x256; no se soportan resoluciones superiores sin reentrenamiento o superresolucion externa.
- Limitaciones de idioma: no aplica (modelo de imagenes).
- Caveats para produccion: el formato de pesos es Pickle (.pkl), lo que implica riesgos de seguridad al cargar ficheros no confiables; el repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria. Las variantes SD con L1 muestran un rFID degradado en FFHQ (4.509), por lo que no son adecuadas si la metrica objetivo es rFID.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-stylegan2-ada
- Articulo (arXiv): https://arxiv.org/abs/2605.08577
- Project page: https://antollo.github.io/sd-gan
- GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluacion: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
- Licencia: https://github.com/Antollo/stylegan2-ada-pytorch/blob/main/LICENSE.txt
