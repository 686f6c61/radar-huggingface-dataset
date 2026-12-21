# halleewong/segmento

## Resumen

Segmento es un modelo de segmentación de imágenes biomédicas 3D en contexto (in-context learning), desarrollado por Hallee E. Wong, Etienne Chollet, Neel Dey, Andrew Hoopes, John Guttag y Adrian V. Dalca (MIT CSAIL). Dado un conjunto de contexto formado por unas pocas imágenes 3D con sus mapas de etiquetas (máscaras densas o garabatos), Segmento segmenta esas mismas etiquetas en imágenes nuevas sin necesidad de fine-tuning.

El modelo resuelve un problema clásico en imagen médica: adaptar un segmentador a una nueva tarea o modalidad sin reentrenar. Con solo 94,6 millones de parámetros en float32, es lo bastante pequeño para ejecutarse en GPU de consumo y, de hecho, el proyecto incluye una demo en navegador basada en ONNX. La relevancia actual reside en que propone una alternativa práctica a los pipelines de entrenamiento específicos por tarea, con pesos publicados en safetensors y ONNX bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de segmentación 3D con extractor de características y cabeza de atención cruzada (cross-attention); no disponible el detalle exacto de capas |
| Parámetros totales | 94,6 M (float32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (contexto en el sentido de in-context learning: unas pocas imágenes 3D de ejemplo; volumen de entrada de 128³ vóxeles en el encoder ONNX) |
| Tipos de cuantización | float32 (pesos safetensors), float16 (pesos ONNX, cómputo en float32) |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Segmento se compone de un extractor de características que convierte un volumen de 128³ vóxeles en características por vóxel y una cabeza de segmentación con atención cruzada que relaciona la imagen objetivo con las imágenes y etiquetas de contexto. El modelo opera en 3D sobre volúmenes biomédicos y acepta como contexto tanto máscaras densas como garabatos (scribbles), lo que flexibiliza la anotación.

No se dispone de información sobre el número de tokens o volúmenes de entrenamiento, la composición del dataset ni sobre si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación destacable es el enfoque de segmentación en contexto sin fine-tuning, con pesos publicados como estado del modelo en safetensors y como dos grafos ONNX (encoder y cabeza) para inferencia en navegador.

## Capacidades

- Segmentación de imágenes biomédicas 3D a partir de un conjunto de contexto con etiquetas.
- Acepta máscaras densas o garabatos como etiquetas de contexto.
- Aprendizaje en contexto (in-context learning) sin fine-tuning.
- Salida como mapa de etiquetas en la rejilla de vóxeles de la imagen objetivo.
- Soporte de formatos de imagen médica NIfTI, MGH y NRRD, y objetos `vx.Volume`.
- Inferencia en navegador mediante los grafos ONNX incluidos.
- No dispone de capacidades de texto, código, tool calling, agentes ni visión 2D general.

## Casos de uso

- Segmentación de órganos en resonancia magnética: se proporcionan unas pocas imágenes con sus máscaras de contexto y el modelo predice las etiquetas en pacientes nuevos sin reentrenar.
- Anotación asistida con garabatos: el clínico marca trazos aproximados en unas pocas imágenes y Segmento propaga esas etiquetas al resto del volumen, reduciendo el tiempo de etiquetado.
- Adaptación rápida a nuevas modalidades de imagen: ante una modalidad no vista (por ejemplo, una secuencia distinta), basta con aportar ejemplos de contexto en lugar de construir un pipeline de entrenamiento.
- Investigación en datasets biomédicos: segmentación exploratoria de volúmenes NIfTI/MGH/NRRD en estudios con pocas anotaciones.
- Demo interactiva en navegador: los grafos ONNX permiten probar el modelo en la página del proyecto sin instalar dependencias.
- Integración en pipelines de análisis de imagen médica: el predictor devuelve un `vx.Volume` que puede guardarse como NIfTI y encadenarse con herramientas de postprocesado o renderizado 3D (extra `vtk`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en float32 ocupan 378 MB y el volumen de entrada del encoder ONNX es de 128³ vóxeles, por lo que el pico de memoria dependerá de las activaciones.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en CUDA (`device="cuda"` en el ejemplo de uso) y también en navegador vía ONNX.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (94,6 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: librería `segmento` (instalable con `pip install -e .`), inferencia ONNX en navegador y ejecución en CUDA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas con modelos similares en la información proporcionada. Como referencia estructural, el modelo comparte categoría con segmentadores biomédicos 3D basados en aprendizaje en contexto, pero no se han facilitado métricas que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Segmento | 94,6 M | No disponible | Apache 2.0 | Hugging Face, GitHub, demo en navegador |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo.
- Riesgo de alucinación en el sentido de segmentaciones incorrectas: no se han publicado evaluaciones de fiabilidad en la información disponible.
- El modelo está orientado a imagen biomédica 3D; no soporta texto ni otros dominios.
- Idiomas soportados: no disponible (no aplica a un modelo de imagen).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del proyecto y de los datasets empleados en el entrenamiento, no detallados.
- Es un preprint (arXiv v1, etiqueta `v0.1`); los pesos pueden cambiar en futuras versiones del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es limitada.
- No se especifican requisitos de memoria ni latencias para producción.

## Enlaces

- Hugging Face: https://huggingface.co/halleewong/segmento
- Página del proyecto y demo: https://segmento.csail.mit.edu
- Código: https://github.com/halleewong/Segmento
- Paper: https://arxiv.org/abs/2612.18696
