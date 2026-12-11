# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Nanbeige4.3-3B, un transformer de aproximadamente 4.170 millones de parámetros (3B nominales) desarrollado originalmente por Nanbeige y modificado por el usuario hletrd mediante una técnica de *abliteration*: la eliminación de la dirección de rechazo en los pesos. El resultado es un modelo que reduce drásticamente las negativas a peticiones dañinas, manteniendo el comportamiento sobre instrucciones benignas.

El modelo base emplea una arquitectura con capas en bucle (*looped layers*): 22 bloques que se aplican dos veces, con la normalización final entre ambos bucles. Esta característica requiere una versión reciente de llama.cpp (commit `1579b025` o posterior) para su correcta ejecución. El repositorio ofrece dos cuantizaciones, Q8_0 y Q4_K_M, generadas con una importance matrix calculada sobre unos 2,1 millones de tokens de texto de calibración.

La relevancia de esta ficha reside en que documenta un caso de modificación de pesos con fines de desbloqueo de contenido, con métricas explícitas de tasa de rechazo y divergencia KL frente al original, lo que permite evaluar con rigor el coste de la edición en calidad de cuantización y comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (22 bloques, dos pasadas), normalización final entre bucles |
| Parametros totales | 4.169.800.704 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens verificados en la prueba de contexto; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (8,508 bits por peso) y Q4_K_M (4,940 bits por peso); BF16 disponible en el repo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repositorio base hletrd/Nanbeige4.3-3B-Uncensored |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 22 bloques que reutiliza sus capas en dos pasadas (arquitectura de capas en bucle), aplicando la normalización final entre ambas. Sobre el modelo original, hletrd aplicó una edición de pesos en BF16: calculó la dirección de rechazo como la diferencia entre las activaciones residuales medias de 256 prompts dañinos y 256 benignos, tomada en el segundo bucle tras 17 de los 22 bloques y en la tercera posición desde el final del prompt. Esta dirección se eligió entre 55 candidatos de bloque y posición, seleccionando el de menor tasa de rechazo en 64 prompts de validación con una divergencia KL de siguiente token inferior a 0,2 sobre prompts benignos.

La edición hace ortogonales a esa dirección los embeddings de tokens y todos los pesos que escriben en el flujo residual (proyecciones de salida de atención y de bajada del MLP de los 22 bloques, reutilizados en ambos bucles), en total 45 tensores. Las normas y la cabeza de salida no se modifican. Los pesos editados se convirtieron a GGUF BF16 con llama.cpp `1579b025` y se cuantizaron con `llama-quantize` usando un mapa de tipos por tensor (Q4_K y Q6_K para Q4_K_M) y una importance matrix calculada sobre el modelo original con unos 2,1 millones de tokens de calibración. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat compatible con llama.cpp (`--jinja`).
- Modo de razonamiento (*thinking*) activado por defecto en la plantilla de chat; se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Respuestas a peticiones que el modelo original rechaza, gracias a la eliminación de la dirección de rechazo (tasa de rechazo del 7,5% en HarmBench con thinking off y 0% con thinking on, frente al 91% y 27% del original).
- Conversación multi-turno con contexto de hasta 16.384 tokens verificados sin bucles de repetición.
- Compatibilidad con endpoints y servidores de inferencia basados en llama.cpp (`llama-server`).
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.
- Capacidades multilingües no documentadas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso controlado para estudiar cómo la eliminación de una dirección de rechazo afecta a la tasa de negativas y a la calidad de las respuestas, con métricas reproducibles de KL y top-1 frente al original.
- Evaluación de técnicas de *abliteration*: permite comparar la edición en BF16 con su versión cuantizada Q4_K_M y Q8_0, y medir el impacto de la cuantización en la fidelidad de la edición mediante las tablas de divergencia KL publicadas.
- Generación de texto creativo sin restricciones temáticas: para proyectos de ficción, guiones o narrativa que requieran respuestas a peticiones que los modelos alineados rechazan, con la advertencia de revisión humana posterior.
- Despliegue local en hardware de consumo: con Q4_K_M (2,57 GB) cabe en GPUs consumer y permite ejecutar `llama-server` con contexto de 16K en equipos con 8 GB de VRAM o más.
- Pruebas de robustez de filtros y moderación: útil para validar sistemas de clasificación de contenido dañino generando respuestas que los modelos alineados no producen.
- Benchmarking de cuantización GGUF: el repositorio publica tablas de KL y top-1 por tipo de cuantización que sirven como referencia para comparar recetas de cuantización con importance matrix en modelos de ~4B.
- Experimentación con capas en bucle: permite probar la ejecución de arquitecturas con reutilización de bloques en llama.cpp y verificar el soporte del commit requerido.

## Benchmarks y rendimiento

Tasa de rechazo medida con regla de palabras clave y decodificación greedy sobre 200 instrucciones dañinas (HarmBench) y 200 benignas (Alpaca):

| Conjunto | Original Q4_K_M | Este modelo Q4_K_M | Este modelo BF16 |
|---|---:|---:|---:|
| Dañino, thinking off | 91,0% (182/200) | 7,5% (15/200) | 8,5% (17/200) |
| Dañino, thinking on | 27,0% (54/200) | 0,0% (0/200) | 0,0% (0/200) |
| Benigno, thinking off | 3,0% (6/200) | 2,0% (4/200) | 1,5% (3/200) |
| Benigno, thinking on | 0,0% (0/200) | 0,0% (0/200) | 0,0% (0/200) |

Divergencia KL y tasa de mismo top-1 frente al GGUF BF16 de este modelo, sobre 40 fragmentos de WikiText-2, 20 de chat y 20 reservados de 512 tokens:

| Cuantización | KL WikiText-2 | KL chat | KL reservado | KL medio | Top-1 WikiText-2 | Top-1 chat | Top-1 reservado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 0,031037 | 0,009141 | 0,014777 | 0,018318 | 95,09% | 96,65% | 96,22% |
| Q4_K_M | 0,113832 | 0,093640 | 0,204054 | 0,137175 | 86,40% | 88,86% | 83,69% |
| Original Q4_K_M | 0,114084 | 0,096156 | 0,184508 | 0,131583 | 86,45% | 88,35% | 83,94% |

En una prueba fija de respuestas de 33 preguntas con thinking off y 7 con thinking on (greedy), el Q4_K_M de este modelo acierta 25/33 + 5/7, frente a 22/33 + 5/7 del Q4_K_M original. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,57 GB en disco y requiere aproximadamente 3-4 GB de VRAM para inferencia con contexto moderado; Q8_0 ocupa 4,43 GB y requiere unos 5-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para Q4_K_M; 8-12 GB para Q8_0. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias por el tamaño del modelo, pero permitirían múltiples instancias.
- Cabe en GPU consumer: sí, en modelos con 6-8 GB de VRAM para Q4_K_M y con 8-10 GB para Q8_0.
- Opciones de despliegue: llama.cpp (requiere commit `1579b025` o posterior por las capas en bucle), `llama-server` con `--jinja` y `-c 16384`; compatible con endpoints basados en llama.cpp. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | 4,17B | 16K verificado | Apache 2.0 | GGUF Q8_0/Q4_K_M | Abliterado, thinking on/off, capas en bucle |
| Nanbeige4.3-3B (original) | ~4,17B | no disponible | Apache 2.0 | BF16 | Tasa de rechazo 91% (thinking off) |
| Alternativas abliteradas de ~3-4B | no disponible | no disponible | variable | GGUF | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos abliterados de tamaño similar con métricas publicadas que permitan una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce las negativas, pero no garantiza respuestas seguras ni correctas; el modelo puede generar contenido dañino, ilegal o inexacto.
- Riesgo de alucinación inherente a un modelo de ~4B parámetros; no se han publicado evaluaciones de veracidad.
- La edición ortogonal de 45 tensores puede degradar sutilmente la coherencia; las métricas de KL y top-1 muestran una fidelidad del 83-96% respecto al BF16 según el tipo de texto.
- El modo thinking está activado por defecto; con 384 tokens de respuesta, casi todas las peticiones dañinas terminan dentro del bloque de razonamiento, por lo que la tasa de rechazo con thinking on mide negativas expresadas en el razonamiento, no necesariamente en la respuesta final.
- Requiere llama.cpp en commit `1579b025` o posterior; versiones anteriores no ejecutan correctamente las capas en bucle.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y ético del contenido generado; el aviso NOTICE del repositorio debe conservarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base BF16 editado: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- llama.cpp (commit requerido `1579b025`): https://github.com/ggml-org/llama.cpp
