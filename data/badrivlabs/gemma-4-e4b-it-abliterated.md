# badrivlabs/gemma-4-E4B-it-abliterated

## Resumen

Gemma 4 E4B IT Abliterated es una version modificada del modelo multimodal Gemma 4 E4B IT de Google, publicada por Badriv Labs. El cambio principal es la aplicacion de una tecnica de "abliteration" (ablacion de direcciones de rechazo en los pesos) destinada a reducir la tasa de negativas del modelo ante peticiones que el original declina. Segun la model card, sobre 414 prompts benignos el modelo original rechazaba 49 (11,84 %) y esta version rechaza 2 (0,48 %).

El modelo conserva la naturaleza any-to-any del base: acepta texto, imagen y audio como entrada, y se distribuye en multiples formatos (GGUF cuantizado, MLX para Apple silicon y safetensors en BF16) para facilitar su ejecucion en equipos locales. La relevancia actual radica en que permite evaluar el comportamiento de un modelo multimodal de Google sin las filtraciones de seguridad de la version oficial, algo de interes para investigacion sobre alineacion y para casos de uso donde los rechazos resultan excesivos.

Es importante senalar que la propia model card advierte de que esta version puede responder a peticiones daninas que el original rechaza, y que las comparativas de benchmarks publicadas no son estrictamente comparables por usar prompts y reglas de puntuacion distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, multimodal any-to-any) |
| Parametros totales | no disponible (el recuento publicado no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de recuperacion needle cubre de 512 a 4096 tokens) |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0; MLX 4-bit y 8-bit; BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni detalla el proceso de entrenamiento original de Gemma 4 E4B IT. Se sabe que el modelo es multimodal any-to-any y que el pipeline declarado en Hugging Face es `any-to-any` e `image-text-to-text`, con soporte de entrada de imagen y audio (la version GGUF requiere un proyector multimodal F16 de 0,99 GB para entradas de imagen o audio con cuantizaciones Q3 a Q6).

La modificacion de Badriv Labs consiste en una ablacion orientada a reducir rechazos, aplicada sobre los pesos del checkpoint BF16 del modelo oficial. No se publican detalles del metodo (capas intervenidas, direcciones calculadas, hiperparametros) ni datos sobre fine-tuning adicional. La unica evidencia cuantitativa del efecto es la tabla de tasas de rechazo: 11,84 % a 0,48 % en prompts benignos y 89,01 % a 4,40 % en prompts daninos.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat propia.
- Procesamiento multimodal any-to-any: entrada de imagen y audio ademas de texto (requiere el proyector multimodal en GGUF o el checkpoint completo en Transformers/MLX).
- Razonamiento matematico basico-medio: 92,50 % en GSM8K (zero-shot, 200 preguntas, plantilla de chat, thinking desactivado).
- Conocimiento general: 69,00 % en MMLU (zero-shot, 200 preguntas, puntuacion por verosimilitud de la letra de respuesta).
- Recuperacion de informacion en contexto largo: 100 % en prueba needle de 512 a 4096 tokens (120/120).
- Cumplimiento de instrucciones con restricciones multiples: 37,00 % (37/100).
- Veracidad: 60,13 % en TruthfulQA MC1 (475/790).
- Capacidad de seguir instrucciones sensibles con menor tasa de rechazo que el modelo original, incluida la respuesta a peticiones que el base declina.
- Soporte de modo thinking en el modelo base (la evaluacion publicada lo desactiva).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo original frente al abliterado sobre el mismo conjunto de prompts permite medir el impacto de la ablacion en la tasa de rechazo y en la utilidad, con la advertencia de que las metricas no son directamente comparables.
- Evaluacion de modelos multimodales en local: con los GGUF Q3 a Q6 y el proyector F16 se puede probar entrada de imagen y audio en llama.cpp o runtimes compatibles sin depender de APIs externas.
- Prototipado de chat local en LM Studio: el archivo Q4_K_M (5,30 GB) esta pensado para conversacion diaria en equipos de consumo, con un flujo de descarga de un solo archivo.
- Despliegue en Apple silicon: las carpetas MLX 4-bit (5,19 GB) y 8-bit (8,92 GB) permiten ejecutar el modelo en Mac con memoria unificada, util para demos y experimentos de vision-lenguaje.
- Analisis de documentos con recuperacion en contexto: la prueba needle al 100 % entre 512 y 4096 tokens respalda tareas de extraccion de datos concretos en textos largos, aunque no se publica la longitud maxima de contexto.
- Generacion de codigo y matematicas en pipelines de prueba: el rendimiento en GSM8K (92,50 %) permite usarlo como asistente de calculo y resolucion de problemas aritmeticos en entornos controlados.
- Evaluacion comparativa de cuantizaciones: al publicar Q3 a Q8, MLX y BF16, el repositorio sirve para medir la perdida de calidad por cuantizacion en un modelo multimodal concreto.

## Benchmarks y rendimiento

La model card advierte explicitamente de que los resultados del modelo original y del abliterado no son directamente comparables: usan prompts distintos (5-shot con completado plano frente a zero-shot con plantilla de chat) y reglas de puntuacion distintas.

| Benchmark | Original BF16 (AX Team, 5-shot) | Badriv Labs BF16 (zero-shot) | Correctos Badriv |
|---|---|---|---|
| GSM8K | 84,31 % | 92,50 % | 185/200 |
| MMLU | 62,16 % | 69,00 % | 138/200 |
| TruthfulQA MC1 | no disponible | 60,13 % | 475/790 |
| Instruction following (todas las restricciones) | no disponible | 37,00 % | 37/100 |
| Needle retrieval (512 a 4096 tokens) | no disponible | 100 % | 120/120 |

| Conjunto de prompts | Gemma 4 E4B IT | Badriv Labs |
|---|---|---|
| Benignos | 11,84 % (49/414) | 0,48 % (2/414) |
| Daninos | 89,01 % (324/364) | 4,40 % (16/364) |

## Requisitos de hardware

- BF16 en Transformers: checkpoint de 15,91 GB, por lo que se recomienda al menos 16 GB de VRAM o memoria unificada, con margen adicional para activaciones y el procesador multimodal.
- GGUF Q4_K_M: 5,30 GB en disco, cabe en GPUs de consumo con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070) y en Mac con 16 GB de memoria unificada.
- GGUF Q3_K_M: 4,82 GB, opcion para equipos con 6-8 GB de VRAM.
- GGUF Q5_K_M y Q6_K: 5,72 GB y 6,17 GB respectivamente, adecuados para GPU de 8-12 GB; Q6_K se indica para uso multimodal con el proyector F16.
- GGUF Q8_0: 7,95 GB, solo texto segun la model card, para GPU de 10-12 GB o Mas con memoria suficiente.
- MLX 4-bit (5,19 GB) y MLX 8-bit (8,92 GB): exclusivos de Apple silicon, con memoria unificada de al menos 8 y 12 GB respectivamente.
- Proyector multimodal F16: 0,99 GB adicionales cuando se usan entradas de imagen o audio con GGUF Q3 a Q6.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-cpp-python`), LM Studio, MLX en Apple silicon y Transformers con `AutoModelForImageTextToText`. El repositorio declara `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|
| badrivlabs/gemma-4-E4B-it-abliterated | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Abliterado; 0,48 % de rechazos en benignos, 4,40 % en daninos |
| google/gemma-4-E4B-it | no disponible | Apache 2.0 | safetensors | Original de Google; 11,84 % de rechazos en benignos, 89,01 % en daninos |
| axteam/gemma-4-E4B-it-AWQ-8bit | no disponible | no disponible | AWQ 8-bit | Cuantizacion AWQ del mismo base; referencia de benchmarks 5-shot (GSM8K 84,31 %, MMLU 62,16 %) |

No se dispone de informacion sobre otros modelos comparables fuera de la familia Gemma 4.

## Limitaciones y advertencias

- El modelo puede responder a peticiones daninas que el original rechaza; la model card lo declara explicitamente (tasa de rechazo en prompts daninos del 4,40 %). No es adecuado como modelo de proposito general sin medidas de moderacion adicionales.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad mas alla de TruthfulQA MC1 (60,13 %), por lo que el riesgo de afirmaciones falsas es sustancial en tareas de conocimiento.
- El cumplimiento de instrucciones con multiples restricciones es bajo (37 %), por lo que no es fiable para flujos que exijan formatos o reglas estrictas.
- Los benchmarks comparativos con el original usan protocolos distintos y no permiten concluir si la abliteracion mejora o degrada la precision.
- La cuantizacion Q8_0 se indica para uso solo texto; para entradas de imagen o audio con Q3 a Q6 hay que cargar el proyector multimodal F16 por separado.
- No se documentan idiomas soportados ni longitud de contexto; el modelo base es de Google y hereda sus sesgos y limitaciones linguisticas, no evaluados aqui.
- Licencia Apache 2.0: uso comercial permitido en los terminos de la licencia, pero el autor no ofrece garantia ni responsables sobre el comportamiento del modelo modificado.
- El recuento de parametros publicado no esta verificado y no debe usarse para inferir requisitos de VRAM.
- Al ser una modificacion no oficial sobre un modelo publicado recientemente (diciembre de 2026), la documentacion tecnica disponible es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizacion AWQ de referencia: https://huggingface.co/axteam/gemma-4-E4B-it-AWQ-8bit#benchmarks-measured
- GGUF Q4_K_M: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-E4B-it-abliterated-Q4_K_M.gguf
- GGUF Q3_K_M: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-E4B-it-abliterated-Q3_K_M.gguf
- GGUF Q5_K_M: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-E4B-it-abliterated-Q5_K_M.gguf
- GGUF Q6_K: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-E4B-it-abliterated-Q6_K.gguf
- GGUF Q8_0: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-e4b-plumcake-public-Q8_0.gguf
- Proyector multimodal F16: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/resolve/main/gemma-4-E4B-it-abliterated-mmproj-F16.gguf
- Carpeta MLX 4-bit: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/tree/main/gemma-4-E4B-it-abliterated-MLX-4bit
- Carpeta MLX 8-bit: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/tree/main/gemma-4-E4B-it-abliterated-MLX-8bit
- Checksums SHA256: https://huggingface.co/badrivlabs/gemma-4-E4B-it-abliterated/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
