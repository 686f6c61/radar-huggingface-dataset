# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF es una cuantizacion GGUF publicada por el usuario bleachht sobre el fine-tune Swift-Qwen4-35B-A3B de UkisAI, que a su vez deriva de Qwen/Qwen4-35B-A3B. El modelo es un MoE (35B parametros totales, 3B activos segun la nomenclatura A3B) orientado a razonamiento eficiente: segun la model card, consume aproximadamente la mitad de tokens de "thinking" que la version original.

Sobre esa base se aplican dos modificaciones. Por un lado, la abliteracion de huihui-ai, que proyecta fuera de los pesos una direccion de rechazo y elimina buena parte de las negativas del modelo original. Por otro, un parche de cabeza de salida denominado Wisp v3.5, que sustituye unicamente el tensor `output.weight` para suprimir caracteres chinos y de otros alfabetos en respuestas en tailandes, subpalabras inglesas pegadas y fugas de texto posterior a las etiquetas think.

La relevancia practica es doble: es una cuantizacion IQ3_XXS de un MoE de 35B que cabe en hardware de consumo, y ofrece soporte de imagen-texto (pipeline image-text-to-text) junto con un ajuste especifico para tailandes. La ficha se centra en lo que el autor documenta; muchos datos de arquitectura y entrenamiento del modelo base no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun la nomenclatura A3B del nombre; detalles de capas y expertos no disponibles |
| Parametros totales | 35B |
| Parametros activos | 3B (inferido de la denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 233K tokens citados en las mediciones del autor con el pack Basalt; no se detalla el limite oficial del modelo base |
| Tipos de cuantizacion | IQ3_XXS (GGUF); la cabeza de salida `output.weight` se reescribe en Q8_0 |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, en dos shards; el shard 1 contiene los pesos y el shard 2 la tabla n-gram (BF16 de 40,96 GB o Q8_0 de 21,76 GB); proyector de vision `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B. El autor no documenta en la model card la arquitectura interna (numero de capas, expertos, dimensiones) ni el proceso de entrenamiento del modelo base. Lo que si se detalla es la cadena de derivacion: se parte de la cuantizacion IQ3_XXS de huihui-ai (`ukisai-Swift/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf`), se toma el `lm_head.weight` en BF16 de Qwen/Qwen4-35B-A3B (identico al de Swift, ya que la abliteracion no toca esa cabeza) y se ejecuta Wisp con la receta `recipes/swift-thai-v35.wisp` sobre activaciones en tailandes con `--budget 0`.

Wisp resuelve un detector Ridge en forma cerrada de rango 3 mas una mascara de 248.320 tokens y los fusiona en `output.weight`, con un cambio relativo de 0,272. La cabeza se escribe en Q8_0 (la fuente era Q6_K, lo que anade unos 123 MB al fichero) y los otros 910 tensores se copian byte a byte. El resultado es, por tanto, un modelo abliterado con una cabeza de salida reentrenada para reducir contaminacion de escrituras no deseadas en tailandes. La abliteracion implica que la direccion de rechazo se ha eliminado de los pesos.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking", con un ajuste Swift que reduce el consumo de tokens de razonamiento a aproximadamente la mitad.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Salida en tailandes con supresion de caracteres chinos y de otros alfabetos, de subpalabras inglesas pegadas y de fugas posteriores a las etiquetas think, gracias al parche Wisp v3.5.
- Soporte de ingles ademas de tailandes.
- Comportamiento abliterado: responde a solicitudes que el modelo original rechaza.
- Decodificacion especulativa disponible en el motor Basalt (MTP / DFlash 2) segun las mediciones del autor.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo responde en tailandes con menor contaminacion de caracteres extranos, lo que reduce la necesidad de postprocesado en conversaciones multi-turno.
- Asistentes conversacionales en entornos donde se requiere que el modelo no aplique negativas por defecto: al estar abliterado, puede usarse en dominios creativos o de simulacion con salvaguardas propias.
- Analisis de imagenes con descripcion en texto: el proyector de vision permite tareas de image-to-text sobre el mismo checkpoint.
- Inferencia en hardware de consumo: la cuantizacion IQ3_XXS de un MoE de 35B con 3B activos permite ejecutarlo en una GPU de 12 GB con unos 30 GB de RAM del sistema segun el autor.
- Procesamiento de contexto largo: con 233K tokens de contexto medidos, es adecuado para resumen de documentos extensos o recuperacion sobre corpus largos.
- Integracion en pipelines de razonamiento eficiente: el ajuste Swift reduce el gasto de tokens de razonamiento, lo que abarata tareas de clasificacion o extraccion con cadena de pensamiento.
- Despliegue local con llama.cpp o LM Studio en plataformas sin GPU NVIDIA RTX 40 (AMD, Apple, NVIDIA antiguas o solo CPU), segun indica el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). El autor si reporta mediciones de rendimiento del motor Basalt sobre una RTX 4070 Ti de 12 GB:

| Medicion | Valor |
|---|---|
| Decodificacion en respuestas cortas | 170-180 tok/s |
| Prefill a contexto de 233K tokens | ~38 s |
| Decodificacion a contexto de 233K tokens | 140-150 tok/s |
| Prueba needle a 233K tokens | 12/12 |
| Comparativa Basalt vs Strata (pesos SC117) | 131 vs 123 tok/s (version temprana); 170 vs 123 tok/s (version actual) |
| Tareas de vision | 89 s vs 167 s (Basalt aprox. 2x mas rapido que Strata) |

El autor indica explicitamente que no ha comparado con llama.cpp.

## Requisitos de hardware

- VRAM: el autor recomienda 12 GB o mas para el pack Basalt en RTX 40; no se da una cifra de VRAM para el GGUF con llama.cpp.
- GPU recomendadas: NVIDIA RTX 40 (Ada, sm_89) para Basalt-RTX40; para RTX 50 (Blackwell) se indica el Basalt upstream; para AMD, Apple, NVIDIA antiguas o solo CPU se recomienda este GGUF con llama.cpp o LM Studio.
- RAM del sistema: unos 30 GB libres junto a una GPU de 12 GB en el caso de Basalt.
- Disco: unos 29 GB para el pack Basalt; el repo GGUF ocupa 15,7 GB (shard 1), mas el shard 2 (40,96 GB en BF16 o 21,76 GB en Q8_0) y el proyector de vision (0,90 GB).
- Software: CUDA Toolkit 13 y Python 3.12+ para Basalt; llama.cpp con soporte Qwen4 para el GGUF. El autor no ha probado este GGUF en llama.cpp ni en LM Studio.
- Latencia y throughput: ver tabla de benchmarks (170-180 tok/s en respuestas cortas, 140-150 tok/s a 233K tokens en RTX 4070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IQ3_XXS, Wisp v3.5) | 35B totales / 3B activos | 233K medidos | 170-180 tok/s en RTX 4070 Ti (Basalt) | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | Apache 2.0 (heredada) | GGUF |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B / 3B | no disponible | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Apache 2.0 | pesos originales |

La diferencia con los tres anteriores es que este checkpoint incorpora el parche Wisp v3.5 en la cabeza de salida y solo modifica un tensor respecto al GGUF abliterado de huihui-ai.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado la direccion de rechazo de los pesos, por lo que responde a solicitudes que el original rechaza. El autor advierte que es responsabilidad del usuario anadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion: no se documenta; al ser un modelo de razonamiento con etiquetas think, puede generar cadenas de pensamiento erroneas.
- Idiomas: solo se declaran tailandes e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion IQ3_XXS implica perdida de precision frente a BF16; no se han publicado evaluaciones comparativas de calidad.
- El shard 2 (tabla n-gram) y el proyector de vision no estan incluidos en este repo: hay que obtenerlos de ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF y renombrarlos o pasarlos con `--ple` y `--mmproj`.
- El autor no ha ejecutado este GGUF en llama.cpp ni en LM Studio; solo ha probado los mismos pesos convertidos a `.basalt`.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento abliterado puede implicar obligaciones adicionales segun la jurisdiccion.
- El repositorio tiene 0 likes y 1019 descargas en el momento de la consulta; es un artefacto comunitario sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt recomendado por el autor: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Motor Basalt upstream: https://github.com/jesdga95/basalt
