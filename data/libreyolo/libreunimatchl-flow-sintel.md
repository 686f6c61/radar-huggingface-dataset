# LibreYOLO/LibreUniMatchl-flow-sintel

## Resumen

LibreUniMatchl-flow-sintel es un checkpoint de estimación de flujo óptico empaquetado para la librería LibreYOLO, dentro de su tarea `flow`. No se trata de un modelo de lenguaje, sino de una red de visión por computador derivada de UniMatch (arquitectura GMFlow+ con refinamiento por regresión local), concretamente la variante `gmflow-scale2-regrefine6` afinada sobre el conjunto de datos MPI Sintel. El autor del empaquetado es el proyecto LibreYOLO; el trabajo original procede de autonomousvision (Universidad de Tubinga y MPI-IS), publicado en el paper "Unifying Flow, Stereo and Depth Estimation" (IEEE TPAMI 2023).

El modelo resuelve el problema de correspondencia densa entre dos fotogramas consecutivos: dada una pareja de imágenes, devuelve un campo de flujo de dimensiones (H, W, 2) en píxeles sobre el lienzo original, que puede visualizarse con la rueda de color de Middlebury. Su relevancia práctica está en que permite integrar estimación de flujo óptico de calidad académica en un pipeline unificado de visión (la API de LibreYOLO), sin gestionar por separado el código y los pesos de UniMatch.

El repositorio es extremadamente ligero (0,0 GB según Hugging Face, probablemente por redondeo), acumula 68 descargas y ninguna valoración, y se publicó en noviembre de 2026. Las modificaciones respecto al checkpoint original son exclusivamente de metadatos: los tensores se almacenan sin cambios dentro del esquema de checkpoint de LibreYOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GMFlow+ (UniMatch) con escala 2 y 6 pasos de refinamiento por regresión local |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de dos imágenes) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (interpretación divulgada por LibreYOLO; el publicador original no emitió licencia separada para los pesos) |
| Formato de pesos | checkpoint `.pt` con esquema LibreYOLO (tarea `flow`); tensores originales sin modificar |

## Arquitectura y entrenamiento

La arquitectura subyacente es GMFlow+, el componente de flujo óptico del marco unificado UniMatch. Se trata de una red de emparejamiento denso que combina una etapa de correlación global a escala 2 con seis iteraciones de refinamiento mediante regresión local, lo que permite recuperar detalles finos en regiones con movimiento complejo u oclusiones. El checkpoint concreto parte de los pesos `gmflow-scale2-regrefine6-sintelft-6e39e2b9.pth` del MODEL_ZOO de UniMatch, correspondientes al ajuste fino sobre MPI Sintel.

No se dispone de información sobre el número de tokens, la composición exacta del dataset de entrenamiento ni el uso de RLHF/DPO (categorías no aplicables a este tipo de modelo). El ajuste fino sobre Sintel es el factor determinante del comportamiento: mejora la precisión en escenas sintéticas con movimiento no rígido y grandes desplazamientos, a costa de possible especialización excesiva respecto a dominios reales.

## Capacidades

- Estimación de flujo óptico denso entre pares de imágenes, con salida de campo (dx, dy) en píxeles sobre el lienzo original.
- Visualización del flujo mediante la rueda de color de Middlebury (`r.flow.to_rgb()`).
- Integración con la API de LibreYOLO: `LibreYOLO("LibreUniMatchl-flow-sintel.pt")` y llamada con una lista de rutas de imagen.
- Manejo de grandes desplazamientos y movimiento no rígido gracias al refinamiento local en seis pasos.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión de alto nivel, audio ni generación de texto.

## Casos de uso

- Estabilización de vídeo: estimar el flujo entre fotogramas consecutivos para compensar movimiento de cámara y aplicar warping temporal, aprovechando la salida densa por píxel.
- Interpolación de fotogramas: usar el campo de flujo para sintetizar fotogramas intermedios en postproducción o reproducción a mayor tasa de refresco.
- Seguimiento de objetos y segmentación por movimiento: derivar máscaras de movimiento a partir de la magnitud del flujo para aislar regiones en movimiento en escenas de vigilancia o conducción.
- Análisis de movimiento en vídeo científico: cuantificar desplazamientos en microscopía o imagen médica donde se requiere flujo denso y subpíxel.
- Preprocesado para modelos de vídeo: alimentar módulos de predicción temporal o de profundidad con correspondencias densas entre fotogramas.
- Evaluación comparativa de algoritmos de flujo: servir como referencia afinada en Sintel dentro de experimentos académicos, dado que reproduce el checkpoint oficial de UniMatch.
- Integración en pipelines de visión con LibreYOLO: unificar detección, segmentación y flujo en una sola dependencia para prototipos rápidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error de punto final (EPE) ni comparaciones numéricas sobre Sintel, KITTI u otros conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un modelo de visión de tamaño moderado (checkpoint de GMFlow+ escala 2), se espera un consumo inferior al de los grandes modelos de lenguaje, pero no se documenta cifra concreta.
- GPU recomendadas: no disponible. Por la naturaleza del modelo, una GPU con soporte CUDA de gama media o alta (por ejemplo, RTX 3060 en adelante) sería suficiente en la mayoría de escenarios, aunque no hay confirmación del autor.
- Compatibilidad con GPU de consumo: probable, pero no confirmada en la información disponible.
- Opciones de despliegue: la vía documentada es la librería LibreYOLO (`pip install libreyolo`), que carga el checkpoint `.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreUniMatchl-flow-sintel | no disponible | no aplica | no disponible (checkpoint Sintel de UniMatch) | MIT (interpretación del empaquetador) | Hugging Face, 68 descargas |
| UniMatch (gmflow-scale2-regrefine6-sintelft) | no disponible | no aplica | referencia oficial del paper TPAMI 2023 | sin licencia de pesos separada | GitHub autonomousvision + S3 |
| GMFlow (original) | no disponible | no aplica | inferior en Sintel según el paper de UniMatch | MIT (código) | GitHub |
| RAFT | no disponible | no aplica | referencia clásica de flujo óptico | BSD-3 (código) | GitHub |

La comparativa se limita a alternativas de la misma categoría (flujo óptico denso); no se dispone de métricas numéricas para contrastar rendimiento.

## Limitaciones y advertencias

- Especialización en Sintel: el ajuste fino sobre un dataset sintético puede degradar el rendimiento en vídeo real con ruido, iluminación variable u oclusiones no representadas.
- Licencia ambigua: el publicador original no emitió una licencia específica para los pesos; el MIT aplicado por LibreYOLO es una interpretación divulgada, no confirmada por autonomousvision. Para uso comercial conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Sin métricas publicadas: no hay benchmarks que permitan validar el rendimiento antes de desplegar.
- Modelo de visión sin capacidades de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier caso de uso debe plantearse como procesamiento de imágenes.
- Dependencia de la librería LibreYOLO: la carga del checkpoint requiere su esquema específico; no es directamente interoperable con otros frameworks sin conversión.
- Sin información sobre sesgos: al no procesar lenguaje ni datos personales de forma directa, el riesgo de sesgo social es bajo, pero puede heredar sesgos de los datasets de entrenamiento (Sintel, KITTI) en cuanto a tipos de escena y condiciones de captura.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de flujo incorrecto en regiones ocluidas o sin textura, donde la red puede producir correspondencias espurias.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreUniMatchl-flow-sintel
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- UniMatch (autonomousvision): https://github.com/autonomousvision/unimatch
- Checkpoint original: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-sintelft-6e39e2b9.pth
- Paper: Xu, Zhang, Cai, Rezatofighi, Yu, Tao y Geiger, "Unifying Flow, Stereo and Depth Estimation", IEEE TPAMI 2023.
