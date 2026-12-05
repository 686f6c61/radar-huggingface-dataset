# epfl-neuroai/mirage-md

## Resumen

MIRAGE-MD es un modelo de codificación cerebral (brain encoding) desarrollado por el laboratorio NeuroAI de la EPFL. Su función no es generar texto ni imágenes, sino predecir la amplitud de respuesta fMRI en 1.412 parcelas corticales ante estímulos visuales (imágenes y vídeos cortos de unos 3 segundos). Se construye sobre el modelo multimodal Qwen3-Omni-30B-A3B-Thinking, congelado, del que extrae los estados ocultos para mapearlos mediante cabezas lineales a la actividad cerebral.

La relevancia del modelo radica en que extiende la arquitectura MIRAGE (presentada en NeurIPS 2026) desde un único dataset a cinco conjuntos de fMRI: Courtois NeuroMod (Friends y Movie10), BOLD Moments, McMahon et al., NSD y THINGS-fMRI. Esto permite obtener predicciones con un único backbone para estímulos visuales muy distintos, algo que antes requería modelos entrenados por separado.

El adaptador publicado contiene 1.237.846.409 parámetros (aproximadamente 1,24 B) y el repositorio ocupa 5,0 GB. El backbone Qwen3-Omni no se redistribuye: se descarga desde el repositorio oficial de Qwen en una revisión fijada, y su ejecución en bfloat16 requiere unos 60 GB de VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre backbone Qwen3-Omni-30B-A3B-Thinking congelado; cabezas lineales por sujeto (30 en total) sobre 1.412 parcelas cerebrales |
| Parametros totales | 1.237.846.409 (adaptador); el backbone Qwen3-Omni-30B-A3B es adicional y no se incluye en el repo |
| Parametros activos | No disponible para el adaptador; el backbone es MoE con 30B totales y 3B activos |
| Longitud de contexto | No disponible (el modelo procesa ventanas de ~3 s de vídeo o imágenes individuales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo no genera lenguaje; procesa estímulos visuales y, opcionalmente, audio y transcripciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, con `trust_remote_code=True` y código propio `modeling_mirage_md.py`) |

## Arquitectura y entrenamiento

MIRAGE-MD sigue la arquitectura MIRAGE: un backbone multimodal congelado (Qwen3-Omni-30B-A3B-Thinking) del que se leen los estados ocultos, y sobre ellos un conjunto de cabezas lineales, una por sujeto de entrenamiento (30 en total), que proyectan a 1.412 parcelas corticales. El adaptador se carga desde este repositorio y el backbone se descarga por separado desde Qwen en una revisión fijada. El modelo admite imágenes, vídeo (leyendo fotogramas), pista de audio y transcripciones con marcas temporales de palabra, aunque audio y transcripción están desactivados por defecto.

El entrenamiento se realizó sobre cinco datasets de fMRI en lugar de uno: Courtois NeuroMod (Friends y Movie10, los datos del MIRAGE original), BOLD Moments y McMahon et al. (clips de vídeo de 3 s) y NSD y THINGS-fMRI (imágenes naturales). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable dado que la tarea es de regresión y no de generación. Una innovación operativa destacable es la caché de características: como el backbone consume casi todo el cómputo, se pueden extraer las características una vez y reutilizarlas con cualquier readout, e incluso cargar solo el adaptador con `load_backbone=False` para predecir desde características guardadas sin ejecutar Qwen.

## Capacidades

- Predicción de respuestas fMRI (amplitud en 1.412 parcelas) ante imágenes y vídeos cortos de aproximadamente 3 segundos.
- Procesamiento de vídeo por ventanas temporales: la salida `betas` tiene forma `(windows, 1412)`, con una fila por ventana de ~3 s.
- Procesamiento de imágenes individuales (rutas, objetos PIL o arrays uint8 HxWx3), con salida `(1, 1412)`.
- Soporte opcional de audio y transcripciones con marcas de tiempo (palabra, inicio, duración) para estímulos audiovisuales.
- Selección de readout: `default`, `all`, `dataset:<nombre>`, `subject:<dataset>:<id>` y `subjects` (las 30 cabezas apiladas).
- Extracción y caché de características del backbone para reutilización con distintos readouts.
- Procesamiento por lotes mixto de vídeos e imágenes, con decodificación en hilos de CPU solapada con el trabajo de GPU.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.

## Casos de uso

- Investigación en neurociencia visual: estimar la respuesta cortical a estímulos nuevos y compararla con datos fMRI reales para estudiar la representación de escenas naturales y clips de vídeo.
- Evaluación de modelos de visión como predictores cerebrales: usar las predicciones de MIRAGE-MD como referencia para medir cuánto se alinea un modelo visual concreto con la actividad cortical humana en 1.412 parcelas.
- Estudios con estímulos audiovisuales: activar `audio=True` y transcripciones con el readout `dataset:friends` para modelar la influencia del sonido y el habla en la respuesta cerebral durante visionado de series.
- Análisis de series temporales de vídeo: procesar clips largos en ventanas de ~3 s y obtener una serie temporal de betas por parcela para alinear con grabaciones fMRI continuas.
- Reutilización de características en pipelines de investigación: extraer características una vez con el backbone y entrenar o comparar readouts alternativos sin volver a ejecutar Qwen, reduciendo coste computacional.
- Docencia y reproducibilidad: reproducir los resultados del paper de NeurIPS 2026 sobre los cinco datasets con un único modelo y revisiones fijadas de pesos.
- Selección de sujeto o dataset: usar `subject:<dataset>:<id>` para análisis por participante en unidades z-score del dataset correspondiente.

## Benchmarks y rendimiento

Correlación de Pearson media sobre parcelas corticales en estímulos reservados de cada dataset, promediada sobre sus sujetos, con fotogramas o imágenes como entrada:

| Readout | BOLD Moments | McMahon | NSD | THINGS-fMRI |
|---|---:|---:|---:|---:|
| Cabeza propia de cada sujeto | 0.225 | 0.264 | 0.198 | 0.134 |
| `default` | 0.186 | 0.208 | 0.148 | 0.121 |
| `all` | 0.184 | 0.243 | 0.138 | 0.110 |
| `dataset:bold-moments` | 0.204 | 0.192 | 0.113 | 0.096 |
| `dataset:friends` | 0.131 | 0.168 | 0.092 | 0.076 |
| `dataset:mcmahon` | 0.137 | 0.243 | 0.103 | 0.077 |
| `dataset:nsd` | 0.166 | 0.196 | 0.159 | 0.099 |
| `dataset:things` | 0.122 | 0.132 | 0.091 | 0.127 |

El readout `default` usa las cabezas de vídeo para BOLD Moments y McMahon y las de imagen para NSD y THINGS-fMRI. Las cabezas propias de cada dataset son las mejores en su propio dataset o empatan con `all` (McMahon). Para estímulos distintos de cualquier conjunto de entrenamiento se recomienda `default` o `all`. Friends no aparece en la tabla porque sus datos reservados son grabaciones continuas no cubiertas por esta métrica.

Efecto del audio (clips reservados de BOLD Moments): el readout `default` baja de 0,186 a 0,158 con las bandas sonoras propias de los clips y a 0,157 con habla no relacionada; una transcripción sin audio apenas cambia el resultado (0,179).

## Requisitos de hardware

- VRAM: unos 60 GB en bfloat16 para ejecutar el backbone Qwen3-Omni junto con el adaptador.
- GPU recomendada: 80 GB (A100 80GB, H100 80GB) según la model card.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) con el backbone completo en bfloat16.
- Es posible cargar solo el adaptador con `load_backbone=False` para predecir desde características previamente guardadas, lo que elimina la necesidad de GPU grande en esa fase.
- Despliegue: librería transformers (>=4.57,<5.22) con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables al tratarse de un modelo de extracción de características y regresión.
- Memoria de CPU: Qwen3-Omni pasa por memoria de CPU antes de ir a la GPU, por lo que se necesita RAM del sistema suficiente además de la VRAM.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona una sección de velocidad que no se incluye completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRAGE-MD | 1,24 B (adaptador) + Qwen3-Omni-30B-A3B congelado | Ventanas de ~3 s | Pearson 0,110-0,264 según dataset y readout | Apache 2.0 | Hugging Face (adaptador); backbone aparte |
| MIRAGE (original) | No disponible | No disponible | Entrenado solo con Courtois NeuroMod (Friends y Movie10) | No disponible | Hugging Face (epfl-neuroai/mirage) |
| Otros modelos de brain encoding | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. La referencia directa es el MIRAGE original, del que MIRAGE-MD hereda la arquitectura y amplía a cinco datasets.

## Limitaciones y advertencias

- Modelo de investigación en neurociencia: no es un asistente conversacional ni un generador de texto, código o imágenes; su salida son betas de respuesta cerebral.
- El backbone Qwen3-Omni no se incluye en el repositorio y debe descargarse aparte, con un coste de ~60 GB de VRAM en bfloat16.
- `trust_remote_code=True` ejecuta código propio del repositorio (`modeling_mirage_md.py`); se recomienda fijar `revision` a la versión revisada.
- Audio y transcripciones están desactivados por defecto y solo las cabezas de Friends se entrenaron con ellos; activarlos empeora las predicciones en experimentos silenciosos (de 0,186 a 0,158 en BOLD Moments con su propia banda sonora).
- Las salidas de grupo mezclan datasets y su escala debe tratarse como aproximada; solo las salidas de un sujeto individual están en unidades z-score de su dataset.
- Las correlaciones son moderadas (máximo 0,264 en McMahon con la cabeza propia del sujeto), por lo que las predicciones individuales tienen un margen de error considerable.
- Friends no está cubierto por la tabla de rendimiento porque sus datos reservados son grabaciones continuas.
- No se detallan sesgos, composición del dataset de entrenamiento ni riesgos de alucinación en la información disponible; al no ser generativo, el riesgo de alucinación textual no aplica, pero sí el de predicciones cerebrales poco fiables fuera de la distribución de estímulos de entrenamiento.
- Licencia Apache 2.0 para el adaptador; conviene verificar la licencia del backbone Qwen3-Omni por separado para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-neuroai/mirage-md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Thinking
- Modelo MIRAGE original: https://huggingface.co/epfl-neuroai/mirage
- arXiv: https://arxiv.org/abs/2605.29850
- OpenReview: https://openreview.net/forum?id=o0Kim6sdzg
- Página del proyecto: https://mirage-brain.epfl.ch/
- Póster NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/poster/149712
