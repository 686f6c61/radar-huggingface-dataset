# Antollo/sd-gan-projected-gan

## Resumen

SD-GAN (Self-Distilling Generative Adversarial Networks) es un conjunto de checkpoints de GAN preentrenados para generacion de imagenes incondicional a resolucion 256x256. El modelo lo desarrollan Antoni Nowinowski y Krzysztof Krawiec, y se publica junto al paper homonimo en arXiv. No se trata de un transformer ni de un modelo de lenguaje: es un generador GAN estilo FastGAN integrado en el marco Projected GAN, con variantes baseline y con auto-destilacion (Self-Distillation, SD).

La relevancia del trabajo reside en la tecnica de auto-destilacion aplicada al entrenamiento GAN: la variante SD mejora de forma notable las metricas de calidad y, sobre todo, de cobertura (rFID), manteniendo el coste de inferencia de un GAN pequeno. Los checkpoints incluidos cubren dos dominios clasicos de la literatura de generacion de imagenes: rostros de FFHQ y edificios de LSUN Church, ambos a 256x256.

Este repositorio no contiene pesos en formato safetensors ni GGUF, sino ficheros `.pkl` (pickle) propios del ecosistema de entrenamiento GAN, y no ofrece inferencia de texto, codigo, vision o tool calling. La ficha siguiente documenta sus especificaciones reales como modelo generativo de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN (Projected GAN con generador FastGAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | `.pkl` (pickle, checkpoints de entrenamiento GAN) |

## Arquitectura y entrenamiento

El modelo sigue la formulacion Projected GAN, que proyecta caracteristicas intermedias de un discriminador preentrenado (en este caso, las proyecciones del marco original) para estabilizar y acelerar el entrenamiento adversarial. El generador es FastGAN, una arquitectura ligera disenada para entrenamiento rapido en alta resolucion. Los checkpoints se entrenaron a 256x256 durante 10.000 kimgs con configuracion `cfg=fastgan`, `batch=64`, `mirror=1` y Ghost Batch Normalization alineada con estadisticas de batch de 8 GPUs.

La innovacion principal es la auto-destilacion (Self-Distillation, SD): el modelo se entrena con una senal adicional de destilacion desde una version EMA de si mismo, con `alpha = 1.0` en las variantes SD. Se exploran dos funciones de perdida de destilacion: LPIPS y L1. En FFHQ, la variante SD con LPIPS reduce el rFID de 79.344 a 14.103 y el FID de 3.90 a 3.15 respecto al baseline; en LSUN Church, el rFID baja de 5.725 a 1.917 y el FID de 2.11 a 1.91. Los datos de entrenamiento son los datasets publicos FFHQ y LSUN Church a 256x256; no se especifica el numero exacto de imagenes ni de tokens.

## Capacidades

- Generacion de imagenes incondicional a 256x256 en dos dominios: rostros (FFHQ) y edificios (LSUN Church).
- Generacion estocastica: cada muestra parte de un vector latente aleatorio, sin condicionamiento por texto, clase o imagen de referencia.
- Variantes con auto-destilacion que mejoran fidelidad y cobertura respecto al baseline.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision por comprension, audio ni otras capacidades multimodales.
- No es un modelo de difusion: no admite guiado por prompt ni control de estilo mediante texto.

## Casos de uso

- Generacion de caras sinteticas para aumento de datos: la variante `ffhq256-sd.pkl` produce rostros 256x256 con FID 3.15 y puede usarse para ampliar datasets de reconocimiento facial o deteccion, siempre que se respeten consideraciones eticas y de privacidad.
- Prototipado de rostros anonimos: util para crear avatares o imagenes de relleno en aplicaciones donde no se pueden usar caras reales.
- Generacion de fachadas y edificios sinteticos: el checkpoint `church256-sd.pkl` (FID 1.91, rFID 1.917) sirve para aumentar datasets de segmentacion de edificios o entrenamiento de modelos de vision en dominios arquitectonicos.
- Investigacion en entrenamiento GAN: los checkpoints baseline y SD permiten reproducir los experimentos del paper y comparar el efecto de la auto-destilacion con LPIPS frente a L1.
- Benchmarking de metricas generativas: los pares baseline/SD son utiles para validar implementaciones de FID, rFID, precision y recall sobre muestras EMA a 50k.
- Docencia y divulgacion: ejemplos ligeros de generacion adversarial a 256x256 que se ejecutan en una sola GPU consumer, utiles para explicar GANs en cursos.
- Baseline para nuevas tecnicas de destilacion: el repositorio y los pesos sirven como punto de partida para experimentar con otras perdidas o dominios.

## Benchmarks y rendimiento

Resultados del paper (Tabla 1, generador EMA, 50k muestras, rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID | rFID | Precision | Recall |
|---|---|---|---|---|---|---|
| `ffhq256-baseline.pkl` | FFHQ 256 | ProjectedGAN | 3.90 | 79.344 ± 7.644 | 0.662 | 0.439 |
| `ffhq256-sd.pkl` | FFHQ 256 | ProjectedGAN + SD (LPIPS) | 3.15 | 14.103 ± 2.091 | 0.666 | 0.452 |
| `ffhq256-sd-l1.pkl` | FFHQ 256 | ProjectedGAN + SD (L1) | 3.35 | 34.394 ± 3.555 | 0.669 | 0.446 |
| `church256-baseline.pkl` | LSUN Church 256 | ProjectedGAN | 2.11 | 5.725 ± 1.256 | 0.561 | 0.474 |
| `church256-sd.pkl` | LSUN Church 256 | ProjectedGAN + SD (LPIPS) | 1.91 | 1.917 ± 0.279 | 0.605 | 0.446 |
| `church256-sd-l1.pkl` | LSUN Church 256 | ProjectedGAN + SD (L1) | 2.18 | 2.950 ± 0.462 | 0.607 | 0.429 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos fuera de las variantes del propio paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un generador FastGAN a 256x256, el uso es moderado y cabe en GPUs consumer, aunque no se aporta cifra concreta.
- GPU recomendadas: no disponible. Por el tipo de arquitectura, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para inferencia; el entrenamiento se realizo con batches de 64 y estadisticas de 8 GPUs.
- Cabe en GPU consumer: si, segun la naturaleza del generador FastGAN, aunque no se documenta el consumo exacto.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue se realiza mediante el repositorio de GitHub `Antollo/sd-gan` y los scripts de evaluacion en `scripts/eval/README.md`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | FID (FFHQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-GAN (este) | Projected GAN + SD | no disponible | 256x256 | 3.15 (SD LPIPS) | MIT | Hugging Face + GitHub |
| Projected GAN (baseline del paper) | Projected GAN | no disponible | 256x256 | 3.90 | MIT (segun repo) | Incluido en este repositorio |
| StyleGAN2 | GAN | no disponible | 256x256+ | no disponible en esta ficha | no disponible | Ampliamente disponible |
| FastGAN | GAN | no disponible | 256x256+ | no disponible en esta ficha | no disponible | Ampliamente disponible |

No se dispone de datos homogeneos de FID para StyleGAN2 o FastGAN en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a las variantes del propio paper.

## Limitaciones y advertencias

- Modelo de generacion de imagenes incondicional: no acepta prompts de texto ni permite control fino del contenido generado.
- Solo dos dominios (rostros FFHQ y edificios LSUN Church) a 256x256; no generaliza a otras categorias sin reentrenamiento.
- Riesgo de sesgos en los datasets de origen: FFHQ y LSUN Church pueden reflejar sesgos demograficos y geograficos en los rostros y arquitecturas generados.
- No apto para generacion de caras con fines de suplantacion o desinformacion; requiere evaluacion etica y legal antes de uso en produccion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre los pesos ni sobre el contenido generado.
- Formato de pesos `.pkl` (pickle): requiere confianza en la fuente y precaucion al deserializar; no es un formato estandar de despliegue como safetensors.
- Sin soporte de cuantizacion documentado ni de frameworks de inferencia de LLM.
- No hay informacion sobre latencia, throughput ni requisitos exactos de VRAM.
- Las metricas rFID presentan alta varianza en FFHQ baseline (± 7.644), lo que debe tenerse en cuenta al comparar ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-projected-gan
- Paper (arXiv): https://arxiv.org/abs/2605.08577
- Project page: https://antollo.github.io/sd-gan
- GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluacion: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
