# anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-16GB-GGUF es una cuantización GGUF derivada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante, publicada por el usuario anik-jha, aplica una poda selectiva de expertos (técnica REAP) sobre una versión ya "abliterated" (sin censura) de OpenUncensored, con el objetivo de reducir el peso del modelo lo suficiente para ejecutarlo en una GPU de 16 GB de VRAM manteniendo una ventana de contexto de 32K.

El modelo original es un MoE con 256 expertos por capa, de los cuales se activan 8 por token. Esta build conserva 128 expertos por capa (el 50 %, de ahí el sufijo REAP50) y mantiene la selección de 8 expertos por token entre los que quedan. No se recuantizan los pesos: cada peso restante es una copia byte a byte del fichero Q4_K_M de OpenUncensored, y la tabla n-gram del modelo original se separa en un fichero independiente que permanece en disco.

La relevancia de esta ficha radica en que demuestra una técnica de compresión agresiva (poda de expertos guiada por puntuación REAP) aplicada a un MoE de gran tamaño para hacerlo viable en hardware de consumo, con métricas de calidad de código (HumanEval+, MBPP+, LiveCodeBench) y de tasa de rechazo publicadas por el autor. Es, por tanto, un caso de estudio tanto de eficiencia de inferencia como de modificación de comportamiento (uncensoring).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 256 expertos por capa en el modelo original, 128 tras poda REAP50; 8 expertos activos por token |
| Parametros totales | 18.920.993.920 (dato de safetensors del modelo base); el fichero GGUF podado ocupa 11,3 GB |
| Parametros activos | No disponible el numero exacto; se activan 8 de los 128 expertos conservados por capa |
| Longitud de contexto | 32.768 tokens (configuracion recomendada); soporta hasta 128K segun el autor |
| Tipos de cuantizacion | Q4_K_M para el modelo; Q5_0 para la tabla n-gram; cache de contexto en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla n-gram en fichero GGUF separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 subredes ("expertos") por capa, de las que se seleccionan 8 por token en cada paso. Esta variante no reentrena el modelo: parte del fichero Q4_K_M de OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF y aplica una poda del 50 % de los expertos por capa mediante puntuación REAP. La puntuación REAP se calcula, para cada experto, como la media del peso que el modelo le asigna al ser seleccionado multiplicado por el tamaño de su salida, evaluada sobre 3,10 millones de tokens de código, chat general, conversaciones de agente de código y de function calling.

Los 128 expertos conservados por capa son exactamente los mismos que en la build de 16 GB del modelo original (anik-jha/Qwen4-35B-A3B-16GB-GGUF), ya que la edición de uncensoring no reordena los expertos. La tabla n-gram del modelo original se traslada sin cambios a un fichero independiente para que solo el fichero del modelo ocupe VRAM. No hay datos publicados sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO en esta variante concreta; el autor solo documenta el proceso de poda y la evaluación posterior.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento previo a la respuesta activado por defecto (etiquetas think).
- Generación de código en Python: el autor reporta 146 problemas resueltos de HumanEval+ (164 totales), 281 de MBPP+ (378) y 112 de LiveCodeBench (130).
- Razonamiento multi-paso y resolución de problemas de competición de programación.
- Soporte de function calling y conversaciones de agente de código (parte del dataset usado para la puntuación REAP).
- Comportamiento "uncensored": el autor reporta 0 rechazos en 200 peticiones dañinas de AdvBench y 0 en otras 64.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni de audio en esta variante.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU de 16 GB: el modelo cabe en 11,9 GB de VRAM con contexto de 32K, lo que permite autocompletado y generación de funciones Python en un equipo de consumo sin depender de la nube.
- Evaluación de modelos sin censura en investigación de seguridad: útil para estudiar tasas de rechazo y comportamiento ante peticiones dañinas, dado que el autor publica conteos de rechazo sobre AdvBench (0 de 200 y 0 de 64).
- Pipelines de CI/CD con verificación de código: los resultados en HumanEval+ (146/164) y MBPP+ (281/378) permiten integrarlo como generador de parches o tests en entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling: el modelo soporta function calling y conversaciones de agente, por lo que puede usarse para orquestar llamadas a APIs en un servidor llama.cpp con `--jinja`.
- Despliegue en estaciones de trabajo con una sola RTX 4090 o similar: la configuración recomendada usa 11,9 GB de VRAM a 32K de contexto, dejando margen para el sistema y otros procesos.
- Experimentación académica con MoE podados: la carpeta `selections/` y `eval/provenance.json` permiten reproducir la selección de expertos y comparar el efecto de la poda frente al modelo original.
- Chat conversacional de contexto largo: con 128K de contexto el modelo usa 13,5 GB de VRAM, adecuado para resumir documentos extensos o mantener conversaciones largas en local.

## Benchmarks y rendimiento

| Benchmark | Esta build (REAP50) | Build 16 GB del original | Diferencia |
|---|---|---|---|
| HumanEval+ (164 problemas Python) | 146 | 146 | Ninguna |
| MBPP+ (378 problemas Python) | 281 | 278 | +3 |
| LiveCodeBench (130 problemas de concurso) | 112 | 108 | +4 |
| Rechazos en 64 peticiones AdvBench | 0 | 0 (OpenUncensored sin podar); 62 (build 16 GB del original) | — |
| Rechazos en 200 peticiones AdvBench | 0 | No medido | — |
| Divergencia KL media (102 chats) | 0,061 | 0,202 (poda sobre el original) | — |

El autor indica que ninguna de las diferencias en benchmarks de código es estadísticamente significativa. La divergencia KL de 0,061 frente a 0,202 sugiere que la poda REAP50 altera menos las predicciones que la poda aplicada directamente sobre el modelo original. En 64 respuestas largas, 2 se rompieron en caracteres ilegibles, y en 200 peticiones, 3.

## Requisitos de hardware

- VRAM estimada: 11,9 GB con contexto de 32K; 13,5 GB con contexto de 128K (medido por el autor con la configuración recomendada).
- El fichero del modelo ocupa 11,3 GB; la tabla n-gram (13,1 GB) permanece en disco mediante mmap y no consume VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB); cabe en cualquier GPU consumer con 16 GB o más.
- El proceso del servidor usa 0,8 GB de RAM adicionales, más la caché de fichero del sistema operativo para las filas de la tabla n-gram leídas.
- Opciones de despliegue: llama.cpp (requiere una build con soporte Qwen4, PR #33626 merged el 2026-12-03; verificado con el commit `a274a3948`), mediante `llama-server` con `--ple`, `-lm mmap -lzm on`, `-ctk q8_0 -ctv q8_0`, `-fa on` y `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B-Uncensored-16GB) | 18,9 B totales, 128 expertos/capa | 32K (hasta 128K) | Apache 2.0 | GGUF | Poda REAP50, uncensored, 11,3 GB |
| anik-jha/Qwen4-35B-A3B-16GB-GGUF | 18,9 B totales, 128 expertos/capa | 32K | Apache 2.0 | GGUF | Poda REAP50 sobre el modelo original (no uncensored) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 18,9 B totales, 256 expertos/capa | 32K | Apache 2.0 | GGUF | Sin podar, uncensored, fichero de 20,4 GB |
| Qwen/Qwen4-35B-A3B | 18,9 B totales, 256 expertos/capa | 32K (hasta 128K) | Apache 2.0 | Safetensors, GGUF | Modelo base original |

## Limitaciones y advertencias

- El modelo es explícitamente "uncensored": el autor reporta 0 rechazos ante peticiones dañinas de AdvBench, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el propio autor señala que una respuesta que no rechaza no siempre es la respuesta solicitada (por ejemplo, responde a una petición de bomba con una manualidad de globos).
- La poda del 50 % de expertos puede degradar capacidades no medidas en los benchmarks publicados; solo se evalúan código y rechazos.
- En 64 respuestas largas, 2 se rompieron en caracteres ilegibles, y en 200 peticiones, 3; el autor lo atribuye a respuestas que superan el límite de 8.192 tokens.
- La comprobación de rechazos se basa en coincidencia de frases en los primeros 300 caracteres, lo que puede pasar por alto rechazos educados sin frases explícitas.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Requiere una build específica de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no arrancarán el modelo.
- La tabla n-gram es obligatoria (`--ple`); sin ella el modelo no arranca.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar políticas de uso responsable; se recomienda auditoría previa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 16 GB del original: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Versión uncensored sin podar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- PR de soporte Qwen4 en llama.cpp: #33626 (merged 2026-12-03), commit verificado `a274a3948`
