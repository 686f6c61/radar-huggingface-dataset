# biggestlocal/hycean12B

## Resumen

Hycean 12B es un modelo de lenguaje de 11.907 millones de parámetros desarrollado por el usuario biggestlocal, presentado como parte de la familia Hycean junto a una variante menor de 1,5B. Se construye mediante ajuste fino supervisado y aprendizaje por refuerzo sobre una base Gemma 4 de 12B (según la model card, `google/gemma-4-12B-it`), con el objetivo declarado de maximizar el razonamiento, reducir la tasa de alucinación y ofrecer un rendimiento especialmente alto en turco. El modelo se distribuye bajo licencia Gemma y está etiquetado para los idiomas turco e inglés.

La propuesta técnica combina destilación multi-profesor (50 profesores), RSLoRA con r=64 y alpha=64, y Fast-GRPO con nueve recompensas verificables. La model card describe un contexto nativo de 128K tokens y un mecanismo de razonamiento con etiquetas think, junto con un bucle de verificación de código y un mecanismo de abstención calibrada. El repositorio incluye pesos en formato transformers, además de cuantizaciones GGUF y MLX.

Es relevante para quienes buscan un modelo de tamaño medio (12B) orientado a agentes autónomos y razonamiento en turco, con despliegue posible en GPUs de consumo mediante cuantización. La información pública disponible es limitada: no hay benchmarks independientes ni documentación detallada del dataset de entrenamiento, por lo que muchas especificaciones deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 12B, según model card) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128K tokens (nativo, según model card) |
| Tipos de cuantizacion | GGUF (Q4_K_M mencionado), MLX |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de una base Gemma 4 de 12B en su variante instruct (`google/gemma-4-12B-it` / `unsloth/gemma-4-12b-it`), por lo que hereda la arquitectura transformer decoder-only de dicha familia. Sobre esa base se aplica un pipeline de ajuste que, según la model card, combina destilación multi-profesor con 50 profesores abiertos, RSLoRA (r=64, alpha=64) y Fast-GRPO con nueve recompensas verificables. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

La model card destaca tres innovaciones a nivel de comportamiento: un modo de razonamiento con etiquetas think para planificación paso a paso, un bucle obligatorio de verificación de código mediante la herramienta `execute_code` para problemas matemáticos y lógicos, y un mecanismo de abstención calibrada con etiquetas verify que busca que el modelo declare desconocimiento en lugar de inventar. No se aportan detalles sobre la implementación interna de estos mecanismos ni sobre si el contexto de 128K se mantiene tras el ajuste.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento multi-paso mediante etiquetas think (planificación antes de responder).
- Generación y verificación de código Python a través de un bucle `execute_code` para validar resultados matemáticos y lógicos.
- Mecanismo anti-alucinación con etiquetas verify y abstención calibrada.
- Soporte declarado para agentes autónomos y razonamiento multi-paso.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.
- No se documentan capacidades de visión, audio ni tool calling genérico más allá del bucle de código.

## Casos de uso

- Asistente conversacional en turco: el modelo está optimizado explícitamente para turco, con contexto de 128K que permite mantener conversaciones multi-turno largas y con historial extenso.
- Resolución de problemas matemáticos con verificación: el bucle `execute_code` permite generar código Python intermedio para comprobar cálculos antes de responder, adecuado para tutoría o herramientas de cálculo asistido.
- Agentes autónomos de planificación: el modo de razonamiento con etiquetas think facilita descomponer tareas en pasos y ejecutarlas de forma secuencial en pipelines de agentes.
- Atención al cliente con control de alucinación: la abstención calibrada reduce el riesgo de respuestas inventadas en dominios donde el modelo no tiene información, útil en soporte con base de conocimiento acotada.
- Generación de código en entornos de desarrollo: puede integrarse en asistentes de programación que necesiten validar fragmentos mediante ejecución, aunque el soporte de tool calling general no está documentado.
- Despliegue en hardware de consumo: las cuantizaciones GGUF y MLX permiten ejecutar el modelo en estaciones de trabajo y equipos Apple Silicon para prototipado local.
- Investigación en técnicas de RL: al documentar RSLoRA y Fast-GRPO con recompensas verificables, sirve como referencia para experimentos de ajuste por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una "puntuación oficial Hycean de razonamiento" de 94,50/100 y una tasa de alucinación del 0,00 %, pero se trata de métricas internas sin metodología pública ni comparación con estándares como MMLU, HumanEval o GSM8K, por lo que no se reproducen como resultados verificables.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB para los 11.907 millones de parámetros, más overhead de contexto.
- Cuantización Q4_K_M (GGUF): en torno a 7-8 GB, apta para GPUs de consumo con 8-12 GB de VRAM.
- Cuantización MLX: orientada a Apple Silicon, con requisitos de memoria unificada similares a los de GGUF.
- GPUs recomendadas: A100 40/80 GB o H100 para FP16 y contexto largo; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones altas; RTX 3090/4080 para Q4/Q5.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF, MLX para Apple Silicon, transformers para pesos completos; vLLM y TGI no están confirmados para esta base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Hycean 12B | 11,9B | 128K | Gemma | tr, en | Ajuste sobre Gemma 4 12B con GRPO; sin benchmarks públicos |
| Gemma 4 12B IT (base) | ~12B | no disponible | Gemma | multilingüe | Modelo original de Google; referencia de partida |
| Qwen2.5 14B Instruct | 14,7B | 128K | Apache 2.0 | multilingüe | Alternativa abierta con amplio soporte de tooling |
| Mistral Nemo 12B | 12B | 128K | Apache 2.0 | multilingüe | Tamaño comparable y contexto largo |

La comparación con Gemma 4 12B IT es la más directa, ya que Hycean 12B es un ajuste de ese modelo; las cifras de rendimiento relativas no están publicadas. Qwen2.5 14B y Mistral Nemo 12B se incluyen como alternativas de tamaño y contexto similares con licencias más permisivas, aunque no se dispone de datos que permitan comparar calidad.

## Limitaciones y advertencias

- Ausencia de benchmarks independientes: las métricas de la model card (94,50/100 y 0,00 % de alucinación) no son verificables ni comparables con estándares públicos.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 12B, pese a la abstención calibrada declarada; conviene validar en producción.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar.
- El contexto de 128K puede degradarse en la práctica; no hay evaluación publicada de recuperación en ventanas largas.
- El bucle `execute_code` implica ejecución de código generado, lo que introduce riesgos de seguridad si no se sandboxea.
- Documentación escasa sobre el dataset de entrenamiento y los profesores de destilación, lo que limita la reproducibilidad.
- El repositorio es de un autor individual con pocas descargas y likes, sin garantías de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biggestlocal/hycean12B
- Perfil del autor: https://huggingface.co/biggestlocal
- Base declarada (Gemma 4 12B IT): https://huggingface.co/google/gemma-4-12B-it
- Base alternativa citada: https://huggingface.co/unsloth/gemma-4-12b-it
