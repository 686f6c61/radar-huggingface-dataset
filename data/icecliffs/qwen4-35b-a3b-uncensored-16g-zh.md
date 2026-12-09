# icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh

## Resumen

Qwen4-35B-A3B-Uncensored-16G-zh es una re-cuantización en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, una variante sin censura del modelo multimodal Qwen4-35B-A3B de Alibaba. El autor del repositorio, icecliffs, parte del trabajo de AtomicChat (que aplicó una dirección anti-rechazo sobre los pesos originales) y genera una versión de precisión mixta optimizada específicamente para Macs con Apple Silicon y 16 GB de memoria unificada, como el M1 Pro.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, de arquitectura multimodal y licencia Apache 2.0. La innovación del repositorio reside en la receta de cuantización: parte de los pesos oficiales Q8_0, replica la asignación de precisión por tensor del IQ2_XXS de AtomicChat, pero recalcula la matriz de importancia (imatrix) con un corpus predominantemente en chino (11 categorías de noticias financieras, políticas y sociales, más wikitext-2 en inglés y código Python/JS/TS). Las tablas de memoria PLE se mantienen en Q4_0 y se leen bajo demanda desde el SSD.

El resultado es un GGUF de 23,1 GB de repositorio que, gracias a la carga perezosa de las tablas de embeddings, cabe en unos 12,4 GiB de presupuesto de memoria de la GPU integrada, lo que permite ejecutar un MoE de 35B en hardware de consumo Apple. El modelo está pensado para inferencia local mediante llama.cpp (versión b12977 o superior) y expone una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (según safetensors del repo) |
| Parametros activos | 3B (según model card del modelo base) |
| Longitud de contexto | 6144 tokens en la configuración recomendada (ampliable según llama.cpp) |
| Tipos de cuantizacion | GGUF de precisión mixta (receta por tensor tipo IQ2_XXS con imatrix en chino; PLE en Q4_0; KV cache q4_0) |
| Idiomas soportados | No disponible de forma oficial; la imatrix está calculada sobre corpus chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 23,1 GB); safetensors del modelo base con 56.376.690.560 parámetros |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, de naturaleza multimodal. Sobre ese base, AtomicChat aplicó una modificación de dirección anti-rechazo (anti-refusal direction, AD) que altera el comportamiento del modelo para que responda a peticiones que la versión original rechazaría. Esta modificación no implica un reentrenamiento completo, sino una intervención sobre los pesos.

La contribución de este repositorio es exclusivamente de cuantización: no se introduce ningún entrenamiento nuevo. El autor parte de los pesos Q8_0 oficiales y aplica una receta de precisión por tensor idéntica a la del IQ2_XXS de AtomicChat, pero sustituye la imatrix original por una calculada con un corpus de 2,5 MB de texto predominantemente chino (11 categorías de noticias) combinado con wikitext-2 en inglés y código fuente en Python, JavaScript y TypeScript. Las tablas de memoria PLE se mantienen en Q4_0 y se leen bajo demanda desde disco (unos 2 KB por token) mediante el modo `--lazy-mode` de llama.cpp, lo que reduce drásticamente el uso de memoria en tiempo de ejecución.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat).
- Capacidades multimodales heredadas del modelo base Qwen4-35B-A3B (visión, según la model card del base).
- Generación de código, con imatrix calculada parcialmente sobre Python, JavaScript y TypeScript.
- Comprensión reforzada de chino, dado el corpus de la imatrix (noticias financieras, políticas y sociales).
- Comportamiento sin censura: responde a peticiones que el modelo original rechazaría.
- Servidor compatible con la API de OpenAI a través de llama-server (`/v1`).
- Soporte de plantillas Jinja (`--jinja`) y métricas (`--metrics`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de 16 GB: el caso de uso principal del repositorio. Un desarrollador con M1 Pro puede ejecutar un MoE de 35B en local gracias a la carga perezosa de las tablas PLE desde el SSD, sin necesidad de GPU dedicada.
- Asistente conversacional privado: al ejecutarse íntegramente en local con llama-server y API compatible con OpenAI, permite integrar el modelo en aplicaciones de chat sin enviar datos a servicios externos.
- Procesamiento de texto en chino: la imatrix calculada sobre noticias financieras, políticas y sociales en chino mejora la calidad en ese dominio frente a cuantizaciones con imatrix genérica, lo que lo hace adecuado para resumen y análisis de noticias en ese idioma.
- Generación y revisión de código: la inclusión de Python, JavaScript y TypeScript en el corpus de calibración permite usar el modelo como asistente de programación local en entornos con recursos limitados.
- Prototipado de aplicaciones con modelos MoE: sirve para experimentar con arquitecturas de mezcla de expertos y cuantizaciones agresivas en hardware de consumo antes de desplegar en infraestructura mayor.
- Investigación sobre alineación y censura: al ser una variante sin censura, permite estudiar el comportamiento de modelos con direcciones anti-rechazo aplicadas y comparar con la versión original.
- Despliegue en entornos con almacenamiento rápido: el requisito de SSD local (o NVMe externo por USB, según el autor) lo hace viable en portátiles y equipos compactos para tareas de inferencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 12,4 GiB de presupuesto en la GPU integrada, con las tablas PLE (10,73 GiB) leídas bajo demanda desde el SSD.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (probado en M1 Pro según el autor).
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 16 GB; no se documenta soporte para GPUs NVIDIA de consumo en la información disponible.
- Almacenamiento: el modelo debe residir en un SSD rápido local (el autor indica que un NVMe externo por USB también funciona).
- Software: llama.cpp versión b12977 o superior, con soporte de `--lazy-mode`.
- Configuración recomendada: `-ngl 40` (40 capas en GPU, el máximo antes de OOM en 16 GB), `-c 6144`, `-fa on`, KV cache `q4_0`, `-t 6`, `--load-mode mmap`, `--lazy-mode on`, `-ot per_layer_token_embd=CPU`.
- Contexto reducido a 2048 tokens para mayor velocidad según el autor.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh | 56,4B totales / 3B activos | 6144 (config. recomendada) | Apache 2.0 | GGUF | Re-cuantización con imatrix en chino para Mac 16 GB |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF (IQ2_XXS) | Versión sin censura de referencia, imatrix original |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | safetensors | Modelo base multimodal con censura estándar |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el modelo original rechazaría; el usuario es responsable del uso y debe operar en entornos legales y conformes.
- La cuantización agresiva (receta tipo IQ2_XXS) degrada la calidad frente a los pesos Q8_0 o de mayor precisión; no se han publicado evaluaciones cuantitativas de esa pérdida.
- La imatrix está sesgada hacia chino y código; el rendimiento en otros idiomas puede ser inferior al de cuantizaciones con calibración más equilibrada.
- El contexto recomendado de 6144 tokens es reducido para tareas que requieran ventanas largas; ampliarlo incrementa el uso de memoria y puede provocar OOM en 16 GB.
- Requiere llama.cpp b12977 o superior y el modo `--lazy-mode`; no funciona en versiones anteriores ni en otros motores de inferencia sin adaptación.
- El rendimiento depende críticamente de la velocidad del SSD: las tablas PLE se leen por token, por lo que un almacenamiento lento degrada la latencia.
- No se documentan resultados de benchmarks ni evaluación de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones del comportamiento sin censura en producción recaen sobre el usuario.
- El repositorio tiene un volumen de descargas bajo (336) y un solo like, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión sin censura de referencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
