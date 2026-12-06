# almbrmj/Atrix-Qwen2.5-Coder-3B-GGUF

## Resumen

Atrix es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B-Instruct, publicado por el usuario almbrmj bajo el identificador almbrmj/Atrix-Qwen2.5-Coder-3B-GGUF. Se distribuye unicamente en formato GGUF cuantizado en Q4_K_M, pensado para su uso en aplicaciones de inferencia local compatibles con llama.cpp, como PocketPal. El modelo se presenta como un asistente de programacion conversacional.

La relevancia de esta ficha es limitada: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin datos de entrenamiento del ajuste fino, sin benchmarks y sin informacion sobre idiomas o composicion del dataset. Toda la informacion tecnica solida proviene del modelo base Qwen2.5-Coder-3B-Instruct, no del propio ajuste.

El modelo hereda la arquitectura y el tamano del base: aproximadamente 3.086 millones de parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas de Qwen2.5-Coder-3B-Instruct). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun especificaciones del modelo base; no confirmado en la model card del ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: Atrix-Q4_K_M.gguf) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5-Coder esta orientado principalmente a ingles y lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El ajuste fino se construye sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de unos 3.090 millones de parametros con atencion causal estandar y contexto de 32.768 tokens. El modelo base fue entrenado por el equipo Qwen con un corpus orientado a codigo y texto general, e incluye una fase de instruccion (post-entrenamiento) que lo hace apto para conversacion y generacion de codigo. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni las tecnicas (SFT, RLHF, DPO) empleadas en el ajuste fino de Atrix, ya que la model card no las documenta.

La unica innovacion declarada por el autor es la publicacion en formato GGUF cuantizado Q4_K_M para su uso en PocketPal u otras aplicaciones compatibles con llama.cpp. No se mencionan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Conversacion multi-turno (el tag "conversational" figura en el repositorio).
- Razonamiento sobre tareas de programacion y explicaciones de codigo (capacidad declarada de forma generica como "coding assistant").
- Soporte de tool calling / function calling: no confirmado en la model card del ajuste; el base Qwen2.5-Coder-Instruct lo soporta, pero no hay verificacion para este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles en la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en editores o entornos de desarrollo que consuman GGUF mediante llama.cpp, ofreciendo autocompletado y explicaciones de codigo sin conexion a la nube, gracias a su tamano de ~3B y cuantizacion Q4_K_M.
- Chat conversacional sobre codigo en dispositivos moviles: el autor indica compatibilidad con PocketPal, una aplicacion orientada a ejecutar modelos GGUF en telefono, por lo que encaja en escenarios de consulta rapida de sintaxis o depuracion basica en movilidad.
- Generacion de fragmentos de codigo en prototipado rapido: util para crear esqueletos de funciones, tests unitarios sencillos o scripts de automatizacion en entornos con recursos limitados.
- Explicacion y documentacion de codigo existente: el modelo puede resumir funciones o generar comentarios, aprovechando su contexto de 32.768 tokens (segun el base) para ficheros de tamano moderado.
- Entornos con requisitos de privacidad: al ejecutarse totalmente en local, permite procesar codigo propietario sin enviarlo a servicios externos, siempre que se acepte la licencia Apache 2.0.
- Educacion y aprendizaje: puede usarse como tutor de programacion en herramientas de escritorio con GPU de gama baja, dado el reducido tamano del modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de ~3B suele ocupar en torno a 2 GB; con overhead de contexto, se estima un uso de 2,5-4 GB de VRAM o RAM segun la longitud de contexto configurada (estimacion basada en el tamano del modelo, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en la mayoria de GPU de gama media y baja con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, PocketPal (mencionado por el autor), y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Atrix-Qwen2.5-Coder-3B-GGUF | ~3,09B | 32.768 (segun base) | Apache 2.0 | GGUF Q4_K_M | Fine-tune sin benchmarks ni documentacion de entrenamiento |
| Qwen2.5-Coder-3B-Instruct | ~3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base original, con benchmarks publicados por Qwen |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa mas ligera para hardware muy limitado |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 | DeepSeek License | safetensors | Alternativa de menor tamano y contexto mas corto |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de ajuste fino, lo que impide evaluar sesgos introducidos por el autor.
- Sin benchmarks publicados: no hay evidencia de que el ajuste mejore al modelo base en tareas de codigo.
- Riesgo de alucinacion inherente a modelos de ~3B, especialmente en APIs poco comunes o codigo de nicho.
- Idiomas soportados no documentados; el base esta orientado a ingles, por lo que el rendimiento en castellano puede ser limitado.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones de mayor o menor precision.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que el ajuste respeta los terminos del modelo base antes de uso comercial.
- No se confirma soporte de tool calling ni de modo agente en este fine-tune concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/almbrmj/Atrix-Qwen2.5-Coder-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
