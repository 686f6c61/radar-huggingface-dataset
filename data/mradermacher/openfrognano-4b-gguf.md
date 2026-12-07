# mradermacher/OpenFrogNano-4B-GGUF

## Resumen

OpenFrogNano-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por Tiiny, especializado en tareas de agente de código y entrenado mediante técnicas de aprendizaje por refuerzo. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo se etiqueta con la arquitectura `qwen3_5`, lo que sugiere que deriva de la familia Qwen 3.5, y está orientado a tareas de SWE-agent (agente de ingeniería de software), generación de código y razonamiento multi-paso.

La relevancia de este modelo radica en su enfoque específico hacia agentes de código con un tamaño compacto (4B), lo que lo hace desplegable en estaciones de trabajo sin GPU de datacenter. El entrenamiento combina técnicas de reinforcement learning como DPPO (Distributed Proximal Policy Optimization) y GRPO (Group Relative Policy Optimization), que son métodos modernos para alinear modelos en tareas de razonamiento y ejecución de código. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

El repositorio GGUF incluye múltiples cuantizaciones que van desde Q2_K (2,1 GB) hasta f16 (8,5 GB), además de suplementos multimodales (mmproj) que sugieren capacidades de visión, aunque la model card no detalla explícitamente las capacidades de visión del modelo base. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetada como `qwen3_5` en los tags) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repo | 40,2 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base Tiiny/OpenFrogNano-4B emplea una arquitectura transformer etiquetada como `qwen3_5`, lo que indica que se construye sobre la familia Qwen 3.5 de Alibaba. Con 4,2 mil millones de parámetros, se sitúa en la gama compacta, adecuada para inferencia en hardware de consumo. No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

El aspecto más destacable del entrenamiento es el uso de aprendizaje por refuerzo con DPPO y GRPO, técnicas orientadas a mejorar el razonamiento multi-paso y la ejecución de tareas de agente. El modelo está específicamente afinado para SWE-agent (agente de ingeniería de software) y generación de código, lo que sugiere un entrenamiento con datos de repositorios, resolución de issues y tareas de programación. La presencia de suplementos multimodales (mmproj) en el repositorio GGUF indica que el modelo base podría tener capacidades de visión, aunque no se detalla en la model card. No se especifica si se aplicó RLHF o DPO adicional más allá del RL mencionado.

## Capacidades

- Generación de código y tareas de agente de ingeniería de software (SWE-agent), incluyendo resolución de problemas en repositorios.
- Razonamiento multi-paso y planificación de acciones, potenciado por el entrenamiento con GRPO y DPPO.
- Soporte de tool calling / function calling (implícito en el enfoque de agente de código, aunque no se detalla explícitamente en la model card).
- Capacidades multimodales potenciales (presencia de archivos mmproj en el repositorio GGUF), aunque no confirmadas en la documentación.
- Generación de texto conversacional en inglés.
- No se dispone de información sobre modo thinking explícito ni sobre capacidades de audio.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede analizar un problema descrito en un issue, explorar el código y proponer un parche, gracias a su entrenamiento específico como SWE-agent.
- Asistente de programación en IDE: integrado mediante llama.cpp u Ollama, puede ofrecer autocompletado y explicaciones de código en local, sin depender de la nube, gracias a su tamaño de 4B y cuantizaciones ligeras (Q4_K_M de 2,8 GB).
- Generación de tests unitarios: el modelo puede leer funciones y generar pruebas automatizadas, aprovechando su afinado en código.
- Automatización de revisiones de código: puede analizar diffs y señalar posibles errores o mejoras, integrándose en pipelines de CI/CD mediante llamadas a la API local.
- Agente de refactorización guiada: con capacidad de razonamiento multi-paso, puede planificar y ejecutar refactorizaciones en varios archivos.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo (por ejemplo, RTX 3060 con 6 GB en Q4_K_M), permite prototipar agentes de código en estaciones de trabajo sin infraestructura dedicada.
- Educación y aprendizaje de programación: puede explicar fragmentos de código y sugerir ejercicios, ejecutándose localmente para preservar la privacidad del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,5 GB (f16), pasando por 2,8 GB (Q4_K_M) y 4,6 GB (Q8_0). Los suplementos mmproj añaden 0,5-0,8 GB si se usan capacidades multimodales.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para cuantizaciones altas; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde una GTX 1650 (4 GB) con Q2_K hasta una RTX 4090 con f16. Para Q4_K_M se recomienda al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenFrogNano-4B (este) | ~4,2B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado para SWE-agent con RL (DPPO/GRPO) |
| Qwen2.5-Coder-3B | ~3B | 32K (típico) | Apache 2.0 | safetensors, GGUF | Modelo de código generalista de Alibaba |
| Llama-3.2-3B | ~3B | 128K | Llama 3.2 Community | safetensors, GGUF | Modelo generalista de Meta, no específico de código |
| DeepSeek-Coder-1.3B | ~1,3B | 16K | DeepSeek License | safetensors, GGUF | Modelo de código compacto |

La comparación es orientativa: no se dispone de benchmarks del modelo para comparar rendimiento real. OpenFrogNano-4B se distingue por su entrenamiento específico con RL para agentes de código, mientras que los alternativos son generalistas o de código sin ese enfoque de agente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y código, puede presentar sesgos lingüísticos y culturales.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en tareas de código puede generar APIs inexistentes o parches incorrectos, por lo que se recomienda validación humana.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se debe conservar el aviso de licencia.
- Caveats para producción: el modelo es una cuantización realizada por un tercero (mradermacher), no el original; para producción se recomienda validar la calidad de la cuantización elegida. La ausencia de benchmarks publicados dificulta la evaluación objetiva. El tamaño de 4B limita la profundidad de razonamiento frente a modelos mayores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/OpenFrogNano-4B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#OpenFrogNano-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
