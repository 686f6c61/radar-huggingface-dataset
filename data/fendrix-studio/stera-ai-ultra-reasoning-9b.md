# Fendrix-Studio/Stera-AI-Ultra-Reasoning-9B

## Resumen
Stera-AI-Ultra-Reasoning-9B es un modelo multimodal (visión-lenguaje) publicado por Fendrix-Studio, un proyecto no lucrativo desarrollado en Francia, y distribuido bajo licencia Apache 2.0. Se trata de un ajuste fino derivado del modelo base Qwen/Qwen3.5-9B, orientado a tareas de razonamiento, uso de herramientas y análisis de imágenes. El repositorio contiene pesos cuantizados en formato GGUF (Q4_K_M para el modelo de lenguaje y F16 para el proyector visual), lo que facilita su ejecución en equipos de consumo mediante LM Studio.

El modelo se presenta como la versión 16.0.5 de la línea Stera AI, con soporte declarado para entradas de texto e imagen. Su relevancia actual reside en la combinación de un tamaño contenido (9B parámetros nominales según el identificador) con capacidades multimodales y de razonamiento, empaquetado en GGUF para despliegue local sin necesidad de infraestructura de GPU de datacenter. No obstante, la información publicada es escasa y parte de los datos técnicos no están disponibles.

La ficha se elabora a partir de la información disponible en Hugging Face y la model card del autor; los apartados sin datos verificables se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-9B; arquitectura concreta no detallada) |
| Parametros totales | No disponible (el identificador indica 9B; alcance del recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector visual mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors también etiquetado en el repositorio) |

## Arquitectura y entrenamiento
La arquitectura concreta no está detallada en la información disponible. El modelo se declara como un ajuste fino multimodal (visión-lenguaje) sobre Qwen/Qwen3.5-9B, con un componente proyector visual (`mmprojStera-AI-Ultra.f16.gguf`) que permite procesar imágenes junto con texto. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.). El tamaño del repositorio es de 6,9 GB, coherente con pesos cuantizados en GGUF. El autor indica que el desarrollo se realizó en Francia por un equipo de personas menores de 17 años en el marco de una organización sin ánimo de lucro, sin más detalles sobre el proceso de entrenamiento.

## Capacidades
- Generación de texto y razonamiento: el modelo se etiqueta como "reasoning" y está orientado a tareas de razonamiento multi-paso.
- Visión-lenguaje: soporta análisis de imágenes mediante el proyector visual incluido (`mmprojStera-AI-Ultra.f16.gguf`).
- Uso de herramientas y agentes: la model card incluye benchmarks de "real-world tool use" y tareas agénticas, lo que sugiere soporte para tool calling, aunque no se detalla el formato exacto.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de pensamiento (thinking): no disponible explícitamente; el nombre incluye "Reasoning" pero no se documenta un modo think separado.
- Otras capacidades especiales (audio, visión avanzada): no disponibles.

## Casos de uso
- Análisis de imágenes en local: el modelo puede procesar imágenes junto con texto gracias al proyector visual F16, ejecutándose en LM Studio o llama.cpp sin conexión a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistencia en tareas de razonamiento y resolución de problemas: el enfoque "Reasoning" lo hace apto para preguntas de lógica, matemáticas básicas y descomposición de problemas, siempre que el contexto disponible lo permita.
- Prototipado de agentes con tool calling: la model card reporta métricas en benchmarks de uso de herramientas (Toolathlon Verified), por lo que puede emplearse en prototipos de agentes que invocan funciones, aunque sin garantías de producción.
- Generación y revisión de código en entornos de desarrollo local: el modelo se evalúa en benchmarks de codificación agéntica (SWE-bench Pro, DeepSWE), lo que sugiere uso como asistente de código en IDE o pipelines locales.
- Automatización de tareas de oficina de largo horizonte: la model card incluye CoWorkBench y JobBench, orientados a tareas administrativas y profesionales multi-paso.
- Experimentación educativa y de investigación: al ser un proyecto no lucrativo con licencia Apache 2.0 y pesos GGUF, es adecuado para aprendizaje, pruebas de concepto y estudios comparativos de modelos pequeños multimodales.
- Despliegue en equipos de consumo: al estar cuantizado en Q4_K_M, puede ejecutarse en GPU consumer con VRAM moderada, útil para demos y evaluación sin infraestructura dedicada.

## Benchmarks y rendimiento
La model card incluye una tabla de "Estimated Performance Benchmarks" (rendimiento estimado) que compara Stera-AI-Ultra (9B) con Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5. Se reproduce tal cual, advirtiendo que el autor las etiqueta como estimaciones y no se han verificado de forma independiente:

| Metrica / Benchmark | Stera-AI-Ultra (9B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 27.8 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 45.2 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39.4 | 75.8 | -- | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 34.6 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 52.1 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 23.6 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 27.9 | 33.6 | -- | 38.5 |
| Real-world tool use (Toolathlon Verified) | 46.7 | 50.6 | 70.3 | 73.1 |

No se han publicado resultados de benchmarks verificados de forma independiente (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los valores anteriores son estimaciones del autor y deben tratarse con cautela.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 6,9 GB; con cuantización Q4_K_M de un modelo de 9B y el proyector F16, se espera un consumo en torno a 6-8 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente sí en GPU con 8 GB o más de VRAM, dado el formato Q4_K_M, aunque no hay confirmación oficial.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp (compatible con GGUF), y presumiblemente Ollama y otros runners GGUF. vLLM y TGI no están documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI-Ultra-Reasoning-9B | ~9B (sin verificar) | No disponible | Apache 2.0 | GGUF (Q4_K_M, F16 mmproj) | Multimodal, derivado de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9B | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Qwen3-32B | ~32B | No disponible | No disponible | No disponible | Referencia en la tabla del autor; mayor tamaño |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | No disponible | Referencia en la tabla del autor |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos suficientes para una comparación técnica detallada con alternativas equivalentes de la misma categoría (modelos multimodales de ~9B en GGUF).

## Limitaciones y advertencias
- Datos técnicos incompletos: no se documentan arquitectura, contexto, idiomas, datos de entrenamiento ni proceso de ajuste; esto dificulta evaluar su idoneidad en producción.
- Benchmarks no verificados: las cifras de rendimiento son "estimadas" por el autor y no han sido validadas de forma independiente; no deben usarse como referencia fiable.
- Proyecto incipiente: 0 descargas y 1 like en el momento de la consulta; el autor menciona una aplicación "coming soon" y un equipo de menores de 17 años, lo que sugiere un proyecto en fase temprana sin soporte garantizado.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre un modelo base de 9B, es previsible que presente alucinaciones en tareas de razonamiento y código.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base Qwen/Qwen3.5-9B, no detallada aquí.
- Caveat de producción: la ausencia de documentación sobre contexto, tool calling y estabilidad hace desaconsejable su uso en sistemas críticos sin una evaluación propia previa.
- Formato GGUF: aunque facilita el despliegue local, no es el formato óptimo para servidores de alto rendimiento (vLLM/TGI), lo que limita su escalado.

## Enlaces
- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Ultra-Reasoning-9B
- Aplicación Stera AI (próximamente): https://stera-ai-fendrix-studio.netlify.app/
- Sitio de Fendrix Studio: https://fendrixstudio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
