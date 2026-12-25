# flintglass/PrismShell-9B-GGUF

## Resumen

PrismShell-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismShell-9B, un ajuste fino especializado en generacion y depuracion de scripts de Bash para entornos Linux, DevOps y SRE. Lo desarrolla el usuario flintglass y parte de la base Qwen/Qwen3.5-9B, con 8.953.803.264 parametros en precision completa. El repositorio ofrece una cuantizacion Q4_K_M de 5,29 GB pensada para ejecutarse con llama.cpp y Ollama.

El problema que aborda es concreto: los modelos generalistas producen scripts de shell que fallan ante casos limites habituales (espacios, comillas, globs, nombres de fichero que empiezan por guion, ausencia de salto de linea final, codigos de salida y limpieza con trap). PrismShell se entrena sobre un corpus verificado en vivo con shellcheck v0.10.0, bash -n y ejecucion en sandbox, y segun la model card eleva la tasa de aprobacion Pass@1 en tareas de shell del 16,20 % del modelo base al 50,80 %.

Su relevancia actual radica en que demuestra que un ajuste fino de 9B con datos sinteticos verificados programaticamente supera, en su dominio estrecho, a modelos mucho mayores (Qwen3.6-35B-A3B, Gemma-4-31B-IT o GPT-OSS-120B segun las cifras del autor) mientras reduce la longitud media de las respuestas un 46,2 %. Todo el pipeline es Apache-2.0 y los pesos estan disponibles en GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B); arquitectura interna detallada no disponible |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica disponible: 5,29 GB) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante un adaptador PEFT LoRA (publicado en flintglass/PrismShell-9B), del cual se derivan los pesos fusionados y la cuantizacion GGUF Q4_K_M. No se especifican detalles de atencion, positional encoding ni otra innovacion arquitectonica en la informacion disponible.

El entrenamiento usa exclusivamente el dataset flintglass/PrismShell-Hard-Corpus, de 3.200 ejemplos de entrenamiento, 300 de validacion y 500 en un conjunto reservado hard_test. Cada script del corpus se verifica con shellcheck v0.10.0 -S warning -s bash, bash -n y ejecucion en sandbox con bash -euo pipefail frente a pruebas unitarias visibles y ocultas adversariales (espacios, comillas, globs, ficheros con guion inicial, falta de salto de linea final, codigos de salida y limpieza con trap). La seleccion del checkpoint se hizo solo con la particion de validacion (best_epoch=2). No se indica numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de scripts de Bash puros con correccion orientada a shellcheck (cero avisos en el 84,4 % de los casos evaluados).
- Manejo de casos limite de linea de comandos: espacios en nombres, comillas, globs, nombres que empiezan por guion, ausencia de salto de linea final.
- Control de codigos de salida, uso de set -euo pipefail y limpieza de recursos con trap.
- Automatizacion para tareas de administracion Linux y operaciones SRE (pure-Bash y coreutils).
- Razonamiento paso a paso dentro del ambito de shell scripting.
- Generacion de scripts mas concisa que el modelo base: 675,4 tokens de media frente a 1255,0.
- Uso conversacional (etiqueta conversational en el Hub) heredado del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los metadatos declaran solo ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Revisores de scripts en pipelines de CI: modificar o revisar scripts en cada Pull Request pasando el diff al modelo para que devuelva una version compatible con shellcheck -S warning, lo que rebaja el ruido de avisos y facilita el bloqueo por linter en la integracion continua.
- Generacion de scripts de despliegue y mantenimiento en hosts Linux: el modelo produce automatizaciones auto-contenidas con manejo correcto de espacios, comillas y codigos de salida, evitando los fallos tipicos de bash que aparecen en ejecucion real.
- Herramientas internas para equipos SRE: traduccion de tareas operativas puntuales (normalizar nombres de fichero, rotar logs, comprobar servicios) a scripts verificables con bash -n antes de ejecutarlos en produccion.
- Asistente local en consolas y terminales: ejecutado con llama-cli o Ollama en la propia maquina del desarrollador, sin enviar scripts ni nombres de fichero a servicios externos, todo offline con 5,29 GB de pesos.
- Automatizacion de utilidades de sistema y scripts de arranque: generacion de scripts robustos con limpieza mediante trap para evitar procesos o ficheros temporales huerfanos.
- Generacion de casos de prueba y pruebas unitarias en shell: a partir de un script dado, crear baterias de pruebas que cubran espacios, guiones iniciales y codigos de salida.
- Formacion y revision de buenas practicas: se puede usar como modelo de referencia para mostrar como escribir scripts que pasan set -euo pipefail y shellcheck.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500, identico entre base y ajustado). Las cifras no proceden de una evaluacion independiente.

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismShell-9B (9B) | 50,80 % | 84,4 % | 62,4 % | 50,8 % | 675,4 |
| Qwen3.6-35B-A3B | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1404,5 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1362,9 |
| Qwen/Qwen3.5-9B (base) | 16,20 % | 48,2 % | 20,4 % | 16,2 % | 1255,0 |

Incrementos del ajuste frente al base: +34,60 puntos en All-Shell Pass@1, +36,2 puntos en ShellCheck Zero-Warning y reduccion del 46,2 % en tokens medios. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M de 5,29 GB, se requiere en torno a 6-7 GB de VRAM para dejar margen a la ventana de contexto y al estado de llama.cpp (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM. Cabe en GPUs de consumo como RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, siempre que tenga 8 GB o mas de VRAM. En equipos con menos memoria se puede clasificar parcialmente a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli -hf flintglass/PrismShell-9B-GGUF:Q4_K_M), Ollama (ollama run hf.co/flintglass/PrismShell-9B-GGUF:Q4_K_M). vLLM y TGI no se mencionan en la informacion disponible; vLLM no admite GGUF GGML en la mayoria de configuraciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Shell Pass@1 | ShellCheck Zero-Warn | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismShell-9B-GGUF | 8,95B | No disponible | 50,80 % | 84,4 % | Apache-2.0 | GGUF en Hugging Face (Q4_K_M) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 16,20 % | 48,2 % | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE (A3B) | No disponible | 35,20 % | 68,0 % | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 34,40 % | 84,2 % | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 33,00 % | 80,0 % | No disponible | Hugging Face |

Nota: todas las cifras comparativas provienen de la tabla publicada en la model card del propio autor y se evaluan sobre el mismo hard_test de 500 tareas.

## Limitaciones y advertencias

- Dominio estrecho: el modelo esta especializado en Bash puro y coreutils. No cubre orquestacion SSH multi-host ni herramientas interactivas con TTY, que quedan fuera de la distribucion evaluada.
- Sesgo de evaluacion: los benchmarks son internos y autoinformados por el autor; el conjunto hard_test pertenece al mismo corpus sintetico que el entrenamiento, por lo que no debe equipararse a rendimiento general de Bash en repositorios publicos.
- Riesgo de alucinacion: como en cualquier modelo de lenguaje, puede inventar comandos o flags; conviene validar siempre con shellcheck, bash -n y ejecucion en sandbox antes de desplegar.
- Idioma: los metadatos declaran solo ingles. No hay informacion de calidad de generacion en castellano.
- Contexto: no se ha publicado la longitud de ventana, lo que impide dimensionar tareas que exijan contexto muy largo.
- Licencia: Apache-2.0 en el ajuste, pero la licencia del modelo base Qwen/Qwen3.5-9B no aparece detallada en la informacion disponible; conviene verificar que el base tambien es Apache-2.0 antes de uso comercial.
- Cuantizacion unica: solo se publica Q4_K_M, sin versiones Q5, Q6, Q8 ni sin cuantizar en GGUF, lo que limita el ajuste entre calidad y memoria.
- Sin soporte confirmado de tool calling ni de modo thinking: para agentes que requieran llamadas a funciones habria que verificar experimentalmente que el formato del modelo base se conserva tras el ajuste.
- Repositorio con 0 likes y 1034 descargas; el proyecto es reciente (creado el 14 de diciembre de 2026) y sin verificacion de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismShell-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismShell-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
