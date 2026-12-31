# balllvin/dory-2.0-SDL-OBLITERATED-GGUF

## Resumen

Dory 2.0 SDL OBLITERATED GGUF es la distribucion cuantizada en formato GGUF de Dory 2.0-4B-OBLITERATED, un modelo de lenguaje de ~4.1 mil millones de parametros desarrollado por balllvin y basado en la arquitectura Nemotron con "Super Dynamic Looping" (SDL). El modelo pertenece a la familia de transformers con bucles (looped transformers): en lugar de fijar un numero constante de pasadas por capa, aplica un numero variable de bucles (1, 2 o 4) token a token, guiado por una sonda binaria compartida (`sdl_trigger_probe.d2sp`) que decide la profundidad de computo en funcion de la dificultad del token.

El problema que aborda es el coste computacional del razonamiento profundo en modelos de razonamiento: mantener 4 bucles fijos en todos los tokens es caro, mientras que reducir la profundidad de forma ingenua corrompe el estado recurrente y el historial de atencion. SDL resuelve esto mediante un backfill exacto de estados ocultos que solo reproduce la porcion diferida en las capas profundas, manteniendo la coherencia del estado recurrente. El autor reporta un 75% de acierto en 8 tareas de BigCodeBench frente al 63% de un modelo con 4 bucles fijos.

El repositorio empaqueta cuatro cuantizaciones GGUF (BF16 ~8 GB, Q8_0 ~4 GB, Q4_K_M ~3 GB, Q4_0 ~2 GB), lo que permite ejecutarlo en hardware de consumo. El tag "abliterated" indica que se han eliminado o reducido las direcciones de rechazo, algo relevante para quien evalue el modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles dinamicos (looped transformer, base Nemotron) con Super Dynamic Looping (SDL) |
| Parametros totales | 4.116.202.816 (~4,1 B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--ctx-size` en el ejemplo de ejecucion del README; el maximo nativo no se detalla) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (Hugging Face la etiqueta como `other`, con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF, mas sonda binaria `sdl_trigger_probe.d2sp` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 4,1 B de parametros derivado de Nemotron y modificado para funcionar como looped transformer: las capas pueden ejecutarse entre 1, 2 y 4 veces por token. El mecanismo SDL anade una sonda de disparo compartida (`sdl_trigger_probe.d2sp`) que decide la profundidad de bucle token a token. Cuando un token requiere mas profundidad que el anterior, el sistema realiza un "backfill" exacto de la porcion diferida en las capas profundas para preservar la continuidad del estado oculto y el historial de atencion. El autor documenta dos variantes, SDL full bidirectional y SDL hybrid.

El autor no detalla en la model card el dataset de entrenamiento, el numero de tokens consumidos ni si hubo RLHF o DPO; estos datos figuran como no disponibles. La model card descarga el numero de parametros de los metadatos del Hub (4.116.202.816) y el modelo base es `balllvin/Dory2.0-4B-OBLITERATED`. Existe tambien un checkpoint cuantizado FITQ SDL y una version en precision completa BF16, ambos referenciados en la documentacion. El repositorio incluye un conjunto de resultados de evaluacion con trazas por tarea en Hugging Face.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo "thinking" (el README menciona "natural thinking enabled" y un cierre con etiquetas think).
- Generacion de codigo, evaluada con BigCodeBench (8 tareas held-out).
- Control de profundidad de computo por token: 1, 2 o 4 bucles, con backfill exacto del estado oculto en transiciones ascendentes.
- Compatibilidad con endpoints (`endpoints_compatible`) y ecosistema llama.cpp mediante `llama-server` con soporte Jinja.
- Ajustes de inferencia documentados: `--reasoning on`, `--flash-attn on`, `--cache-type-k f16`, `--cache-type-v f16` y claves KV `dory2.num_loops`, `dory2.recurrent_kv_cache_mode`.
- Capacidades de "abliteration" (reduccion de rechazos), segun el nombre y los tags del modelo; el alcance exacto no se detalla.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en ingles con razonamiento: el modelo puede resolver tareas de codigo con bucles dinamicos que reducen el coste en tokens rutinarios y lo aumentan en tokens complejos, segun los resultados de BigCodeBench reportados por el autor.
- Chat conversacional con contexto largo: con 32.768 tokens de ventana y cache KV en f16, es adecuado para conversaciones multi-turno y analisis de documentos extensos en ingles.
- Despliegue en hardware de consumo: la cuantizacion Q4_0 (~2 GB) y Q4_K_M (~3 GB) permiten ejecutar el modelo en GPU consumer con llama.cpp, sin depender de infraestructura de datacenter.
- Servicio local detras de una API compatible: `llama-server` expone el modelo como endpoint HTTP, integrable en aplicaciones que necesiten un LLM autoalojado.
- Evaluacion e investigacion del mecanismo SDL: el repositorio incluye la sonda `sdl_trigger_probe.d2sp` y trazas publicadas, utiles para reproducir los experimentos de continuidad de estado oculto.
- Generacion de codigo con control de coste: en pipelines donde se conocen tokens sencillos, el modo SDL permite bajar profundidad en formato y respuesta, reservando los 4 bucles para pasos dificiles.
- Uso en entornos con restricciones de memoria: las cuatro cuantizaciones permiten elegir entre precision y huella de memoria segun la GPU disponible.

## Benchmarks y rendimiento

Los datos siguientes provienen de ejecuciones en BF16 con thinking natural y decodificacion greedy usando la sonda `sdl_trigger_probe.d2sp` incluida, segun el autor.

| Benchmark | SDL full bidirectional | SDL hybrid | 4 loops |
| --- | --- | --- | --- |
| BigCodeBench (8 tareas held-out) | 6/8 (75%) | 6/8 (75%) | 5/8 (63%) |
| Continuidad de estado oculto | 100% match greedy exacto (error de estado 14x menor) | 100% match greedy exacto | Referencia |

Metricas de tokens y bucles:

| Metrica | SDL full bidirectional | SDL hybrid | 4 loops |
| --- | --- | --- | --- |
| Tokens de salida | 25.653 | 25.358 | 21.170 |
| Pasadas efectivas de bucle | 100.428 | 99.288 | 84.680 |
| Tokens de backfill | 48 | 0 | 0 |
| Paradas por bucle repetitivo | 0 | 0 | 0 |

No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Las metricas de BigCodeBench son sobre 8 tareas, una muestra pequena.

## Requisitos de hardware

- VRAM estimada para los pesos: BF16 ~8 GB, Q8_0 ~4 GB, Q4_K_M ~3 GB, Q4_0 ~2 GB (cifras del README del autor).
- A la VRAM de pesos hay que sumar la cache KV: el ejemplo usa `--ctx-size 32768` con cache K y V en f16 y modo unico (`--parallel 1`), lo que incrementa el consumo total en contexto largo.
- GPU consumer: las cuantizaciones Q4 y Q8 caben en GPUs de 8-16 GB (por ejemplo, RTX 3060, 4060, 4080, 4090) segun el contexto y la cantidad de capas descargadas a GPU (`-ngl 999`).
- GPU de datacenter: A100/H100 no son necesarias; el tamano de 4,1 B no las requiere.
- Despliegue: `llama-server` de la rama Dory 2 de llama.cpp, y `dory2 infer` (repositorio github.com/Balllvin/dory2-infer) para inferencia SDL por token.
- Compatible con endpoints; no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El README no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Dory 2.0 SDL OBLITERATED GGUF | ~4,1 B | 32.768 tokens | 75% en 8 tareas BigCodeBench (autor) | OpenMDW-1.1 | GGUF en HF |
| Dory2.0-4B-OBLITERATED (base) | ~4,1 B | no disponible | no disponible | no disponible | HF |
| Modelos de 4 B comparables (por ejemplo, familias Qwen3-4B o Llama 3.2 3B) | ~3-4 B | 32.000-128.000 tokens segun modelo | no disponible en la informacion proporcionada | varian | ampliamente disponibles |

No se dispone de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado solo en ingles, el rendimiento fuera de ese idioma no esta garantizado.
- El riesgo de alucinacion no se evalua en los benchmarks publicados; los resultados se limitan a 8 tareas de codigo y a una prueba de continuidad de estado oculto.
- La muestra de evaluacion es pequena (8 tareas) y los resultados no se comparan con modelos externos.
- El tag "abliterated" implica que el modelo ha reducido sus direcciones de rechazo; puede generar contenido que otros modelos rechazarian, algo a considerar antes de desplegarlo en produccion.
- La licencia OpenMDW-1.1 se etiqueta como `other` en Hugging Face; conviene revisar sus terminos antes de uso comercial.
- El uso de SDL requiere el binario `sdl_trigger_probe.d2sp` junto con los pesos GGUF; no funciona con un servidor llama.cpp estandar sin la rama Dory 2 y las claves KV `dory2.*`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-30; es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/dory-2.0-SDL-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Dataset de resultados de evaluacion SDL: https://huggingface.co/datasets/balllvin/dory-2-sdl-eval-results
- Repositorio dory2-infer: https://github.com/Balllvin/dory2-infer
