# EigenLabs/Muse-Glimmer-30B-NVFP4

## Resumen

Muse-Glimmer-30B-NVFP4 es la versión cuantizada en FP4 del modelo Muse-Glimmer-30B desarrollado por Meta Superintelligence Lab, publicada por EigenLabs (con el respaldo técnico de NVIDIA Model Optimizer). Se trata de un transformer causal denso con un codificador de percepción dedicado que acepta entradas intercaladas de texto e imagen, diseñado específicamente para tareas agénticas locales: razonamiento multi-paso, uso de herramientas y comprensión multimodal. La cuantización NVFP4 reduce el peso del modelo a aproximadamente 24,7 GB en el repositorio, lo que lo hace desplegable en hardware de consumo con soporte para FP4 nativo.

El modelo resuelve el problema de ejecutar agentes autónomos multimodales con contexto largo (hasta 131K tokens) en estaciones de trabajo y GPUs de consumo, manteniendo capacidades de recuperación ante fallos en el uso de herramientas. Su relevancia actual radica en que combina una ventana de contexto amplia, entrada visual de hasta 4.096 tokens por imagen y un modo de razonamiento controlable (low/medium/high/xhigh) en un paquete cuantizado de menos de 25 GB, con licencia Apache 2.0 que permite uso comercial sin restricciones.

La arquitectura es un transformer denso con encoder de percepción (`MuseGlimmerForConditionalGeneration`), con 29,6B parámetros declarados por el autor incluyendo el encoder visual, aunque el recuento real de safetensors es de 19.807.536.128 parámetros. La fecha de corte de conocimiento es el 4 de enero de 2026 y el modelo fue publicado originalmente el 9 de enero de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (`MuseGlimmerForConditionalGeneration`) |
| Parametros totales | 29,6B declarados por el autor (incluye encoder visual); 19.807.536.128 reales en safetensors |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | NVFP4 (FP4 con escalado de bloque, cuantizado con nvidia-modelopt v0.46.0) |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 24,7 GB) |
| Tokens visuales por imagen | Hasta 4.096 |
| Fecha de corte de conocimiento | 4 de enero de 2026 |
| Version de cuantizacion | NVFP4 1.0 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un encoder de percepción dedicado que procesa imágenes RGB intercaladas con texto. Acepta entradas de hasta 131K tokens de contexto y hasta 4.096 tokens visuales por imagen, lo que permite interpretar capturas de pantalla, gráficos y documentos junto con la conversación. El modelo no está optimizado explícitamente para vídeo; el vídeo se procesa como fotogramas individuales. La arquitectura corresponde a la clase `MuseGlimmerForConditionalGeneration`, propia de la familia Muse-Glimmer de Meta.

La información sobre el entrenamiento del modelo base está mayoritariamente indisponible: la model card declara que la modalidad, el método de recolección y el etiquetado de los datos de entrenamiento (texto, imagen y vídeo) son "undisclosed". La cuantización NVFP4 se realizó con NVIDIA Model Optimizer v0.46.0 usando el dataset de calibración Nemotron-Post-Training-Dataset-v3, un corpus multimillonario de NVIDIA orientado a SFT y RL para alineamiento, razonamiento y capacidades agénticas. No se especifican en la información disponible detalles sobre RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con fuerza de razonamiento controlable en cuatro niveles (low, medium, high, xhigh) para equilibrar calidad y velocidad.
- Comprensión multimodal de texto e imagen intercalados: interpretación de capturas de pantalla, gráficos, documentos y diagramas.
- Uso de herramientas (tool calling / function calling) con mecanismos de recuperación ante fallos.
- Ejecución de tareas agénticas autónomas, incluyendo planificación multi-paso y agentes de codificación.
- Razonamiento sobre código y tareas de terminal en entornos sandbox (evaluado en Terminal-Bench 2.1 y SciCode).
- Capacidades matemáticas y de razonamiento científico (evaluado en GPQA Diamond).
- Procesamiento de vídeo como fotogramas individuales (no optimizado para vídeo nativo).
- Capacidades multilingües: no especificadas en la información disponible.

## Casos de uso

- Agentes de codificación autónomos: el modelo puede operar en entornos de terminal y contenedores, ejecutar comandos y recuperarse de errores, gracias a su entrenamiento en tareas agénticas y su contexto de 131K tokens que permite mantener el estado de la tarea.
- Automatización de soporte técnico con capturas de pantalla: el encoder de percepción permite interpretar imágenes de errores, paneles de administración o interfaces junto con la conversación del usuario, con hasta 4.096 tokens visuales por imagen.
- Análisis de documentos y gráficos financieros: la entrada intercalada texto-imagen permite extraer y razonar sobre tablas, gráficos y texto en un mismo flujo, adecuado para informes y auditorías.
- Planificación multi-paso en pipelines de CI/CD: el soporte de tool calling y la recuperación ante fallos permiten integrar el modelo como planificador que invoca herramientas de build, test y despliegue.
- Asistentes de desarrollo local en hardware de consumo: la cuantización NVFP4 y el tamaño de 24,7 GB permiten ejecutar el modelo en GPUs Blackwell de consumo y en DGX Spark, habilitando asistentes privados sin dependencia de la nube.
- Evaluación y respuesta a incidencias en entornos sandbox: el modelo está evaluado en Terminal-Bench 2.1 con 89 tareas reales en entornos de línea de comandos, lo que lo hace adecuado para agentes de diagnóstico y reparación automatizada.
- Razonamiento científico asistido: con GPQA Diamond como benchmark de referencia, puede emplearse en tareas de investigación que requieran razonamiento de nivel experto combinado con lectura de figuras y tablas.

## Benchmarks y rendimiento

La model card menciona los conjuntos de evaluación empleados (Terminal-Bench 2.1, GDPVal, GPQA Diamond, MMMU Pro, SciCode, IFBench y AA-LCR), pero no se han publicado los resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 24,7 GB en FP4, por lo que se necesita al menos ~25 GB de VRAM para cargar los pesos, más memoria para el contexto KV (que crece con los 131K tokens de ventana).
- GPUs soportadas oficialmente: NVIDIA Blackwell B200, NVIDIA Blackwell B300 y NVIDIA DGX Spark.
- Cabe en GPU de consumo: sí, en GPUs con soporte FP4 nativo y al menos ~25-32 GB de VRAM; no se especifican modelos concretos de consumo en la información disponible.
- Motores de despliegue soportados: vLLM y SGLang.
- Sistema operativo preferido: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-NVFP4 (este) | 29,6B declarados (19,8B reales) | 131K | NVFP4 | Apache 2.0 | Blackwell B200/B300, DGX Spark |
| Muse-Glimmer-30B (base) | 29,6B | 131K | Sin cuantizar | Apache 2.0 | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; se recomienda evaluar sesgos específicos del caso de uso antes de producción.
- Riesgo de alucinación inherente a los modelos generativos; la model card no cuantifica este riesgo.
- Los datos de entrenamiento (texto, imagen, vídeo), su recolección y etiquetado están declarados como "undisclosed", lo que limita la trazabilidad y la evaluación de riesgos de datos.
- El modelo no está optimizado para vídeo; el vídeo se procesa como fotogramas individuales, lo que puede degradar la coherencia temporal.
- La lista de idiomas soportados no está especificada, por lo que el rendimiento multilingüe es incierto.
- La cuantización FP4 puede introducir degradación de calidad respecto al modelo base; no se publican métricas de la pérdida de precisión.
- Requiere hardware con soporte FP4 (Blackwell) para aprovechar la cuantización; en otras arquitecturas el rendimiento puede no ser óptimo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la model card exige pruebas específicas del caso de uso siguiendo la metodología V-model antes del despliegue en producción.
- El modelo no es propiedad de NVIDIA; fue desarrollado por Meta y cuantizado por terceros, por lo que la responsabilidad sobre el modelo base recae en su autor original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/EigenLabs/Muse-Glimmer-30B-NVFP4
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- NVIDIA Model Optimizer (repositorio): https://github.com/NVIDIA/Model-Optimizer
- Dataset de calibración Nemotron-Post-Training-Dataset-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
