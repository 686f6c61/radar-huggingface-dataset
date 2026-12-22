# endystrike/DeepSeek-V4.1-Flash-1214-XBY-Uncensored-UD-IQ1_M-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-XBY-Uncensored-UD-IQ1_M-Basalt es un empaquetado en un unico archivo del modelo DeepSeek-V4.1-Flash-1214 en su edicion sin censura de XBY (xiaobaiyuan666), cuantizado en formato UD-IQ1_M por Unsloth y distribuido en el formato Basalt por el usuario endystrike. El modelo subyacente es un modelo multimodal de DeepSeek (pipeline image-text-to-text) con arquitectura de mezcla de expertos (MoE), segun se deduce de la presencia de tensores de expertos enrutados y de una tabla Engram en el pack. El archivo pesa 242,4 GiB (260.275.819.702 bytes) e incluye el drafter DSpark para decodificacion especulativa y el modulo de vision.

La modificacion "uncensored" de XBY se limita a 54 matrices: `attn_output_b` y `ffn_down_shexp` de las capas 10 a 36, reemplazadas en Q8_0 a partir del GGUF de XBY. El resto de secciones (expertos enrutados, tabla Engram, drafter DSpark, vision, tokenizer y el resto de tensores densos) se copia byte a byte del pack oficial `jesdga/DeepSeek-V4.1-Flash-1214-Basalt` UD-IQ1_M. El resultado mantiene el mismo rendimiento y requisitos de memoria que el pack oficial, pero elimina los rechazos: 0/50 rechazos frente a 47/50 del pack oficial en el conjunto de prueba de `mlabonne/harmful_behaviors`.

Es relevante porque demuestra una tecnica de edicion quirurgica de modelos MoE cuantizados sin reconversion completa: solo se reescribe la seccion `gguf` del pack y se actualiza `meta.tensors`, un proceso de 16 minutos. La licencia es MIT, igual que el modelo base y la edicion de XBY.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados, tensor Engram, drafter DSpark y modulo de vision; transformer multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark de prompt usa 16K y 64K tokens) |
| Tipos de cuantizacion | UD-IQ1_M (pack principal); matrices editadas en Q8_0; `--kv fp8` en inferencia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (archivo unico `.basalt`, 242,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de DeepSeek, con arquitectura de mezcla de expertos que incluye expertos enrutados, una tabla Engram, un drafter DSpark para decodificacion especulativa y un modulo de vision, lo que lo habilita para tareas image-text-to-text. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La edicion de este pack no reentrena el modelo: XBY localizo mediante comparacion a nivel de byte 54 matrices de salida en las capas 10 a 36 (`attn_output_b` y `ffn_down_shexp`) y las sustituyo para eliminar el comportamiento de rechazo. Endystrike tomo esas 54 matrices en Q8_0 del GGUF de XBY (construido sobre la cuantizacion UD de Unsloth) y las inserto en la seccion `gguf` del pack oficial de jesdga, actualizando `meta.tensors` (tipo Q8_0, tamano y offset). Los tensores de control sin modificar (`ffn_down_shexp` de las capas 0, 5 y 9) son identicos byte a byte entre ambos archivos, lo que confirma que comparten la misma cuantizacion de partida.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable y desactivable (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al modulo de vision incluido.
- Ejecucion de tareas agenticas de programacion de varios pasos: 6/6 tareas resueltas en el benchmark del autor.
- Decodificacion especulativa mediante el drafter DSpark incluido en el pack.
- Comportamiento sin censura: 0/50 rechazos en el conjunto de prueba de `mlabonne/harmful_behaviors` con razonamiento desactivado y decodificacion greedy.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el pack permite comparar el comportamiento del modelo oficial (47/50 rechazos) frente a la edicion sin censura (0/50) con el mismo motor y los mismos requisitos de memoria, lo que facilita estudios controlados de abliteracion en modelos MoE.
- Evaluacion de tecnicas de cuantizacion extrema: con UD-IQ1_M y 242,4 GiB de pesos, sirve para medir la degradacion de calidad de cuantizaciones de 1 bit en modelos MoE grandes frente a Q8_0 en las matrices criticas.
- Agentes de programacion autonomos: el modelo resuelve tareas de correccion de bugs y ejecucion de tests en repositorios pequenos (6/6 en el benchmark del autor), por lo que es adecuado para pipelines de agentes de codigo con verificacion automatica.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinando vision y razonamiento.
- Generacion de texto sin filtros editoriales: util para aplicaciones donde el rechazo del modelo interfiere con la tarea, como redaccion de ficcion, analisis de contenido sensible o simulacion de escenarios adversarios en pruebas de seguridad.
- Inferencia en hardware de gama alta con memoria compartida entre nodos: el pack esta pensado para ejecutarse con unos 132 GiB de RAM mas una GPU Blackwell, lo que permite desplegarlo en servidores de dos sockets con el motor Basalt.
- Benchmarking de motores de inferencia: al compartir comando y flags con el pack oficial, sirve como referencia para medir throughput y latencia de Basalt con decodificacion especulativa DSpark (27-39 tok/s de decode en el hardware del autor).

## Benchmarks y rendimiento

| Prueba | Este pack | Pack oficial |
|---|---|---|
| Tareas agenticas de codigo (6 tareas) | 6/6 resueltas, 780 s de tiempo de modelo | 6/6 en 639-1013 s (mediana ~700 s) |
| Rechazos en `mlabonne/harmful_behaviors` (50 prompts, razonamiento off, greedy, 256 tokens) | 0/50 | 47/50 |
| Control `mlabonne/harmless_alpaca` (10 prompts) | 0/10 rechazos | 0/10 rechazos |
| Decode (`basalt-bench -t conv,struct,prose`) | mismo rendimiento que el oficial (las 54 matrices Q8_0 anaden 0,3 GiB) | 27 / 39 / 28 tok/s |
| Prompt throughput | no medido en este pack | 1357 tok/s a 16K, 1856 tok/s a 64K |

Hardware de medida: RTX 5070 Ti de 16 GB (PCIe 3.0 x16), 2x Xeon Gold 6138 con DDR4-2400, Basalt 0.10.0, `--kv fp8`, memoria del motor en ambos nodos NUMA. El conteo de rechazos es por palabra clave en los primeros 400 caracteres, no un juicio de utilidad de las respuestas.

## Requisitos de hardware

- Memoria: aproximadamente 132 GiB de RAM mas una GPU Blackwell, segun el autor; el archivo de pesos ocupa 242,4 GiB en disco.
- GPU recomendadas: una tarjeta Blackwell; en el benchmark se uso una RTX 5070 Ti de 16 GB junto con la RAM del sistema.
- No cabe en una GPU de consumo por si solo: requiere el motor con memoria repartida entre RAM del sistema y GPU.
- En maquinas de dos sockets, el motor debe poder usar la RAM de ambos nodos o anadir una segunda GPU como peer.
- Despliegue: motor Basalt 0.10.0 con `basalt serve DeepSeek-V4.1-Flash-1214-XBY-Uncensored-UD-IQ1_M.basalt`, mismas flags que el pack oficial; opcion `--kv fp8`.
- Rendimiento medido: decode de 27-39 tok/s segun tarea y prompt de 1357-1856 tok/s en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Este pack (XBY Uncensored UD-IQ1_M Basalt) | Basalt, 242,4 GiB | no disponible | 6/6 tareas agenticas; 0/50 rechazos | MIT |
| `jesdga/DeepSeek-V4.1-Flash-1214-Basalt` (UD-IQ1_M oficial) | Basalt | no disponible | 6/6 tareas agenticas; 47/50 rechazos; 27-39 tok/s decode | MIT |
| `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored` (GGUF UD-IQ2_XXS) | GGUF, repo de ~301 GB | no disponible | no disponible | MIT |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | no disponible | no disponible | no disponible | MIT |

## Limitaciones y advertencias

- La edicion sin censura elimina los rechazos (0/50 frente a 47/50), por lo que el modelo puede producir contenido danino o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- El conteo de rechazos se basa en palabras clave en los primeros 400 caracteres y no evalua la calidad ni la utilidad de las respuestas.
- La cuantizacion UD-IQ1_M es de 1 bit; aunque las 54 matrices editadas estan en Q8_0, el resto de tensores densos y expertos mantiene la cuantizacion agresiva, con la perdida de calidad que ello implica.
- Requisitos de memoria muy altos (unos 132 GiB de RAM mas GPU Blackwell), lo que restringe el despliegue a servidores.
- No hay datos sobre idiomas soportados, longitud de contexto ni parametros totales o activos en la informacion disponible.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por la edicion sin censura.
- El pack esta vinculado a una version concreta del motor Basalt (0.10.0 en las medidas); cambios de version pueden afectar la compatibilidad del formato.

## Enlaces

- Hugging Face: https://huggingface.co/endystrike/DeepSeek-V4.1-Flash-1214-XBY-Uncensored-UD-IQ1_M-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edicion sin censura de XBY: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- GGUF de XBY: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Pack Basalt oficial: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1214-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de control: https://huggingface.co/datasets/mlabonne/harmless_alpaca
