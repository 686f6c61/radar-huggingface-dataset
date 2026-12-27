# micdun/merlin-lungblue-v1

## Resumen

merlin-lungblue-v1 es un ajuste fino denso (todos los pesos entrenables) del modelo multimodal Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. El modelo toma imagenes de TC abdominal y genera hallazgos en formato si/no y, en la misma fila, un informe radiological descriptivo, según el patrón "finding yes/no, report" del dataset Merlin.

El entrenamiento se realizó sobre 32.349 filas del split de entrenamiento de Merlin (TC abdominal), lo que equivale a unos 159 millones de tokens, con una entrada consistente en 64 cortes axiales a 336 píxeles empaquetados como un único vídeo a 1 fps. Se trata de un modelo de investigación, sin validación retenida, que hereda la arquitectura Qwen2.5-VL 3B (visión-lenguaje) y el formato de pesos safetensors compatible con transformers.

Su relevancia práctica reside en demostrar cómo un ajuste fino especializado sobre un modelo multimodal de 3B parámetros puede cubrir una tarea concreta (análisis de TC abdominal) con un coste de inferencia moderado. La principal particularidad técnica es la codificación en canales RGB de ventanas Hounsfield: en este modelo, el canal azul usa una ventana pulmonar calculada sobre el canal rojo de 8 bits, lo que exige replicar exactamente esa codificación en inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal visión-lenguaje), base Qwen/Qwen2.5-VL-3B-Instruct |
| Parámetros totales | 3.754.622.976 (~3,75 B) |
| Parámetros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles (pesos publicados en bf16; safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 7,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un modelo multimodal de 3,75 mil millones de parámetros que procesa texto e imágenes/vídeo. El ajuste denso permite entrenar todos los pesos. La entrada específica de este modelo son volúmenes de TC abdominal representados como vídeos de 64 cortes axiales a 336 píxeles, a 1 fps, con tres ventanas Hounsfield empaquetadas en RGB: rojo = ventana amplia (-1024 a 1024), verde = tejido blando (-150 a 250), azul = ventana pulmonar (-1350 a 150) calculada sobre el canal rojo de 8 bits. Es crítico usar esta codificación en inferencia, ya que difiere de la ventana hepática original (-5 a 145) del modelo de referencia.

El entrenamiento consistió en 1 época con AdamW, tasa de aprendizaje 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (1 por GPU x 48 pasos de acumulación x 4 GPU), lo que equivalió a 169 pasos de optimizador. La pérdida es la media sobre todos los tokens supervisados de cada paso; se supervisa cada turno del asistente y se enmascaran tokens de imagen y vídeo, turnos de usuario y cabeceras de rol. Los pesos se mantuvieron en float32 con autocast bf16 y se guardaron en bf16. La pérdida final fue ~1,07 (1,19 de media en la época). No se realizó evaluación con conjunto retenido.

## Capacidades

- Generación de texto a partir de imágenes y vídeos de TC abdominal (pipeline image-text-to-text).
- Clasificación binaria de hallazgos ("finding yes/no") por fila.
- Generación de informes descriptivos de TC abdominal (un informe por fila).
- Procesamiento de volumen TC como vídeo de 64 cortes axiales a 336 px, a 1 fps.
- Razonamiento multimodal secuencial sobre cortes axiales de cabeza a pies.
- Compatibilidad con transformers (clase Qwen2_5_VLForConditionalGeneration) y con text-generation-inference (tags del Hub).
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (visión general, texto, tool calling, agentes): no verificadas específicamente para este ajuste.
- No se documenta soporte de thinking mode, audio ni visión 3D nativa.

## Casos de uso

- Investigación en radiología automatizada: generar hallazgos binarios "finding yes/no" e informe descriptivo sobre TC abdominal usando exactamente la codificación RGB (ventana amplia, tejido blando, ventana pulmonar) descrita.
- Prototipado de pipelines de informes asistidos por IA: integrar el modelo en un sistema de segunda lectura que consuma series de TC empacadas como vídeo de 64 cortes.
- Evaluación académica de modelos multimodal con fines de comparación: al estar basado en Qwen2.5-VL-3B-Instruct, sirve de línea base reproducible para estudios de ajuste fino sobre datasets de TC abdominal.
- Extracción de estructura de informes: generar respuestas en formato controlado (sí/no + informe) para poblar bases de datos de anotaciones a partir de TC.
- Pruebas de concepto en entornos con recursos GPU limitados: con 3,75 B parámetros puede desplegarse en una GPU consumer de gama alta y validar el flujo de codificación de ventanas Hounsfield.
- Auditoría de codificaciones de imagen médica: estudiar el impacto de sustituir la ventana hepática por la pulmonar en la calidad de los informes generados.
- Educación y formación: mostrar cómo el empaquetado RGB de ventanas HU afecta al rendimiento de un modelo multimodal sobre datos radiológicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la pérdida de entrenamiento final fue ~1,07 (media de 1,19 en la época) y que no se ha realizado evaluación con conjunto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~7,5 GB de pesos más activaciones y caché; orientativamente entre 9 y 12 GB según longitud de contexto y tamaño del lote.
- En cuantización de 8 bits se puede reducir a ~4-5 GB; en 4 bits, ~2-3 GB (las cuantizaciones no están publicadas, habría que generarlas con herramientas de terceros).
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB), RTX 3090 (24 GB).
- Cabe en GPU consumer de gama alta (RTX 3090, RTX 4090) en bf16 o cuantizado; en GPUs de 8-12 GB solo con cuantización.
- Opciones de despliegue: transformers (clase Qwen2_5_VLForConditionalGeneration), text-generation-inference (TGI), vLLM si soporta Qwen2.5-VL; llama.cpp/Ollama requerirían conversión previa a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles; el repositorio tiene 7,5 GB y las descargas registradas son 0 en el momento de la consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| merlin-lungblue-v1 | 3,75 B (denso, multimodal) | No disponible | No disponible | Hugging Face, safetensors, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3,75 B (denso, multimodal) | Según el modelo base (no indicado aquí) | Según el modelo base (no indicada aquí) | Hugging Face |
| ct-dense-v2-toknorm (mismo autor, receta similar) | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de benchmarks ni de evaluación retenida de merlin-lungblue-v1 que permitan comparar rendimiento. Se indica "no disponible" ante cualquier afirmación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card indica explícitamente "Research model. Not for clinical use."
- Sin evaluación retenida: no se ha verificado el rendimiento en datos no vistos, por lo que la fiabilidad en producción no está establecida.
- Sesgos desconocidos: no se reporta análisis de sesgos del dataset Merlin ni del ajuste.
- Riesgo de alucinación: típico en modelos de lenguaje multimodal sin evaluación de fidelidad clínica; no hay datos de tasas de error.
- Restricciones de licencia: no disponibles en la información proporcionada; antes de uso comercial hay que consultar la licencia del repo y la del modelo base Qwen2.5-VL-3B-Instruct.
- Dependencia estricta de la codificación RGB: usar una ventana azul distinta a la ventana pulmonar (-1350 a 150) o ventanas rojo/verde distintas degrada o invalida los resultados.
- Contexto e idiomas no documentados: no se puede asumir soporte multilingüe ni una longitud de contexto concreta.
- Datos: el ajuste se hizo sobre una única época y sin split de validación; la pérdida de 1,07 no equivale a una métrica clínica.
- Advertencia de despliegue: el repo pesa 7,5 GB y tiene 0 descargas; conviene verificar integridad y reproducibilidad en el propio entorno antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/merlin-lungblue-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Referencia de receta del mismo autor: https://huggingface.co/micdun/ct-dense-v2-toknorm
