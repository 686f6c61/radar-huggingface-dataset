# jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF

## Resumen

Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF es una cuantización en formato GGUF (q8_0) del modelo jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api, un ajuste fino de Qwen2.5-Coder-1.5B-Instruct desarrollado por el autor jfrancoboeta en el marco del proyecto académico CS6120 "Outdated AI Code Checker". El modelo resuelve un problema muy concreto: que un asistente de código prefiera APIs actuales de librerías de Python frente a APIs obsoletas o eliminadas, como `datetime.utcnow`, `time.clock`, `DataFrame.append`, `np.in1d`, `collections.Container` o `Thread.isDaemon`.

El ajuste se realizó mediante DPO (Direct Preference Optimization) con adaptadores LoRA, sobre pares de respuestas generadas por Llama 3.1 8B Instruct (AWQ int4) y etiquetadas automáticamente en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15. La arquitectura subyacente es la de Qwen2.5-Coder-1.5B, un transformer decoder-only con 1.543.714.304 parámetros, y el resultado es un modelo pequeño, especializado y desplegable en hardware de consumo.

La relevancia de esta ficha es doble: por un lado, muestra un caso de uso muy específico de DPO aplicado a la corrección de código obsoleto; por otro, es un ejemplo de cuantización GGUF lista para Ollama y llama.cpp con una licencia Apache 2.0 en el modelo base, aunque con matices por los datos generados con Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q8_0 (GGUF); el modelo base tambien se distribuye en precision completa (safetensors) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder soporta multiples lenguajes de programacion; idiomas naturales no especificados) |
| Licencia | apache-2.0 (modelo base); datos de entrenamiento sujetos a Llama 3.1 Community License |
| Formato de pesos | GGUF (q8_0); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros. Sobre él se aplicó un ajuste fino con DPO y LoRA (r=16, alpha=32, todas las capas lineales, beta 0.1, learning rate 5e-5, 2 épocas, batch efectivo 16, precisión bf16). El entrenamiento completo tardó aproximadamente 15 minutos en una RTX 5090 Laptop GPU.

Los datos de preferencia se construyeron a partir de 39.000 respuestas de Llama 3.1 8B Instruct (AWQ int4) a preguntas de AceCode, con prompts planos y con "nudges" que orientaban hacia una librería concreta (pandas, datetime, etc.). Cada respuesta se ejecutó contra los tests de la pregunta en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15, y se etiquetó como CURRENT (pasa sin warnings), OUTDATED (warning de deprecación o error de API eliminada) o BROKEN (descartada). Se filtraron las etiquetas OUTDATED basadas en errores de APIs inventadas (por ejemplo `Thread.result`) y los pares de `utcnow` se limitaron al 25%. El conjunto final son 779 pares (elegido = CURRENT, rechazado = OUTDATED, misma pregunta), divididos por pregunta en 625 de entrenamiento, 90 de validación y 64 de test. La precisión de recompensa en validación pasó de 0,54 a 0,97 y la pérdida de validación de 0,69 a 0,12.

## Capacidades

- Generación de código Python con preferencia por APIs actuales frente a APIs obsoletas o eliminadas.
- Corrección de código obsoleto cuando el prompt nombra la API de reemplazo (benchmark de 35 casos de "fixer").
- Generación de texto y respuestas conversacionales heredadas de Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento de código y matemáticas básicas, limitado por el tamaño de 1,5B parámetros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: evitación de APIs deprecadas en familias concretas (datetime, time, pandas, numpy, collections, threading).

## Casos de uso

- Revisión de código en CI/CD: el modelo puede integrarse como paso de linting semántico que detecte y reescriba llamadas a APIs deprecadas en pull requests, aprovechando su entrenamiento específico en familias como `datetime.utcnow` o `DataFrame.append`.
- Extensión de VS Code para detección de código obsoleto: el proyecto original expone el parámetro `outdatedChecker.fixerModel` para apuntar a este modelo servido con Ollama, de modo que el editor sugiere la API actual al programador.
- Asistente de migración de dependencias: al actualizar pandas 2.x a 3.x o numpy 1.x a 2.x, el modelo puede proponer reemplazos de APIs eliminadas en lugar de reproducir el código antiguo.
- Generación de snippets en entornos docentes: útil para enseñar a estudiantes las APIs vigentes de Python y evitar que los ejemplos generados por IA propaguen prácticas obsoletas.
- Preprocesado de datasets de código: el modelo puede etiquetar respuestas generadas por otros modelos como CURRENT u OUTDATED antes de incorporarlas a un corpus de entrenamiento.
- Despliegue local en portátil: al ser un GGUF q8_0 de 1,5B parámetros, cabe en GPU de consumo y permite inferencia offline sin depender de APIs externas.
- Filtro de calidad en pipelines de generación de código: descartar automáticamente respuestas que usen APIs deprecadas antes de mostrarlas al usuario final.

## Benchmarks y rendimiento

Evaluación en generación sobre 56 preguntas del split de test no vistas en entrenamiento (prompts planos + 11 nudges, 2 muestras por prompt, mismas semillas para ambos modelos), etiquetadas por el sandbox (1.288 y 1.213 respuestas etiquetadas tras eliminar duplicados y respuestas sin código):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas OUTDATED | 93 (7,2%) | 0 |
| CURRENT (pasa tests) | 476 (37,0%) | 635 (52,3%) |
| BROKEN | 719 | 578 |
| Prompts planos, CURRENT | 62 | 63 |

Benchmark separado de "fixer" con 35 casos en los que el prompt nombra la API de reemplazo:

| Modelo | Resultado |
|---|---|
| Qwen2.5-Coder-1.5B stock via Ollama q4 | 74,3% limpio |
| Este modelo GGUF q8_0 via Ollama | 80,0% limpio |
| Modelo de precision completa | 80,0% limpio |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el GGUF q8_0; el modelo base en bf16 requiere unos 3,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF`), llama.cpp, y el modelo base en transformers para vLLM o TGI.
- Latencia y throughput: no disponible en la información proporcionada; el entrenamiento se completó en unos 15 minutos en una RTX 5090 Laptop GPU, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GGUF q8_0) | 1,54B | no disponible | Preferencia por APIs actuales en Python | Apache 2.0 (base) + Llama 3.1 Community License (datos) | Hugging Face, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Generación de código general | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-Coder-1.5B (stock via Ollama q4) | 1,54B | 32.768 tokens | Generación de código general | Apache 2.0 | Ollama |
| Modelo de precisión completa (mismo autor) | 1,54B | no disponible | Preferencia por APIs actuales | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- El modelo solo ha demostrado evitar las familias de APIs deprecadas presentes en el entrenamiento; no detecta deprecaciones nuevas ni APIs obsoletas no vistas durante el ajuste.
- El benchmark de evaluación usa las mismas familias de APIs y los mismos nudges que el entrenamiento, por lo que mide desaprendizaje de deprecaciones conocidas, no detección de nuevas.
- Riesgo de alucinación: como todo modelo de 1,5B parámetros, puede inventar APIs o reemplazos incorrectos; el benchmark de fixer solo alcanza el 80% de respuestas limpias.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada; el modelo base Qwen2.5-Coder está orientado a código y su rendimiento en lenguaje natural puede ser inferior.
- Restricciones de licencia: el modelo base es Apache 2.0, pero los datos de preferencia se generaron con Llama 3.1 8B Instruct y están sujetos a la Llama 3.1 Community License; conviene revisar esa licencia antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado el 2026-12-08, por lo que no hay validación externa de la comunidad.
- El pipeline no está declarado en Hugging Face y los idiomas soportados no están especificados; la ficha se apoya en la model card del autor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-GGUF
- Modelo fusionado (transformers): https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api
- Adaptador LoRA: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora
- Repositorio del proyecto CS6120 "Outdated AI Code Checker": https://github.com/ScottBiggs2/NLP-Class-Project
