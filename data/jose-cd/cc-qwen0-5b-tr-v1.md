# jose-cd/cc-qwen0.5b-tr-v1

## Resumen

cc-qwen0.5b-tr-v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-0.5B orientado a la finalización de código en formato FIM (fill-in-the-middle) con comentarios en turco. Lo desarrolla el usuario jose-cd y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto: completar fragmentos de código intermedios a partir de un prefijo y un sufijo, generando comentarios en turco dentro del código, algo que el modelo base no hace de forma consistente.

Se trata de un transformer decoder-only de 494.032.768 parámetros (etiquetado como 0.5B) basado en la arquitectura Qwen2, derivado del base Qwen2.5-Coder-0.5B mediante LoRA (r=16, alpha=16) con las ponderaciones posteriormente fusionadas. Cubre los lenguajes Python, C++, JavaScript y C#, y está pensado para integrarse en flujos de autocompletado de editores (por ejemplo VS Code vía Ollama y llama-vscode) más que para uso conversacional.

Su relevancia radica en dos aspectos: por un lado, demuestra un caso de especialización lingüística (turco) de bajo coste computacional en un modelo pequeño desplegable en hardware de consumo; por otro, aporta métricas de evaluación FIM sobre 15.998 muestras, aunque estas provienen del mismo conjunto de datos que el entrenamiento. El modelo se publicó el 29 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la plantilla para Ollama fija `num_ctx 4096`) |
| Tipos de cuantizacion | no disponible (se distribuye GGUF F16; el repositorio incluye safetensors y GGUF) |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | Apache 2.0 (con avisos sobre los datasets de entrenamiento) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-0.5B: un transformer decoder-only con 494 millones de parámetros, sin mezcla de expertos ni mecanismos híbridos. El ajuste se realizó con LoRA (r=16, alpha=16, tasa de aprendizaje 1e-4) sobre 57.883 ejemplos FIM generados a partir de 30.448 fragmentos de código, durante 1 época (1.773 pasos), y las ponderaciones LoRA se fusionaron en el modelo final. Los datos de entrenamiento incluyen los conjuntos CodeFeedback-Filtered-Instruction (m-a-p) y Magicoder-OSS-Instruct-75K (ise-uiuc). Los comentarios en turco se generaron mediante la API de DeepSeek V4.1 Flash (1214).

El formato de prompting FIM es `<|fim_prefix|>ANTES<|fim_suffix|>DESPUES<|fim_middle|>`, con token de parada `<|endoftext|>`. No se menciona uso de RLHF, DPO, ni técnicas como decodificación especulativa o atención lineal; la innovación principal es la especialización en turco y en completado FIM de cuatro lenguajes, con el modelo base como referencia. La model card señala explícitamente que el resultado no es un modelo de chat.

## Capacidades

- Generación de código en Python, C++, JavaScript y C#, en modo fill-in-the-middle (FIM) con prefijo, sufijo y hueco central.
- Generación de comentarios en turco integrados en el código, aunque la card advierte que a veces produce comentarios en inglés.
- Autocompletado en editor: la card incluye instrucciones concretas para Ollama y la extensión llama-vscode con endpoint compatible con OpenAI en `http://127.0.0.1:11434/v1`.
- Detención autónoma de la generación (criterio «kendiliğinden durma») que alcanza el 97,2 % frente al 88,6 % del base.
- Capacidades conversacionales: no disponibles (el autor indica que no es un modelo de conversación).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Autocompletado en IDE: el modelo completa huecos de código en Python, C++, JavaScript y C# siguiendo el formato FIM; el flujo recomendado es desplegarlo con Ollama y conectarlo a llama-vscode vía endpoint compatible con OpenAI, lo que permite sustituir el motor de completado local sin salir del editor.
- Documentación de código en turco: equipos que mantienen bases de código con desarrolladores turco-parlantes pueden obtener comentarios y anotaciones en turco para funciones y bloques de código existentes, reduciendo el trabajo manual de localización de documentación.
- Generación de tests unitarios en modo FIM: dado un prefijo (firma de función o definición de clase) y un sufijo (asserts o llamadas de prueba), el modelo puede rellenar el cuerpo de la prueba con la lógica intermedia, dentro de los cuatro lenguajes soportados.
- Traducción de comentarios inglés-turco en el código: al completar un hueco que incluya un comentario en inglés como prefijo, el modelo tiende a generar los comentarios adyacentes en turco, útil para localizar proyectos pequeños o internos.
- Evaluación de modelos pequeños en investigación: el paquete proporciona un protocolo FIM reproducible con métricas publicadas (coincidencia exacta, similitud media, coincidencia de primera línea y parada autónoma) que sirve como línea base para comparar técnicas de fine-tuning o modelos más grandes en tareas de completado con idioma no inglés.
- Prototipado de asistentes de código en entornos con restricciones de hardware: al ser un modelo de 0.5B y ofrecerse en GGUF F16, es adecuado para demos en portátiles con GPU consumer o incluso CPU, lo que permite validar una integración de IA de código antes de escalar a modelos mayores.
- Anotación automática de snippets en pipelines de datos: el modelo puede completar fragmentos en lotes para enriquecer datasets de código con comentarios en turco, como primer paso en la construcción de corpus propios.

## Benchmarks y rendimiento

Resultados FIM sobre 15.998 ejemplos generados a partir de 8.000 fragmentos de código separados del entrenamiento (según la model card):

| Metrica | Modelo base (Qwen2.5-Coder-0.5B) | cc-qwen0.5b-tr-v1 |
|---|---|---|
| Coincidencia exacta | 29,2 % | 34,3 % |
| Similitud media (0-100) | 63,1 | 73,1 |
| Coincidencia de primera línea | 46,4 % | 47,9 % |
| Parada autónoma | 88,6 % | 97,2 % |

En 1.480 ejemplos se gana coincidencia exacta respecto al base y en 665 se pierde. No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks de código estándar.

## Requisitos de hardware

- VRAM estimada: por el tamaño de 0,5B parámetros, la inferencia en FP16 consume del orden de 1 GB de pesos y alrededor de 2 GB considerando activaciones y KV cache para contextos cortos; en el caso de GGUF F16 el requisito es equivalente. No hay cifras de latencia ni throughput publicadas.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU, dado el tamaño reducido; también cabe en A100/H100 aunque sería desaprovecharlas.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: transformers (ejemplo proporcionado en la card), Ollama con `Modelfile` y `num_ctx 4096`, llama.cpp (GPF/GGUF), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cc-qwen0.5b-tr-v1 | 494.032.768 | no disponible (num_ctx 4096 en la plantilla Ollama) | FIM + turco en 4 lenguajes | Apache 2.0 | Hub de Hugging Face |
| Qwen2.5-Coder-0.5B (base) | 494M | no disponible | FIM y código general, principalmente inglés | Apache 2.0 | Hub de Hugging Face |
| Magicoder-OSS-Instruct-75K | depende de base | no disponible | Dataset de instrucciones de código | MIT | Hub de Hugging Face |
| Qwen2.5-Coder-1.5B | 1.500M aprox. | no disponible | Código general, inglés | Apache 2.0 | Hub de Hugging Face |

No se dispone de otros modelos comparables especializados en turco dentro de la información disponible.

## Limitaciones y advertencias

- El código generado no se ejecutó durante la evaluación: las métricas comparan texto esperado, no corrección funcional.
- Los conjuntos de test provienen de las mismas fuentes de datos que el entrenamiento (aunque separados), lo que puede sobreestimar el rendimiento real.
- La calidad de los comentarios en turco no fue puntuada por humanos; el modelo puede generar código y comentarios con apariencia fluida pero incorrectos, y en ocasiones produce comentarios en inglés.
- No es un modelo de chat: no debe usarse como base conversacional sin adaptación adicional.
- Restricciones licencia: el base y los datos principales son Apache 2.0 y MIT, pero dos fuentes del dataset CodeFeedback (Python-Code-23k-ShareGPT y Evol-Instruct-Code-80k-v1) tienen etiquetas de licencia que restringen el uso comercial; parte de los datasets se generaron con modelos de OpenAI, por lo que hay que revisar sus términos antes de un despliegue comercial.
- Riesgo de alucinación en código: al tratarse de un modelo de 0.5B, la precisión en lenguajes no presentes en el ajuste (Java, Go, Rust, etc.) no está garantizada y probablemente sea muy inferior.
- Calidad multilingüe: los idiomas soportados son turco e inglés; no se declara el comportamiento en castellano ni en otros idiomas.
- Al ser un modelo reciente con 0 descargas y 0 likes, no existe validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jose-cd/cc-qwen0.5b-tr-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Extensión llama-vscode: no disponible como enlace directo en la información proporcionada.
