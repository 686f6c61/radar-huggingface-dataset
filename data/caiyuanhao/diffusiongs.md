# CaiYuanhao/DiffusionGS

## Resumen

DiffusionGS es un modelo de generación y reconstrucción 3D a partir de una única imagen (image-to-3D) presentado en ICCV 2025. Lo desarrolla Cai Yuanhao y propone "hornear" Gaussian Splatting dentro del denoiser de un modelo de difusión, de modo que la generación 3D se realiza en una sola etapa, de forma rápida y escalable, sin necesidad de pipelines multi-etapa de optimización por instancia. El modelo cubre tanto generación a nivel de objeto como a nivel de escena, con resoluciones espaciales de 256x256 y 512x512, y permite exportar mallas en el caso de objetos.

A diferencia de enfoques como LRM o métodos basados en SDS, DiffusionGS integra la representación de Gaussian Splatting directamente en el proceso de difusión, lo que reduce la latencia y mejora la escalabilidad. Se publican tres modelos entrenados para distintas tareas (objeto y escena) y se ofrece demo online en Hugging Face Spaces, además del código en GitHub.

El repositorio en Hugging Face ocupa 11,3 GB, tiene licencia Apache 2.0, está etiquetado únicamente para inglés y acumula 157 descargas y 2 likes en el momento de la consulta. Es relevante ahora porque combina dos líneas de investigación activas (difusión y Gaussian Splatting) en un pipeline de una sola etapa con salida directa utilizable (nube de puntos gaussianos y malla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con Gaussian Splatting integrado en el denoiser (single-stage image-to-3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; la entrada es imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 11,3 GB; la model card no detalla formatos) |

## Arquitectura y entrenamiento

DiffusionGS es un modelo de difusión para image-to-3D que "hornea" Gaussian Splatting en el denoiser, de forma que cada paso de difusión predice directamente parámetros de gaussianas 3D en lugar de operar en un espacio latente intermedio que requiera una etapa posterior de optimización. Esto permite una generación de una sola etapa, rápida y escalable, frente a pipelines que combinan generación multivista y reconstrucción o que optimizan representaciones por instancia.

La model card indica tres modelos entrenados para generación image-to-3D a nivel de objeto y de escena, con resoluciones espaciales de 256x256 y 512x512. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF/DPO (no aplicables en este dominio). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El modelo está asociado al paper arXiv:2411.14384 y aceptado en ICCV 2025.

## Capacidades

- Generación 3D a partir de una única imagen de referencia (image-to-3D).
- Generación a nivel de objeto con exportación de malla (mesh exportation).
- Generación a nivel de escena (scene-level generation) con salida de vídeo renderizado en la demo.
- Producción de nubes de puntos gaussianos (Gaussian point clouds) descargables.
- Salida multimodal: imagen de entrada, nubes de puntos y malla.
- Resoluciones espaciales de 256x256 y 512x512 según el modelo.
- Generación en una sola etapa (single-stage), sin optimización por instancia.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de una imagen conceptual se obtiene una nube gaussiana y, en el caso de objetos, una malla exportable, lo que acelera la creación de borradores de assets antes del modelado final.
- Reconstrucción de objetos para comercio electrónico: generar representaciones 3D de productos desde una foto para visores interactivos o fichas de producto con vista 360 grados.
- Digitalización de escenas para realidad aumentada y virtual: el modelo de escena permite obtener una representación 3D navegable desde una imagen, útil para previsualizaciones de interiorismo o montajes.
- Generación de assets para impresión 3D: la exportación de malla en el modelo de objeto facilita obtener geometría lista para slicers, previa limpieza y reparación.
- Creación de contenido para pipelines de VFX y animación: nubes gaussianas como base para renderizado volumétrico o como referencia de bloqueo (blocking) en preproducción.
- Investigación en visión 3D: reproducción de experimentos de image-to-3D single-stage con Gaussian Splatting, comparación con métodos multi-etapa y evaluación de la calidad geométrica.
- Demos interactivas sin instalación: uso de los Spaces de objeto y escena para validar la calidad del modelo antes de desplegarlo localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 11,3 GB, lo que da una referencia del tamaño de los pesos, pero no se detalla el consumo en GPU.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer? no disponible; sin datos de VRAM no se puede confirmar.
- Opciones de despliegue: se ofrece demo online en Hugging Face Spaces (objeto y escena) y código en GitHub (Open-DiffusionGS); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGS | no disponible | 256x256 y 512x512 | Difusión single-stage con Gaussian Splatting | Apache 2.0 | Hugging Face + GitHub + Spaces |
| Alternativas image-to-3D (p. ej. LRM, TripoSR, TRELLIS) | no disponible en esta ficha | no disponible | Mayoritariamente transformer/multi-etapa | varía | varía |

No se dispone de datos de benchmarks ni de especificaciones de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets 3D concretos puede heredar sesgos de categoría y estilo de dichos datos.
- Riesgo de alucinación geométrica: como modelo generativo, puede producir geometría plausible pero incorrecta en zonas ocluidas o poco representadas en la imagen de entrada.
- Limitaciones de idioma: el repo está etiquetado solo para inglés; la entrada es una imagen, por lo que el idioma afecta principalmente a la documentación y a posibles prompts asociados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las licencias de los datasets y pesos de terceros que pudieran haberse utilizado.
- Caveats para producción: no se han publicado latencias, requisitos de VRAM ni métricas de calidad; el repo de 11,3 GB implica un coste de almacenamiento y despliegue considerable; la exportación de malla puede requerir post-procesado (reparación topológica, decimación) antes de su uso industrial.
- La información disponible no detalla el pipeline de cuantización ni formatos de pesos alternativos, lo que limita la planificación de despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/DiffusionGS
- Dataset: https://huggingface.co/datasets/CaiYuanhao/DiffusionGS
- Demo objeto: https://huggingface.co/spaces/CaiYuanhao/DiffusionGS-Object
- Demo escena: https://huggingface.co/spaces/CaiYuanhao/DiffusionGS-Scene
- Paper (arXiv): https://arxiv.org/abs/2411.14384
- GitHub: https://github.com/caiyuanhao1998/Open-DiffusionGS
- Página del proyecto: https://caiyuanhao1998.github.io/project/DiffusionGS/
- Artículo en Zhihu: https://zhuanlan.zhihu.com/p/1962623398749372601
