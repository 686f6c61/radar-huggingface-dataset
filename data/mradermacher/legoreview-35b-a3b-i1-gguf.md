# mradermacher/LegoReview-35B-A3B-i1-GGUF

## Resumen

LegoReview-35B-A3B-i1-GGUF es la versión cuantizada con imatrix del modelo LegoReview-35B-A3B, un modelo especializado en revisión de código (code review) de carácter agéntico, desarrollado por Lego-X y empaquetado en formato GGUF por mradermacher. El modelo base parte de una arquitectura Qwen3.5 MoE (mezcla de expertos), según indica la etiqueta `qwen3_5_moe`, y ha sido afinado mediante supervisión (SFT) sobre el dataset LegoReview-Traj para tareas de revisión de código dentro de flujos agénticos.

El modelo cuenta con aproximadamente 34.660 millones de parámetros totales (34,66 B) en formato safetensors, con un tamaño de repositorio de 28,8 GB. Está orientado a inglés y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia radica en ser un modelo específico para revisión automática de código, un caso de uso con creciente demanda en pipelines de integración continua y herramientas de desarrollo asistido.

Esta ficha describe la variante cuantizada i1-GGUF, que incluye cuantizaciones con imatrix para reducir el peso manteniendo la calidad. El autor indica que el modelo base es un modelo de visión, por lo que los ficheros mmproj, si existen, se encuentran en el repositorio estático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_5_moe`) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base LegoReview-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) etiquetada como `qwen3_5_moe`, con 34,66 mil millones de parámetros totales. La denominación "A3B" sugiere aproximadamente 3 mil millones de parámetros activos por token, aunque este dato no está confirmado explícitamente en la información disponible. El modelo fue afinado mediante supervisión (SFT) sobre el dataset LegoReview-Traj, un conjunto de trayectorias orientado a tareas de revisión de código de carácter agéntico.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador tampoco aporta detalles sobre innovaciones arquitectónicas específicas más allá de la propia arquitectura MoE. El proceso de cuantización i1 utiliza ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Revisión de código automatizada: el modelo está específicamente afinado para detectar problemas, sugerir mejoras y comentar cambios en código.
- Razonamiento agéntico multi-paso: las etiquetas `agentic` indican soporte para flujos de trabajo con múltiples pasos y uso de herramientas.
- Generación de texto conversacional en inglés.
- Capacidades de visión: el cuantizador indica que el modelo base es un modelo de visión, con ficheros mmproj en el repositorio estático.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Revisión automática de pull requests: el modelo puede analizar diffs de código y generar comentarios de revisión, integrándose en plataformas como GitHub o GitLab para asistir a los revisores humanos.
- Integración en pipelines de CI/CD: puede ejecutarse como paso de verificación de calidad de código antes del merge, detectando patrones problemáticos de forma automatizada.
- Asistente de desarrollo en IDE: gracias a su orientación conversacional, puede responder preguntas sobre fragmentos de código y proponer refactorizaciones.
- Auditoría de código heredado: su capacidad para analizar código y razonar sobre él permite revisar bases de código antiguas en busca de malas prácticas.
- Formación de desarrolladores: puede explicar por qué un fragmento de código es problemático, sirviendo como herramienta educativa en revisión de código.
- Automatización de flujos agénticos de revisión: su naturaleza agéntica permite encadenar pasos de análisis, consulta de documentación y generación de informes de revisión.
- Análisis de visión sobre capturas de código: si se emplean los ficheros mmproj del repositorio estático, podría procesar imágenes de código o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización i1-Q2_K ocupa 13,0 GB, por lo que requiere al menos ~14 GB de VRAM para cargarse completamente en GPU. Las cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K) requerirán progresivamente más memoria, aunque no se dispone de los tamaños exactos de cada una en la información proporcionada.
- GPU recomendadas: para la cuantización Q2_K, una GPU con 16 GB (RTX 4080, RTX 4090, A4000) sería suficiente; para cuantizaciones mayores se recomiendan GPUs de 24 GB o más (RTX 4090, A6000, A100).
- Cabe en GPU de consumo: sí, al menos la cuantización i1-Q2_K (13 GB) cabe en GPUs consumer de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LegoReview-35B-A3B | 34,66 B (MoE) | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en code review agéntico |
| Modelos Qwen3.5 MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | El modelo base deriva de esta familia; no se dispone de datos comparativos concretos |
| Alternativas genéricas de revisión de código | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables específicos |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado únicamente en inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se dispone de información sobre sesgos conocidos; al ser un modelo de código, puede heredar sesgos de sus datos de entrenamiento.
- Alucinación: como todo modelo generativo, puede producir comentarios de revisión incorrectos o inventar problemas inexistentes; se recomienda validación humana.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribución.
- Es una cuantización: las versiones i1 de baja precisión (Q2_K, IQ2, IQ1) pueden degradar la calidad respecto al modelo base en safetensors.
- Contexto: no se dispone de la longitud de contexto, lo que limita la planificación de casos de uso con repositorios grandes.
- Modelo de visión: los ficheros mmproj no están en este repositorio, sino en el estático; para uso multimodal debe descargarse desde allí.
- Fecha de creación: el repositorio figura creado el 2026-12-04, lo que puede indicar una fecha futura o un error de metadatos; conviene verificar la vigencia del modelo.

## Enlaces

- Repositorio Hugging Face (cuantización i1-GGUF): https://huggingface.co/mradermacher/LegoReview-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/LegoReview-35B-A3B-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#LegoReview-35B-A3B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lego-X/LegoReview-Traj
- Paper de referencia (arXiv 2612.00862): no disponible como enlace directo en la información proporcionada
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
