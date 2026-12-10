# markjiang1/NeuroTaskFM

## Resumen

NeuroTaskFM-C (NTFM-C) es un paquete de pesos de neuroimagen desarrollado por el usuario markjiang1 y publicado bajo el paraguas del proyecto NeuroTaskFM. Su objetivo es modelar relaciones entre estructura cerebral, actividad en reposo (resting-state), función durante tareas, comportamiento y estado clínico longitudinal, es decir, aprender un espacio compartido entre distintas modalidades de resonancia magnética y fenotipos. No es un modelo de lenguaje: es un modelo multimodal de neuroimagen con pipeline any-to-any, orientado a investigación.

El repositorio de Hugging Face distribuye únicamente los pesos compilados en formato Safetensors (14 shards, 1.294 tensores, 36.131.008.036 elementos en BF16, 72,26 GB de descarga). Las definiciones del modelo, el preprocesado (NeuroCompiler), la calibración y los ejecutables de inferencia viven en un repositorio de código externo, por lo que este paquete no es autocontenido: sin el proyecto fuente no puede ejecutarse.

Es relevante ahora porque propone un enfoque de "compiled-space" para neuroimagen: compilar T1 y fMRI en reposo junto con atlas y metadatos en paquetes de características HDF5 y producir mapas de efecto de tarea con incertidumbre, además de una firma individual (NeuroSignature). La licencia Apache-2.0 y el objetivo declarado de uso en investigación lo sitúan en un nicho muy específico, con requisitos de hardware de gama alta (dos NVIDIA B200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (las definiciones residen en el repositorio fuente; no se detalla en la model card) |
| Parametros totales | 36.131.010.147 elementos almacenados (BF16), según cabeceras de los 14 shards |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de neuroimagen, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, 14 shards, 1.294 tensores; índice en model.safetensors.index.json; configuración en config.json |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; indica explícitamente que los ajustes de arquitectura en tiempo de ejecución provienen del proyecto fuente y que config.json solo describe el paquete de descarga. El paquete contiene 36.131.008.036 elementos en BF16, además de 1.920 elementos F32 y 192 elementos I64 almacenados como buffers, lo que sugiere componentes auxiliares además de los pesos principales. No se especifica si se trata de un transformer, un modelo híbrido o una arquitectura específica para datos volumétricos.

Respecto al entrenamiento, la documentación remite a docs/training.md del repositorio fuente y no se aportan en la información disponible el número de tokens o sujetos, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de ajuste. La innovación metodológica declarada es el espacio compilado: el pipeline NeuroCompiler transforma T1, fMRI en reposo, atlas y metadatos de observación en paquetes de características HDF5, sobre los que el modelo aprende relaciones entre modalidades y estados clínicos longitudinales. Tampoco se documentan técnicas de decodificación especulativa ni mecanismos de atención concreta.

## Capacidades

- Modelado multimodal de neuroimagen: integra T1 estructural, fMRI en reposo, atlas y metadatos de observación como entradas compiladas.
- Predicción de mapas de efecto de tarea (task-effect) con estimación de media e incertidumbre.
- Generación de una firma individual del participante (NeuroSignature) a partir de los datos compilados.
- Producción de metadatos estructurados de resultado junto a las salidas principales.
- Aprendizaje de relaciones entre estructura, función en reposo, función en tarea, comportamiento y estado clínico longitudinal, según la descripción del proyecto.
- Interfaz any-to-any declarada en el pipeline tag, aunque la model card solo documenta el flujo de entrada T1/fMRI hacia mapas y firma.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en neuroimagen estructural y funcional: el modelo permite obtener mapas de efecto de tarea con incertidumbre a partir de T1 y fMRI en reposo compilados, lo que resulta adecuado para estudios que necesitan estimar activación sin adquirir datos de tarea.
- Estudios longitudinales de estado clínico: al modelar la evolución del estado clínico junto con estructura y función, puede emplearse para analizar trayectorias de participantes en cohortes con seguimiento.
- Fenotipado individual: la NeuroSignature permite resumir a un participante en un vector compacto para análisis de similitud, clustering o asociación con medidas de comportamiento.
- Armonización de datos multimodales: el pipeline de compilación a HDF5 facilita procesar cohorts heterogéneas de T1 y fMRI con atlas y metadatos comunes antes de la inferencia.
- Reproducibilidad de experimentos: el uso de revisiones fijas (--revision) y de un paquete de pesos versionado permite replicar resultados en entornos de investigación.
- Evaluación de incertidumbre en predicciones: los mapas de incertidumbre son útiles para descartar regiones o sujetos con baja fiabilidad antes de análisis estadísticos posteriores.
- Desarrollo de herramientas de investigación: el esquema de petición de inferencia (inference_request.schema.json) permite integrar el modelo en servicios internos de análisis de neuroimagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo de despliegue documentado: dos NVIDIA B200 en un mismo dominio NVLink.
- Almacenamiento: aproximadamente 72,3 GB para los 14 shards, más espacio de trabajo para el despliegue.
- VRAM estimada: no disponible de forma explícita; con 36.131 millones de parámetros en BF16, los pesos ocupan unos 72 GB, por lo que no caben en una GPU consumer.
- GPU consumer: no viable según la configuración documentada; no se indican alternativas en una sola GPU.
- Runtime: C++20, LibTorch y CUDA; la CLI de Hugging Face solo sirve para descargar.
- Despliegue: imagen Docker deploy/Dockerfile.b200 y configuración de referencia configs/deployment/product_b200x2.yaml con ruta de checkpoints /checkpoints/neurotaskfm-c.
- vLLM, llama.cpp, Ollama o TGI: no aplicables ni documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de neuroimagen con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- El paquete no es autocontenido: requiere el repositorio fuente para definiciones del modelo, preprocesado, calibración y ejecutables de inferencia.
- La propia model card advierte que la carga extremo a extremo en el runtime distribuido del proyecto fuente no se ha validado en la auditoría de empaquetado.
- El rendimiento diagnóstico clínico no está establecido; el uso declarado es de investigación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma; al no ser un modelo lingüístico, estas categorías no aplican directamente, pero tampoco hay evaluación de sesgo demográfico o de generalización entre cohorts.
- Los recuentos de elementos tensoriales incluyen buffers y no constituyen una medida de rendimiento de inferencia.
- Dependencia de hardware muy específico (dos B200 con NVLink) y de artefactos de compilación y calibración, lo que limita la reproducibilidad fuera de entornos con ese equipamiento.
- Licencia Apache-2.0 permite uso comercial según los términos de la licencia, pero la model card restringe el uso declarado a investigación y no garantiza validez clínica.
- El número de descargas (27) y la ausencia de likes indican una adopción muy baja y escasa validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/markjiang1/NeuroTaskFM
- Repositorio fuente: https://github.com/rest2task/NeuroTaskFM
- Guía de despliegue: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/deployment.md
- Documentación de datos: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/data.md
- Documentación de entrenamiento: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/training.md
- Documentación de arquitectura: https://github.com/rest2task/NeuroTaskFM/blob/main/docs/architecture.md
- Configuración de despliegue de referencia: https://github.com/rest2task/NeuroTaskFM/blob/main/configs/deployment/product_b200x2.yaml
- Esquema de petición de inferencia: https://github.com/rest2task/NeuroTaskFM/blob/main/contracts/inference_request.schema.json
- Ejemplo de petición de inferencia: https://github.com/rest2task/NeuroTaskFM/blob/main/examples/inference_request.json
- Reglas de conteo de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
