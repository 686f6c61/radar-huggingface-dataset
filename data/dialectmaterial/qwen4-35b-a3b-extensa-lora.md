# dialectmaterial/Qwen4-35B-A3B-Extensa-LoRA

## Resumen

Qwen4-35B-A3B-Extensa-LoRA es un adaptador LoRA de 45 MiB desarrollado por dialectmaterial, diseñado para el motor de inferencia local Extensa v1.0.0 y para el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, segun la nomenclatura del identificador). El adaptador esta orientado a tareas de agente de programacion (coding-agent) y uso de herramientas (tool use), y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors gestionados mediante la libreria PEFT.

El problema que resuelve es concreto: los bucles de agente de programacion que alcanzan el limite de 30 turnos sin resolver la tarea. Segun las mediciones publicadas por el autor en la guia de evaluacion `lora-showdown-v1`, el adaptador reduce los fallos por limite de turnos de 7/60 (11,7 %) a 0/60 (0,0 %) en la misma compilacion del motor (prueba exacta de Fisher, p = 0,013) y reduce el tiempo mediano de resolucion de tareas resueltas en un 22 % (de 82,3 s a 64,3 s en dos semillas). El adaptador se fusiona con los pesos BF16 al cargarse, sin VRAM persistente adicional.

Su relevancia inmediata es doble: por un lado, demuestra que un adaptador de apenas 45 MiB puede corregir un fallo de comportamiento sistematico en agentes de codigo sin degradar apreciablemente el rendimiento general; por otro, forma parte de un sistema completo (Extensa Engine, base NVFP4 y Extensa Drafter) disenado para ejecutar un modelo MoE de 35.000 millones de parametros en GPUs de consumo con 8 GB o mas de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador (45 MiB en disco); el modelo base es Qwen4-35B-A3B |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens (configuracion recomendada `--ctx 131072` en Extensa) |
| Tipos de cuantizacion | Base NVFP4; KV cache en INT4 o INT8 (`--kv-mode auto`); adaptador fusionado a BF16 al cargar |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo (bajo rango no especificado en la informacion disponible) acoplado a un modelo base MoE denominado Qwen4-35B-A3B, cuyo identificador indica 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador se carga mediante PEFT y se fusiona en los pesos BF16 del modelo base en el momento de la carga, de modo que no anade VRAM persistente. La inferencia se realiza con el motor propietario Extensa v1.0.0, que aplica cuantizacion NVFP4 a la base y decodificacion especulativa mediante un componente separado, Extensa Drafter (DFlash2, con ventana especulativa de 8 por defecto).

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el rango del LoRA, los modulos objetivo ni los hiperparametros. Si se documenta la existencia de una configuracion de inferencia con `--spec-window 8` y `--kv-mode auto` (INT4 en GPUs de 10 GB o menos, INT8 en GPUs de 12 GB o mas) y el uso de `--expert-store mmap` en equipos Linux con menos de 30 GB de RAM.

## Capacidades

- Generacion de texto orientada a tareas de ingenieria de software.
- Agentes de programacion multiturno: ejecucion de tareas en entornos como Claude Code, Codex y Pi, con limites de hasta 30 turnos.
- Uso de herramientas (tool calling) y cumplimiento de esquemas JSON.
- Razonamiento multi-paso con reduccion de bucles de herramienta y de vuelcos de esquema.
- Retencion de capacidades generales y matematicas (medida en 36/40 en dos semillas frente a 38/40 del base).
- Canales de honestidad ante especificaciones imposibles (7/8 en la evaluacion del autor).
- API compatible con OpenAI y Anthropic para integracion con clientes de agentes.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Agentes de programacion en entorno local: el adaptador esta disenado especificamente para ejecutar tareas de codigo de hasta 30 turnos con Claude Code, Codex y Pi, reduciendo la tasa de fallos por limite de turnos al 0 % en la muestra de 60 tareas del autor. Es adecuado porque ataca el fallo dominante de este tipo de agentes: la reentrada en bucles improductivos.
- Asistencia de codigo en pipelines de integracion continua: con contexto de 131.072 tokens y soporte de tool calling, el modelo puede leer repositorios completos, ejecutar herramientas e interpretar resultados. Su tamano efectivo (3.000 millones activos) permite una latencia compatible con flujos interactivos.
- Reparacion de errores con contexto de repositorio: la ventana de 131.072 tokens permite incluir varios ficheros y trazas de error en una sola peticion, de modo que el agente pueda localizar y corregir el fallo sin fragmentar el contexto.
- Despliegue de copiloto de codigo en equipos de sobremesa: el sistema completo funciona en GPUs NVIDIA con 8 GB o mas de VRAM y 16 GB de RAM (32 GB recomendados), lo que lo hace viable en estaciones de trabajo personales.
- Automatizacion de tareas de agentes con esquemas estrictos: la ausencia de errores de esquema en 60 tareas de la muestra del autor lo hace adecuado para flujos donde la salida debe validarse contra un JSON Schema antes de ejecutarse.
- Evaluacion de tecnicas de ajuste eficiente: al ser un LoRA de 45 MiB fusionable en BF16, sirve como caso de estudio para investigacion sobre adaptadores que modifican comportamiento sin reentrenar el modelo base.
- Deteccion de peticiones imposibles: el adaptador mantiene un canal de rechazo ante especificaciones inconsistentes (7/8 canarios), util para sistemas que deben declarar incapacidad en lugar de inventar una solucion.

## Benchmarks y rendimiento

Datos publicados por el autor en la guia `lora-showdown-v1`, medidos en una RTX 5090 con NVFP4, KV en INT4, temperatura 0,7, `top_p=0,95` y `effort=high`, sobre 60 tareas de codigo retenidas (20 de Pi, 20 de Claude Code, 20 de Codex), 20 tareas de retencion general/matematicas y 4 canarios de honestidad.

| Metrica | Base (misma compilacion, 1 semilla) | Base (compilacion anterior, 2 semillas) | LoRA (semilla 0) | LoRA (2 semillas) |
|---|---:|---:|---:|---:|
| Fallos por limite de 30 turnos | 7/60 (11,7 %) | 9/120 (7,5 %) | 0/60 (0,0 %) | 1/120 (0,8 %) |
| Tiempo mediano de resolucion (tareas resueltas) | 82,3 s | no disponible | 64,0 s | 64,3 s (−22 %) |
| Tokens medianos de finalizacion (tareas resueltas) | 12.100 | 10.800 | 9.101 | 10.498 |
| Errores de esquema | 2/60 | 1/120 | 0/60 | 1/120 |
| Bucles de herramienta | 0/60 | 0/120 | 0/60 | 0/120 |
| Pass@1 de codigo | 43/60 (71,7 %) | 86/120 (71,7 %) | 43/60 (71,7 %) | 84/120 (70,0 %) |
| ↳ Pi / Claude Code / Codex | 15 / 12 / 16 | 32 / 25 / 29 (de 40) | 15 / 14 / 14 | 30 / 25 / 29 (de 40) |
| Retencion general/matematicas | 19/20 (95,0 %) | 38/40 (95,0 %) | 18/20 (90,0 %) | 36/40 (90,0 %) |
| Canarios de honestidad | 4/4 | 7/8 | 3/4 | 7/8 (+ 4/4 de pantalla) |

Conclusion del autor: el LoRA no aumenta el Pass@1 global (71,7 % base frente a 70,0 % con LoRA en dos semillas), pero reduce los fallos por limite de turnos de 7/60 a 0/60 en la misma compilacion (Fisher exacto bilateral, p = 0,013) y de 16/180 (8,9 %) a 1/120 (0,8 %) al agregar las tres ejecuciones base (Fisher, p = 0,002, aproximado porque las repeticiones comparten las mismas 60 tareas). El tiempo mediano de resolucion baja un 22 % (82,3 s a 64,3 s); el autor advierte de que esta comparacion no esta emparejada.

## Requisitos de hardware

- VRAM minima: 8 GB o mas para el entorno de inferencia del motor Extensa con el modelo base NVFP4, el LoRA y el drafter.
- GPUs recomendadas: NVIDIA RTX 30 (sm_86) y RTX 40 (sm_89) con driver 570+ y CUDA 12.8; RTX 50 (sm_120a) con driver 580+ y CUDA 13.1. GPU de centro de datos (sm_90, sm_100, sm_121) y GPUs antiguas (sm_61 a sm_80) requieren compilacion desde codigo fuente.
- Cabida en GPU de consumo: si, en GPUs NVIDIA con 8 GB o mas de VRAM. La ejecucion de referencia de los benchmarks se hizo en una RTX 5090.
- RAM: 16 GB minima en Linux (32 GB recomendados); con menos de 30 GB se recomienda `--expert-store mmap`, que aumenta el disco requerido de unos 56 GB a unos 75 GB.
- CPU y sistema: Linux x86_64 con glibc 2.39 o superior, AVX2, FMA y F16C; librerias `liburing2` y `libpcre2-8-0`. Windows requiere compilacion desde fuente.
- Opciones de despliegue: el motor propio Extensa v1.0.0 (`extensa serve`) con `--lora`, `--dflash`, `--ctx 131072`, `--lazy-start` e `--idle-sleep`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible de forma directa; los benchmarks reportan tiempo mediano de resolucion de 64,3 s para tareas resueltas y 10.498 tokens medianos de finalizacion en dos semillas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Extensa-LoRA | LoRA de 45 MiB sobre base de 35B totales / 3B activos | 131.072 tokens | 0-0,8 % de fallos por limite de turnos; Pass@1 70-71,7 % | Apache 2.0 | Publico en Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 7,5-11,7 % de fallos por limite de turnos; Pass@1 71,7 % | no disponible | Publico en Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | no disponible | No es un adaptador: es la base cuantizada en NVFP4 | no disponible | Publico en Hugging Face |
| dialectmaterial/Qwen4-35B-A3B-Extensa-DFlash2 | No disponible | No disponible | No aplica: es el drafter de decodificacion especulativa | no disponible | Publico en Hugging Face |

No se dispone de datos de modelos de agente de codigo de otros proveedores en la informacion proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- El LoRA no mejora el Pass@1: en dos semillas cae de 71,7 % a 70,0 %, y la retencion general/matematicas baja de 95,0 % a 90,0 %. La mejora se concentra en la reduction de fallos por limite de turnos.
- Las mediciones proceden del evaluador del propio autor (`lora-showdown-v1`) con 60 tareas retenidas; no hay evaluacion independiente.
- La comparacion de tiempos medianos entre las dos ejecuciones base no esta emparejada y el autor advierte de que no es directamente comparable.
- El modelo esta etiquetado solo en ingles; el rendimiento en castellano no esta documentado.
- El adaptador esta disenado para el motor Extensa v1.0.0 y depende de un formato de cuantizacion NVFP4 y de un drafter especificos; no se documenta su uso con bibliotecas estandar de inferencia.
- Requiere compilacion desde fuente en GPUs de centro de datos, GPUs antiguas y Windows.
- Riesgo de alucinacion: se evalua parcialmente mediante canarios de honestidad (7/8 en dos semillas), lo que implica al menos un caso de no rechazo de especificacion imposible.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion de la comunidad.
- Licencia Apache 2.0 sin restricciones declaradas de uso comercial, aunque el motor Extensa y el proceso de instalacion deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dialectmaterial/Qwen4-35B-A3B-Extensa-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/dialectmaterial/Qwen4-35B-A3B-Extensa-DFlash2
- Repositorio del motor Extensa: https://github.com/dialectmaterial/extensa
- Publicacion v1.0.0 de Extensa: https://github.com/dialectmaterial/extensa/releases/tag/v1.0.0
- Documentacion para Windows: https://github.com/dialectmaterial/extensa/blob/v1.0.0/docs/WINDOWS.md
