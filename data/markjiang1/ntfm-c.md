# markjiang1/NTFM-C

## Resumen

NTFM-C (NeuroTaskFM-C) es un paquete de pesos en formato Safetensors para NeuroTaskFM, un modelo multimodal de neuroimagen desarrollado por el autor markjiang1 y publicado bajo el paraguas del repositorio fuente rest2task/NeuroTaskFM. El modelo aprende relaciones entre estructura cerebral, actividad en reposo, función de tarea, comportamiento y estado clínico longitudinal, y su pipeline de inferencia es de tipo any-to-any: recibe packs de características HDF5 compilados a partir de T1 MRI y fMRI en reposo, junto con metadatos de atlas y observaciones, y devuelve mapas de efecto de tarea con incertidumbre, una firma neurocerebral del participante (NeuroSignature) y metadatos estructurados de resultado.

El paquete contiene 36.131.008.036 elementos tensoriales en BF16 distribuidos en 14 shards, con 1.294 tensores almacenados y un total de 72,26 GB (67,30 GiB) de descarga. No se trata de un modelo de lenguaje: es un modelo de investigación en neuroimagen, sin idiomas declarados ni pipeline de generación de texto, y su runtime no es Python sino C++20 con LibTorch y CUDA.

Su relevancia es acotada pero específica: cubre el nicho de modelos fundacionales aplicados a resonancia magnética estructural y funcional con salidas calibradas de incertidumbre, un área donde la mayoría de publicaciones no liberan pesos. La model card advierte explícitamente de que el rendimiento diagnóstico clínico no está establecido y de que la carga extremo a extremo en el runtime distribuido del proyecto fuente no se ha validado en esta auditoría de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (las definiciones viven en el repositorio fuente; el paquete solo distribuye pesos) |
| Parametros totales | 36.131.008.036 elementos tensoriales BF16 (incluye buffers almacenados) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No aplicable / no disponible (modelo de neuroimagen, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en BF16 con 1.920 elementos F32 y 192 I64 |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, 14 shards, con model.safetensors.index.json y config.json |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: indica que las definiciones de modelo, el pipeline de preprocesamiento NeuroCompiler, el flujo de calibración y los ejecutables de inferencia residen en el repositorio fuente github.com/rest2task/NeuroTaskFM, y que los ajustes de arquitectura en tiempo de ejecución provienen de ese proyecto, no de config.json. Por tanto, no se dispone de datos verificables sobre tipo de transformer, mecanismos de atención, número de capas ni dimensión oculta.

Respecto al entrenamiento, la información disponible se limita a que el modelo aprende relaciones entre estructura cerebral, actividad en reposo, función de tarea, comportamiento y estado clínico longitudinal. No se especifican el número de tokens o sujetos de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. Sí se documenta un flujo de calibración específico en el repositorio fuente (docs/deployment.md), lo que sugiere que las salidas de incertidumbre dependen de artefactos de calibración que deben configurarse por despliegue. La entrada no es texto ni imágenes crudas, sino packs HDF5 generados por el compilador de características a partir de T1 MRI y fMRI en reposo.

## Capacidades

- Procesamiento multimodal de neuroimagen: ingesta T1 MRI estructural y fMRI en reposo compilados a packs HDF5 mediante NeuroCompiler.
- Predicción de mapas de efecto de tarea (task-effect maps) con estimación de incertidumbre asociada.
- Generación de NeuroSignature, una representación por participante derivada del estado cerebral y conductual.
- Modelado longitudinal: incorpora estado clínico a lo largo del tiempo, lo que permite comparar sujetos entre visitas.
- Salida de metadatos estructurados de resultado, aptos para serialización e integración en pipelines.
- Integración con metadatos de atlas y observaciones como entradas adicionales al pipeline.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, visión genérica, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en neuroimagen funcional: el modelo permite estimar mapas de efecto de tarea a partir de T1 y fMRI en reposo, lo que resulta útil en estudios donde no se dispone de adquisición task-based y se quiere inferir la respuesta funcional esperada.
- Análisis de cohorts longitudinales: al incorporar estado clínico longitudinal, se puede emplear para comparar la evolución de un participante entre visitas y detectar desviaciones en su NeuroSignature.
- Fenotipado cerebral a gran escala: la generación de una firma por participante facilita agrupar sujetos por similitud estructural-funcional en estudios poblacionales.
- Cuantificación de incertidumbre en pipelines de investigación: las salidas incluyen mapas de incertidumbre, adecuados para filtrar casos ambiguos antes de análisis estadístico posterior.
- Reproducibilidad de estudios: al publicarse pesos con revisión fijable mediante `--revision <commit-id>`, se puede congelar una versión exacta del modelo para replicar resultados publicados.
- Integración en infraestructura de cálculo científico: el runtime C++20 con LibTorch y CUDA permite desplegarlo dentro de contenedores Docker sobre clústeres con GPUs B200 en un mismo dominio NVLink, encajando en flujos HPC existentes.
- Desarrollo de herramientas de investigación derivadas: el repositorio fuente expone esquemas de petición (inference_request.schema.json) y ejemplos, lo que sirve de base para construir servicios internos de inferencia neuroimagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo de despliegue documentado: dos NVIDIA B200 en un único dominio NVLink, con C++20, LibTorch y CUDA.
- Almacenamiento: aproximadamente 72,3 GB para los 14 shards, más espacio de trabajo adicional para el despliegue y los artefactos de calibración.
- VRAM estimada para inferencia: no disponible de forma explícita; con 36.131.008.036 elementos en BF16, el peso bruto de los tensores ronda los 67 GiB, lo que excede cualquier GPU de consumo individual y requiere reparto entre las dos B200 indicadas.
- GPU de consumo: no cabe en RTX 4090, RTX 3090 ni similares por tamaño de pesos y por el runtime CUDA/LibTorch específico.
- Opciones de despliegue: contenedor Docker `deploy/Dockerfile.b200` del repositorio fuente, con checkpoint montado en `/checkpoints/neurotaskfm-c` según `configs/deployment/product_b200x2.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card aclara que los recuentos de elementos tensoriales no constituyen un benchmark de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de neuroimagen fundacional con pesos abiertos ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Rendimiento diagnóstico clínico no establecido: la propia model card indica que el paquete no acredita utilidad clínica; su uso declarado es de investigación.
- Carga extremo a extremo no validada: el índice de shards está publicado, pero la carga completa en el runtime distribuido del proyecto fuente no se ha verificado en la auditoría de empaquetado.
- Dependencia crítica del repositorio externo: sin el código de rest2task/NeuroTaskFM no se puede ejecutar el modelo, ya que el paquete solo contiene pesos, índice y config.json.
- Dependencia de artefactos de calibración: las salidas de incertidumbre requieren el flujo de calibración del proyecto fuente, cuya ausencia o desajuste puede invalidar los resultados.
- Arquitectura no documentada en el paquete: no es posible auditar capas, atención ni hiperparámetros solo con los archivos publicados.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni la distribución demográfica, clínica o de equipos de resonancia, por lo que no se pueden evaluar sesgos de población ni de dominio.
- Riesgo de generalización fuera de dominio: al no declararse los datos de entrenamiento, no hay garantía de comportamiento en poblaciones, secuencias de MRI o atlas distintos de los usados en el desarrollo.
- Sin soporte multilingüe ni de texto: no debe emplearse como modelo de lenguaje ni integrarse en pipelines conversacionales.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero la model card restringe el uso declarado a investigación y no otorga garantías clínicas.
- Métricas de descarga y likes a cero: el modelo no tiene tracción comunitaria verificable, lo que reduce la probabilidad de soporte o de validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markjiang1/NTFM-C
- Repositorio fuente: https://github.com/rest2task/NeuroTaskFM
- Guía de despliegue: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/deployment.md
- Configuración de despliegue de referencia: https://github.com/rest2task/NeuroTaskFM/blob/main/configs/deployment/product_b200x2.yaml
- Documentación de datos: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/data.md
- Documentación de entrenamiento: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/training.md
- Documentación de arquitectura: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/architecture.md
- Esquema de petición de inferencia: https://github.com/rest2task/NeuroTaskFM/blob/main/contracts/inference_request.schema.json
- Ejemplo de petición: https://github.com/rest2task/NeuroTaskFM/blob/main/examples/inference_request.json
