# KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP es una distribucion cuantizada del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), adaptada especificamente para Apple Silicon mediante el framework MLX y el toolkit oMLX. Se trata de un modelo vision-lenguaje (image-text-to-text) con arquitectura Mixture-of-Experts que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce la presion sobre el ancho de banda de memoria y mejora el rendimiento computacional.

La contribucion principal de esta version es la cuantizacion oQ4e guiada por una importance matrix (imatrix), que preserva la precision en pesos criticos de enrutamiento del MoE, proyecciones de vision y representaciones de codigo y razonamiento. Ademas, se conservan los modulos de Multi-Token Prediction (MTP) del modelo base, lo que permite acelerar la generacion mediante decodificacion especulativa en runtimes compatibles.

El modelo resulta relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan ejecutar localmente un VLM de gran tamano con capacidades agenticas, tool calling y vision, sin depender de GPUs dedicadas. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal vision-lenguaje |
| Parametros totales | 35.000 millones |
| Parametros activos | aproximadamente 3.000 millones por token |
| Longitud de contexto | hasta 128k tokens (segun recomendacion de memoria del autor) |
| Tipos de cuantizacion | oQ4e (4 bits optimizado con imatrix); pesos originales en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, combinando procesamiento vision-lenguaje con eficiencia computacional. La version distribuida por KeyAI-LLM mantiene intacta esta topologia y anade una cuantizacion oQ4e de 4 bits generada con oMLX, guiada por una importance matrix calculada para proteger los pesos de enrutamiento del MoE, los componentes de proyeccion visual y las representaciones asociadas a codigo y razonamiento.

Los modulos de Multi-Token Prediction (MTP) se conservan en la conversion, lo que habilita decodificacion especulativa en runtimes que lo soporten (como oMLX Desktop o mlx-vlm con MTP activado). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card no detalla estos aspectos.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto conjuntamente (pipeline image-text-to-text).
- Vision: descripcion de imagenes, razonamiento visual y procesamiento multi-imagen.
- Codigo: el esquema de cuantizacion preserva explicitamente representaciones de codigo.
- Tool calling y function calling: etiquetado como tool-use y agentic en los tags del repositorio.
- Flujos agenticos y razonamiento multi-paso: soporte para tareas de agente segun los benchmarks citados (APEX-Agents, Terminal Bench, AutomationBench).
- Modo thinking y modo no-thinking: la model card recomienda parametros de muestreo distintos para cada modo.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en editores o terminales para autocompletar, explicar y refactorizar codigo, aprovechando la preservacion de representaciones de codigo en la cuantizacion y el soporte de tool calling para invocar herramientas de build o tests.
- Automatizacion agentica en el escritorio: con soporte agentic y tool-use, puede orquestar flujos multi-paso (lectura de archivos, llamadas a APIs, ejecucion de comandos) en entornos locales sobre Apple Silicon.
- Analisis de documentos e imagenes: al ser un VLM con contexto de hasta 128k tokens, permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales largas.
- Atencion al cliente con contexto extendido: la ventana de 128k tokens y el modo conversacional (no-thinking) lo hacen adecuado para gestionar historiales multi-turno extensos en un despliegue local.
- Prototipado de pipelines de vision por computador: descripcion automatica de imagenes, extraccion de informacion visual y generacion de texto a partir de capturas, usando la API de mlx-vlm.
- Evaluacion e investigacion en hardware Apple: sirve como banco de pruebas para estudiar el impacto de la cuantizacion oQ4e con imatrix y la decodificacion especulativa MTP en un MoE multimodal de 35B.
- Generacion asistida en flujos de trabajo profesionales: los benchmarks Work360 y AutomationBench sugieren uso en tareas industriales y de automatizacion de oficina, ejecutables localmente con memoria unificada de 32-48 GB.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) con puntuaciones en Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Memoria unificada minima: 24 GB en Apple Silicon para contextos estandar y cargas conversacionales.
- Memoria recomendada: 32 GB a 48 GB o mas para generacion de contexto largo (hasta 128k tokens), procesamiento multi-imagen y alto throughput concurrente.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el modelo esta empaquetado en formato MLX para Apple Silicon y no se distribuyen pesos en otros formatos en este repositorio.
- Cabe en equipos consumer Apple: si, en Mac con chip de la serie M y memoria unificada de 24 GB o superior.
- Opciones de despliegue: mlx-vlm (CLI y API Python), oMLX Desktop con MTP/decodificacion especulativa activada. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible; el autor indica que MTP permite acelerar la generacion mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP | 35B totales, ~3B activos | hasta 128k | Apache 2.0 | MLX 4 bits | Cuantizacion oQ4e con imatrix y MTP, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar; mayor huella de memoria |
| Otros MoE multimodales de escala similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir degradacion de precision frente al modelo base, aunque el esquema oQ4e con imatrix busca minimizarla; no se aportan metricas de la perdida exacta.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento visual y agenticas con tool calling.
- Idiomas soportados no documentados en la model card; no se puede garantizar un rendimiento multilingue equilibrado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD sin reconversion.
- Requiere runtimes actualizados (mlx-vlm, mlx, omlx) y, para aprovechar MTP, que el runtime soporte decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B; conviene revisar la model card original para cualquier restriccion adicional.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ4e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
