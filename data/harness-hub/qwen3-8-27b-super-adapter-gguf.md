# harness-hub/Qwen3.8-27B-super-adapter-GGUF

## Resumen

Qwen3.8-27B-super-adapter-GGUF es la version en formato GGUF de un adaptador LoRA publicado por harness-hub para el modelo base Qwen/Qwen3.8-27B. No es un modelo completo, sino un adaptador de rango 96 (unos 956 MB en F16) que se aplica sobre los pesos del modelo base para mejorar su comportamiento como agente dentro de tres arneses (harnesses) de codificacion concretos: pi, Hermes Agent y OpenCode. El adaptador se obtuvo fusionando tres adaptadores individuales, uno por arnes, entrenados sobre los pesos BF16 del modelo base.

El objetivo del proyecto es que un unico adaptador sirva para los tres entornos de agente sin necesidad de cambiar de fichero segun el arnes, manteniendo el modo de razonamiento (thinking) activado. Segun la model card, con thinking activo mejora al modelo base en cinco de las seis combinaciones arnes-benchmark y empata en la sexta, con un pass@1 medio que pasa de 55,5% a 63,5% y entre un 19% y un 48% menos de llamadas a herramientas por tarea.

La relevancia practica esta en el despliegue local: al distribuirse como LoRA en GGUF, se puede servir con llama.cpp sobre una cuantizacion del modelo base (Q8_0 recomendado, Q4_K_M como alternativa mas ligera) sin necesidad de GPUs de datacenter. La licencia es Apache 2.0. Conviene advertir que el repositorio declara 478.150.656 parametros en safetensors, un dato que corresponde al adaptador y no al modelo base de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; formato GGUF para llama.cpp |
| Parametros totales | 478.150.656 (adaptador, segun safetensors del repo); rango LoRA 96 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (ventana de evaluacion y valor recomendado de `-c`) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); el modelo base se sirve en Q8_0 (recomendado) o Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en F16, ~956 MB); el base en GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repo | 1.0 GB |
| Libreria declarada | hermes |
| Fecha de creacion / actualizacion | 2026-11-16 / 2026-11-27 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 96 entrenado sobre los pesos BF16 de Qwen3.8-27B. Se construyo fusionando tres adaptadores individuales, cada uno entrenado para un arnes distinto (pi, Hermes Agent y OpenCode), y despues se convirtio a GGUF con `convert_lora_to_gguf.py` en `--outtype f16`. El modelo base subyacente es un transformer de la familia Qwen3.8 con 27B parametros y ventana de contexto de 131.072 tokens; la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO.

La innovacion principal es de empaquetado y evaluacion: un solo adaptador cubre tres arneses con modos de interaccion distintos (incluido el reenvio del razonamiento de cada turno al modelo en Hermes Agent y OpenCode), lo que exige contextos largos. La evaluacion publicada se hizo con el adaptador en BF16 servido por vLLM, una tentativa por tarea, presupuesto de 100 pasos, contexto de 131.072 tokens y temperatura 0,8. El propio autor advierte que el fichero GGUF no se ha reevaluado a traves de llama.cpp y que una base cuantizada altera los resultados.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable con `enable_thinking: false`).
- Resolucion de tareas de ingenieria de software: localizacion y correccion de bugs, ejecucion de tests (evaluado en SWE-bench Pro hard 51).
- Uso de terminal y ejecucion de comandos (evaluado en Terminal-Bench 2.1).
- Tool calling y function calling dentro de arneses de agente (pi, Hermes Agent, OpenCode).
- Razonamiento multi-paso y flujos de agente con reenvio del razonamiento entre turnos.
- Reduccion del numero de llamadas a herramientas por tarea (19-48% con thinking activo; 53-73% con thinking desactivado) frente al modelo base.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Correccion automatica de bugs en repositorios: el adaptador esta entrenado y evaluado en tareas del tipo "encuentra por que fallan los tests de `tests/test_parser.py` y corrige el bug", ejecutables con `hermes chat -q` u `opencode run` contra un servidor llama.cpp local.
- Agente de terminal para tareas de sistema: con Terminal-Bench 2.1 como referencia (57,6% bajo pi, 64,4% bajo Hermes Agent), es adecuado para automatizar secuencias de comandos, diagnostico de entornos y operaciones de mantenimiento con supervision.
- Integracion en pipelines de CI/CD: el servidor expone una API compatible con OpenAI (`/v1`) en el puerto 8080, de modo que puede conectarse a herramientas que hablen ese protocolo y proponer parches ante fallos de build.
- Desarrollo asistido en local sin enviar codigo a la nube: al ejecutarse con llama.cpp sobre una cuantizacion Q8_0 o Q4_K_M, permite trabajar con repositorios propietarios manteniendo los datos en la maquina.
- Estandarizacion de un unico modelo para varios arneses de equipo: si el equipo alterna entre pi, Hermes Agent y OpenCode, un solo adaptador evita mantener tres despliegues distintos.
- Automatizacion de tareas de refactorizacion o exploracion de codigo con contexto largo: la ventana de 131.072 tokens permite cargar ficheros y trazas extensas en una sola sesion, algo necesario cuando el arnes reenvia el razonamiento de cada turno.

## Benchmarks y rendimiento

Datos de la model card, con thinking activado y adaptador BF16 servido por vLLM (no reevaluado en GGUF/llama.cpp). Formato: base → adaptado.

| Benchmark | Arnes | Base | Adaptado |
|---|---|---|---|
| SWE-bench Pro (hard 51) | pi | 74,5% | 74,5% |
| SWE-bench Pro (hard 51) | Hermes Agent | 45,1% | 60,8% |
| SWE-bench Pro (hard 51) | OpenCode | 47,1% | 66,7% |
| Terminal-Bench 2.1 | pi | 52,9% | 57,6% |
| Terminal-Bench 2.1 | Hermes Agent | 58,6% | 64,4% |
| Terminal-Bench 2.1 | OpenCode | 54,7% | 58,1% |

Con thinking desactivado, el adaptador supera al modelo base en las seis combinaciones arnes-benchmark, con una media de 39,5% a 49,0% y entre un 53% y un 73% menos de llamadas a herramientas por tarea. La media de pass@1 con thinking activado pasa de 55,5% a 63,5%. El autor indica que estas cifras no son comparables con las de la model card de Qwen3.8-27B, que usa otros arneses y presupuestos mayores.

## Requisitos de hardware

- El adaptador en si ocupa unos 956 MB en F16; el consumo dominante es el modelo base de 27B.
- VRAM estimada para el base: aproximadamente 28-30 GB en Q8_0 y 16-18 GB en Q4_K_M (estimacion a partir del tamano de parametros; no publicada en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto completo de 131.072 tokens; RTX 4090 (24 GB) queda justa para Q8_0 y mas holgada con Q4_K_M, sacrificando precision respecto a lo que aprendieron los adaptadores.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantizaciones Q4_K_M y contextos reducidos; el contexto de 131.072 tokens exige memoria adicional para la cache KV.
- Despliegue: llama.cpp (`llama serve -m ... --lora ... -c 131072`), con integracion documentada para pi (`pi-llama`), Hermes Agent y OpenCode via API compatible con OpenAI. No se documenta vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-GGUF | Adaptador sobre base 27B (rango 96) | 131.072 | Un adaptador para tres arneses | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B-pi-adapted-GGUF | Adaptador sobre base 27B | 131.072 | Optimizado solo para pi | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B-hermes-adapted-GGUF | Adaptador sobre base 27B | 131.072 | Optimizado solo para Hermes Agent | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B-opencode-adapted-GGUF | Adaptador sobre base 27B | 131.072 | Optimizado solo para OpenCode | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | 27B | 131.072 | Modelo generalista sin adaptar | no disponible en esta ficha | HF |

Segun la model card, con thinking desactivado y un unico arnes conviene usar el adaptador especifico de ese arnes en lugar del super-adapter; con thinking activado, el super-adapter es la opcion preferente.

## Limitaciones y advertencias

- Los resultados publicados corresponden al adaptador BF16 con vLLM; el fichero GGUF no se ha reevaluado con llama.cpp y una base cuantizada puede degradar el rendimiento.
- Con Q4_K_M el modelo se aleja mas de las condiciones de entrenamiento que con Q8_0, segun advierte el propio autor.
- Con thinking desactivado y un solo arnes, los adaptadores individuales superan a este super-adapter.
- Las sesiones largas con thinking activo bajo Hermes Agent y OpenCode requieren mantener el contexto en 131.072 tokens o mas, lo que incrementa mucho el consumo de memoria.
- La model card no documenta composicion del dataset, idiomas soportados ni sesgos conocidos; no hay datos para evaluar riesgo de alucinacion mas alla de los benchmarks de agente.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.
- El dato de parametros del repo (478.150.656) corresponde al adaptador, no al modelo base; no debe interpretarse como el tamano del modelo efectivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, no detalladas en esta ficha.
- El rendimiento esta medido con una sola tentativa por tarea, presupuesto de 100 pasos y temperatura 0,8; variaciones en estos parametros pueden cambiar los resultados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Adaptador original (BF16): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador especifico para pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Adaptador especifico para Hermes Agent: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted-GGUF
- Adaptador especifico para OpenCode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Integracion de pi para llama.cpp: https://github.com/huggingface/pi-llama
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
