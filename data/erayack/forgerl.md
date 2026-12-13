# erayack/ForgeRL

## Resumen

ForgeRL es un motor de entrenamiento escrito en C++20 para Apple Silicon, acompañado de una serie de experimentos de aprendizaje por refuerzo (RL) sobre el modelo base Qwen2.5-1.5B. Lo desarrolla el usuario erayack y se publica bajo licencia Apache-2.0. No se trata de un modelo independiente ni de un adaptador LoRA, sino de un conjunto de tres checkpoints de decodificador nativo que sustituyen los dos ultimos bloques del modelo base fijado, junto con el codigo del motor que los produce.

El objetivo declarado del experimento es comprobar si un modelo puede aprender a arrastrar un subtotal de una operacion a la siguiente en trazas aritmeticas verificables, del estilo `(7+9)*3=16*3=48`. El motor incluye retropropagacion escrita a mano, un optimizador factorizado y actualizaciones de politica group-relative (GRPO), con una implementacion independiente en Transformers que sirve para verificar los gradientes y las salidas.

La relevancia es fundamentalmente metodologica: el autor publica un resultado negativo. De 128 prompts, el modelo RL genero 117 trazas bien formadas con multiplicaciones internamente coherentes, pero solo 3 usaron el subtotal y la respuesta final correctos. El piloto no demuestra una ganancia de RL, y la model card lo explicita junto con las limitaciones del protocolo. Es, por tanto, material de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con los dos ultimos bloques sustituidos por bloques entrenados nativamente en C++20 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B); tamano del repo 1,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en formato propio del motor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | formato personalizado del motor ForgeRL (custom-format); requiere descarga via `hf download` y ejecucion con el binario nativo |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B, un transformer decoder-only de 1.500 millones de parametros. ForgeRL no reentrena el modelo completo: sustituye los dos ultimos bloques del decodificador por bloques entrenados con su propio motor, manteniendo congelados los embeddings y la normalizacion final. El rango de bloques entrenables del motor va de 1 a 28. La inferencia usa decodificacion incremental, rollouts por lotes, caches KV independientes y muestreo greedy o con temperatura y top-p.

El entrenamiento combina dos fases: un arranque supervisado (warm start) con completions de longitud variable, retropropagacion escrita a mano, replay de activaciones y comprobacion independiente de gradientes en Python, seguido de RL con recompensas group-relative, actualizaciones de politica con recorte y KL sobre todo el vocabulario en los estados muestreados. El motor aprovecha NEON nativo, productos matriciales con Accelerate en inferencia y kernels Metal opcionales para la proyeccion de salida, RMSNorm del decodificador y SwiGLU. No depende de PyTorch ni de un motor de autograd durante el entrenamiento. Se probo en un Apple M4 Pro con 24 GiB de memoria.

## Capacidades

- Generacion de texto en ingles sobre la base Qwen2.5-1.5B, limitada a los dos ultimos bloques reentrenados.
- Razonamiento aritmetico de varios pasos en el formato de traza del experimento (`(a+b)*c=d*c=e`).
- Inferencia incremental con caches KV independientes por secuencia.
- Rollouts por lotes para RL y evaluacion.
- Muestreo greedy y con temperatura/top-p.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Investigacion en RL para LLM: el motor permite reproducir el pipeline completo (warm start, GRPO, control supervisado y evaluacion) en local sobre Apple Silicon, sin GPU dedicada ni servicios alojados.
- Estudio de resultados negativos: sirve como caso de referencia sobre como un reward mal disenado puede aceptar respuestas incorrectas; el autor senala que comprobar solo la ultima ecuacion habria aceptado 114 respuestas erroneas de 117.
- Verificacion de gradientes: la implementacion paralela en Transformers y los scripts de comprobacion permiten validar la correccion matematica de un motor de entrenamiento propio.
- Prototipado de kernels Metal: los kernels de proyeccion de salida, RMSNorm y SwiGLU sirven de base para experimentar con aceleracion en Apple Silicon.
- Docencia y formacion: el codigo C++20 con retropropagacion escrita a mano es material didactico para entender backprop, GRPO y KL a nivel de implementacion.
- Benchmarking de infraestructura local: el demo ejecuta los 128 prompts sobre cada checkpoint y verifica hashes SHA-256, util como prueba de humo de un entorno de inferencia nativo.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni despliegues generales, dado que solo se reentrenan dos bloques y el alcance es un piloto de investigacion.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del experimento de trazas aritmeticas sobre 128 prompts (ocho pares de sumandos no vistos y desordenados):

| Checkpoint | Traza unica correcta | Dos prompts separados |
|---|---:|---:|
| Warm start supervisado | 5/128 | 66/128 |
| Warm start + GRPO | 3/128 | 66/128 |
| Warm start + mas supervision | 2/128 | 66/128 |

El autor indica que el diagnostico de dos llamadas se anadio despues de inspeccionar los fallos y que cambia el prompt y el presupuesto total de generacion. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Entorno probado: Apple M4 Pro con 24 GiB de memoria unificada.
- Espacio en disco: unos 1,12 GB para los tres checkpoints sufijos y unos 3,09 GB para la descarga completa del modelo base.
- No se documenta VRAM para GPU NVIDIA; el motor esta orientado a Apple Silicon con NEON, Accelerate y Metal.
- Dependencias: Xcode command line tools, `json-c`, `pkg-config`, Python 3, `uv` y la CLI `hf`.
- Despliegue: binario nativo del repositorio mediante `make release-demo` o `make demo`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| ForgeRL | 1.500 M (2 bloques reentrenados) | no disponible | Motor RL nativo en C++ sobre Qwen2.5-1.5B | Apache-2.0 | Checkpoints de investigacion, no standalone |
| Qwen2.5-1.5B | 1.500 M | no disponible | LLM base completo | Apache-2.0 | Modelo completo listo para uso |
| no disponible | - | - | - | - | - |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Los checkpoints no son modelos independientes ni adaptadores LoRA: sustituyen solo los dos ultimos bloques del modelo base fijado y requieren el motor ForgeRL para ejecutarse.
- El experimento no demuestra una ganancia de RL: 3/128 trazas correctas con GRPO frente a 5/128 con warm start supervisado.
- Los 128 prompts cubren solo ocho pares de sumandos no vistos y desordenados; no son evidencia de razonamiento matematico general.
- El diagnostico de dos llamadas se anadio a posteriori y altera el prompt y el presupuesto de generacion, por lo que sus cifras no son directamente comparables.
- Riesgo elevado de respuestas aritmeticas incorrectas con apariencia coherente: 117 de 128 trazas eran bien formadas pero solo 3 correctas.
- Idiomas: solo ingles documentado.
- Sesgos: no documentados en la informacion proporcionada.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el estado de investigacion y la falta de validacion en produccion desaconsejan su uso fuera de entornos experimentales.
- Requiere hardware Apple Silicon y un conjunto de dependencias especifico; no hay soporte documentado para GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erayack/ForgeRL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Protocolo y limitaciones del experimento de dos pasos: `docs/two-step.md` (dentro del repositorio)
- Experimentos anteriores y recetas de reproduccion: `docs/early-experiments.md` (dentro del repositorio)
- Checkpoints y licencia: `checkpoints/README.md` y `checkpoints/LICENSE` (dentro del repositorio)
