# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt es un empaquetado en formato `.basalt` de un fine-tune del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35 000 millones de parametros totales con 3000 millones activos por token. El autor, bleachht, parte del fine-tune de razonamiento eficiente Swift-Qwen4-35B-A3B de UkisAI, le aplica la abliteracion de huihui-ai (proyeccion fuera de los pesos de la direccion de rechazo) y anade un parche de cabeza de salida para tailandes (Wisp v3.5) de centillex. El resultado se empaqueta como un unico fichero de 28,56 GiB autocontenido, pensado para el fork Basalt-RTX40, que permite ejecutar el modelo en GPUs Ada Lovelace de consumo.

La relevancia de este artefacto es fundamentalmente practica: reune en un solo fichero los pesos cuantizados IQ3_XXS, la torre de vision, los drafters MTP y DFlash 2, y la tabla n-gram IQ4_NL, de modo que no hace falta descargar componentes adicionales. Ademas, el autor verifica que los 1021 tensores no pertenecientes a la cabeza son byte a byte identicos a la publicacion oficial abliterada de huihui-ai, lo que aporta trazabilidad sobre el origen de los pesos. El modelo esta orientado a inferencia local en tarjetas de 12 GB con desbordamiento a RAM del sistema, y soporta contexto de hasta 262 144 tokens.

Se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, cuya utilidad principal es servir como pack listo para usar en el ecosistema Basalt-RTX40, no como modelo de referencia para produccion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision y drafters MTP y DFlash 2 |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 262 144 tokens (256K) |
| Tipos de cuantizacion | IQ3_XXS (expertos, i-quants mixtos GSQ-RCO), Q8_0 (cabeza de salida), IQ4_NL (tabla n-gram) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`), 19 secciones, 30 670 658 880 bytes (28,56 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que le permite un coste de computo por token comparable a un modelo denso de 3B pese a su capacidad total. Sobre esa base, UkisAI produce el fine-tune Swift, descrito como un ajuste de razonamiento eficiente que emplea aproximadamente la mitad de tokens de pensamiento que el modelo original. huihui-ai aplica despues la abliteracion: se proyecta fuera de los pesos la direccion de rechazo en 82 tensores de las capas 3 a 31, de modo que el modelo deja de negarse a muchas peticiones que el original rechaza. Finalmente, centillex aporta el parche Wisp v3.5, que sustituye la cabeza de salida (`output.weight`) por una version Q8_0 calculada a partir del `lm_head` en BF16 para mejorar la generacion en tailandes.

El empaquetado Basalt anade componentes de inferencia: un drafter MTP, un drafter DFlash 2 (decodificacion especulativa) y una torre de vision, copiados byte a byte de un pack hermano del mismo autor, y una tabla n-gram IQ4_NL de Unsloth para decodificacion asistida por n-gramas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las etapas de fine-tune; la model card no los detalla.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), usando aproximadamente la mitad de tokens de razonamiento que el modelo base.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen4-35B-A3B.
- Vision: la torre de vision esta incluida en el fichero y se carga de forma dinamica solo cuando llega una imagen.
- Capacidades multilingues limitadas a tailandes e ingles, con la cabeza de salida parcheada especificamente para mejorar el tailandes.
- Decodificacion especulativa mediante drafters MTP y DFlash 2, y decodificacion asistida por tabla n-gram.
- Servido mediante APIs compatibles con OpenAI y Anthropic a traves del servidor Basalt.
- Comportamiento abliterado: responde a muchas peticiones que el modelo original rechaza.

## Casos de uso

- Inferencia local en GPU de consumo: el pack esta disenado para ejecutarse en una RTX 4070 Ti de 12 GB con unos 30 GB de RAM del sistema, lo que permite tener un MoE de 35B en un equipo de escritorio.
- Asistencia en tailandes: el parche Wisp v3.5 en la cabeza de salida mejora la generacion en tailandes, adecuado para tareas de redaccion o traduccion th-en en entornos locales.
- Procesamiento de documentos largos: con 262 144 tokens de contexto y `--kv-resident 20480`, puede mantener conversaciones o analisis sobre corpus extensos sin truncar.
- Analisis de imagenes: la torre de vision cargada dinamicamente permite describir o extraer informacion de imagenes bajo demanda sin ocupar VRAM de forma permanente.
- Prototipado de agentes con APIs compatibles: el servidor expone endpoints compatibles con OpenAI y Anthropic, lo que facilita integrarlo en frameworks de agentes existentes sin adaptadores.
- Experimentacion con modelos abliterados: util para investigadores que estudian el efecto de la proyeccion de la direccion de rechazo sobre el comportamiento del modelo, en un entorno controlado y local.
- Despliegue con decodificacion especulativa: los drafters MTP y DFlash 2 incluidos permiten evaluar tecnicas de aceleracion de decodificacion en hardware Ada Lovelace.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de velocidad propias del autor en una RTX 4070 Ti de 12 GB: con `--kv-resident 20480` se observo aproximadamente un +43 % de velocidad de decodificacion a 233K tokens de contexto, y `--kv int8` no aporto ganancia de decodificacion frente a `k8v4` (que ademas ralentizo el prefill a 233K en unos 8 segundos). No se proporcionan cifras absolutas de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: 12 GB es suficiente para el modelo con desbordamiento de expertos a RAM; el fichero completo ocupa 28,56 GiB.
- RAM del sistema: aproximadamente 30 GB junto a una tarjeta de 12 GB (expertos que no caben en VRAM mas la tabla n-gram de 10,7 GiB con `--ple-io ram`).
- GPU probada: NVIDIA GeForce RTX 4070 Ti de 12 GB (sm_89, Ada Lovelace) con driver 621.47, compartiendo la tarjeta con el escritorio de Windows.
- CPU de referencia: Intel Core i9-13900K con Hyper-Threading desactivado (8 P + 16 E cores, AVX2); RAM de 128 GB DDR5 a 3600 MT/s.
- Software: Basalt-RTX40 v0.3.10 o posterior, CUDA Toolkit 13 (proporciona cuBLAS) y Python 3.12 o superior.
- Opciones de despliegue: servidor `basalt serve` con APIs compatibles con OpenAI y Anthropic; Basalt-Ada tambien carga este formato, pero este fichero concreto no se probo en el.
- Banderas recomendadas: `--kv int8 --max-context 262144 --ple-io ram --vision dynamic --vram-reserve-mib 1536 --kv-resident 20480`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (bleachht) | 35B totales / 3B activos | 256K | IQ3_XXS + Q8_0 + IQ4_NL | Apache 2.0 | Abliterado, cabeza tailandesa, formato Basalt |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | GGUF (incluye IQ3_XXS) | Apache 2.0 | Abliterado sin parche tailandes; pesos identicos salvo la cabeza |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | IQ3_XXS GSQ-RCO | Apache 2.0 | Fine-tune de razonamiento eficiente sin abliterar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Modelo base original |

## Limitaciones y advertencias

- El modelo esta abliterado: se ha eliminado la direccion de rechazo, por lo que responde a peticiones que el original rechaza. Es responsabilidad del usuario anadir salvaguardas antes de exponerlo a terceros.
- El autor advierte explicitamente sobre el riesgo de contenido y la necesidad de controles propios en produccion.
- Idiomas limitados a tailandes e ingles; no se garantiza un rendimiento adecuado en castellano u otras lenguas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan evaluar la fiabilidad.
- Cuantizacion agresiva IQ3_XXS en los expertos, lo que puede degradar la calidad frente a los pesos BF16 originales.
- Requiere un stack de software especifico (Basalt-RTX40 v0.3.10+, CUDA 13, Python 3.12+); no es un GGUF estandar compatible con llama.cpp u Ollama.
- El fichero no se probo en Basalt-Ada, solo en Basalt-RTX40.
- Con 0 descargas y 0 likes, no hay validacion de la comunidad sobre su comportamiento en produccion.
- El uso comercial esta permitido por la licencia Apache 2.0, pero las implicaciones eticas y legales de un modelo abliterado recaen sobre el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Parche tailandes Wisp v3.5 (centillex): https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Pack hermano del mismo autor: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Motor Basalt-RTX40 (FahadAlAlawi): https://github.com/FahadAlAlawi/basalt-RTX40
- Motor Basalt-Ada (KurrynDev13): https://github.com/KurrynDev13/Basalt-Ada
