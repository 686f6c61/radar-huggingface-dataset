# BEG19/Qwen3.5-4B-TR-Math-LoRA-GGUF

## Resumen

Qwen3.5-4B-TR-Math-LoRA-GGUF es la version cuantizada en formato GGUF del modelo BEG19/Qwen3.5-4B-TR-Math-LoRA, un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B orientado a la resolucion de problemas matematicos en turco. Lo desarrolla el usuario BEG19 y esta pensado para su ejecucion en llama.cpp y en runtimes moviles basados en llama.cpp, como llama.rn. El repositorio incluye seis cuantizaciones del modelo de lenguaje (de Q8_0 a IQ1_M) y un proyector visual independiente que anade entrada de imagen.

El modelo resuelve el problema de disponer de un asistente matematico en turco que pueda ejecutarse en hardware modesto, incluidos telefonos. Con 4.205.751.296 parametros totales y una arquitectura hibrida `qwen35` (24 capas Gated DeltaNet mas 8 capas de atencion completa), el ajuste LoRA mejora la precision del modelo base en el test GSM8K-TR v0.2 del 77,7 % al 84,1 %, una diferencia de +6,5 puntos con McNemar p = 4,6·10⁻⁹.

La relevancia actual reside en que combina un ajuste especializado en matematicas turcas con un empaquetado GGUF listo para produccion movil, incluida una matriz de importancia (imatrix) calculada exclusivamente sobre datos de entrenamiento y una plantilla de chat fijada al modo sin razonamiento (non-thinking), que es el unico modo en el que el modelo fue entrenado y evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35` (llama.cpp): 32 capas, 24 Gated DeltaNet + 8 de atencion completa |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite de generacion observado: 4.096 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q2_K, IQ1_M (mas mmproj Q8_0 para vision) |
| Idiomas soportados | Turco (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA (λ = 1,0, fusionado en bf16) sobre el dataset BEG19/GSM8K-TR-Math-SFT, un conjunto de problemas matematicos en turco derivado de GSM8K. La arquitectura subyacente es hibrida: de las 32 capas, 24 usan Gated DeltaNet (un mecanismo de estado recurrente lineal) y 8 emplean atencion completa, lo que reduce el coste computacional en secuencias largas. El vocabulario es de 248.320 tokens, con una matriz de embeddings de aproximadamente 636 millones de parametros (cerca del 15 % del modelo) compartida con la capa de salida.

La conversion a GGUF se realizo con llama.cpp v1.1.0 (commit 171527522610996f5f0acf12334e185156ca8f44). Q8_0 se genero directamente desde los pesos bf16 con `--no-mtp`; el resto de cuantizaciones se produjeron con `llama-quantize` a partir de un GGUF BF16 intermedio, usando una imatrix calculada sobre 320 ejemplos aleatorios del conjunto de entrenamiento (146.130 tokens, 285 fragmentos de 512 tokens, semilla 0), sin incluir preguntas de desarrollo ni de test. El modelo de lenguaje contiene 378 tensores, de los cuales 177 son parametros F32 (normas y parametros SSM). La plantilla de chat de todos los ficheros esta fijada al modo sin razonamiento, incluso si el runtime envia `enable_thinking=true`. El proyector visual se construyo desde el codificador de vision del mismo modelo fusionado y no recibio el ajuste LoRA, por lo que esas capas coinciden con el Qwen3.5-4B base.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos en turco, con salida en formato `\boxed{}`.
- Razonamiento matematico de varios pasos (problemas tipo GSM8K).
- Entrada de imagen mediante el fichero `mmproj-Qwen3.5-4B-TR-Math-LoRA-Q8_0.gguf` (lectura de problemas en fotografias).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en llama.cpp y runtimes moviles basados en llama.cpp (llama.rn).
- Modo sin razonamiento forzado por plantilla; no se entreno ni evaluo en modo thinking.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Otras capacidades multilingues: no disponibles (solo turco declarado).

## Casos de uso

- Aplicacion movil de matematicas en turco: el fichero Q4_K_M (2,74 GB) cabe en telefonos con RAM limitada y se integra en llama.rn; la model card indica que la app EGAL Android descarga Q8_0 y el modulo visual desde este repositorio en el primer arranque.
- Correccion de deberes con foto: combinando el modelo de lenguaje con el proyector visual Q8_0 (0,37 GB) se puede leer un problema impreso o manuscrito en una imagen y resolverlo paso a paso.
- Tutoria educativa offline: al ejecutarse localmente con llama.cpp no requiere conexion, lo que resulta adecuado para entornos escolares con conectividad limitada.
- Generacion de ejercicios y soluciones en turco: el modelo produce soluciones detalladas con resultado final en `\boxed{}`, utiles para bancos de problemas y materiales didacticos.
- Evaluacion automatizada de respuestas matematicas: se puede usar como referencia para comparar soluciones de alumnos o de otros modelos, extrayendo el contenido de `\boxed{}`.
- Prototipado en portatiles sin GPU dedicada: las cuantizaciones Q5_K_M (3,09 GB) y Q4_K_M (2,74 GB) permiten inferencia en CPU con llama.cpp manteniendo la precision del dev set (48/60 y 52/60 respectivamente, frente a 47/60 de Q8_0).
- Despliegue en servidores modestos con vLLM: el modelo base bf16 se midio con vLLM, de modo que la variante sin cuantizar es viable en infraestructura con GPU de gama media.

## Benchmarks y rendimiento

Resultados medidos por el autor. El test GSM8K-TR v0.2 (1.316 preguntas) solo se evaluo con el modelo bf16 en vLLM; los ficheros GGUF solo se comprobaron en el conjunto de desarrollo (60 preguntas, greedy, `max_tokens` 4096, llama.cpp Metal en Mac).

| Modelo / fichero | Conjunto | Precision | Notas |
|---|---|---|---|
| Qwen3.5-4B base (bf16) | GSM8K-TR v0.2 test | 77,7 % | Referencia |
| LoRA (bf16, vLLM) | GSM8K-TR v0.2 test | 84,1 % | +6,5 puntos (IC 95 % +4,3 a +8,6; McNemar p = 4,6·10⁻⁹) |
| bf16 (vLLM, Colab) | Dev, 60 preguntas | 49/60 | 384 tokens de media |
| Q8_0 | Dev, 60 preguntas | 47/60 | 0 truncados, 0 sin `\boxed{}`, 390 tokens de media |
| Q6_K | Dev, 60 preguntas | 47/60 | 2 aciertos exclusivos frente a Q8_0 |
| Q5_K_M | Dev, 60 preguntas | 48/60 | Mismo nivel que Q8_0 |
| Q4_K_M | Dev, 60 preguntas | 52/60 | Mismo nivel que Q8_0 (diferencia atribuida a azar) |
| Q2_K | Dev, 60 preguntas | 38/60 | Perdida clara: aumentan los errores de calculo |
| IQ1_M | Dev, primeras 20 preguntas | 0/20 | Inutilizable: bucles hasta el limite de 4.096 tokens |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q8_0 4,48 GB; Q6_K 3,46 GB; Q5_K_M 3,09 GB; Q4_K_M 2,74 GB; Q2_K 1,97 GB; IQ1_M 1,51 GB; proyector visual 0,37 GB.
- GPU recomendadas: no especificadas por el autor; las mediciones se hicieron con llama.cpp Metal en un Mac. Para el modelo bf16 con vLLM se uso una instancia de Colab (GPU no detallada).
- Cabe en GPU de consumo: si, en tarjetas con al menos 3-5 GB de VRAM libre para las cuantizaciones Q4_K_M a Q8_0; el autor recomienda Q4_K_M para telefonos con poca RAM.
- Opciones de despliegue: llama.cpp, llama.rn y otros runtimes basados en llama.cpp; vLLM para el modelo bf16; Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste, la generacion media en el dev set fue de 384-390 tokens por respuesta con `max_tokens` 4096.
- Nota: las cuantizaciones bajas son mayores de lo que sugiere su bitrate porque el embedding de 248.320 tokens se mantiene en Q5_K/Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-TR-Math-LoRA-GGUF (este) | 4,2 B | No disponible | Matematicas en turco, GGUF movil | Apache 2.0 | Hugging Face, 2.297 descargas |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | Proposito general | No disponible | Hugging Face |
| BEG19/Qwen3.5-4B-TR-Math-LoRA (bf16) | 4,2 B | No disponible | Matematicas en turco, pesos completos | Apache 2.0 | Hugging Face |
| Otras alternativas de matematicas en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa de rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte de turco; su rendimiento en castellano u otros idiomas no se ha evaluado.
- La plantilla de chat esta fijada al modo sin razonamiento; enviar `enable_thinking=true` no activa el modo thinking, que no fue entrenado ni evaluado.
- IQ1_M es inutilizable en la practica (0/20 en dev, respuestas en bucle hasta 4.096 tokens); Q2_K degrada claramente la precision (38/60 frente a 47/60 de Q8_0).
- La precision de los ficheros GGUF solo se midio en el conjunto de desarrollo (60 preguntas); no hay resultados en el test de 1.316 preguntas para las cuantizaciones.
- El proyector visual solo se probo con el fichero Q8_0; con el resto de cuantizaciones del modelo de lenguaje no esta verificado.
- El ajuste LoRA no se aplico a las capas visuales, que son identicas a las del Qwen3.5-4B base.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un ajuste sobre GSM8K, el dominio esta acotado a problemas matematicos de nivel escolar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B, no detalladas en la informacion disponible.
- El repositorio ocupa 17,6 GB e incluye todas las cuantizaciones; en produccion conviene descargar solo el fichero necesario y verificar su sha256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA-GGUF
- Modelo base (bf16 fusionado): https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA
- Dataset de ajuste: https://huggingface.co/datasets/BEG19/GSM8K-TR-Math-SFT
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
