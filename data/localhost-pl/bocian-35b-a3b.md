# localhost-pl/Bocian-35B-A3B

## Resumen

Bocian-35B-A3B es un ajuste fino (finetune) de Qwen/Qwen4-35B-A3B orientado al idioma polaco y al uso de herramientas (tool calling), desarrollado por el usuario localhost-pl. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano. El modelo esta especializado en tareas de agente y function calling en polaco e ingles.

La version actual, Bocian S 1.02 (publicada el 29 de diciembre de 2026), corrige los escalados de pesos de algunos expertos para que las exportaciones a GGUF y MLX se comporten igual que el modelo servido en SGLang, e incorpora una nueva cabeza MTP (multi-token prediction) entrenada sobre el propio modelo. Segun el autor, esto eleva la velocidad de generacion en llama.cpp sobre Mac de unos 48 a unos 62 tokens por segundo.

Es relevante porque combina un modelo base de ultima generacion con un ajuste especifico para polaco y agentes, y se distribuye en cuatro formatos (NVFP4/safetensors, Basalt, GGUF y MLX) que cubren desde servidores con GPU Blackwell hasta Macs con Apple Silicon. El repositorio principal pesa 90,4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de SGLang con `--context-length 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A4) en el repositorio principal; exportaciones en GGUF (expertos IQ3_S, capas densas NVFP4), MLX y Basalt |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El ajuste fino se ha realizado directamente en formato NVFP4 (W4A4), es decir, con pesos y activaciones de 4 bits, que es el formato en el que el modelo fue entrenado segun la model card. Esto implica que el repositorio principal contiene pesos ya cuantizados en precision de 4 bits, lo que explica el tamano del repositorio (90,4 GB).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; estos datos figuran como no disponibles. Como innovacion tecnica destacable, la version 1.02 incorpora una cabeza MTP (multi-token prediction) entrenada especificamente sobre Bocian, que predice tokens futuros para acelerar la decodificacion: en llama.cpp sobre Mac, la velocidad pasa de aproximadamente 48 a 62 tokens por segundo. Ademas, se han equilibrado las escalas de pesos de algunos expertos para que las exportaciones a GGUF y MLX mantengan el mismo comportamiento que el modelo servido en SGLang.

## Capacidades

- Generacion de texto en polaco e ingles, con especial enfasis en polaco.
- Razonamiento y modo de pensamiento (thinking mode), con parser de razonamiento `qwen4` en SGLang; la model card menciona etiquetas think.
- Tool calling y function calling, con parser `qwen4` para herramientas.
- Uso en agentes y razonamiento multi-paso: el modelo se evalua en el benchmark de agentes tau2-bench en su version polaca.
- Capacidades de evaluacion academica y conocimiento general en polaco, reflejadas en los tests de la model card (Open PL LLM Leaderboard, LLMzSzL, Matura).
- Decodificacion acelerada mediante cabeza MTP propia.
- API compatible con OpenAI en todos los formatos distribuidos (SGLang, Basalt, llama.cpp, LM Studio, MLX).
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada en polaco: el modelo soporta conversaciones multi-turno con una ventana de 32.768 tokens y esta ajustado especificamente para polaco, lo que permite atender consultas de usuarios polacos con mayor calidad y velocidad que un modelo multilingue generico.
- Agentes que invocan herramientas: gracias al soporte de tool calling y al resultado de 0,747 (con pensamiento, media de 3 dominios) en tau2-bench PL, es adequado para asistentes que consultan APIs, bases de datos o sistemas externos.
- Automatizacion de tareas dentro de aplicaciones: la API compatible con OpenAI y el formato GGUF permiten integrar el modelo en aplicaciones de escritorio (LM Studio) o en pipelines backend sin cambios en el codigo cliente.
- Razonamiento en entorno de servidor con GPU Blackwell: el formato NVFP4 con SGLang permite desplegar el modelo en servidores con RTX PRO 4500 de 32 GB o RTX PRO 6000, con el parser de herramientas y razonamiento configurado.
- Ejecucion local en Mac: las exportaciones GGUF y MLX, diferentes del formato principal, permiten ejecutar el modelo en Macs con Apple Silicon con 24 GB o mas de memoria, util para desarrollo local y prototipado.
- Generacion de contenido y respuesta a examenes en polaco: el resultado de 95,76 en Matura y 64,47 en LLMzSzL muestran rendimiento solido en tareas academicas y de evaluacion lingüistica en polaco.
- Extraccion y estructuracion de informacion con function calling en ingles: el modelo base es Qwen4 y el ajuste mantiene soporte para ingles, por lo que puede usarse en pipelines de procesamiento de documentos con herramientas externas.

## Benchmarks y rendimiento

La model card publica resultados de la version 1.01 y 1.02 obtenidos con el mismo conjunto de pruebas:

| Test | 1.01 | 1.02 |
|---|---|---|
| Open PL LLM Leaderboard | 68,46 | 68,38 |
| LLMzSzL | 64,03 | 64,47 |
| tau2-bench PL (con pensamiento, media de 3 dominios) | 0,640 | 0,747 |
| Matura | 95,49 | 95,76 |

Los resultados son muy estables entre versiones, con una mejora notable en tau2-bench PL. No se han publicado datos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en servidor NVIDIA: el repositorio principal (NVFP4, safetensors) esta pensado para GPU NVIDIA Blackwell con al menos 32 GB de VRAM, probado sobre RTX PRO 4500 32 GB y RTX PRO 6000.
- Inferencia en equipo con RTX 50xx o RTX PRO (Blackwell): existe una build Basalt en un formato `.basalt` con servidor propio.
- Inferencia en Mac con Apple Silicon: las builds GGUF y MLX requieren al menos 24 GB de memoria unificada, segun la model card.
- Otras GPU (incluyendo NVIDIA anteriores y AMD) o CPU: la build GGUF con llama.cpp, LM Studio o PolyStrata cubre estos casos.
- Opciones de despliegue: SGLang (`sglang.launch_server` con `--tool-call-parser qwen4` y `--reasoning-parser qwen4`), Basalt, llama.cpp (`llama-server`), LM Studio, MLX, PolyStrata.
- Latencia y throughput: segun el autor, en llama.cpp sobre Mac se pasa de aproximadamente 48 a 62 tokens por segundo con la cabeza MTP de la version 1.02.
- No se han publicado requisitos de VRAM para pesos FP16/BF16 ni tasas de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Bocian-35B-A3B (localhost-pl) | 35B totales / ~3B activos (MoE) | 32.768 | Apache 2.0 | NVFP4/safetensors, Basalt, GGUF, MLX | 837 descargas, 16 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo base) | safetensors | Modelo base publico en Hugging Face |
| Otros ajustes polacos de Qwen4 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La model card no incluye una comparativa formal con otras alternativas polacas; los datos sobre modelos similares figuran como no disponibles.

## Limitaciones y advertencias

- Sesgos e idiomas: el ajuste esta orientado a polaco e ingles; para otros idiomas no hay garantias de calidad.
- Riesgo de alucinacion: no se reportan estudios especificos de alucinacion en la model card; como modelo de lenguaje generativo, existe el riesgo habitual de inventar informacion.
- Dependencia de hardware: el formato principal (NVFP4) esta pensado para GPU NVIDIA Blackwell; en otros equipos hay que recurrir a builds GGUF, MLX o Basalt, con posibles diferencias de rendimiento.
- La version 1.02 corrige el escalado de pesos de algunos expertos para que los exports se comporten como SGLang; no se mencionan incidentes previos en produccion, pero las versiones anteriores (`v1.01`, `v1.0`) pueden presentar comportamientos diferentes en exportaciones.
- El tamano del repositorio (90,4 GB) puede ser elevado para entornos con almacenamiento limitado; las builds alternativas (Basalt, GGUF, MLX) estan en repositorios separados.
- Uso comercial: la licencia Apache 2.0 lo permite, aunque la model card no aclara restricciones adicionales heredadas del modelo base.
- La model card no detalla el dataset ni los procedimientos de evaluacion de seguridad; no se dispone de datos sobre sesgos medidos.

## Enlaces

- Repositorio principal (NVFP4, safetensors): https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Build Basalt para RTX 50xx / RTX PRO: https://huggingface.co/localhost-pl/Bocian-35B-A3B-Basalt
- Build GGUF para Mac, PC y CPU: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Build MLX para Apple Silicon: https://huggingface.co/localhost-pl/Bocian-35B-A3B-MLX
- Repositorio del proyecto Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
