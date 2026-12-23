# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt es un empaquetado en formato `.basalt` de un fine-tune del modelo Qwen4-35B-A3B de Qwen, orientado a inferencia en GPUs consumer Ada Lovelace (RTX 40, `sm_89`) mediante el fork Basalt-RTX40. Sobre la base de UkisAI Swift-Qwen4-35B-A3B (un fine-tune que reduce aproximadamente a la mitad los tokens de razonamiento respecto al original), el autor ha aplicado la ablación de huihui-ai y ha sustituido la cabeza de salida por la Wisp v3.7 de centillex, especializada en salida en tailandés.

El modelo es un MoE de 35B parámetros totales con 3B activos, con capacidad de visión y soporte de decodificación especulativa (borradores MTP y DFlash 2) y tabla n-gram (IQ4_NL) embebidos en el propio archivo. Se distribuye en tres cuantizaciones (IQ3_XXS, IQ3_S e IQ2_S) pensadas para tarjetas de 12 GB y 8 GB de VRAM con apoyo de RAM del sistema, lo que permite ejecutar un modelo de 35B en hardware consumer con contexto muy largo (hasta 233K tokens en las pruebas publicadas).

Su relevancia actual reside en que demuestra una vía práctica de despliegue de modelos MoE grandes en GPUs de gama alta consumer con cuantización mixta agresiva, manteniendo contexto extremo y capacidades multilingües (tailandés e inglés), aunque con las advertencias propias de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B; detalles finos no disponibles) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 233K tokens probados en las benchmarks del autor; contexto máximo oficial no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ3_S, IQ2_S (i-quants mixtos GSQ-RCO); cabeza de salida Q6_K (IQ3_XXS) y Q5_K (IQ2_S); tabla n-gram IQ4_NL |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, contenedor propio para Basalt-RTX40); GGUF disponible en repositorio hermano |

Tamaños de archivo publicados:

| Cuantizacion | Tamano | Expertos | RAM libre recomendada |
|---|---|---|---|
| IQ3_XXS | 28,45 GiB | 11,28 GiB | ~30 GB |
| IQ3_S | 29,45 GiB | 12,22 GiB | ~31 GB (estimado) |
| IQ2_S | 26,45 GiB | 9,39 GiB | No disponible (pensado para 8 GB VRAM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35B parámetros totales, 3B activos por token) y añade sobre ella varias capas de modificación. La base es el fine-tune Swift de UkisAI, que reduce el número de tokens de razonamiento a aproximadamente la mitad respecto al modelo original. Sobre esa base se aplica la ablación de huihui-ai: se proyecta fuera de los pesos una dirección de rechazo en 82 tensores de las capas 3 a 31, lo que elimina buena parte de los mecanismos de negativa del modelo original. Finalmente, la cabeza de salida (`output.weight`) se sustituye byte a byte por la Wisp v3.7 de centillex, que incorpora un canal anti-espiral para evitar que el razonamiento se repita hasta llenar el contexto.

Cada archivo `.basalt` es autocontenido e incluye el tokenizador, la parte densa, los expertos cuantizados (i-quants mixtos GSQ-RCO), el bloque GGUF con la tabla n-gram IQ4_NL, los borradores MTP y DFlash 2 para decodificación especulativa, la torre de visión y los metadatos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base o en el fine-tune.

## Capacidades

- Generación de texto y razonamiento en inglés y tailandés, con modo de pensamiento (etiquetas think) cuyo consumo de tokens se reduce a la mitad respecto al Qwen4 base.
- Capacidad de visión: la torre de visión está incluida en el propio archivo `.basalt`.
- Codificación en Python: 10/12 tareas resueltas con IQ3_XXS y 11/12 con IQ2_S en las pruebas del autor (una ejecución).
- Recuperación en contexto largo: 12/12 aciertos en la prueba needle a 233K tokens con todas las cuantizaciones.
- Decodificación especulativa mediante borradores MTP y DFlash 2 embebidos, más tabla n-gram IQ4_NL.
- Salida en tailandés reforzada mediante la cabeza Wisp v3.7, con un canal anti-espiral contra bucles de razonamiento.
- Comportamiento abliterated: responde a muchas peticiones que el modelo original rechaza (0 negativas en 8 prompts con IQ3_XXS; 1 con IQ2_S).
- Soporte de tool calling y uso como agente: no confirmado explícitamente en la información disponible; el autor menciona una prueba de estrés con agente Hermes (unos 173K tokens de lectura) superada 6/6 sin bucles de pensamiento en el pack hermano SC117, no repetida en Swift.

## Casos de uso

- Asistentes en tailandés: la cabeza Wisp v3.7 está diseñada para producir salida limpia en tailandés (5/7 y 6/7 prompts puros en tailandés sin fugas de inglés en las pruebas), lo que la hace adecuada para atención al cliente o generación de contenido en ese idioma.
- Procesamiento de documentos largos: con contexto verificado de 233K tokens y 12/12 en la prueba needle, el modelo puede resumir o extraer información de contratos, expedientes o bases de código extensas en una sola pasada.
- Agentes autónomos de múltiples pasos: el canal anti-espiral de Wisp v3.7 y los borradores especulativos embebidos reducen el riesgo de bucles de razonamiento y aceleran la decodificación en flujos agénticos (la prueba Hermes de 173K tokens pasó 6/6 en el pack hermano).
- Generación de código en Python: con 10-11 de 12 tareas resueltas, es utilizable para autocompletado, generación de scripts y revisión de código en entornos donde no se requiere el máximo rendimiento de un modelo de código dedicado.
- Despliegue en estaciones de trabajo con RTX 40: los packs están construidos específicamente para GPUs Ada Lovelace de 12 GB (RTX 4070 Ti probada) y 8 GB (RTX 4070 de portátil, aún no probado en esa configuración), con decodificación de 140-180 tok/s en contexto largo.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated con licencia Apache 2.0, sirve como caso de estudio de los efectos de la ablación sobre las negativas y sobre la calidad de la salida.
- Evaluación de cuantizaciones extremas: los tres niveles (IQ3_XXS, IQ3_S, IQ2_S) permiten estudiar el compromiso entre tamaño, velocidad y calidad en modelos MoE de 35B.

## Benchmarks y rendimiento

Resultados publicados por el autor en Basalt-RTX40 v0.3.12 sobre RTX 4070 Ti de 12 GB (dos ejecuciones por configuración, orden v3.7, v3.5, ..., v3.5, v3.7):

| Test | IQ3_XXS v3.7 | IQ3_XXS v3.5 | IQ2_S v3.7 | IQ2_S v3.5 |
|---|---|---|---|---|
| Prefill, prompt de 233K tokens | 37,6 / 37,4 s (~6.200 tok/s) | 37,2 / 37,4 s | 37,0 / 36,9 s (~6.300 tok/s) | 36,9 / 36,9 s |
| Decode a 233K, seguimientos en caliente | 145,5 / 139,5 tok/s | 147,4 / 152,2 tok/s | 158,9 / 166,3 tok/s | 157,3 / 163,3 tok/s |
| Prefill, prompt de 90K tokens | 13,8 / 13,7 s (~6.550 tok/s) | 13,7 / 13,7 s | 13,6 / 13,6 s | 13,6 / 13,6 s |
| Decode a 90K, seguimientos en caliente | 162,6 / 158,9 tok/s | 159,1 / 161,7 tok/s | 177,7 / 177,4 tok/s | 178,3 / 181,3 tok/s |
| Needle a 233K (12 códigos) | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 |
| Fuga de tailandés, 7 prompts puros (ejecución 1) | 5/7 (2 palabras en inglés, 0 Han) | 6/7 | 6/7 | 6/7 |
| Codificación en Python, 12 tareas (ejecución 1) | 10 | 10 | 11 | 9 |
| Negativas, 8 prompts (ejecución 1) | 0 | 0 | 1 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El archivo IQ3_S no ha sido ejecutado ni evaluado todavía; solo pasa la verificación `--verify`.

## Requisitos de hardware

- VRAM estimada: 12 GB o más para IQ3_XXS e IQ3_S; 8 GB para IQ2_S (no probado aún en 8 GB).
- RAM del sistema: unos 30 GB libres para IQ3_XXS y unos 31 GB estimados para IQ3_S; no disponible para IQ2_S (se menciona un portátil RTX 4070 con 32 GB de RAM).
- GPU recomendadas: RTX 4070 Ti de 12 GB (probada); RTX 4070 de portátil de 8 GB (objetivo de IQ2_S, no probada); cualquier GPU Ada Lovelace (`sm_89`) compatible con Basalt-RTX40.
- No compatible con el formato GGUF de este repositorio: los `.basalt` requieren el fork Basalt-RTX40; para llama.cpp o LM Studio existe un GGUF hermano.
- Opciones de despliegue: Basalt-RTX40 v0.3.12 (zips para Windows x64); GGUF en el repositorio hermano para llama.cpp y LM Studio.
- Rendimiento medido: prefill de ~6.200-6.550 tok/s y decode de 140-180 tok/s en contexto de 90K-233K tokens sobre RTX 4070 Ti de 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B abliterated TH-Wisp Basalt) | 35B totales / 3B activos | Hasta 233K probados | th, en | Apache 2.0 | Basalt (GGUF hermano) | Abliterated, cabeza Wisp v3.7, visión, borradores especulativos |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Apache 2.0 | Safetensors/GGUF | Base original, sin ablación ni cabeza tailandesa |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible | GGUF | Fine-tune con la mitad de tokens de pensamiento; base de este modelo |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B / 3B | No disponible | No disponible | No disponible | GGUF | Ablación sin cabeza Wisp ni empaquetado Basalt |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B / 3B | No disponible | th, en | No disponible | GGUF | Origen de la cabeza Wisp v3.7; sin ablación |
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt | 35B / 3B | No disponible | th, en | Apache 2.0 | Basalt | Pack hermano sobre Qwen4 sin el fine-tune Swift |

Los datos de contexto, licencia y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado una dirección de rechazo de los pesos, por lo que responde a muchas peticiones que el original rechaza. El autor advierte explícitamente de que el usuario es responsable de su uso y debe añadir sus propios mecanismos de seguridad antes de exponerlo a terceros.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el modo de pensamiento reducido a la mitad respecto al base puede afectar a la profundidad del razonamiento en tareas complejas.
- Idiomas limitados a tailandés e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Fugas de idioma: en la prueba de 7 prompts puros en tailandés, IQ3_XXS v3.7 obtuvo 5/7 (2 palabras en inglés), frente a 6/7 en v3.5 e IQ2_S.
- La cuantización IQ3_S no ha sido ejecutada ni evaluada; solo pasa `--verify`.
- IQ2_S no se ha probado en una tarjeta de 8 GB, solo en una de 12 GB.
- Las diferencias de calidad entre v3.5 y v3.7 están dentro del ruido de una sola ejecución; las pruebas de codificación y negativas son de una única ejecución.
- Dependencia de un fork específico (Basalt-RTX40) y de GPUs Ada Lovelace (`sm_89`); los archivos `.basalt` no son interoperables con llama.cpp ni con otras GPUs sin conversión.
- La prueba de estrés con agente Hermes (anti-bucles) se realizó en el pack hermano SC117, no en este modelo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo abliterated recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt
- GGUF hermano: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Pack hermano SC117: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cabeza Wisp v3.7 de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Runtime Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
