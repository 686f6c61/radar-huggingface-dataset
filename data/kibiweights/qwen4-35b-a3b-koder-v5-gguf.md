# KibiWeights/Qwen4-35B-A3B-Koder-v5-GGUF

## Resumen

Koder v5 (publicado como build de release v1) es un fine-tune de Qwen4-35B-A3B orientado a generacion y edicion de codigo en local, distribuido en formato GGUF por KibiWeights. El modelo base es un transformer con arquitectura Mixture-of-Experts de 35.896.231.808 parametros totales, del que este derivado hereda los pesos de los expertos enrutados de la build GSQ-RCO de ISTA-DASLab y anade actualizaciones de fine-tuning sobre 220 proyecciones.

El objetivo declarado del post-entrenamiento es reducir la longitud de las secuencias de razonamiento en tareas de programacion: segun la evaluacion del autor, Koder genera un 33,2% menos de tokens de salida que el modelo base en un conjunto emparejado de 407 tareas, con una diferencia de tasa de acierto de -1,47 puntos porcentuales (intervalo bootstrap del 95%: -5,41 a +2,21).

Su relevancia practica esta en el empaquetado: builds GGUF de 16,04 a 22,16 GB que, combinados con una tabla de embeddings por capa en BF16 de 40,96 GB, permiten ejecutar un MoE de ~35,9B en hardware de consumo o de gama profesional con llama.cpp y soporte `--ple`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4-35B-A3B); routers, expertos enrutados, tabla de embeddings y draft head congelados durante el fine-tuning |
| Parametros totales | 35.896.231.808 |
| Parametros activos | No disponible (el identificador del modelo base indica A3B, pero la cifra exacta de parametros activos no se publica en la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | GSQ-RCO-IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M (builds GGUF); KV cache Q8_0 en la evaluacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere tabla de embeddings por capa BF16 en GGUF separada (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen4-35B-A3B, un transformer con mezcla de expertos. KibiWeights modifico 220 proyecciones, fusiono las actualizaciones y cuantizo el resultado; los routers, los expertos enrutados, la tabla de embeddings y el draft head permanecieron congelados. La build compacta GSQ-RCO conserva los pesos de los expertos enrutados de la cuantizacion de ISTA-DASLab, y los GGUF publicados omiten la tabla de embeddings, que se descarga por separado en BF16 (40,96 GB, compartida entre builds). El identificador `v5` del nombre de fichero corresponde a la build de entrenamiento usada para el release v1.

El entrenamiento consistio en un merge final que combina actualizaciones de dos rondas de fine-tuning on-policy sobre soluciones que pasaron comprobaciones de ejecucion (65% del merge) y una etapa previa de codigo y edicion (35%). Para algunos problemas de concurso, la seleccion se baso unicamente en los casos de ejemplo publicos, y el efecto de esa limitacion sobre el rendimiento en tests ocultos no se ha medido. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo y edicion de codigo en tareas de programacion, con modo de razonamiento configurable (la evaluacion usa "high reasoning effort").
- Razonamiento orientado a reducir tokens de salida: -33,2% de tokens frente al modelo base en el conjunto emparejado de 407 tareas.
- Soporte de chat conversacional mediante plantilla Jinja (`--jinja` en llama-server).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multilingue: no disponible.
- Tool calling, uso de agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede ejecutarse en una estacion de trabajo con llama-server y un unico slot (`-np 1`), gestionando peticiones de generacion y edicion de codigo sin salida a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Edicion de codigo en repositorios con ventanas de 8K tokens: el ejemplo oficial usa `-c 8192`, suficiente para parchear ficheros individuales y contextos de funcion o modulo; el autor recomienda revisar los parches generados y ejecutar tests en un workspace aislado.
- Generacion de soluciones para problemas de programacion competitiva: el fine-tuning se hizo sobre soluciones que pasaron comprobaciones de ejecucion, y la evaluacion incluye LiveCodeBench y Aider Polyglot, por lo que el modelo esta ajustado a ese tipo de tareas.
- Automatizacion de tareas de refactorizacion acotadas: al reducir la longitud de las secuencias de razonamiento, el modelo es adecuado para pipelines donde el coste por token de salida importa y las tareas son de alcance limitado.
- Despliegue en hardware con VRAM limitada: las builds IQ3_XXS (16,04 GB) e IQ3_S (16,27 GB) permiten servir el modelo descargando parte de la tabla de embeddings a CPU (`-ot "per_layer_token_embd=CPU"`), lo que hace viable la inferencia en GPUs de consumo de gama alta.
- Evaluacion comparativa de derivados de Qwen4: el autor publica CSV de resultados y protocolo de evaluacion, lo que permite reproducir la comparativa Koder/Swift/base con las mismas tareas y ajustes de generacion.

## Benchmarks y rendimiento

Resultados publicados por el autor con la build GSQ-RCO IQ3_XXS (405 tareas con respuesta valida en las tres builds):

| Suite | Koder | Swift | Base |
|---|---:|---:|---:|
| HumanEval+ | 147/164 | 148/164 | 145/164 |
| BigCodeBench-Hard | 39/148 | 37/148 | 36/148 |
| Aider Polyglot | 23/59 | 23/59 | 25/59 |
| LiveCodeBench | 17/34 | 22/34 | 25/34 |
| **Total aprobadas** | **226/405** | **230/405** | **231/405** |
| Tokens de salida | 514.187 | 522.981 | 780.613 |

Comparacion emparejada con el modelo base (407 tareas, excluyendo Swift): Koder genero 536.989 tokens frente a 803.614 del base (-33,2%) y aprobo 226 tareas frente a 232; diferencia de tasa de acierto de -1,47 puntos porcentuales (IC bootstrap 95%: -5,41 a +2,21).

Ajustes de ejecucion de la evaluacion: RTX PRO 6000 Blackwell, llama-server 4fd7910, PLE en BF16, KV cache Q8_0, high reasoning effort, limite de 16.384 tokens de salida, temperature 0.6, top-p 0.95, top-k 20, seed 42. Cada build se ejecuto una vez por prompt sobre 417 tareas, con ocho timeouts por build; el grader v2.1 incluye tests ocultos de LiveCodeBench. Los recuentos incluyen razonamiento y no miden latencia.

## Requisitos de hardware

- VRAM/almacenamiento del modelo: GSQ-RCO-IQ3_XXS 16,04 GB; IQ3_S 16,27 GB; IQ4_XS 19,74 GB; Q4_K_M 22,16 GB. La tabla de embeddings BF16 anade 40,96 GB, con un total en disco de 57,00 a 63,12 GB segun build.
- La tabla de embeddings puede descargarse a CPU con `-ot "per_layer_token_embd=CPU"`, lo que reduce la VRAM necesaria a la del modelo cuantizado mas la cache KV.
- GPU de referencia en la evaluacion: RTX PRO 6000 Blackwell. GPU recomendadas para el resto de escenarios: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; las builds IQ3_XXS e IQ3_S (16,04 y 16,27 GB) son las unicas con tamano compatible con GPUs de 24 GB si la tabla de embeddings se descarga a CPU, pero no hay datos publicados de rendimiento en ese hardware.
- Opciones de despliegue: llama.cpp (llama-server con soporte `--ple` y `--jinja`); vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la evaluacion no mide latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (405 tareas) | Tokens de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Koder v5 (GSQ-RCO IQ3_XXS) | 35,9B (MoE) | No disponible | 226/405 | 514.187 | Apache 2.0 | GGUF en Hugging Face |
| Swift-Qwen4-35B-A3B (GSQ-RCO) | 35,9B (MoE) | No disponible | 230/405 | 522.981 | No disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35,9B (MoE) | No disponible | 231/405 | 780.613 | Apache 2.0 | Pesos en Hugging Face |

Koder y Swift son builds cuantizadas del mismo modelo base; la diferencia principal frente al base es la reduccion de tokens de salida, no el numero de tareas aprobadas.

## Limitaciones y advertencias

- El modelo aprueba menos tareas que el base (226 frente a 231 en el conjunto de 405; 226 frente a 232 en el emparejado de 407), con una diferencia de tasa de acierto de -1,47 puntos porcentuales cuyo intervalo de confianza incluye el cero.
- La caida mas marcada se da en LiveCodeBench (17/34 frente a 25/34 del base), por lo que no es recomendable para problemas de concurso con tests ocultos exigentes.
- La seleccion de datos de entrenamiento se baso en parte en casos de ejemplo publicos, y el efecto sobre tests ocultos no se ha medido.
- Es posible que haya exposicion previa a tareas individuales de los benchmarks; los recuentos incluyen tokens de razonamiento y no miden latencia.
- La evaluacion se hizo con una sola ejecucion por prompt, ocho timeouts por build y la build IQ3_XXS; no hay datos publicados para IQ3_S, IQ4_XS ni Q4_K_M.
- Los GGUF omiten la tabla de embeddings: sin descargar la tabla BF16 de 40,96 GB y usar un llama-server con soporte `--ple`, el modelo no funciona.
- El autor recomienda revisar los parches generados y ejecutar tests en un workspace aislado; no hay garantia de correccion del codigo producido.
- Sesgos conocidos, idiomas soportados y restricciones adicionales de licencia: no disponible. La licencia Apache 2.0 permite uso comercial, pero el modelo es un derivado independiente de Qwen y conserva pesos de expertos de la cuantizacion de ISTA-DASLab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KibiWeights/Qwen4-35B-A3B-Koder-v5-GGUF
- Ficheros del repositorio: https://huggingface.co/KibiWeights/Qwen4-35B-A3B-Koder-v5-GGUF/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Builds alternativas (HighPrec): https://huggingface.co/killian1024/Qwen4-35B-A3B-Koder-v5-HighPrec-GGUF
- Cuantizacion GSQ-RCO y tabla de embeddings: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Modelo comparable Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Informe tecnico: https://kibiweights.com/koder.html
- Protocolo de evaluacion: https://kibiweights.com/koder.html#breakdown
- CSV de comparativa a tres modelos: https://kibiweights.com/comparison.csv
- CSV de comparativa emparejada: https://kibiweights.com/results.csv
- Imagen comparativa de tokens y aciertos: https://kibiweights.com/koder-comparison.png
- Imagen de Aider Polyglot: https://kibiweights.com/koder-aider.png
- Portada: https://kibiweights.com/koder-cover.png
