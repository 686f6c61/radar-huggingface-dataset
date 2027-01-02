# HorizonRobotics/HWM-0-HandsOn

## Resumen

HWM-0 HandsOn es un conjunto de pesos de política (policy) para el modelo HWM-0 de HorizonRobotics, distribuido a través de Hugging Face con la librería `hwm` y etiquetado para la tarea de robótica (`pipeline_tag: robotics`). El snapshot corresponde a los pesos oficiales destinados a la suite de evaluación simulada HandsOn e incluye el transformer HWM-0 en formato Safetensors, un codificador de texto congelado, un VAE de vídeo congelado, además del scheduler y los ajustes de procesador definidos en `model_index.json`.

El modelo se publica bajo licencia Apache 2.0 por Beijing Horizon Information Technology Co., Ltd. y está orientado a flujos de trabajo de robótica simulada, donde el transformer actúa como política condicionada por texto y observaciones visuales. El repositorio ocupa 27,4 GB y fue creado el 16 de diciembre de 2026, con última actualización el 28 de diciembre de 2026.

La relevancia actual radica en que se trata de un lanzamiento reciente (diciembre de 2026) con integración directa en el ecosistema `diffusers`/`hwm`, lo que facilita la reproducción de la evaluación HandsOn y su uso como referencia para investigación en políticas robóticas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 (pipeline con codificador de texto congelado y VAE de vídeo congelado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con `SHA256SUMS` para verificación de integridad) |

## Arquitectura y entrenamiento

La model card describe un pipeline compuesto por un transformer HWM-0 como política principal, un codificador de texto congelado y un VAE de vídeo congelado, junto con un scheduler y ajustes de procesador declarados en `model_index.json`. La inclusión de un VAE de vídeo y de un codificador de texto sugiere un modelo multimodal condicionado por instrucciones textuales y observaciones visuales, típico de políticas robóticas basadas en difusión o en modelos generativos condicionados.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de ajuste. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El snapshot se presenta explícitamente como los pesos de política para la suite oficial de evaluación simulada HandsOn, sin información adicional sobre el procedimiento de entrenamiento.

## Capacidades

- Generación de acciones de política robótica en entornos simulados de la suite HandsOn.
- Condicionamiento multimodal: pipeline con codificador de texto congelado y VAE de vídeo congelado, lo que implica entrada textual y visual.
- Integración con la librería `hwm` y con el ecosistema `diffusers` (etiqueta `diffusers` presente en los tags del repositorio).
- Verificación de integridad de pesos mediante `SHA256SUMS`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).

## Casos de uso

- Reproducción de la evaluación HandsOn: el snapshot está diseñado específicamente para ejecutar la suite oficial simulada HandsOn, por lo que su uso principal es replicar los resultados de referencia del modelo en ese benchmark.
- Investigación en políticas robóticas multimodales: sirve como punto de partida para comparar arquitecturas de política condicionada por texto y vídeo en entornos simulados.
- Desarrollo de pipelines de robótica simulada con `diffusers`/`hwm`: al incluir `model_index.json` con los componentes del pipeline, permite cargar el modelo directamente en flujos de inferencia estándar.
- Experimentación con codificadores congelados: la presencia de un codificador de texto y un VAE de vídeo congelados facilita estudios de ablación centrados únicamente en el transformer de política.
- Benchmarking interno de hardware: el tamaño de 27,4 GB permite evaluar requisitos de VRAM y throughput en distintas GPU antes de escalar a modelos mayores.
- Verificación y auditoría de pesos: el archivo `SHA256SUMS` permite validar la integridad de la descarga manual en entornos de producción o investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 27,4 GB, lo que da una cota inferior del espacio en disco necesario para el snapshot completo (transformer, codificador de texto, VAE de vídeo, scheduler y procesador).
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en Safetensors de ese tamaño, se requiere al menos una GPU con capacidad suficiente para alojar el conjunto de componentes, probablemente en el rango de 24-80 GB según precisión, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del snapshot (27,4 GB) sugiere que no cabe en GPU de consumo de gama media sin cuantización, pero no se documentan variantes cuantizadas.
- Opciones de despliegue: integración con la librería `hwm` y con `diffusers` (según los tags y `model_index.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (políticas robóticas multimodales para evaluación simulada) es específica y no se ofrecen referencias a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 HandsOn | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (HorizonRobotics/HWM-0-HandsOn) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre únicamente los pesos del modelo; no otorga derechos sobre los datasets de benchmark, simuladores ni recursos de robots asociados.
- Al redistribuir los pesos o derivados, es obligatorio incluir la licencia, marcar los archivos modificados y conservar los avisos de copyright y atribución, incluidos los de `NOTICE.md` (sección 4 de la licencia).
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas, pero tampoco se aporta información que permita descartarlos.
- El modelo está orientado a la suite simulada HandsOn; su transferencia a robots físicos o a otros entornos no está validada en la documentación.
- No se publican benchmarks ni métricas de rendimiento, por lo que no es posible evaluar su calidad frente a alternativas.
- El número de descargas (77) y de likes (0) es bajo, lo que indica un modelo muy reciente y con poca validación comunitaria.
- No se ofrecen variantes cuantizadas ni guías de despliegue en hardware de consumo, lo que limita su uso fuera de entornos con GPU de alta capacidad.
- Los idiomas soportados no están informados, lo que impide garantizar un comportamiento multilingüe fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn
- Licencia Apache 2.0 (referenciada en el repositorio): https://huggingface.co/HorizonRobotics/HWM-0-HandsOn/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn/blob/main/NOTICE.md
- Verificación de integridad: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn/blob/main/SHA256SUMS
