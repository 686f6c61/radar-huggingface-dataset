# AtomicChat/Flint-v1.1-GGUF

## Resumen

Flint-v1.1-GGUF es la colección de cuantizaciones GGUF del modelo Flint v1.1, desarrollado originalmente por RecursiveSI y empaquetado para llama.cpp por AtomicChat, el equipo detrás de la aplicación de escritorio Atomic Chat. Se trata de un modelo de lenguaje de texto orientado a código y conversación, con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 2.500 millones de parámetros por token sobre un total de 39.785 millones.

El modelo base es Flint v1.1 de RecursiveSI, publicado bajo licencia Apache 2.0. Esta ficha cubre específicamente los pesos cuantizados en formato GGUF, que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, con presets que van desde los 12,12 GB del build AD-IQ1_M hasta los 42,35 GB del Q8_0.

La relevancia de este repositorio radica en su estrategia de calibración: AtomicChat emplea matrices de importancia (importance matrix, imatrix) recogidas sobre los pesos BF16 originales de v1.1, y publica una comparativa de divergencia KL y acierto top-1 frente a los builds de Unsloth sobre los mismos pesos de referencia. Esa transparencia en la medición de la degradación por cuantización es poco habitual y resulta útil para decidir qué fichero desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; texto únicamente |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa 4.096 tokens) |
| Tipos de cuantizacion | AD-IQ1_M, AD-IQ2_XXS, AD-IQ2_M, AD-IQ3_S, IQ3-Early, F4, Q4_K_M, Q5_K_M, Q6-Mixed, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo de mezcla de expertos de tipo transformer, solo texto, especializado en código y conversación. De sus 39,8 mil millones de parámetros totales, activa aproximadamente 2,5 mil millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card del repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de este repositorio no está en el modelo base sino en el proceso de cuantización. AtomicChat construye una matriz de importancia a partir de los pesos BF16 originales de v1.1 y la aplica a sus builds F4, IQ y mixtos. Además, publica métricas de divergencia KL y coincidencia top-1 frente a la referencia BF16, tanto en un conjunto general como en uno específico de código, lo que permite cuantificar la pérdida de fidelidad de cada preset en lugar de estimarla.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat.
- Generación y asistencia de código, su dominio principal declarado.
- Razonamiento de varios pasos dentro de la ventana de contexto configurada.
- Inferencia local y offline mediante llama.cpp, con soporte de plantillas de chat vía `--jinja`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Autocompletado y asistencia de código en el IDE: con un preset F4 de 24,51 GB o un Q4_K_M de 24,17 GB cabe en una GPU de 40-48 GB y ofrece 124,7 tok/s de generación en el piloto de A100 reportado, suficiente para sugerencias interactivas.
- Revisión de código en pipelines de CI: el modelo puede analizar diffs y señalar problemas en un paso previo al merge, ejecutándose en un servidor con una sola A6000 de 48 GB y contexto de 4.096 tokens.
- Chat de soporte técnico para desarrolladores: su naturaleza conversacional y su foco en código lo hacen adecuado para responder dudas sobre APIs y errores de compilación en una aplicación de escritorio local, sin enviar código a la nube.
- Despliegue en estaciones de trabajo de desarrollador: el build AD-IQ1_M de 12,12 GB permite ejecutar el modelo con offload parcial a CPU en GPUs de consumo, útil para entornos sin acceso a aceleradores de centro de datos.
- Generación de documentación técnica y comentarios de código a partir de fragmentos fuente, con la ventaja de que el modelo activa solo ~2,5B parámetros por token y mantiene un throughput alto (119,6-133 tok/s en los builds medidos).
- Prototipado de agentes de código en local: al ser GGUF y compatible con llama-server, se puede integrar en flujos que requieran privacidad total de los datos, aunque el soporte de tool calling no está documentado y habría que validarlo empíricamente.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL publicados permiten elegir el preset con el mejor compromiso tamaño/fidelidad para un presupuesto de VRAM concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16 de v1.1:

| Build | GB en disco | KL general | Top-1 general | KL código | Top-1 código | Generación (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| AtomicChat F4 | 24,51 | 0,546 | 82,86% | 1,300 | 71,89% | 124,7 |
| Unsloth UD-Q4_K_XL | 25,11 | 0,579 | 82,81% | 1,394 | 71,34% | 127,8 |
| AtomicChat Q6-Mixed | 37,15 | 0,437 | 86,06% | 1,102 | 75,50% | 121,7 |
| Unsloth UD-Q6_K_XL | 36,37 | 0,440 | 85,94% | 1,119 | 75,40% | 122,6 |
| AtomicChat Q8_0 | 42,35 | 0,428 | 86,41% | 1,072 | 76,18% | 119,6 |
| Unsloth Q8_0 | 42,35 | 0,428 | 86,41% | 1,072 | 76,18% | 120,0 |
| Unsloth UD-Q2_K_XL | 13,61 | 0,821 | 70,35% | 1,506 | 60,23% | 133,0 |
| Unsloth UD-Q3_K_XL | 18,54 | 0,575 | 77,39% | 1,237 | 65,19% | 126,1 |

Las mediciones se realizaron con contexto de 4.096 tokens; F4 se ejecutó íntegramente en una A100 de 40 GB, y F4, Q6-Mixed y Q8_0 en una RTX A6000 de 48 GB. Los candidatos Q2_K y Q3_K_M del primer ciclo de calibración de AtomicChat quedaron por detrás de los ficheros Q2 y Q3 de Unsloth en ambos conjuntos, por lo que no se publicaron.

## Requisitos de hardware

- VRAM estimada: desde ~12 GB (AD-IQ1_M, 12,12 GB en disco) hasta ~42 GB (Q8_0, 42,35 GB); hay que sumar memoria para la caché KV y los buffers de cómputo.
- GPU validadas por el autor: A100 de 40 GB (F4 completo) y RTX A6000 de 48 GB (F4, Q6-Mixed y Q8_0 completos).
- GPU de consumo: los presets IQ1/IQ2 (12-16 GB) y Q3 (18,8 GB) caben en tarjetas de 16-24 GB, como una RTX 4090 o 4080, con contexto reducido; para presets mayores se puede usar offload parcial a CPU en llama.cpp.
- Despliegue: llama.cpp con `llama-server` y builds compatibles con Flint; el ejemplo del autor usa `-ngl 99 -c 4096 --jinja --temp 1.0 --top-p 0.95 --top-k 20`.
- Throughput reportado: entre 119,6 y 133,0 tok/s de generación según el build, en el hardware del piloto.
- No se documentan requisitos para vLLM, TGI u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 (este, GGUF) | 39,8B | ~2,5B | no disponible | Apache 2.0 | GGUF |
| Flint v1.1 build Unsloth (UD-Q4_K_XL) | 39,8B | ~2,5B | no disponible | Apache 2.0 | GGUF |
| Flint v1.1 build Unsloth (UD-Q6_K_XL) | 39,8B | ~2,5B | no disponible | Apache 2.0 | GGUF |

La comparación directa disponible es frente a los builds de Unsloth sobre los mismos pesos: F4 ocupa 0,60 GB menos que UD-Q4_K_XL con menor divergencia KL en general y en código, y Q6-Mixed ocupa 0,78 GB más que UD-Q6_K_XL con divergencia ligeramente inferior en ambos conjuntos. Los Q8_0 de ambos autores coinciden en KL y top-1 a la precisión publicada. No se dispone de datos para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo solo texto: no procesa imágenes ni audio.
- No se documentan idiomas soportados; el rendimiento fuera del inglés es desconocido.
- No se documenta soporte de tool calling ni de agentes; habría que validarlo antes de usarlo en pipelines automatizados.
- La longitud de contexto máxima no se indica; el ejemplo usa 4.096 tokens y contextos mayores consumen más memoria de caché KV.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en explicaciones de APIs o código que no esté en el contexto.
- Los presets de baja precisión (IQ1, IQ2) muestran divergencia KL notablemente mayor (0,821 en UD-Q2_K_XL) y menor top-1 (70,35%), con degradación esperable en calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint-v1.1 por si añade restricciones.
- Las métricas de rendimiento proceden del hardware y la configuración del autor; el throughput real variará según GPU, backend y longitud de contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
