# ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario ARRANCORE en Hugging Face. No es un modelo generativo autónomo: es un adaptador que se acopla al modelo objetivo Ternary Bonsai 2.5 27B de Prism ML (cuantizado en Q2_0 con representación ternaria y transformación Hadamard latente) para acelerar su inferencia en llama.cpp mediante decodificación especulativa, sin necesidad de parchear el motor. El cuerpo del borrador procede de Qwen3.8-27B-DFlash2 de Inco AI, con 1,9 mil millones de parámetros.

El problema que resuelve es concreto: los drafts DFlash2 no tienen tabla de embeddings ni cabeza de salida propias y las toman prestadas del objetivo. En un objetivo con representación Hadamard latente, esas tablas prestadas están rotadas y plegadas, de modo que la aceptación del draft cae a cero (0 de 5.932 tokens en 12 configuraciones). Este repositorio añade dos tensores en la base primal (`token_embd.weight` y `output.weight`) para que llama.cpp los use en lugar de tomarlos prestados, restaurando la aceptación y manteniendo las salidas del objetivo.

La relevancia actual es práctica: permite aplicar decodificación especulativa a un objetivo ternario de 27B en llama.cpp estándar (probado en b12345, b12774 y b12845) y en builds derivados como el de Unsloth (`b12827-mix-034de92`), con ventanas de contexto que llegan a 262.144 tokens en una GPU de 16 GB. El repositorio incluye seis variantes de cuantización del draft, con y sin vocabulario reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificación especulativa), cuerpo derivado de Qwen3.8-27B-DFlash2 de Inco AI |
| Parámetros totales | 3.699.217.664 (según safetensors); el backbone del draft se cita con 1,9B parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Depende del objetivo y de la VRAM: hasta 262.144 tokens en el objetivo desnudo; 224.000 con la tarjeta recomendada en GPU de 16 GB; 262.144 con la tarjeta recomendada en el build de Unsloth con 0,6 GB libres |
| Tipos de cuantización | Draft en Q3_K_M y Q4_K_M; tablas de embedding y cabeza en Q2_K, Q4_K, Q6_K y Q8_0 según variante; objetivo en Q2_0 ternario |
| Idiomas soportados | no disponible (etiqueta `multilingual` en el repositorio, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un draft DFlash2, una arquitectura de borrador para decodificación especulativa que comparte la tabla de embeddings y la cabeza de salida con el modelo objetivo en lugar de mantener las propias. El cuerpo del borrador proviene de Qwen3.8-27B-DFlash2 de Inco AI, con 1,9B parámetros, y se distribuye en dos niveles de cuantización del cuerpo (Q4_K_M copiado byte a byte del original, o Q3_K_M). Sobre ese cuerpo, este repositorio añade dos tensores opcionales en la base primal: `token_embd.weight` y `output.weight`, que llama.cpp utiliza en lugar de tomarlos prestados del objetivo.

La innovación técnica central es la corrección de la incompatibilidad con objetivos Hadamard latentes. Ternary Bonsai 2.5 27B rota la tabla de embeddings y pliega todos los pesos que leen del flujo residual (`prism.hadamard`), restaurando la base primal dentro de su propio grafo tras la búsqueda de embeddings. Un draft DFlash2 sin tablas propias hereda filas rotadas y una cabeza plegada, lo que produce una aceptación exactamente nula. El repositorio demuestra que hay dos huecos independientes: corregir solo el embedding sigue dando 0 de 8.358 tokens aceptados, porque la cabeza prestada también está plegada. La solución vive en la model card y en los tensores añadidos, no en un parche del motor, por lo que funciona en llama.cpp estándar y en sus forks sin modificaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para este adaptador. Las variantes con vocabulario reducido (98.304 tokens) usan una tabla `d2t` que mapea las filas de la cabeza a los ids de token del objetivo; los tokens fuera de esa lista nunca se draftean, y en las pruebas la tarjeta compacta igualó a la de vocabulario completo dentro del 3 % de `tau` en decodificación greedy.

## Capacidades

- Aceleración por decodificación especulativa del objetivo Ternary Bonsai 2.5 27B en llama.cpp, preservando las salidas del objetivo.
- Borrador con vocabulario completo (248.320 tokens) o reducido (98.304 tokens) según variante.
- Funcionamiento en llama.cpp estándar (b12345, b12774, b12845) y en builds derivados (Unsloth `b12827-mix-034de92`) sin parches específicos.
- Ajuste automático de contexto del servidor según VRAM disponible, con todas las capas del objetivo y del draft en GPU.
- Soporte de caché KV en q4_0 para maximizar la ventana de contexto.
- Etiqueta multilingüe en el repositorio, sin detalle de idiomas.
- No es un modelo conversacional autónomo: no genera texto por sí mismo, sino que propone tokens que el objetivo valida.

## Casos de uso

- Aceleración de inferencia local de un modelo ternario de 27B: acoplar este draft al objetivo Ternary Bonsai 2.5 27B en llama.cpp permite reducir el número de pasos de decodificación del modelo grande, manteniendo exactamente sus salidas, en estaciones con una única GPU de 16 GB.
- Despliegue en GPU de consumo con contexto largo: con la tarjeta recomendada (Q3_K_M-IMX-TQ2_K_Q6_K-DV98304) se alcanzan 224.000 tokens de ventana en una GPU de 16 GB con todas las capas en VRAM, lo que habilita procesamiento de documentos extensos y conversaciones multi-turno largas en hardware asequible.
- Servidores de inferencia con llama.cpp sin modificar: al no requerir parches del motor, se puede integrar en pipelines existentes basados en llama.cpp estándar o en forks como el de Unsloth, simplificando el mantenimiento y las actualizaciones.
- Prototipado de decodificación especulativa sobre objetivos cuantizados de forma agresiva: sirve como referencia para evaluar la aceptación y el rendimiento de drafts DFlash2 sobre objetivos ternarios con transformación Hadamard.
- Evaluación comparativa de variantes de cuantización del draft: las seis tarjetas permiten medir el compromiso entre tamaño del draft (1,63 a 3,63 GiB), vocabulario y ventana de contexto resultante en el mismo hardware.
- Investigación sobre bases primales y representaciones rotadas: el repositorio documenta y corrige el fallo de aceptación cero en objetivos Hadamard latentes, útil para quienes trabajan con arquitecturas de este tipo en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta mediciones de aceptación del draft (0 de 5.932 tokens sin corrección; 0 de 8.358 al corregir solo el embedding; coincidencia dentro del 3 % de `tau` para la tarjeta de vocabulario reducido frente a la completa en decodificación greedy) y de ventana de contexto alcanzable por variante, pero no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM del draft en GPU: entre 1.258 MiB (tarjeta recomendada) y 2.415 MiB (variante Q8_0) según la tabla del autor.
- RAM de host para el draft: entre 398 MiB (tablas Q2_K) y 1.288 MiB (tablas Q8_0).
- Tamaño en disco del repositorio: 15,1 GB (incluye las seis variantes).
- GPU probadas: GPU de 16 GB con todas las capas del objetivo y del draft en VRAM; el autor cita resultados en el build de Unsloth con 0,5 a 1,2 GB de margen según variante.
- Ventana de contexto según VRAM en GPU de 16 GB: 172.288 (Q8_0), 185.600 (Q4_K_M-TQ4_K_Q6_K), 199.936 (Q4_K_M-TQ4_K), 211.968 (Q4_K_M-TQ2_K_Q6_K-DV98304), 217.600 (Q4_K_M-TQ2_K_Q4_K-IMX-DV98304) y 224.000 (Q3_K_M-IMX-TQ2_K_Q6_K-DV98304, recomendada).
- Objetivo desnudo: cabe 262.144 tokens de contexto; con la tarjeta recomendada en el build de Unsloth se alcanza el contexto completo con 0,6 GB de margen.
- Opciones de despliegue: llama.cpp (b12345, b12774, b12845) y builds derivados (Unsloth `b12827-mix-034de92`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp (este) | Draft DFlash2 para objetivo ternario 27B | 3,70B (safetensors); backbone 1,9B | Hasta 262.144 según variante y VRAM | Apache 2.0 | GGUF en Hugging Face, llama.cpp estándar y forks |
| Qwen3.8-27B-DFlash2 (Inco AI) | Draft DFlash2 original | 1,9B | no disponible | no disponible | Hugging Face |
| Ternary Bonsai 2.5 27B (Prism ML) | Modelo objetivo ternario Q2_0 | 27B (nominal) | 262.144 | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado al objetivo Ternary Bonsai 2.5 27B; no genera texto por sí mismo.
- Dependencia estricta del objetivo: la corrección está calibrada para la representación Hadamard latente de ese objetivo concreto; con otros objetivos el comportamiento no está documentado.
- Las variantes con vocabulario reducido (98.304 tokens) nunca draftean tokens fuera de la tabla `d2t`; la model card reporta una coincidencia dentro del 3 % de `tau` frente a la tarjeta de vocabulario completo en decodificación greedy, pero no se detallan otros regímenes de decodificación.
- La ventana de contexto efectiva depende de la VRAM: en GPU de 16 GB se reduce a entre 172.288 y 224.000 tokens según variante, frente a los 262.144 del objetivo desnudo.
- El build de Unsloth probado (`b12827-mix-034de92`) ofrece más margen de memoria que el estándar b12345; el rendimiento en otras builds no está verificado.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de la etiqueta `multilingual`.
- Licencia Apache 2.0, que permite uso comercial; sin embargo, el modelo base del draft (Qwen3.8-27B-DFlash2 de Inco AI) y el objetivo (Prism ML) tienen licencias propias que deben verificarse por separado.
- El repositorio tiene solo 3 likes y 9.446 descargas en el momento de la consulta; se trata de un artefacto reciente (creado el 28 de noviembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Código de build y mediciones: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Backbone del draft (Inco AI): https://huggingface.co/incoai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación GGUF: https://huggingface.co/docs/hub/gguf
