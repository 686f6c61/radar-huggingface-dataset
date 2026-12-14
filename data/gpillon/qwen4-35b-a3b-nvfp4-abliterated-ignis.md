# gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis

## Resumen

Qwen4-35B-A3B-NVFP4-abliterated-ignis es un empaquetado en formato propietario del modelo Qwen4-35B-A3B de Alibaba, en su variante "abliterated" (sin direccion de rechazo) producida por huihui-ai, y cuantizado en NVFP4 para ejecutarse en tarjetas NVIDIA Blackwell de 32 GB o mas, como la RTX 5090. Lo publica el autor independiente gpillon como parte del ecosistema ignis, un servidor compatible con la API de OpenAI orientado a ejecutar un unico modelo en una sola GPU de consumo profesional. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B.

La relevancia del artefacto es fundamentalmente practica: no existe un checkpoint NVFP4 publicado del modelo abliterated, por lo que el autor lo reconstruye a partir de tres fuentes (los expertos NVFP4 del checkpoint original de RadixArk, los expertos modificados re-codificados desde los pesos BF16 abliterated, y el resto de pesos tomados de su propio empaquetado trellis de 3 bits por peso). El resultado es un unico fichero de 33,6 GB que incluye pesos de texto, torre de vision, cabeza MTP y un drafter DFlash2 para decodificacion especulativa.

Se trata, en palabras del propio autor, de un experimento admitido tras una comprobacion superficial con unos pocos prompts leidos a mano, no de un modelo validado con las mediciones habituales del resto de la familia ignis. La licencia es Apache 2.0 y la fecha de publicacion es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 10.240 expertos enrutados; pesos de texto en NVFP4 para expertos y 8 bits para el resto |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), 8 bits (resto de pesos de texto), tabla n-gram, MTP head, torre de vision y drafter DFlash2 en precision propia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ignis` (formato propietario del servidor ignis; no es safetensors ni GGUF) |

Desglose del fichero segun la model card:

| Parte | Contenido | Tamano |
|---|---|---:|
| text | modelo: expertos NVFP4, resto en 8 bits | 21,05 GB |
| ngram | tabla n-gram | 11,52 GB |
| mtp | cabeza MTP para decodificacion especulativa | 0,36 GB |
| vision | torre de vision | 0,48 GB |
| dflash2 | drafter DFlash2 para decodificacion especulativa | 0,22 GB |
| record | registro de conversiones | 0,7 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 10.240 expertos enrutados por capa, de los que se activan aproximadamente 3.000 millones de parametros por token. El empaquetado ignis conserva esa estructura y aplica cuantizacion NVFP4 (formato de 4 bits con escalas por grupo que las tensor cores FP4 de Blackwell multiplican de forma nativa) a los expertos enrutados, mientras que el resto de pesos de texto se mantiene en 8 bits. La tabla n-gram, que ocupa 11,52 GB del fichero, sugiere un mecanismo de decodificacion asistida por n-gramas, y la presencia de una cabeza MTP (multi-token prediction) y de un drafter DFlash2 apunta a decodificacion especulativa en dos niveles.

El proceso de construccion del checkpoint, documentado en la model card, combina tres origenes: los expertos enrutados no modificados por la abliteration se toman byte a byte del checkpoint NVFP4 de RadixArk (revision `7d83fac3c8f038eebf69d6373e332853fb5001a7`), lo que cubre 13.056 de los 20.480 registros; los expertos modificados por la abliteration (proyeccion down de las capas 3 a 31, 7.424 registros) se re-codifican en ignis a partir de los pesos BF16 abliterated (revision `ab982bc91941d8fb1404683ba9e8d3baef3ebe39`), conservando las escalas publicadas en 7.363 registros y tomando escalas de los maximos propios en 61; el resto de pesos, la tabla n-gram, la cabeza MTP, la torre de vision y el drafter DFlash2 se copian byte a byte del empaquetado trellis de 3 bits por peso del mismo autor. La validacion del codificador se hizo contra los 13.056 registros intactos y no se encontro ninguna diferencia en 24.427.626.496 valores. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las etapas de RLHF o DPO del modelo Qwen4-35B-A3B.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de imagenes en conversacion (pipeline image-text-to-text, torre de vision incluida en el fichero).
- Decodificacion especulativa mediante cabeza MTP y drafter DFlash2, con verificacion de cada token redactado por el modelo principal.
- Decodificacion asistida por tabla n-gram.
- Comportamiento "abliterated": la direccion de rechazo fue eliminada por la abliteration upstream, por lo que el modelo responde a peticiones que el original declina.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo se ejecuta en una unica GPU Blackwell de 32 GB mediante ignis, que expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`; adecuado para prototipos y entornos de desarrollo donde no se quiere depender de servicios en la nube.
- Procesamiento de imagenes en chat: la torre de vision incluida permite enviar imagenes junto con texto en la conversacion, util para descripcion de capturas, extraccion de datos de documentos escaneados o asistencia sobre diagramas.
- Investigacion sobre alineacion y rechazo: al estar abliterated, sirve para estudiar como se comporta un modelo sin direccion de rechazo en tareas de evaluacion de seguridad, comparandolo con el checkpoint original.
- Despliegue en estaciones de trabajo con RTX 5090: el fichero esta pensado para tarjetas Blackwell de 32 GB o mas, lo que permite tener un MoE de 35.000 millones en una sola GPU de consumo profesional con 34 GB de disco.
- Generacion de texto de baja latencia en local: la combinacion de NVFP4 con decodificacion especulativa (MTP y DFlash2) busca reducir el coste por token en inferencia interactiva, aunque el autor no publica mediciones de aceptacion de borradores.
- Base para experimentos de cuantizacion: el registro de conversiones y la documentacion del proceso de re-codificacion lo convierten en material de referencia para quien quiera reproducir empaquetados NVFP4 de modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo fue admitido tras una comprobacion superficial con unos pocos prompts leidos a mano, no con las mediciones con las que se publicaron el resto de modelos ignis, y que no se midio cuantos borradores acepta la decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 33,6 GB en disco y requiere una GPU Blackwell de 32 GB o mas; no se detalla el reparto exacto entre VRAM y memoria del sistema.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) y cualquier Blackwell de 32 GB o mas. Para tarjetas que no sean Blackwell existe la variante trellis de 3 bits por peso del mismo autor.
- Cabe en GPU de consumo: si, en RTX 5090; no en tarjetas de 24 GB o menos.
- Opciones de despliegue: exclusivamente el servidor ignis, version 0.12.0 o superior (catalogo con el modelo) o cualquier version que acepte `--model-artifact` con la ruta al fichero. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ignis` es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis | 35B totales, 3B activos | no disponible | `.ignis` (NVFP4) | Apache 2.0 | Hugging Face, requiere ignis |
| gpillon/Qwen4-35B-A3B-NVFP4-ignis | 35B totales, 3B activos | no disponible | `.ignis` (NVFP4) | Apache 2.0 | Hugging Face, requiere ignis |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis | 35B totales, 3B activos | no disponible | `.ignis` (trellis 3 bits) | Apache 2.0 | Hugging Face, requiere ignis; para tarjetas no Blackwell |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | no disponible | BF16 (Transformers) | Apache 2.0 | Hugging Face; modelo base de este empaquetado |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face; modelo original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la direccion de rechazo fue eliminada, por lo que responde a peticiones que el original declina y puede seguir instrucciones daninas. El autor recomienda colocar las salvaguardas en la capa de aplicacion o de herramientas y no exponerlo directamente a usuarios no confiables.
- Es un experimento: fue admitido tras una comprobacion superficial con unos pocos prompts, no con las mediciones del resto de la familia ignis. La fiabilidad en produccion no esta establecida.
- No se midio la tasa de aceptacion de los borradores de la decodificacion especulativa; la cabeza MTP y el drafter DFlash2 se construyeron para los pesos originales, no para los abliterated.
- Formato propietario: solo lo lee ignis; no es un checkpoint de Transformers, ni safetensors, ni GGUF, lo que limita la portabilidad a otras herramientas.
- Compatibilidad de hardware restringida: requiere GPU Blackwell de 32 GB o mas; para otras tarjetas hay que usar la variante trellis.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento abliterated traslada al desplegador la responsabilidad sobre el filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis
- Variante estandar NVFP4: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-ignis
- Variante trellis 3 bits por peso abliterated: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Repositorio del servidor ignis: https://github.com/gpillon/ignis
- Guia para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Indice de documentacion en Markdown: https://gpillon.github.io/ignis/llms.txt
