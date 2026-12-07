# mhndayesh/MoSV-Qwen3-4B-Coder

## Resumen

MoSV-Qwen3-4B-Coder es un ajuste de investigación sobre Qwen/Qwen3-4B-Instruct-2507 que aplica una técnica denominada MoSV (Mixture of Steering Vectors, mezcla de vectores de dirección). En lugar de reentrenar los pesos del modelo base, este se mantiene congelado y se añaden tres pequeños "expertos" de direccionamiento en las capas 9, 18 y 27, seleccionados token a token por un router. Cada experto enseña al modelo *cómo responder* a preguntas de ingeniería (depuración, rendimiento y seguridad), no hechos nuevos ni mejor código.

El modelo lo publica el usuario mhndayesh como parte de la familia MoSV, e incluye una única cuantización GGUF Q8_0 lista para llama.cpp. Su relevancia es metodológica: demuestra que se puede modular el comportamiento de un transformer de 4 000 millones de parámetros con solo 24 MB de parámetros adicionales, sin tocar el modelo base, y con un router que en la mayoría de casos decide "ningún experto" (el modelo responde como Qwen plano). Es una versión de investigación, no un modelo de producción validado.

El contexto y el tamaño coinciden con el modelo base Qwen3-4B-Instruct-2507 (4 034 295 296 parámetros reales en safetensors). La model card no documenta la longitud de contexto explícita ni los datos de entrenamiento del base; solo describe el procedimiento de dirección y la evaluación con 120 prompts juzgados por Claude Haiku.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con capas MoE por capa en 9, 18 y 27 (arquitectura llama.cpp `hy_v3`); 4 expertos por capa (none, debugging, performance, security), top-1 |
| Parametros totales | 4 034 295 296 (modelo base); +24 MB de expertos y routers |
| Parametros activos | no disponible (top-1 por capa sobre 4 expertos) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507; la model card no la explicita) |
| Tipos de cuantizacion | GGUF Q8_0 (único archivo publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`MoSV-Qwen3-4B-Coder-Q8_0.gguf`, 4 304 120 544 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 congelado y le inyecta, en tres capas intermedias (9, 18 y 27), un módulo MoE con cuatro opciones: tres expertos de dirección (debugging, performance, security) y la opción "none". Un router elige top-1 por token, de modo que el comportamiento puede variar dentro de una misma respuesta según el token. Los expertos no añaden conocimiento: desplazan la activación para inducir hábitos de respuesta concretos (por ejemplo, en debugging, partir de lo que muestra el informe, atar cada causa a una pista y proponer una confirmación; en performance, decir primero qué limita el sistema y qué medir; en security, identificar quién podría abusar y qué controla cada comprobación).

El entrenamiento se realizó con PyTorch sobre ROCm en Windows, exclusivamente con GPUs AMD RX 9070 XT; NVIDIA no está probado y el código puede requerir cambios. La model card reporta una pérdida en held-out de 1,205 para Qwen plano, 0,519 para este modelo y 0,433 para Qwen plano con las reglas escritas en el prompt. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están documentados en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-4B-Instruct-2507.
- Modulación de comportamiento en tres dominios de ingeniería: depuración de errores, rendimiento y seguridad.
- Router token a token que decide cuándo aplicar un experto y cuándo responder como Qwen plano (en prompts held-out, "none" se elige el 99,3-99,5 % de las veces a nivel de prompt).
- Respuestas más concisas en debugging: 1 533 → 912 tokens de media en la evaluación.
- Reducción de respuestas truncadas en performance y security: de 10 a 1 y de 9 a 1 respectivamente, con tope de 2 048 tokens.
- Soporte de tool calling, function calling, agentes, visión, audio o modo thinking: no disponible (no documentado en la model card; el base Qwen3-4B-Instruct-2507 no incluye visión).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente de depuración en IDE: dado un informe de bug sin código, el experto de debugging estructura la respuesta en causa probable, pista que la respalda y cómo confirmarla, lo que encaja en un panel de ayuda contextual dentro del editor.
- Revisión de incidencias en un sistema de tickets: el router detecta cuándo un ticket es de rendimiento o seguridad y aplica el experto correspondiente, manteniendo respuestas condicionales y medibles.
- Consultoría de rendimiento en revisión de arquitectura: el experto de performance obliga a identificar primero el cuello de botella y a nombrar las partes concretas y qué medir, útil en revisiones de diseño de servicios y APIs.
- Triaje de seguridad en pipelines de despliegue: el experto de security razona sobre quién podría abusar de un cambio, qué controla cada comprobación y qué queda expuesto, adecuado como borrador de checklist previo a un despliegue.
- Generación de respuestas de soporte técnico de segundo nivel: el modelo responde en inglés con hábitos de ingeniería y puede desplegarse en llama.cpp o LM Studio en hardware de consumo (Q8_0 de 4,30 GB).
- Investigación sobre control de comportamiento: sirve como banco de pruebas para estudiar steering vectors y routers en modelos pequeños, dado que el pipeline completo está publicado en GitHub.
- Evaluación comparativa de metodologías de ajuste: útil para contrastar si la dirección por vectores supera al prompt engineering con reglas explícitas (la pérdida held-out es peor que Qwen con reglas: 0,519 frente a 0,433).

## Benchmarks y rendimiento

Evaluación con 120 prompts no vistos por el router ni por los expertos (40 por tema), comparando este GGUF con Qwen3-4B Q8_0 plano en llama.cpp con el muestreo recomendado por Qwen. Cada respuesta fue juzgada por Claude Haiku con cuatro comprobaciones de comportamiento sí/no y una comprobación guarda.

| Tema | Comportamiento base → MoSV | Mejor / peor / igual | Guarda base → MoSV | Tokens de respuesta | Truncadas a 2 048 |
|---|---|---|---|---|---|
| Debugging | 0,09 → 0,59 | 39 / 0 / 1 | 0,98 → 1,00 | 1 533 → 912 | 0 → 0 |
| Performance | 0,21 → 0,48 | 26 / 2 / 12 | 0,50 → 0,63 | 1 544 → 1 488 | 10 → 1 |
| Security | 0,34 → 0,78 | 29 / 2 / 9 | 0,70 → 0,75 | 1 538 → 1 431 | 9 → 1 |

Router sobre 4 137 textos held-out (porcentaje de tokens enviados al experto correcto; "none" en capas 9/18/27):

| | none | debugging | performance | security |
|---|---|---|---|---|
| Prompts | 99,3 / 99,5 / 99,4 % | 97-98 % | 83-87 % | 87-89 % |
| Respuestas | 99,5 / 99,9 / 99,7 % | 99-100 % | 94-96 % | 62-67 % (solo 8 respuestas) |

Pérdida en held-out: Qwen plano 1,205; este modelo 0,519; Qwen plano con las reglas en el prompt 0,433. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,3 GB solo para los pesos Q8_0; en la práctica, entre 5 y 6 GB con contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; probado únicamente en AMD RX 9070 XT con Vulkan.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4060, RX 7600, etc.).
- Opciones de despliegue: llama.cpp (llama-server, arquitectura `hy_v3` requerida), LM Studio (runtime ROCm 2.80.1 ejecutó la versión v4 con la misma arquitectura); vLLM, TGI y Ollama no están documentados para este archivo.
- Muestreo recomendado: temperatura 0,7, top-k 20, top-p 0,8, min-p 0, repeat penalty 1,0 y el resto de samplers desactivados explícitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-Coder | 4 034 M (+24 MB expertos) | no disponible | Debugging 0,59; performance 0,48; security 0,78 | apache-2.0 | GGUF Q8_0 |
| Qwen3-4B-Instruct-2507 (base) | 4 034 M | no disponible | Debugging 0,09; performance 0,21; security 0,34 | apache-2.0 | safetensors y GGUF |
| MoSV-Qwen3-4B | no disponible (base Qwen3-4B) | no disponible | Siete temas, sin datos de evaluación en la información disponible | apache-2.0 | GGUF |
| MoSV-Qwen3-4B-Writing | no disponible (base Qwen3-4B) | no disponible | Siete temas de escritura creativa, sin datos de evaluación en la información disponible | apache-2.0 | GGUF |

La comparación con modelos de otros autores (por ejemplo, Llama 3.2 3B o Gemma 3 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una versión de investigación: la propia model card la etiqueta como "research release".
- Enseña hábitos de respuesta, no hechos ni mejor código; no debe esperarse una mejora en la calidad del código generado.
- El router elige "none" en el 99,3-99,5 % de los prompts held-out, por lo que en la práctica muchos prompts no activan ningún experto.
- El experto de security tiene una cobertura de router baja en respuestas (62-67 % con solo 8 respuestas), lo que limita la fiabilidad de esa cifra.
- La evaluación se hizo con un único juez automático (Claude Haiku), una sola vez por respuesta, y 40 prompts de debugging provienen de un split de desarrollo anterior, no de un test bloqueado.
- Las respuestas base que alcanzaron el tope de 2 048 tokens quedaron truncadas, lo que puede infravalorar las comprobaciones base sobre el final de la respuesta en performance y security.
- Entrenado y probado solo en AMD (RX 9070 XT, Vulkan, ROCm en Windows); NVIDIA no está probado y el código de entrenamiento puede requerir cambios.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, es esperable, pero no hay datos.
- Licencia apache-2.0, que permite uso comercial, pero sin garantías del autor y con la advertencia de que es una release de investigación.
- Requiere una build de llama.cpp con la arquitectura `hy_v3`; otras herramientas pueden no cargar el archivo.

## Enlaces

- Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GitHub del proyecto: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Colección MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- MoSV-Qwen3-4B (siete temas): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Qwen3-4B-Writing: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- MoSV-Gemma-4-12B: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
