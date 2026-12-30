# flintglass/Gemma-4-E4B-PrismC-GGUF

## Resumen
`flintglass/Gemma-4-E4B-PrismC-GGUF` es la version cuantizada en formato GGUF (Q4_K_M) del ajuste fino `flintglass/Gemma-4-E4B-PrismC`, un especialista en programacion de sistemas en C17 derivado de `google/gemma-4-e4b-it`. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. El modelo resuelve tareas de generacion de codigo C17 estricto, compilable sin avisos con GCC y verificable con el sanitizador de comportamiento indefinido (UBSan).

El ajuste se realizo sobre `flintglass/PrismC-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` y validado en vivo con `gcc -std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`. Segun la model card, el modelo base (sin ajustar) obtenia un 8.95% de Pass@1 en el conjunto de pruebas `hard_test` (n=313), y tras el ajuste alcanza el 24.60%, con una tasa de compilacion sin avisos del 68%. La relevancia del modelo esta en que un modelo de ~7.46 mil millones de parametros totales se acerca en tareas de C17 verificado a modelos mucho mas grandes como Qwen3.8-27B, manteniendo un tamaño de fichero de 4.94 GB desplegable en hardware de consumo.

La model card no menciona explicitamente la arquitectura ni la longitud de contexto nativa del modelo base; el unico dato de contexto indicado es el uso de `-c 8192` en el ejemplo de arranque con `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de `google/gemma-4-e4b-it`, adaptador PEFT LoRA y fusion/cuantizacion; arquitectura del base no especificada en la informacion) |
| Parametros totales | 7.463.013.674 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE; se trata del Gemma E4B base) |
| Longitud de contexto | no disponible (el ejemplo de arranque con `llama-server` usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M en los ficheros publicados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-E4B-PrismC-Q4_K_M.gguf`, 4.94 GB) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante un adaptador PEFT LoRA publicado por separado en `flintglass/Gemma-4-E4B-PrismC`. El conjunto de entrenamiento es `flintglass/PrismC-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` y validado en ejecucion con GCC 17 en modo C17 estricto y UBSan. La validacion se realizo con `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`, y la seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion (`best_epoch=2`).

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se empleo RLHF o DPO. La innovacion tecnica destacable es el proceso de verificacion en compilacion y ejecucion: todas las soluciones candidatas se compilan y ejecutan en vivo con GCC, lo que permite filtrar soluciones que compilan con avisos o incurren en comportamiento indefinido. Ademas, el ajuste reduce la longitud media de salida de 1726.1 a 1092.3 tokens (-36.7%), lo que se traduce en respuestas mas concisas.

## Capacidades
- Generacion de codigo C17 con foco en codigo compilable sin avisos bajo `-Wall -Wextra -Werror -Wshadow`.
- Programacion de sistemas: algoritmos de biblioteca estandar, estructuras de datos y utilidades de sistema en C puro.
- Cumplimiento de reglas estrictas de compilacion (warnings como errores) y buenas practicas de memoria y desbordamiento.
- Generacion de codigo resistente a comportamiento indefinido (verificado con UBSan).
- Conversacion multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con `endpoints_compatible` segun los tags del Hub.
- Capacidades generales heredadas del modelo base (`google/gemma-4-e4b-it`), no documentadas en detalle en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso
- Generacion de funciones C17 en entornos con `-Werror`: el modelo puede producir funciones completas de biblioteca estandar que compilan sin avisos, util en pipelines de CI que tratan los warnings de GCC como errores.
- Revision y correccion de codigo C17 en bloques pequenos: dado su rendimiento en pruebas visible/hidden (46.3% / 24.6% de Pass), puede usarse como asistente para proponer correcciones en fragmentos aislados antes de pasar una suite de pruebas unitarias.
- Educacion y ejemplos de codigo de sistemas: util como generador de ejemplos didacticos de C estandar con sanitizacion, ya que las respuestas son mas cortas (media de 1092.3 tokens) y verificables.
- Despliegue local en equipos modestos: al ser un fichero GGUF Q4_K_M de 4.94 GB, se puede ejecutar con `llama.cpp` u Ollama en estaciones de trabajo sin GPU dedicada o con GPUs de consumo.
- Prototipado rapido de utilidades C17: util para esbozar funciones de cadenas, arrays, listas enlazadas o algoritmos clasicos sin dependencias externas.
- Generacion de soluciones para evaluaciones tecnicas de C: con un Pass@1 del 24.60% en el conjunto `hard_test`, es una referencia para comparar bases frente a modelos ajustados en tareas de compilacion estricta.
- Benchmarking comparativo de modelos en compilacion C17: el propio autor propone el modelo como linea base ligera frente a modelos mas grandes (DeepSeek-V3.2, Gemma-4-31B-IT, Qwen3.8-27B), por lo que sirve como referencia reproducible.

## Benchmarks y rendimiento
La model card publica resultados sobre `hard_test` (n=313, comparacion con el mismo prompt "Identical Base vs Trained"). Las metricas incluyen compilacion C17 con `-Werror` y UBSan, tasa de compilacion sin avisos, tasa de aprobacion en tests visibles y ocultos y tokens de salida medios.

| Modelo | All-C17 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 43.13% | 78.0% | 73.8% | 43.1% | 1310.6 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 37.06% | 73.2% | 60.4% | 37.1% | 1117.7 |
| **flintglass/Gemma-4-E4B-PrismC (E4B Edge)** | **24.60%** | 68.0% | 46.3% | 24.6% | 1092.3 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 24.28% | 50.2% | 43.5% | 24.3% | 1600.4 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 17.57% | 26.2% | 26.8% | 17.6% | 1952.5 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 14.06% | 34.8% | 26.5% | 14.1% | 1586.9 |
| Identical Base (`google/gemma-4-e4b-it`) | 8.95% | 22.0% | 16.3% | 8.9% | 1726.1 |

Resumen de ganancias frente al base:
- All-C17 Pass@1: 8.95% -> 24.60% (+15.65 puntos).
- Zero-Warning Compile Rate: 22.0% -> 68.0%.
- Visible / Hidden Pass Rate: 16.3% / 8.9% -> 46.3% / 24.6%.
- Tokens de salida medios: 1726.1 -> 1092.3 (reduccion del 36.7%).

## Requisitos de hardware
- VRAM estimada para inferencia: con Q4_K_M (fichero de 4.94 GB) se requiere aproximadamente entre 5 y 6 GB de VRAM para pesos, mas margen para el contexto (con `-c 8192`, alrededor de 1 a 2 GB adicionales segun implementacion).
- GPU recomendadas: no hay una recomendacion oficial en la model card. Por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, y en GPUs de datacenter como A10, L4 o A100.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (ejemplo oficial: `llama-server -hf flintglass/Gemma-4-E4B-PrismC-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (ejemplo oficial: `ollama run hf.co/flintglass/Gemma-4-E4B-PrismC-GGUF:Q4_K_M`). No se documentan vLLM ni TGI para esta variante.
- Latencia y throughput: no disponibles. La model card solo aporta el uso de `-c 8192` en el arranque.
- Es posible ejecucion CPU mediante `llama.cpp` dado el tamaño del fichero, aunque no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismC (GGUF) | 7.46B totales | no disponible (ejemplo con 8192) | 24.60% | 68.0% | Apache-2.0 | GGUF en el Hub |
| google/gemma-4-e4b-it (base) | 7.46B totales | no disponible | 8.95% | 22.0% | no disponible en la informacion | Modelo base |
| google/gemma-4-31b-it | no disponible | no disponible | 43.13% | 78.0% | no disponible en la informacion | Modelo base |
| qwen/qwen3.5-27b | no disponible | no disponible | 24.28% | 50.2% | no disponible en la informacion | Referencia comparativa |
| openai/gpt-oss-120b | no disponible | no disponible | 17.57% | 26.2% | no disponible en la informacion | Referencia comparativa |

Observaciones: el fine-tune de 7.46B supera en Pass@1 a `qwen/qwen3.5-27b` (24.28%) y a `openai/gpt-oss-120b` (17.57%) en este conjunto de pruebas C17, y queda por debajo de `google/gemma-4-31b-it` (43.13%) y `deepseek/deepseek-v3.2` (37.06%). Frente a su base, multiplica por 2.7 el Pass@1 y por 3.1 la tasa de compilacion sin avisos.

## Limitaciones y advertencias
- El corpus de entrenamiento es sintetico y autodeclarado en la model card: solo cubre C17 puro con biblioteca estandar. No se evaluan sistemas de compilacion multi-fichero, sockets POSIX ni bibliotecas de terceros.
- El rendimiento de Pass@1 en el conjunto `hard_test` es del 24.60%; es decir, tres de cada cuatro intentos no superan las pruebas ocultas. No es adecuado para generacion automatica sin verificacion.
- No se documentan sesgos, pero al ser un ajuste sobre un modelo base generico y sin datos de composicion, no es posible descartar sesgos heredados.
- Riesgo de alucinacion en APIs y firmas de bibliotecas no presentes en el corpus, dado que el entrenamiento se centra en C17 con biblioteca estandar.
- No se documentan idiomas soportados; el foco del ajuste es codigo C, no prosa multilingue.
- Licencia Apache-2.0 declarada, pero el modelo base `google/gemma-4-e4b-it` no lleva licencia detallada en la informacion disponible; conviene verificar la licencia efectiva del modelo base antes de uso comercial.
- No se ha publicado latencia ni threshold de hardware medido; las estimaciones de VRAM son orientativas a partir del tamaño del fichero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; falta validacion externa de la comunidad.
- Los resultados de benchmarks son autopublicados por el autor del modelo y no han sido replicados por terceros.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismC-GGUF
- Adaptador PEFT LoRA asociado (mencionado en la model card): https://huggingface.co/flintglass/Gemma-4-E4B-PrismC
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
