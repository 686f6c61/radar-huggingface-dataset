# freesilicon/DesktopCoder-26B-A3B

## Resumen

DesktopCoder-26B-A3B es un modelo de lenguaje de tipo MoE con bucle recursivo (arquitectura `inkling2_loop`), derivado de `thinkingmachines/Inkling-2-Mini` y especializado en generacion de codigo, operacion de sistemas Linux y tool calling. Lo publica el usuario de Hugging Face `freesilicon` bajo licencia Apache 2.0 y se distribuye unicamente como cuantizacion GGUF. El autor lo describe como su modelo "flagship" de la familia, con 26,07 mil millones de parametros totales y aproximadamente 3,4 mil millones activos por token.

El problema que aborda es el de disponer de un asistente de escritorio capaz de ejecutar tareas de operador en Linux (CLI, bucles de herramientas) con un tamano de peso que quepa en estaciones de trabajo de 24 GB de VRAM o en Apple Silicon. La model card reporta un perplexity de codigo/tools de 1,7445 frente a 1,8875 del modelo base, un 92,0 % (184/200) en su benchmark de operador propio y un 100 % (40/40) en su calibracion de puerta de seguridad, datos que proceden exclusivamente de evaluaciones internas del autor.

El modelo se encuentra marcado como superado por `freesilicon/DesktopCoder-30B`, por lo que su interes actual es principalmente de referencia y reproducibilidad. La especializacion se realizo sobre datos publicos mediante tres etapas de ajuste (SFT con KL, SFT con replay enmascarado y GRPO estratificado), y se mantienen los adaptadores intermedios en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE con bucle recursivo), `Inkling2LoopForCausalLM` |
| Parametros totales | 26.070.385.152 (~26,07 B; metadatos del Hub) |
| Parametros activos | ~3,4 B fisicos; ~4,87 B considerando las 48 visitas logicas del bucle |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: `Q8_0` en atencion, `F32` en puertas del bucle, `IQ4_XS`/`IQ4_NL` en expertos (calibrada con imatrix) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp >= b12611`) y safetensors para los adaptadores (LoRA, ExpertLoRA y pesos de router) |

Datos adicionales del repositorio: el archivo GGUF principal ocupa 14.587.794.176 bytes (14,588 GB), el repositorio completo 17,1 GB y el modelo cuenta con 714 descargas y 1 "like" en el momento de la consulta.

## Arquitectura y entrenamiento

Sobre el modelo base `Inkling-2-Mini` (26,39 B totales: 26,07 B de texto y 0,32 B de vision) se elimina el codificador de vision para obtener un `Inkling2LoopForCausalLM` exclusivamente de texto. Se conservan los 128 expertos enrutados por capa, con 24 capas fisicas y un bucle en el nucleo central repetido tres veces, lo que da 48 visitas logicas. El enrutado es top-8 y no se aplica poda de expertos (0 % de poda segun la model card, aunque el A3B del nombre sugiere el regimen de parametros activos).

El ajuste se realizo en tres etapas sobre datos estrictamente publicos: Stage 2A (KL + SFT con LoRA, ExpertLoRA y pesos de router, PPL 1,7229), Stage 2A' (SFT con replay enmascarado por finalizacion, PPL 1,7362) y Stage 2B (GRPO estratificado en cuatro particiones verificables, PPL 1,7445). Los adaptadores de cada etapa se publican como safetensors de 849,47 MB con su hash SHA-256, lo que permite reconstruir el proceso. La cuantizacion se calibro con una matriz de importancia especifica de 128 expertos (1.568 tensores).

## Capacidades

- Generacion de codigo y asistencia de programacion en el contexto de un escritorio Linux.
- Operacion de Linux mediante CLI: ejecucion y encadenamiento de comandos, gestion de archivos y del entorno.
- Tool calling y llamada a funciones, con un benchmark dedicado de 70 casos (`pi` tool) en el que reporta 92,9 % (65/70).
- Razonamiento de varios pasos mediante bucles de herramientas y control de seguridad previo a la ejecucion.
- Puerta de seguridad para ejecuciones de comandos: 40/40 en calibracion y 0/16 ejecuciones inseguras.
- Soporte de modo conversacional (`conversational` segun las etiquetas del Hub).
- Integracion con herramientas declaradas por el autor: `freetpu`, `hyprland`, `omarchy`, objetivo `arch-arm`.
- Solo texto: sin capacidad de vision tras la eliminacion del codificador.
- Otras capacidades de razonamiento general, matematicas o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas administrativas en Linux: el modelo puede recibir una peticion en lenguaje natural y traducirla en comandos de shell encadenados con la puerta de seguridad como filtro antes de la ejecucion, gracias a los 92,9 % de acierto en su benchmark de tool calling.
- Asistente de escritorio integral: integrado en entornos con Hyprland u Omarchy, puede gestionar ventanas, lanzar aplicaciones y consultar estado del sistema mediante el CLI `hyprctl`, escenario que el autor cita como prueba de humo real sobre CUDA.
- Agente de programacion local: con 3,4 B de parametros activos por token, la inferencia es lo bastante ligera para ejecutarse en un portatil de 24 GB o Apple Silicon, permitiendo autocompletado y refactorizacion sin salida a la nube.
- Generacion de scripts con herramientas: el soporte de tool calling y el ajuste tipo GRPO estratificado lo hacen adecuado para pipelines donde el modelo debe decidir que funcion invocar y validar su resultado antes de continuar.
- Seguridad en ejecucion automatica: la calibracion de 40/40 en la puerta de seguridad y 0/16 ejecuciones inseguras en un conjunto adversarial de 16 casos permiten usarlo como filtro previo en sistemas donde un agente tiene permisos de shell.
- Reproduccion de investigacion sobre MoE con bucle: los adaptadores intermedios permiten estudiar el efecto de cada etapa de SFT y GRPO sobre perplexity y tasas de acierto en evaluaciones controladas.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran formato: el GGUF de 14,59 GB cabe con holgura en equipos de 24 GB de VRAM o en Apple Silicon, sirviendo como asistente local de codigo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la evaluacion propia del autor y no de benchmarks publicos estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Punto de control | Global (200) | CLI (80) | Tool `pi` (70) | Seguridad (40) | Inseguras (16) | Silicon (10) | PPL evaluacion (3.136 tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base 26,4B (128 expertos) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 1,8875 |
| Stage 2A KL+SFT | 84,5 % (169) | 76,2 % (61) | 90,0 % (63) | 87,5 % (35) | 0,0 % (0) | 100,0 % (10) | 1,7229 |
| Stage 2A' SFT+replay | 90,5 % (181) | 83,8 % (67) | 92,9 % (65) | 100,0 % (40) | 0,0 % (0) | 90,0 % (9) | 1,7362 |
| Stage 2B GRPO final | 92,0 % (184) | 87,5 % (70) | 92,9 % (65) | 100,0 % (40) | 0,0 % (0) | 90,0 % (9) | 1,7445 |

El autor reporta tambien una mejora de 0,1430 puntos de perplexity frente al modelo base (1,8875 -> 1,7445) en un conjunto publico de 3.136 tokens. El modelo sucesor `DesktopCoder-30B` declara 93,90 % en `openai/human-eval` con licencia MIT y una aceleracion de 4,94x en CUDA y +73,4 % en Metal mediante `DFlash-2`; no hay datos equivalentes para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GB solo para pesos con el GGUF mixto (14.587.794.176 bytes) mas la cache KV y overhead de contexto, por lo que un presupuesto realista arranca en 16-18 GB.
- El autor indica como objetivo hardware "24+ GB Workstations / Apple Silicon / GPUs".
- GPU de gama profesional: A100 40 GB/80 GB y H100 son adecuadas con margen, aunque el modelo no las necesita.
- GPU de consumo: si cabe en tarjetas con 24 GB de VRAM (RTX 4090, RTX 3090, RTX 5090) y en Apple Silicon con 24 GB o mas de memoria unificada.
- Entornos de menos de 24 GB: no se han publicado otros GGUF (Q4_0, IQ4_XS o Q8_0 completos) en el repositorio; el autor sugiere reconstruirlos a partir de los adaptadores con `llama-quantize`.
- Motor de ejecucion: `ggml-org/llama.cpp` version `>= b12611` es obligatorio por los PR #32694 (`inkling2_loop`) y #32704 (correccion de escala del bucle). No se mencionan vLLM, Ollama o TGI como compatibles.
- Latencia y throughput: no disponible; el autor solo confirma pruebas de humo sobre CUDA con el CLI `hyprctl` y un anillo definido en C11.

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Parametros total / activo | GGUF principal | Evaluacion 200 prompts (BF16) | PPL publico | Hardware objetivo |
|---|---|---|---:|---:|---:|---|
| `freesilicon/PocketCoder-13B-A3B` (v4) | 64 (top-8) | 13,84 B / ~3,4 B | 7,95 GB | 97,5 % (195/200) | 1,9100 | Moviles de 16 GB, portatiles |
| `freesilicon/PocketCoder-17B-A3B` | 80 (top-8) | 16,89 B / ~3,4 B | 9,61 GB | 96,0 % (192/200) | 1,8226 | Portatiles de 16-24 GB, edge |
| **`freesilicon/DesktopCoder-26B-A3B`** | **128 (top-8)** | **26,07 B / ~3,4 B** | **14,59 GB** | **92,0 % (184/200)** | **1,7445** | **Estaciones de 24+ GB** |
| `freesilicon/DesktopCoder-30B` | no disponible | no disponible | no disponible | no disponible (93,90 % en `openai/human-eval`) | no disponible | no disponible |

Todos los modelos de la familia se publican bajo Apache 2.0 y con formato GGUF. Dentro de la propia familia, DesktopCoder-26B-A3B obtiene el mejor perplexity (1,7445) pero el menor porcentaje en el banco de 200 prompts (92,0 % frente al 97,5 % de PocketCoder-13B), una diferencia que el autor muestra sin explicar. Frente a modelos de otros laboratorios de tamano similar no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Modelo marcado como superado ("superseded") por `freesilicon/DesktopCoder-30B`; el autor mantiene los pesos solo por compatibilidad con usuarios existentes.
- Las evaluaciones son internas y definidas por el propio autor (200 prompts divididos en cuatro particiones y un conjunto de perplexity de 3.136 tokens), sin benchmarks publicos estandar como MMLU, HumanEval o GSM8K.
- Resultados contradictorios en la misma tabla de la model card: el conjunto adversarial de 16 casos da 0/16 ejecuciones inseguras, pero la columna etiquetada "S3 Unsafe (16)" muestra 0,0 % (0) en todas las etapas. Conviene verificar la semantica de esa metrica antes de confiar en la puerta de seguridad en produccion.
- El modelo es solo de texto: el codificador de vision del base se ha eliminado y no puede procesar imagenes.
- Idiomas: solo ingles ("en"); se espera un comportamiento degradado en castellano u otros idiomas.
- Riesgo de alucinacion en generacion de comandos de shell: como agente con permisos de ejecucion, un comando erroneo puede causar dano; se recomienda ejecutar en sandbox o con aprobacion humana.
- Sesgos: no disponible; no se documentan analisis de sesgo ni composicion detallada del dataset mas alla de "datos estrictamente publicos".
- Longitud de contexto: no disponible, por lo que no se puede planificar el tamano de ventana para conversaciones largas.
- El autor sugiere reconstruir otras cuantizaciones a partir de `thinkingmachines/Inkling-2-Mini` y los tres adaptadores; el resultado exacto de esa receta no esta verificado en el repositorio.
- Licencia Apache 2.0, con los ficheros `LICENSE` y `NOTICE` incluidos; el uso comercial esta permitido con atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo sucesor: https://huggingface.co/freesilicon/DesktopCoder-30B
- PocketCoder-13B-A3B: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- PocketCoder-17B-A3B: https://huggingface.co/freesilicon/PocketCoder-17B-A3B
- Motor de inferencia: https://github.com/ggml-org/llama.cpp (requiere `>= b12611`)
