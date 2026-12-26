# imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint

## Resumen

Swift-Qwen4-35B-A3B-MLX-Imprint es una cuantización mixta en precisión calibrada (formato MLX) del modelo ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B optimizada por UkisAI para razonamiento conciso. La publica el usuario imprintlabs y está pensada para ejecutarse íntegramente en Macs de Apple Silicon con 32 GB de memoria unificada, empleando el motor de inferencia Metal 4 Splash 1.9.2 con decodificación especulativa DFlash2 y streaming de la tabla PLE desde SSD.

El modelo resuelve un compromiso habitual en equipos de 32 GB: los GGUF de 4 bits (32,9 GB) son lentos en GPU de Apple Silicon y dejan solo 295K de contexto en RAM; el MLX oficial de 4 bits (34,8–35,2 GB) no cabe residente con contexto largo; y un 3-bit estándar (25,2 GB) cabe pero pierde calidad de forma notable. Este build de 27,0 GB combina calidad cercana a 4 bits (PPL 1,541), 548K de contexto en RAM (434K con visión) y el razonamiento abreviado de Swift, sin sobrecoste de tamaño ni de velocidad.

La arquitectura es un modelo MoE con tabla de embeddings por capa (PLE) de 8,5 GiB que se transmite desde SSD, dejando aproximadamente 16,5 GiB de pesos en RAM (14,7 GiB de expertos enrutados completamente residentes) y más de 10 GiB libres para caché KV en int8. El repositorio ocupa 27,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con Per-Layer Embedding (PLE) y atención de Qwen4; etiqueta `qwen4_moe` |
| Parametros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base; no verificado) |
| Longitud de contexto | 548K en RAM en modo solo texto; 434K con visión habilitada (en 32 GB, motor Splash) |
| Tipos de cuantizacion | 3-bit con precisión mixta calibrada (imatrix); el autor la describe como inteligencia de 4 bits a velocidad de 3 bits |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (tamaño de repositorio: 27,0 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización calibrada en precisión mixta del checkpoint ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva de Qwen/Qwen4-35B-A3B. La variante Swift aplica deltas de atención propios de UkisAI que recortan la longitud de las trazas de razonamiento (etiquetas think) entre un 40 % y un 68,5 % respecto al modelo base, manteniendo la arquitectura original. La cuantización de imprintlabs usa imatrix para calibrar la precisión mixta: el autor reporta que el PPL resultante (1,541) mejora al de una cuantización GGUF de 4 bits de comparación (UD-IQ4_XS, 1,553) y que el 3-bit sin calibrar presenta una deriva de logits 12 veces mayor.

La particularidad técnica del despliegue es el streaming de la tabla PLE: Qwen4 incorpora una tabla de Per-Layer Embedding de 8,5 GiB que Splash carga bajo demanda desde SSD, de modo que el modelo puede residir con contexto muy largo en 32 GB de memoria unificada. Las mediciones del autor se realizaron con el motor Splash 1.9.2 (inferencia Metal 4 para Macs M3 o superiores) con decodificación especulativa DFlash2 usando el modelo borrador incoai/Qwen4-35B-A3B-DFlash2, activaciones bf16, estados de caché exactos en bf16 y caché en disco de hasta 8 GB. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento en modo pensamiento (etiquetas think) con nivel de esfuerzo configurable (high, xhigh).
- Generación de código y matemáticas: el autor reporta 11/12 en una batería propia de estrés de código y matemáticas frente a 8/12 del GGUF de 4 bits de comparación.
- Entrada de imágenes: pipeline image-text-to-text; el soporte de visión se activa eliminando el flag `--language-only` (reduce el contexto en RAM a 434K).
- Llamada a herramientas y function calling en JSON: la batería de evaluación del autor incluye un caso de JSON tool calling.
- Agentes y delegación de subtareas con límites claros (código acotado, edición, refactorización, validación); el autor recomienda un rol de sub-agente, no de planificador abierto.
- Capacidades multilingües: no disponibles como dato explícito; el autor no detalla idiomas.
- Modo de razonamiento conciso (Swift) con menor longitud de trazas think y 0/8 bucles de razonamiento en una prueba de 55K de contexto con esfuerzo xhigh (medido en Splash 1.8.x).

## Casos de uso

- Asistente de código acotado en local para un desarrollador con Mac de 32 GB: el modelo genera y edita funciones con un objetivo definido, aprovechando 548K de contexto en RAM y las trazas think cortas de Swift para reducir tiempos de espera.
- Sub-agente de refactorización y validación dentro de un pipeline de agentes: se delega una tarea con especificación concreta y se usa el modelo para aplicar cambios y validarlos, función que el autor considera su uso recomendado.
- Chat multi-turno con contexto largo: sesiones de programación de 20K tokens repetidas se aceleran con la caché persistente y los estados cacheados exactos que documenta el autor.
- Análisis de imágenes con preguntas: activando visión (434K de contexto en RAM) puede describir o razonar sobre capturas, diagramas o documentos escaneados en local, sin nube.
- Generación de llamadas a herramientas en JSON para integraciones: la evaluación del autor incluye JSON tool calling, útil para un asistente que dispara funciones de API locales.
- Automatización de tareas de matemáticas o cálculo acotado: el modelo resuelve problemas con procedimiento verificado y trazas más cortas que el modelo base, con menos bucles en contexto largo.
- Servidor local multiusuario modesto: el recipe de Splash admite hasta 4 peticiones concurrentes con caché en disco de 8 GB, adecuado para un pequeño equipo u offload personal.

## Benchmarks y rendimiento

Mediciones del autor en un MacBook Air M4 de 32 GB sin ventilador, batería en corriente alterna, media de 5 ejecuciones en orden aleatorio sobre un conjunto propio de 6 prompts (código, prosa y matemáticas, JSON tool calling y contexto de 4K). Velocidades en tokens por segundo; PPL menor es mejor (evaluación teacher-forced en fp64 sobre 257 posiciones mixtas).

| Configuracion | Velocidad estandar | Velocidad en modo pensamiento (high) | Contexto en RAM | Perplejidad |
|---|---:|---:|---:|---:|
| llama.cpp + unsloth/UD-IQ4_XS | 21,4 tok/s (n=1) | — | 16K (probado con ranura de 16K) | 1,553 |
| Splash + unsloth/UD-IQ4_XS | 73,5 tok/s | 66,6 tok/s | 295K | 1,553 |
| Splash + Imprint (3 bits, Qwen4 base) | 87,9 tok/s | 81,4 tok/s | 548K | 1,551 |
| Splash + Imprint-4bit (todo 4 bits) | 79,6 tok/s | 78,6 tok/s | 245K–278K | 1,533 |
| Splash + Swift-Imprint (este repositorio) | 86,7 tok/s | 78,5 tok/s | 548K | 1,541 |

Otras cifras del autor: en la batería propia de estrés de código y matemáticas a esfuerzo high, Swift-Imprint obtiene 11/12 (11/11 completados, 49,6 s por problema resuelto) frente a 8/12 y 71,2 s por problema de UD-IQ4_XS; la ganancia de velocidad en tokens de pensamiento es del 17,9 % sobre UD-IQ4_XS con Splash 1.9.2; y en una prueba de 55K de contexto a esfuerzo xhigh se observan 0/8 bucles de razonamiento (calidad y bucles medidos en Splash 1.8.x). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el build ocupa 27,0 GB en disco; en RAM quedan aproximadamente 16,5 GiB de pesos (14,7 GiB de expertos enrutados residentes), con la tabla PLE de 8,5 GiB transmitida desde SSD y más de 10 GiB libres para caché KV int8 en un Mac de 32 GB.
- Equipo de referencia: MacBook Air M4 de 32 GB (sin ventilador). El motor Splash requiere Metal 4, es decir, Macs con chip M3 o superiores según su descripción.
- Cabe en GPU de consumo: sí, en Apple Silicon con 32 GB de memoria unificada; no hay datos para GPU NVIDIA.
- Opciones de despliegue: Splash 1.9.2 o superior (motor objetivo, con decodificación especulativa DFlash2 y modelo borrador incoai/Qwen4-35B-A3B-DFlash2). No se indica compatibilidad con vLLM, TGI, Ollama ni llama.cpp para este formato MLX; llama.cpp se usó solo como referencia con el GGUF UD-IQ4_XS.
- Rendimiento: 86,7 tok/s en velocidad estándar y 78,5 tok/s en modo pensamiento (high), con 548K de contexto en RAM en modo solo texto y 434K con visión. La configuración de lanzamiento recomienda 512K de contexto máximo, 4 peticiones concurrentes, caché en disco de 8 GB y espaciado de caché de 4K.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto en RAM (32 GB) | Velocidad estandar (Splash 1.9.2) | Perplejidad | Licencia |
|---|---|---:|---:|---:|---|
| Swift-Qwen4-35B-A3B-MLX-Imprint (este) | MLX 3-bit mixto, 27,0 GB | 548K (434K con visión) | 86,7 tok/s | 1,541 | Apache 2.0 |
| imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit | MLX 3-bit mixto | 548K | 87,9 tok/s | 1,551 | Apache 2.0 (según el mismo autor) |
| imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit | MLX 4-bit, todo en 4 bits | 245K–278K | 79,6 tok/s | 1,533 | Apache 2.0 (según el mismo autor) |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit | MLX 4-bit oficial, 34,8–35,2 GB | No cabe residente con contexto largo en 32 GB | No disponible | No disponible | No disponible |
| unsloth/UD-IQ4_XS (GGUF) | GGUF 4-bit, 32,9 GB | 295K con Splash; 16K con llama.cpp | 73,5 tok/s | 1,553 | No disponible en la información |

El autor recomienda Swift-Imprint para tareas acotadas y el build Imprint-4bit para trabajo abierto (planificación, investigación, razonamiento largo sin criterio de parada claro), porque las trazas think más cortas de Swift rinden en tareas acotadas pero pierden profundidad en trabajo sin final explícito.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; el autor advierte de que no hay evaluación que mida profundidad de planificación abierta, por lo que las cifras de calidad son de una batería propia y acotada.
- Razonamiento: las trazas think más cortas de Swift reducen la profundidad en planificación abierta e investigación; para esos casos el autor recomienda el build de 4 bits.
- Contexto e idioma: el contexto de 548K solo aplica en modo texto; con visión baja a 434K. Los idiomas soportados no están documentados.
- Dependencia de hardware y software: requiere Metal 4 (Macs M3 o superiores según Splash) y el motor Splash 1.9.2; el streaming PLE depende del SSD, por lo que la latencia en disco afectará al rendimiento.
- Datos no verificados: el tamaño de parámetros (35B totales y 3B activos) proviene del nombre del modelo base y el autor indica que el recuento no está verificado; tampoco se han publicado benchmarks estándar.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio apunta a un modelo base de terceros (ukisai/Swift-Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B) y no se documentan más términos; conviene revisar los términos del modelo base antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo base intermedio: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX 4-bit de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit
- Imprint 3-bit sobre Qwen4 base: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit
- Imprint 4-bit: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit
- Motor de inferencia Splash: https://github.com/incoai/splash
- Modelo borrador DFlash2: integrado en el lanzamiento como incoai/Qwen4-35B-A3B-DFlash2 (el enlace directo no aparece en la información disponible)
- GGUF de referencia: unsloth/UD-IQ4_XS (el enlace directo no aparece en la información disponible)
