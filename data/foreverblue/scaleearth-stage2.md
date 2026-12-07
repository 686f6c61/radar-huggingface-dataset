# ForeverBlue/ScaleEarth-Stage2

## Resumen

ScaleEarth-Stage2 es un adaptador de ajuste fino (Stage-2) del modelo ScaleEarth, un VLM especializado en teledetección y observación de la Tierra desarrollado por ForeverBlue y el grupo deep-efficiency-ntu. El adaptador implementa las variantes CS-HLoRA y SSE-U descritas en el artículo "One Adapter, Every Resolution: Gated Low-Rank Adaptation for Remote Sensing VLMs" (arXiv:2605.07562), y se entrena sobre el conjunto GeoScale-VQA manteniendo congelados tanto el backbone como la torre de visión. El resultado es un módulo ligero que se acopla al modelo base para resolver tareas de VQA sobre imágenes de satélite y escenas aéreas a múltiples resoluciones.

La propuesta técnica central es un adaptador gated de bajo rango que pretende funcionar con cualquier resolución de entrada sin necesidad de reentrenar por cada escala, un problema habitual en teledetección donde conviven imágenes de decenas de centímetros por píxel con escenas de metros por píxel. El adaptador se distribuye como un repositorio de 0,7 GB, lo que sugiere que solo contiene los pesos del adaptador y no el backbone completo (el modelo base debe descargarse por separado).

Es relevante para investigadores que trabajan con VLM en dominios geoespaciales porque ofrece un mecanismo de adaptación parametrizado y reutilizable sobre un backbone tipo Qwen3-VL, con licencia MIT y código de inferencia publicado. La información pública disponible es, no obstante, muy limitada: no hay datos de benchmarks, idiomas declarados ni detalles de composición del dataset más allá de su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador gated de bajo rango (CS-HLoRA y SSE-U) sobre backbone VLM tipo Qwen3-VL (según tags); backbone y torre de visión congelados |
| Parametros totales | no disponible (el adaptador ocupa 0,7 GB; el backbone se distribuye aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de adaptador; el comando de descarga sugiere pesos compatibles con la librería `scaleearth`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un backbone de visión-lenguaje identificado en los tags como Qwen3-VL, con la torre de visión y el backbone completamente congelados durante el entrenamiento. La innovación declarada son dos componentes: CS-HLoRA (una variante de Low-Rank Adaptation con compuertas o *gating*) y SSE-U, que según el título del artículo abordan el problema de "un adaptador para cada resolución". La motivación es que los VLM de teledetección suelen degradarse cuando la resolución de las imágenes de inferencia difiere de la de entrenamiento, y la propuesta es que un único adaptador generalice a través de escalas.

El entrenamiento se realizó sobre el dataset GeoScale-VQA (publicado por el mismo autor en Hugging Face), orientado a pregunta-respuesta visual sobre escenas de observación de la Tierra. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. El repositorio Stage-2 es la segunda etapa de un pipeline de adaptación, siendo el modelo base ForeverBlue/ScaleEarth el punto de partida.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imágenes de teledetección y escenas aéreas, incluyendo conteo de objetos (el ejemplo de la model card pregunta cuántos edificios son visibles).
- Procesamiento de imágenes a múltiples resoluciones mediante un único adaptador, según el diseño CS-HLoRA/SSE-U.
- Comprensión de imagen y texto conjunta (pipeline `image-text-to-text`).
- Integración con un backbone VLM tipo Qwen3-VL, por lo que hereda las capacidades del modelo base en la medida en que el adaptador las preserve.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Análisis de escenas satelitales para conteo de infraestructuras: el adaptador responde a preguntas como "¿cuántos edificios hay?" sobre una imagen de satélite, útil en planificación urbana y catastro.
- Monitorización de cambios en el territorio: comparar imágenes de la misma zona a distintas resoluciones y formular preguntas sobre la presencia o ausencia de elementos (vegetación, construcción, agua), aprovechando el diseño multi-resolución del adaptador.
- Inventario agrícola: consultas VQA sobre parcelas para estimar presencia de cultivos o estados fenológicos a partir de imágenes aéreas de distinta escala.
- Evaluación de daños tras catástrofes: preguntas dirigidas sobre imágenes post-evento para identificar edificios dañados o zonas inundadas, con la ventaja de que el adaptador funciona sobre resoluciones heterogéneas de fuentes de emergencia.
- Investigación en VLM geoespaciales: servir como componente de referencia para reproducir los experimentos del artículo sobre adaptación gated de bajo rango, dado que el código de inferencia está publicado.
- Prototipado rápido sobre el backbone ScaleEarth: al ser un adaptador ligero (0,7 GB) que se acopla a un modelo base ya descargado, permite experimentar con VQA de teledetección sin reentrenar el backbone completo.
- Asistencia a analistas GIS: integrar el modelo en un flujo donde el analista formula preguntas en lenguaje natural sobre recortes de imágenes y obtiene respuestas textuales como primer filtro antes de una inspección manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone ScaleEarth (no incluido en este repositorio) y de la cuantización elegida; el adaptador en sí ocupa 0,7 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; condicionada al tamaño del backbone subyacente.
- Opciones de despliegue: el autor proporciona un CLI propio (`python -m scaleearth.infer`) que carga el modelo base y el adaptador por separado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría (VLM para teledetección).

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador Stage-2; es imprescindible descargar el modelo base ForeverBlue/ScaleEarth para poder ejecutarlo.
- No se declaran idiomas soportados, por lo que no puede garantizarse un comportamiento correcto en castellano ni en otros idiomas distintos del usado en el entrenamiento (presumiblemente inglés, no confirmado).
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- Al ser un VLM, existe riesgo de alucinación en la descripción de imágenes, especialmente en escenas densas o de baja resolución; conviene validar las respuestas en contextos críticos.
- No se documentan sesgos conocidos, pero un modelo entrenado sobre un dataset de teledetección concreto (GeoScale-VQA) puede generalizar mal a regiones, sensores o condiciones atmosféricas no representadas.
- La licencia MIT permite uso comercial, pero el backbone base puede tener condiciones propias que deben verificarse por separado.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican requisitos de hardware ni formato de pesos, lo que dificulta planificar el despliegue en producción sin probar el código de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ForeverBlue/ScaleEarth-Stage2
- Modelo base: https://huggingface.co/ForeverBlue/ScaleEarth
- Dataset de entrenamiento: https://huggingface.co/datasets/ForeverBlue/GeoScale-VQA
- Artículo: https://arxiv.org/abs/2605.07562
- Repositorio de código: https://github.com/deep-efficiency-ntu/ScaleEarth
