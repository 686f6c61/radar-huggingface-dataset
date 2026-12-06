# blaj/Qwen-Image-2.1-Uncensored-int8-ov

## Resumen

Regular Uncensored Image 2.1 OpenVINO INT8 es una adaptación del modelo de difusión texto-a-imagen Qwen/Qwen-Image-2.1, publicada por el usuario blaj en Hugging Face. El modelo base lo desarrolla el equipo Qwen (Alibaba), y esta variante aplica compresión de pesos INT8 asimétrica por canal mediante NNCF y exportación a formato OpenVINO IR para su despliegue en hardware Intel, incluyendo GPU Arc. El resultado se distribuye como un repositorio de 24,4 GB con la librería openvino y el pipeline text-to-image.

La modificación principal respecto al original es el uso de dos codificadores de prompt "Heretic" (procedentes de pottokao/Qwen-Image-2.1-Text-Encoder-Heretic), que sustituyen a los codificadores estándar con el objetivo de eliminar el filtrado de contenido, de ahí la etiqueta "Uncensored". El transformer y ambos codificadores de prompt se comprimen a INT8, mientras que el codificador visual y el VAE se reutilizan sin cambios desde el pipeline INT4 publicado.

La relevancia de esta ficha es acotada: se trata de una conversión de terceros, sin descargas ni valoraciones en el momento de la consulta, orientada a investigación y evaluación sobre hardware Intel. No se ha establecido equivalencia exacta con la CLI oficial del modelo original, y la licencia qwen-research restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen basado en transformer (Qwen-Image-2.1), exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimetrica por canal (NNCF) en transformer y codificadores de prompt; vision encoder y VAE en INT4 (reutilizados) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other), con LICENSE-HERETIC y Notice adicionales |
| Formato de pesos | OpenVINO IR (compatible con Optimum Intel OVDiffusionPipeline) |

## Arquitectura y entrenamiento

El modelo parte de Qwen-Image-2.1, un modelo de difusión texto-a-imagen de Qwen. Esta variante no reentrena el modelo: aplica compresión de pesos INT8 asimétrica por canal con NNCF sobre el transformer y sobre los dos codificadores de prompt Heretic, y exporta el conjunto a OpenVINO IR mediante Optimum. El codificador visual y el VAE se toman sin modificar del pipeline INT4 ya publicado. El transformer incorpora conversiones de E/S en FP32 para el cargador del pipeline, sin recuantizar sus pesos INT8.

Los pesos derivan de dos fuentes fijadas por commit: Qwen/Qwen-Image-2.1 en la revisión d26bb61231c349cf6b7896fa83353113880e1ba3 y pottokao/Qwen-Image-2.1-Text-Encoder-Heretic en la revisión 047e54342fc4bfcd2addd54049db9c90bb74731e. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO, ya que se trata de una conversión de pesos existentes. Tampoco se detalla la innovación técnica del modelo base más allá de su naturaleza de difusión.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) mediante el pipeline de difusión.
- Edición de referencia imagen-a-imagen (reference editing), con soporte de resolución de salida configurable junto con width y height.
- Modo no-Turbo de generación, es decir, sin el modo rápido Turbo del modelo base.
- Codificadores de prompt "Heretic" orientados a reducir el filtrado de contenido en las respuestas generadas.
- Ejecución sobre OpenVINO con precisión de inferencia FP16 en GPU Intel Arc.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Investigación sobre filtrado de contenido: el uso de codificadores Heretic permite estudiar cómo afecta la sustitución de codificadores de prompt al comportamiento del modelo en tareas de generación, en un entorno controlado de evaluación.
- Evaluación de cuantización INT8 en difusión: comparar la calidad de salida del transformer INT8 frente al modelo original en FP o INT4, midiendo degradación visual con prompts de referencia.
- Despliegue en hardware Intel Arc: probar el pipeline OVDiffusionPipeline con compile=False, device=GPU e INFERENCE_PRECISION_HINT=f16 en equipos con GPU Arc para validar latencia y consumo de memoria.
- Edición de imágenes local: usar el modo de edición de referencia (PE-I2I) para modificar regiones concretas de una imagen, como el cambio de color de un objeto, con resolución de salida ajustable.
- Pruebas de integración en pipelines OpenVINO: validar la carga secuencial de modos (generación y edición) y la liberación de solicitudes del codificador tras la codificación del prompt en GPUs con memoria limitada.
- Estudio de gestión de memoria en GPUs consumer: el modelo documenta la necesidad de cargar un modo cada vez y limpiar solicitudes del encoder antes del denoising, lo que lo hace útil para analizar estrategias de offloading en memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una prueba cualitativa en GPU Intel Arc: generación de una manzana y edición de un círculo rojo a verde a 256x256 con ocho pasos, sin métricas cuantitativas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 24,4 GB, por lo que la carga completa en memoria requiere un margen considerable, aunque la cuantización INT8/INT4 reduce el peso en ejecución.
- GPU recomendadas: Intel Arc (probado por el autor); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: el autor advierte que en GPUs con memoria limitada debe cargarse un solo modo a la vez y limpiarse las solicitudes del codificador tras la codificación del prompt antes del denoising.
- Despliegue: Optimum Intel OVDiffusionPipeline con compile=False, device=GPU, INFERENCE_PRECISION_HINT=f16 y COMPILATION_NUM_THREADS=2.
- Latencia y throughput: no disponibles; solo se reporta una generación de prueba a 256x256 y ocho pasos sin tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-Uncensored-int8-ov | no disponible | no disponible | OpenVINO IR INT8/INT4 | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | no disponible | qwen-research | Modelo base oficial de Qwen |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | no disponible | no disponible | no disponible | no disponible | Codificador de prompt Heretic |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión de terceros: no es un modelo oficial de Qwen y el autor indica que no se ha establecido equivalencia exacta con la CLI estándar del modelo original.
- Licencia qwen-research: restringe el uso, y la model card especifica "research or evaluation only"; el uso comercial requiere revisar LICENSE, LICENSE-HERETIC y Notice.
- Contenido sin filtrar: los codificadores Heretic eliminan el filtrado de contenido, lo que puede producir salidas inapropiadas, ofensivas o no seguras; no es apto para producción sin moderación adicional.
- Riesgo de alucinación visual: como modelo de difusión, puede generar imágenes incoherentes o que no correspondan al prompt, especialmente con la cuantización INT8.
- Memoria: en GPUs con poca VRAM es necesario cargar un modo a la vez y liberar solicitudes del codificador, lo que limita el uso concurrente de generación y edición.
- Idiomas: no se documenta el soporte multilingüe de los prompts.
- Sin métricas: no hay benchmarks publicados que permitan evaluar la degradación introducida por la cuantización frente al modelo base.
- Fecha de creación futura (2026-12-05) en los metadatos, lo que conviene verificar antes de confiar en la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-Uncensored-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador Heretic: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Revisión del modelo base: d26bb61231c349cf6b7896fa83353113880e1ba3
- Revisión del codificador Heretic: 047e54342fc4bfcd2addd54049db9c90bb74731e
- Licencia: LICENSE, LICENSE-HERETIC y Notice incluidos en el repositorio
