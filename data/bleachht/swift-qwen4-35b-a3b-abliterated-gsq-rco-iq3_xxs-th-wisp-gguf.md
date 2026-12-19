# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF es una cuantizacion GGUF en formato IQ3_XXS de un fine-tune de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario bleachht y combina tres modificaciones sobre el modelo base: el fine-tune Swift de UkisAI, que reduce aproximadamente a la mitad los tokens de razonamiento; la abliteracion de huihui-ai, que proyecta fuera de los pesos una direccion de rechazo; y la cabeza de salida Wisp v3.7 de centillex, orientada a respuestas en tailandes.

La relevancia de esta ficha radica en que es un ejemplo de cadena de derivaciones sobre un mismo modelo: cada capa de modificacion (fine-tune, abliteracion, parche de cabeza de salida, cuantizacion) la aplica un autor distinto y el resultado final solo cambia un tensor respecto al GGUF de huihui-ai. El modelo declara soporte de imagen y texto (`image-text-to-text`), contexto de hasta 233.000 tokens segun las mediciones del autor y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 233.000 tokens (medido por el autor en el pack Basalt); 32.768 tokens en el ejemplo de llama-server |
| Tipos de cuantizacion | IQ3_XXS (shard 1); el shard 2 (tabla n-gram) en BF16 o Q8_0; proyector de vision en BF16; cabeza de salida en Q6_K |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 ficheros) y pack `.basalt` alternativo |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre el se aplica el fine-tune Swift de UkisAI, descrito por el autor como un ajuste "reasoning-efficient" que consume aproximadamente la mitad de tokens de pensamiento que el modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cadena de modificaciones es la siguiente: huihui-ai aplica abliteracion (proyeccion de una direccion de rechazo fuera de los pesos) sobre el fine-tune Swift; centillex desarrolla la cabeza de salida Wisp v3.7, que suprime escritura china y de otros alfabetos extranos, subpalabras inglesas pegadas y fugas posteriores a la etiqueta think en respuestas en tailandes, ademas de incluir un canal anti-espiral que ataca el razonamiento repetitivo hasta llenar el contexto. bleachht copia el GGUF abliterado de huihui-ai y sobrescribe unicamente el tensor `output.weight` (Q6_K, 417.177.600 bytes) con la cabeza de centillex; los otros 910 tensores son identicos byte a byte. El modelo incorpora ademas una tabla n-gram para decodificacion especulativa (PLE) y un proyector de vision (`mmproj`) que no se incluyen en el shard 1 y deben obtenerse del repositorio de UkisAI.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento, con etiquetas think y un consumo de tokens de razonamiento reducido respecto al modelo base.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el proyector de vision `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Capacidades multilingues limitadas a tailandes e ingles, con la cabeza Wisp orientada a evitar mezcla de alfabetos en tailandes.
- Decodificacion especulativa mediante tabla n-gram (PLE) y, en el pack Basalt, MTP / DFlash 2.
- Comportamiento sin rechazos en muchas peticiones que el modelo original rechaza, por efecto de la abliteracion.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente en tailandes con contexto largo: el modelo puede mantener conversaciones de hasta 233.000 tokens con la cabeza Wisp, que evita fugas de caracteres chinos y subpalabras inglesas en respuestas en tailandes.
- Analisis de documentos e imagenes: con el proyector de vision `mmproj` se pueden procesar capturas, formularios o paginas escaneadas y responder en tailandes o ingles.
- Investigacion sobre abliteracion y seguridad: permite comparar el comportamiento del modelo original frente al abliterado con los mismos pesos salvo la direccion de rechazo proyectada.
- Evaluacion de tecnicas de cuantizacion extrema: el formato IQ3_XXS de 15,5 GB por shard permite estudiar la degradacion de calidad frente a cuantizaciones mayores en un MoE de 35B.
- Despliegue en GPU de consumo con Basalt: en una RTX 4070 Ti de 12 GB el autor mide unos 140-145 tok/s de decodificacion a 233.000 tokens de contexto y 160 tok/s a 90.000, con test de aguja 12/12.
- Servidor local via llama.cpp o LM Studio: el ejemplo de `llama-server` con `--jinja -fa on -ngl 99 -c 32768` permite exponer el modelo en un puerto local para aplicaciones propias.
- Estudio de decodificacion especulativa: la tabla n-gram Q8_0 de 21,76 GB o la BF16 de 40,96 GB permiten medir el impacto del PLE en el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas proporcionadas son mediciones del autor en el pack Basalt sobre una RTX 4070 Ti de 12 GB (Basalt-RTX40 v0.3.12):

| Escenario | Prefill | Decodificacion | Otros |
|---|---|---|---|
| Contexto de 233.000 tokens | ~6.200 tok/s (~37,5 s) | ~140-145 tok/s | Test de aguja 12/12 |
| Contexto de 90.000 tokens | ~6.600 tok/s (~13,7 s) | ~160 tok/s | No disponible |

## Requisitos de hardware

- VRAM estimada: el shard 1 IQ3_XXS ocupa 15,5 GB; con el shard 2 Q8_0 (21,76 GB) y el proyector de vision (0,90 GB) el total ronda los 38 GB en disco/RAM, aunque el pack Basalt cabe en 12 GB de VRAM con expertos en CPU.
- GPU recomendadas: RTX 40 (Ada, `sm_89`) de 12 GB o mas para el pack Basalt; RTX 50 (Blackwell) con el Basalt upstream; otras GPU, AMD, Apple o solo CPU deben usar el GGUF con llama.cpp o LM Studio.
- Cabe en GPU de consumo: si, en RTX 4070 Ti de 12 GB con Basalt y unos 30 GB de RAM libre del sistema.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4), LM Studio, Basalt-RTX40 (v0.3.12 probada por el autor) y Basalt upstream. El autor no ha probado este GGUF concreto en llama.cpp ni LM Studio.
- Requisitos adicionales para Basalt: CUDA Toolkit 13, Python 3.12+, unos 29 GB de disco y compilaciones para Windows x64 y Linux.
- Latencia y throughput: prefill de ~6.200-6.600 tok/s y decodificacion de 140-160 tok/s segun contexto, medidos en el pack Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / 3B activos | Hasta 233K tokens | 140-160 tok/s en RTX 4070 Ti (Basalt) | Apache 2.0 | GGUF y pack Basalt |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | GGUF; base directa de este modelo |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | GGUF con shard 2 y proyector de vision |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | GGUF; fuente de la cabeza Wisp v3.7 |

## Limitaciones y advertencias

- El modelo esta abliterado: responde a muchas peticiones que el original rechaza. El autor advierte explicitamente de que el usuario es responsable de su uso y debe anadir sus propias salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la degradacion por la cuantizacion IQ3_XXS ni por la abliteracion.
- Idiomas limitados a tailandes e ingles; la cabeza Wisp esta orientada a tailandes y no hay datos sobre su comportamiento en castellano.
- El shard 1 no es autonomo: requiere el shard 2 (tabla n-gram) y el proyector de vision del repositorio de UkisAI, renombrados o pasados con `--ple` y `--mmproj`.
- El autor no ha ejecutado este GGUF en llama.cpp ni LM Studio; la unica prueba realizada es sobre Basalt-RTX40 tras conversion a `.basalt`.
- La licencia Apache 2.0 se hereda del modelo base; las modificaciones de terceros (abliteracion, cabeza Wisp) no documentan condiciones adicionales, pero conviene verificarlas antes de uso comercial.
- El modelo tiene 0 likes y 2.582 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Pack Basalt: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- GGUF tailandes de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Motor Basalt upstream: https://github.com/jesdga95/basalt
