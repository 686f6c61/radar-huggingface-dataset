# flintglass/PrismShell-4B-GGUF

## Resumen

PrismShell-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo PrismShell-4B, un ajuste fino tipo LoRA sobre Qwen/Qwen3.5-4B especializado en generacion de scripts Bash limpios y seguros para entornos Linux, DevOps y SRE. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0. El checkpoint base tiene 4.205.751.296 parametros y la distribucion GGUF ocupa 2,55 GB, lo que permite ejecutarlo en GPU de consumo.

El modelo resuelve un problema muy concreto: los modelos generalistas producen scripts Bash funcionales pero con fallos habituales de robustez (espacios en nombres de fichero, guiones iniciales, comillas sin escapar, ausencia de `trap` para limpieza, codigos de salida incorrectos). PrismShell-4B se entrena sobre un corpus propio, `flintglass/PrismShell-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado), con verificacion automatica mediante `shellcheck v0.10.0 -S warning -s bash`, `bash -n` y ejecucion en sandbox con `bash -euo pipefail`.

Su relevancia actual radica en que consigue una tasa de aprobacion Pass@1 del 44,00% en el conjunto `hard_test` (n=500) frente al 9,20% del modelo base identico, con una reduccion del 53,8% en tokens de salida (644,2 frente a 1393,4). Ademas supera en ese benchmark a modelos mucho mayores como Qwen3.6-35B-A3B (35,20%), Gemma-4-31B-IT (34,40%) o GPT-OSS-120B (33,00%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); no se detalla configuracion interna en la informacion disponible |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unicamente esta publicada) |
| Idiomas soportados | en (solo ingles declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismShell-4B-Q4_K_M.gguf`); el adaptador LoRA original esta en `flintglass/PrismShell-4B` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador PEFT LoRA publicado aparte (`flintglass/PrismShell-4B`), del que esta ficha GGUF es la version cuantizada. No se especifican en la informacion disponible detalles de la arquitectura interna del backbone (numero de capas, dimension del modelo, atencion utilizada ni longitud de contexto nativa), por lo que no es posible confirmar si emplea atencion estandar o alguna variante.

El entrenamiento se realiza integramente sobre `flintglass/PrismShell-Hard-Corpus`, un dataset sintetico generado con profesores bajo licencia Apache-2.0 y verificado en vivo con `shellcheck v0.10.0 -S warning -s bash`, `bash -n` y ejecucion sandbox con `bash -euo pipefail`. La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`), sin consultar el test. La evaluacion combina pruebas visibles y pruebas ocultas adversariales que cubren espacios, comillas, globs, nombres que empiezan por guion, ficheros sin salto de linea final, codigos de salida y limpieza con `trap`. No se informa de uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y scripts Bash orientados a produccion, con enfasis en robustez ante casos limite.
- Salidas conformes a `shellcheck -S warning` en el 83,6% de los casos del conjunto `hard_test`.
- Uso correcto de `bash -euo pipefail`, `trap` para limpieza y manejo explicito de codigos de salida.
- Tratamiento seguro de nombres de fichero con espacios, comillas, globs y prefijos con guion.
- Tareas de administracion de sistemas y operaciones: normalizacion de ficheros, comprobaciones de estado, scripts idempotentes y utilidades CLI sobre Bash y coreutils.
- Modo conversacional (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declaran capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Validacion previa en CI/CD: integrar el modelo en un pipeline que genere o corrija scripts Bash y ejecute `shellcheck -S warning` como puerta de calidad; la tasa de cero avisos del 83,6% reduce los rechazos automaticos en la primera iteracion.
- Generacion de utilidades de normalizacion de ficheros: renombrado de ficheros con espacios, comillas o guiones iniciales, un caso que el modelo trata de forma explicita en entrenamiento y evaluacion.
- Scripts de mantenimiento para SRE: rotacion de logs, comprobacion de servicios, limpieza de directorios temporales con `trap` y codigos de salida controlados, ejecutables bajo `bash -euo pipefail`.
- Autocompletado y reparacion en editores: dado un fragmento de script deficiente, proponer una version conforme a `shellcheck`; el modelo funciona con `llama.cpp` u Ollama en local, sin dependencia de API externa.
- Asistente de documentacion de infraestructura: convertir descripciones en ingles de tareas operativas en scripts comentados y seguros, con una media de 644,2 tokens de salida que encaja en herramientas de revision de codigo.
- Formacion y revision de codigo: revisar scripts de terceros y senalar patrones peligrosos (comillas sin escapar, ausencia de `set -euo pipefail`, falta de limpieza), aprovechando que fue entrenado con pruebas adversariales.
- Despliegue en entornos sin conexion: la cuantizacion Q4_K_M de 2,55 GB permite ejecucion en estaciones de trabajo o portatiles con GPU de gama media para tareas de generacion de scripts en redes aisladas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `hard_test` (n=500), con el mismo conjunto para todos los modelos comparados:

| Modelo | All-Shell Pass@1 | ShellCheck cero avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismShell-4B (4B) | 44,00% | 83,6% | 53,4% | 44,0% | 644,2 |
| Qwen3.6-35B-A3B | 35,20% | 68,0% | 42,2% | 35,2% | 1405,5 |
| Gemma-4-31B-IT | 34,40% | 84,2% | 42,4% | 34,4% | 945,6 |
| GPT-OSS-120B | 33,00% | 80,0% | 39,0% | 33,0% | 2115,3 |
| Qwen3.8-27B | 29,60% | 65,4% | 34,6% | 29,6% | 1404,5 |
| DeepSeek-V3.2 | 21,40% | 64,6% | 27,4% | 21,4% | 1362,9 |
| Qwen/Qwen3.5-4B (base identico) | 9,20% | 30,4% | 10,6% | 9,2% | 1393,4 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M pesa 2,55 GB; con una ventana de contexto moderada y caché KV, se situa aproximadamente entre 3 y 4 GB de VRAM, aunque la longitud de contexto no esta publicada y por tanto la cifra exacta de cache KV no puede calcularse.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas es suficiente para esta cuantizacion; encaja en RTX 3060, RTX 4060, RTX 4090 y tambien en A100 o H100, aunque en estas ultimas el modelo queda muy infrautilizado.
- Cabe en GPU de consumo: si, con 4-6 GB de VRAM disponibles.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/PrismShell-4B-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/PrismShell-4B-GGUF:Q4_K_M`). Al ser un GGUF unico con tag `endpoints_compatible`, es apto para servidores compatibles con API de endpoints; no se documentan configuraciones para vLLM ni TGI con esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Shell Pass@1 (hard_test) | ShellCheck cero avisos | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PrismShell-4B-GGUF | 4B | no disponible | 44,00% | 83,6% | Apache-2.0 | GGUF Q4_K_M y adaptador LoRA |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 9,20% | 30,4% | no disponible en esta ficha | Modelo base de referencia |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 35,20% | 68,0% | no disponible en esta ficha | Modelo generalista |
| Gemma-4-31B-IT | 31B | no disponible | 34,40% | 84,2% | no disponible en esta ficha | Modelo generalista instruct |
| GPT-OSS-120B | 120B | no disponible | 33,00% | 80,0% | no disponible en esta ficha | Modelo generalista |

La comparativa se limita al benchmark de scripts Bash publicado por el autor; no hay datos de contexto, licencia ni cuantizaciones del resto de modelos en la informacion disponible.

## Limitaciones y advertencias

- El test reservado (`hard_test`, n=500) lo elabora el propio autor del modelo; los resultados son autoinformados y no han sido replicados por terceros segun la informacion disponible.
- La distribucion evaluada cubre tareas puras de Bash y coreutils. La orquestacion SSH multi-host y las herramientas interactivas de TTY quedan fuera del ambito evaluado, tal como declara el autor.
- El dataset es sintetico, generado con profesores y verificado automaticamente; esto puede introducir sesgos hacia los patrones que `shellcheck` premia y penalizar estilos correctos pero poco convencionales.
- Solo se declara ingles como idioma soportado; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion en opciones de comandos, rutas o comportamientos de utilidades no cubiertos por el corpus; la verificacion con `shellcheck` y `bash -n` es necesaria en produccion.
- No se ha publicado la longitud de contexto, lo que complica dimensionar la cache KV y planificar tareas con scripts muy largos.
- Licencia Apache-2.0 en el modelo, pero el uso comercial de las salidas depende tambien de las condiciones del dataset sintetico y de los profesores empleados, no detalladas.
- Solo existe una cuantizacion publicada (Q4_K_M); no hay versiones de mayor precision para escenarios donde la perdida de calidad por cuantizacion sea critica.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/flintglass/PrismShell-4B-GGUF
- Adaptador LoRA de origen: https://huggingface.co/flintglass/PrismShell-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
