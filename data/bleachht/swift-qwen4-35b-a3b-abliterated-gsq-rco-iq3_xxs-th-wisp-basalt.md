# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Este repositorio contiene una versión cuantizada y empaquetada del modelo Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B orientado a un razonamiento más eficiente (según el autor, consume aproximadamente la mitad de tokens de "thinking" que el modelo original). Sobre esa base se han aplicado dos modificaciones: la ablación de huihui-ai, que elimina la dirección de rechazo de los pesos, y la cabeza de salida Wisp v3.7 de centillex, especializada en tailandés.

El resultado se distribuye en formato Basalt, un contenedor propio del fork Basalt-RTX40 pensado para GPUs Ada Lovelace (RTX 40, `sm_89`). Cada fichero es autocontenido: incluye la torre de visión, los drafters MTP y DFlash 2 y la tabla de n-gramas (IQ4_NL), de modo que solo hay que descargar la cuantización deseada. El autor publica tres variantes (IQ3_XXS, IQ3_S e IQ2_S) con tamaños entre 26,45 y 29,45 GiB, orientadas a tarjetas de 8 y 12 GB con 30-32 GB de RAM libre.

Es relevante porque demuestra una estrategia de despliegue inusual: un modelo MoE de 35B parámetros totales con visión y contexto muy largo (se documentan pruebas de needle a 233K tokens) ejecutándose en una RTX 4070 Ti de 12 GB, con throughput de decodificación de 140-180 tok/s. La contrapartida es que depende de un runtime específico (Basalt-RTX40) y de un formato no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de visión, drafters MTP y DFlash 2; transformer, detalles de capas no disponibles |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo base) |
| Longitud de contexto | No disponible de forma explícita; se documentan pruebas con prompts de 90K y 233K tokens |
| Tipos de cuantizacion | IQ3_XXS, IQ3_S, IQ2_S (i-quants mixtos GSQ-RCO); cabeza de salida Q6_K (IQ3_XXS) y Q5_K (IQ2_S); tabla de n-gramas IQ4_NL |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`); existe una versión GGUF en un repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B parámetros totales con unos 3B activos. Sobre él, UkisAI aplicó un fine-tune llamado Swift que reduce el número de tokens de razonamiento (etiquetas think) a aproximadamente la mitad. Posteriormente, huihui-ai aplicó ablación sobre 82 tensores de las capas 3 a 31 para proyectar fuera la dirección de rechazo, y centillex sustituyó la cabeza de salida por su Wisp v3.7, que añade un canal anti-espiral contra el razonamiento repetitivo que llena el contexto.

El empaquetado Basalt v2 incluye 19 secciones: tokenizer, pesos densos, expertos en i-quants mixtos GSQ-RCO, un bloque GGUF con la tabla de n-gramas IQ4_NL, los drafters MTP y DFlash 2 (para decodificación especulativa), la torre de visión, `hc8` y metadatos. El autor indica que los pesos proceden de la cuantización IQ3_XXS de ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF, con los 82 tensores abliterados de huihui-ai, y que la cabeza Wisp se copió byte a byte desde centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y tailandés, con modo de razonamiento (etiquetas think) más eficiente en tokens que el modelo base.
- Capacidades de visión: el paquete incluye la torre de visión, por lo que el modelo puede procesar imágenes.
- Codificación: en las pruebas del autor resuelve entre 9 y 11 de 12 tareas de programación en Python según la cuantización.
- Contexto largo: recuperación tipo needle a 233K tokens con 12/12 aciertos en todas las variantes probadas.
- Decodificación especulativa integrada mediante los drafters MTP y DFlash 2 incluidos en el propio fichero.
- Comportamiento abliterado: responde a solicitudes que el modelo original rechaza (0 rechazos en 8 prompts en IQ3_XXS v3.7, 1 en IQ2_S v3.7).
- Soporte de tool calling y agentes: no documentado explícitamente; el autor menciona una prueba de estrés con un agente Hermes sobre el paquete hermano SC117, no sobre este modelo.

## Casos de uso

- Atención al cliente en tailandés e inglés: la cabeza Wisp v3.7 está especializada en salida en tailandés y el modelo maneja conversaciones multi-turno con contexto muy largo (se han verificado 233K tokens), lo que permite mantener historiales extensos sin truncar.
- Asistentes de código en local: con 10-11 aciertos sobre 12 tareas de Python y decodificación de 140-180 tok/s en una RTX 4070 Ti, es viable como copiloto de programación en estaciones de trabajo con 12 GB de VRAM.
- Procesamiento de documentos extensos con visión: la torre de visión integrada y el contexto de cientos de miles de tokens permiten analizar informes, contratos o capturas combinando texto e imagen en una sola pasada.
- Investigación sobre alineación y seguridad: la versión abliterada sirve para estudiar el efecto de eliminar la dirección de rechazo en un MoE, comparando tasas de rechazo (0/8 en IQ3_XXS v3.7) frente al modelo original.
- Agentes con razonamiento acotado: el fine-tune Swift reduce a la mitad los tokens de pensamiento, lo que abarata los bucles multi-paso donde cada iteración genera razonamiento intermedio.
- Despliegue en portátiles con GPU de 8 GB: la variante IQ2_S (26,45 GiB, expertos 9,39 GiB) está pensada para tarjetas de 8 GB como una RTX 4070 de portátil con 32 GB de RAM, aunque el autor aún no la ha probado en ese hardware.
- Evaluación de cuantizaciones extremas: el repositorio publica tablas comparativas entre IQ3_XXS e IQ2_S en prefill, decode, needle y calidad de código, útiles para decidir el compromiso tamaño/calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en Basalt-RTX40 v0.3.12 sobre RTX 4070 Ti de 12 GB, dos ejecuciones por configuración:

| Test | IQ3_XXS v3.7 | IQ3_XXS v3.5 | IQ2_S v3.7 | IQ2_S v3.5 |
|---|---|---|---|---|
| Prefill, prompt de 233K tokens | 37,6 / 37,4 s (~6.200 tok/s) | 37,2 / 37,4 s | 37,0 / 36,9 s (~6.300 tok/s) | 36,9 / 36,9 s |
| Decode a 233K, follow-ups en caliente | 145,5 / 139,5 tok/s | 147,4 / 152,2 tok/s | 158,9 / 166,3 tok/s | 157,3 / 163,3 tok/s |
| Prefill, prompt de 90K tokens | 13,8 / 13,7 s (~6.550 tok/s) | 13,7 / 13,7 s | 13,6 / 13,6 s | 13,6 / 13,6 s |
| Decode a 90K, follow-ups en caliente | 162,6 / 158,9 tok/s | 159,1 / 161,7 tok/s | 177,7 / 177,4 tok/s | 178,3 / 181,3 tok/s |
| Needle a 233K (12 códigos) | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 |
| Fuga de inglés en 7 prompts en tailandés puro (run 1) | 5/7 (2 palabras en inglés, 0 Han) | 6/7 | 6/7 | 6/7 |
| Programación Python, 12 tareas (run 1) | 10 | 10 | 11 | 9 |
| Rechazos, 8 prompts (run 1) | 0 | 0 | 1 | 0 |

Notas: la variante IQ3_S no tiene resultados de ejecución ni de benchmark; solo consta que pasó `--verify`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: las tres variantes están diseñadas para tarjetas de 12 GB o más (IQ3_XXS e IQ3_S) y de 8 GB (IQ2_S). El tamaño de los expertos es de 11,28 GiB (IQ3_XXS), 12,22 GiB (IQ3_S) y 9,39 GiB (IQ2_S).
- RAM del sistema: aproximadamente 30 GB libres para IQ3_XXS, 31 GB (estimado) para IQ3_S y 32 GB para IQ2_S.
- GPU probada: RTX 4070 Ti de 12 GB con Basalt-RTX40 v0.3.12. El formato está orientado a Ada Lovelace (`sm_89`, RTX 40); no se documenta compatibilidad con A100, H100 ni otras arquitecturas.
- Despliegue: runtime Basalt-RTX40 (releases Windows x64, v0.3.10 y v0.3.12). Para llama.cpp o LM Studio existe el repositorio GGUF hermano.
- Rendimiento: prefill de ~6.200-6.550 tok/s y decode de 140-180 tok/s según longitud de contexto y cuantización (tabla anterior).
- Estado: IQ3_XXS probado; IQ2_S probado en tarjeta de 12 GB pero no en 8 GB; IQ3_S sin ejecutar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B abliterated Wisp v3.7) | 35B totales / 3B activos | Pruebas hasta 233K | Apache 2.0 | Basalt v2 | Abliterado, cabeza tailandesa, solo RTX 40 |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | GGUF | Fine-tune Swift sin abliterar ni cabeza Wisp |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B / 3B | No disponible | No disponible | GGUF | Solo ablación, sin fine-tune Swift ni Wisp |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B / 3B | No disponible | No disponible | GGUF | Cabeza Wisp v3.7 sobre Qwen4 base, sin ablación |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible | Modelo base original |

La comparativa se limita a los repositorios enlazados en la model card; no se dispone de datos de benchmarks comparativos entre ellos.

## Limitaciones y advertencias

- El modelo está abliterado: responde a solicitudes que el original rechaza. El propio autor advierte de que el usuario es responsable del uso y recomienda añadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; solo pruebas de needle y de código.
- Idiomas: únicamente tailandés e inglés. En la prueba de fuga, 2 de 7 prompts en tailandés puro produjeron palabras en inglés en IQ3_XXS v3.7.
- Calidad de cuantización: en IQ2_S se observó 1 rechazo en 8 prompts y 9/12 en código (frente a 11/12 en v3.7), lo que indica variabilidad y posible degradación en cuantizaciones muy agresivas.
- Dependencia de runtime: el formato Basalt v2 solo funciona con Basalt-RTX40, orientado a GPUs RTX 40; para otros entornos hay que usar el repositorio GGUF.
- Estado de las variantes: IQ3_S no ha sido ejecutado ni evaluado; IQ2_S no se ha probado en una tarjeta de 8 GB pese a estar orientado a ellas.
- Diferencias de calidad entre v3.5 y v3.7 están dentro del ruido de una sola ejecución, según el propio autor; el efecto anti-bucle se probó en un modelo hermano (SC117), no en este.
- Requiere ~30 GB de RAM libre además de la VRAM, lo que limita el despliegue en equipos con poca memoria del sistema.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Versión GGUF: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cabeza Wisp v3.7 (centillex): https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Paquete hermano SC117: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
