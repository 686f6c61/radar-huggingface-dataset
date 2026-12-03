# embed2scale/odadi

## Resumen

ODADi (Online Detection and Attribution of Forest Disturbances) es un repositorio de pesos de modelos publicado por el equipo del proyecto europeo Embed2Scale, coordinado desde la Universidad de Zúrich (contacto: Damien Robert). Su objetivo es detectar perturbaciones forestales y atribuir su causa a partir de series temporales de imágenes de los satélites Sentinel-1 (radar de apertura sintética) y Sentinel-2 (óptico multiespectral), procesando las imágenes a medida que llegan en flujo continuo.

El repositorio se encuentra en estado de anuncio: en el momento de la consulta no contiene pesos entrenados. La model card indica que los modelos se publicarán en diciembre de 2026, junto con el conjunto de datos de referencia alojado en Hugging Face. Por tanto, la información disponible sobre arquitectura, tamaño, contexto y entrenamiento es prácticamente nula; esta ficha recoge lo declarado y marca explícitamente como no disponible todo lo que el autor no ha especificado.

La relevancia del proyecto reside en su enfoque operativo: no se trata de un modelo de clasificación estática de imágenes, sino de un sistema de monitorización continua de cubierta forestal que combina dos fuentes satelitales heterogéneas y añade atribución causal de la perturbación (tala, incendio, estrés hídrico, etc.). Esto lo sitúa en la intersección entre teledetección, aprendizaje sobre series temporales y sistemas de alerta temprana medioambiental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo para series temporales de observación de la Tierra; sin detalle publicado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo multimodal satelital, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio sin pesos publicados aún) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La model card únicamente describe la tarea: detección en línea de perturbaciones forestales y atribución de su causa a partir de series temporales de Sentinel-1 y Sentinel-2. No se especifica si se trata de un transformer, una red convolucional temporal, un modelo híbrido o un enfoque basado en state space models, ni tampoco el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens o muestras, ni si se emplearon técnicas de ajuste fino supervisado, RLHF o DPO.

Lo que sí se declara es la existencia de un conjunto de datos de referencia propio (`embed2scale/odadi`) que se publicará junto con los pesos en diciembre de 2026, lo que sugiere un pipeline de entrenamiento y evaluación reproducible. El proyecto está financiado por Horizon Europe (grant agreement No 101131841) y por la Secretaría de Estado de Educación, Investigación e Innovación de Suiza (SERI).

## Capacidades

- Detección de perturbaciones forestales sobre series temporales de imágenes satelitales, procesando nuevas observaciones a medida que llegan (modo en línea).
- Atribución de la causa de la perturbación, según lo declarado en la model card.
- Fusión de dos modalidades de observación de la Tierra: Sentinel-1 (SAR) y Sentinel-2 (óptico multiespectral).
- Procesamiento de series temporales, no de imágenes aisladas.
- No se declaran capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni agentes; el modelo no es un LLM.
- Soporte multilingüe: no aplica.

## Casos de uso

- Monitorización de deforestación a escala regional: el modelo procesaría las nuevas escenas Sentinel-1 y Sentinel-2 de un área de interés para emitir alertas de cambio en la cubierta forestal, aprovechando la naturaleza en línea del sistema.
- Verificación de cumplimiento de normativa forestal: las administraciones podrían contrastar declaraciones de tala autorizada con las detecciones del modelo y su atribución de causa.
- Alimentación de sistemas de alerta temprana de incendios: la combinación de SAR y óptico permite detectar cambios estructurales en la vegetación incluso con cobertura nubosa, situación en la que Sentinel-2 por sí solo falla.
- Seguimiento de proyectos de restauración y créditos de carbono: la serie temporal permite auditar la persistencia de la cubierta forestal y detectar reversiones.
- Investigación climática y ecológica: generación de series etiquetadas de perturbaciones con causa atribuida para estudios de dinámica forestal.
- Integración en plataformas de observación de la Tierra (por ejemplo, Copernicus o servicios nacionales) como módulo de análisis continuo sobre catálogos de imágenes.
- Validación y calibración de otros productos de cambio forestal: el dataset de referencia anunciado permitiría comparar detecciones entre sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al no ser un modelo de lenguaje, estas herramientas probablemente no sean aplicables, pero el autor no especifica el stack de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación con alternativas de detección de perturbaciones forestales.

## Limitaciones y advertencias

- El repositorio no contiene pesos en el momento de la consulta; la model card indica una publicación prevista para diciembre de 2026. No es utilizable en producción.
- No se ha publicado información sobre arquitectura, tamaño, datos de entrenamiento ni evaluación, por lo que no es posible valorar su calidad técnica.
- La atribución de causa de perturbaciones es una tarea propensa a error: distintas causas (tala, incendio, viento, sequía) pueden producir señales espectrales y radar similares.
- La dependencia de Sentinel-1 y Sentinel-2 limita la aplicabilidad a zonas con cobertura satelital adecuada y a la resolución espacial y temporal de ambas misiones.
- La licencia MIT permite uso comercial, pero al no existir pesos publicados no puede ejercerse todavía.
- No se declaran sesgos conocidos ni limitaciones geográficas; la ausencia de esta información no implica que no existan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/embed2scale/odadi
- Código: https://github.com/embed2scale/odadi
- Dataset de referencia (anunciado): https://huggingface.co/datasets/embed2scale/odadi
- Colección del proyecto: https://huggingface.co/collections/embed2scale/odadi
- Proyecto Embed2Scale: https://embed2scale.eu
- Contacto: Damien Robert, Universidad de Zúrich, damien.robert@uzh.ch
