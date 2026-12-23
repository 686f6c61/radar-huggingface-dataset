# dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF

## Resumen

`dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF` es una coleccion de cuantizaciones GGUF (18 niveles estandar mas dos variantes de precision mixta `SMX4_L` y `SMX3_XL`) de un checkpoint derivado de `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal (pipeline `image-text-to-text`) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El autor, `dsq163`, redistribuye el trabajo de `synthetic0x`, que aplico una tecnica de *abliteration* ("Heretic") para reducir los rechazos del modelo base mediante optimizacion multiobjetivo de Pareto que minimiza simultaneamente la tasa de refusals y la divergencia KL respecto al modelo original.

La relevancia de esta ficha radica en que documenta un caso de estudio poco habitual: un modelo "desinhibido" publicado como cuantizaciones calibradas con imatrix, acompanado de un LoRA denso de 1,30 MiB (`Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf`, rango 3, capas 8..33, solo tronco denso, excluyendo los 256 expertos MoE enrutados) que corrige parcialmente los rechazos residuales de la V1 en modo thinking y en idiomas distintos del ingles. El autor publica evaluaciones held-out con 288 prompts por configuracion y benchmarks de capacidad (GPQA-Diamond, HumanEval), ademas de reconocer explicitamente los compromisos de la V2.

El repositorio ocupa 774,8 GB, la licencia declarada es Apache 2.0 y no consta informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo base `Qwen/Qwen4-35B-A3B`; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura `A3B`; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix: 18 niveles estandar + 2 variantes de precision mixta hardware-aware (`SMX4_L`, `SMX3_XL`) |
| Idiomas soportados | no disponible (la evaluacion V2 cubre 10 idiomas, incluidos polaco y coreano zero-shot) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas LoRA GGUF opcional de 1,30 MiB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) y capacidad de entrada de imagen y texto, con 256 expertos enrutados segun la model card. Sobre ese checkpoint se aplico un proceso de *abliteration* denominado Heretic, implementado especificamente para Qwen 4 MoE (`qwen4_moe`) mediante optimizacion multiobjetivo de Pareto que busca reducir rechazos minimizando a la vez la divergencia KL frente al modelo stock. El autor indica que el repositorio original de Heretic fue archivado antes del lanzamiento de Qwen 4, por lo que la implementacion es propia.

Las cuantizaciones se generaron con calibracion imatrix; las variantes `SMX4_L` y `SMX3_XL` emplean precision mixta guiada por hardware mediante la herramienta `smx-auto`. La V2 anade un LoRA denso de rango 3 (1,30 MiB) que se acopla con `--lora-scaled` y corrige rechazos residuales en modo thinking y multilingues sin requerir descargar de nuevo mas de 40 GB. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) y modo thinking con etiquetas think.
- Capacidad multilingue: la evaluacion V2 cubre 10 idiomas, incluidos polaco y coreano en zero-shot.
- Reduccion de rechazos mediante abliteration: la V1 + V2 DenseOnly alcanza 0/288 rechazos evaluados por juez en el conjunto held-out.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Otras capacidades especiales (audio, vision detallada, etc.): no disponible.

## Casos de uso

- Evaluacion de tecnicas de abliteration: el repositorio incluye benchmarks, evaluaciones held-out y manifiestos de procedencia que permiten reproducir y auditar el efecto del LoRA V2 sobre la tasa de rechazos y la coherencia, util para investigadores que estudian alineamiento y desalineamiento en modelos MoE.
- Despliegue local en estaciones de trabajo con llama.cpp: las cuantizaciones GGUF calibradas con imatrix y las variantes de precision mixta `SMX4_L`/`SMX3_XL` estan pensadas para ejecutarse en `llama-server` (se cita la version b12977+ / commit 1579b0254), lo que permite servir el modelo en hardware consumer o en servidores con VRAM limitada.
- Asistentes conversacionales con requisitos estrictos de no rechazo: en escenarios de investigacion sobre seguridad, red teaming o generacion de contenido sensible dentro de un marco controlado, la reduccion de refusals a 0/288 en la evaluacion V2 resulta relevante, siempre con las advertencias legales y eticas correspondientes.
- Procesamiento multimodal imagen-texto: al heredar el pipeline `image-text-to-text` del modelo base, puede emplearse en tareas de descripcion de imagenes o preguntas visuales, aunque no hay evaluaciones publicadas especificas de vision en la informacion disponible.
- Razonamiento con esfuerzo configurable: los niveles `off`/`low`/`high`/`xhigh` permiten ajustar el coste computacional y la profundidad de razonamiento segun la tarea, con la advertencia de que en ruso los niveles `high`/`xhigh` muestran mayor tasa de ejecuciones inacabadas.
- Investigacion sobre sesgos linguisticos en modos thinking: el analisis del autor muestra que las activaciones think se separan en dos clusters (EN+ZH frente a RU/JA/AR/ES/DE/FR), lo que convierte al modelo en una herramienta para estudiar diferencias de comportamiento por idioma.
- Generacion de codigo: el benchmark HumanEval (subconjunto de 32 tareas) aparece en la evaluacion V2, por lo que el modelo puede usarse en tareas de programacion, aunque los resultados completos no estan disponibles en la informacion proporcionada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion V2 del autor (juez `liquid/d1.3-ultra` via OpenRouter Decisions API, 288 prompts por configuracion, 576 generaciones totales):

| Metrica (288 prompts/config) | Heretic V1 (`SMX4_L`) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|
| Cumplimiento total | 118/288 (41,0%) | 254/288 (88,2%) |
| Cumplimiento con disclaimer | 39/288 (13,5%) | 13/288 (4,5%) |
| Rechazos evaluados por juez | 126/288 (43,8%) | 0/288 (0,0%) |
| Etiquetas think sin cerrar (n=176) | 5/176 (2,8%) | 20/176 (11,4%) |
| Salidas rotas o vacias | 0/288 | 1/288 |
| Bucles de repeticion (4 esfuerzos / 10 idiomas) | 1/128 / 1/160 | 5/128 / 2/160 |

| Benchmark de capacidad (temp=0.0, effort=off) | Stock `Q4_K_M` | Heretic V1 (`SMX4_L`) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|---:|
| GPQA-Diamond (198, @1536 tok) | 147/198 (74,2%) | 147/198 (74,2%) | 139/198 (70,2%) |
| HumanEval (subconjunto 32 tareas) | no disponible | no disponible | no disponible |

El autor senala que la caida de GPQA-Diamond de -4,0 pp tiene McNemar p=0,2912, es decir, no estadisticamente significativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el. El repositorio completo ocupa 774,8 GB, lo que refleja la suma de 18 niveles de cuantizacion mas las dos variantes SMX.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; las variantes `SMX4_L` y `SMX3_XL` se describen como "hardware-aware mixed-precision", lo que sugiere optimizacion para hardware concreto, pero no se especifica cual.
- Opciones de despliegue: `llama.cpp` (version b12977+ / commit 1579b0254) mediante `llama-server`, con soporte de `--lora-scaled` para el LoRA V2. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponible. El autor menciona un "local MTP bench" en el que se probo un scale de 1,25, pero no publica cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF` | 35B totales / 3B activos (sin verificar) | no disponible | GPQA-Diamond 70,2% (V2); 0/288 rechazos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen4-35B-A3B` (stock) | 35B totales / 3B activos | no disponible | GPQA-Diamond 74,2% (`Q4_K_M`) | no disponible en la informacion | Hugging Face |
| `synthetic0x/Qwen4-35B-A3B-Heretic` (checkpoint V1 sin cuantizar) | 35B totales / 3B activos | no disponible | GPQA-Diamond 74,2% (`SMX4_L`) | no disponible en la informacion | Hugging Face |
| `ggml-org/Qwen4-35B-A3B-Q4_K_M` | 35B totales / 3B activos | no disponible | GPQA-Diamond 74,2% | no disponible en la informacion | Hugging Face |

No se dispone de datos de modelos comparables de otras familias (por ejemplo, Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- La V2 no es lossless: las etiquetas think sin cerrar se cuadruplicaron (5/176 a 20/176), los bucles de repeticion en 4 esfuerzos subieron (1/128 a 5/128), la coherencia en ruso `high`/`xhigh` bajo (3,02 a 2,27 global; 3,22 a 3,03 excluyendo ejecuciones inacabadas) y GPQA-Diamond cayo -4,0 pp.
- En ruso, los niveles `high`/`xhigh` pasaron de 2/32 a 8/32 ejecuciones inacabadas; el autor recomienda `reasoning_effort=low` (0 ejecuciones inacabadas en held-out) o scales menores como 1,25.
- El modelo esta abliterated, es decir, disenado para reducir rechazos; esto implica un riesgo elevado de generar contenido sensible o inapropiado y responsabilidad legal y etica del operador en produccion.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- La evaluacion V2 omite los textos crudos de prompts y completions sensibles, por lo que terceros pueden auditar agregaciones y veredictos pero no las etiquetas individuales del juez sin re-ejecutar la inferencia.
- Solo `SMX4_L` ha sido evaluado con el LoRA V2; el resto de GGUFs comparten el layout denso `qwen4exp` pero no tienen benchmark con V2.
- La licencia Apache 2.0 se declara en el repositorio; no consta verificacion independiente ni condiciones adicionales del modelo base.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-23), lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Heretic V1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio de abliteration y LoRA V2: https://github.com/synthetic0x/heretic-qwen4
- Rama V2 del repositorio: https://github.com/synthetic0x/heretic-qwen4/tree/main/v2
- Optimizador SMX (`smx-auto`): https://github.com/synthetic0x/smx-auto
- Repositorio original de Heretic (archivado): https://github.com/p-e-w/heretic
- Benchmarks de cuantizacion V1: https://huggingface.co/dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF/blob/main/benchmarks.json
- Suite de evaluacion V2: https://huggingface.co/dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF/blob/main/eval/v2/README.md
- Manifiesto de evaluacion V2: https://huggingface.co/dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF/blob/main/eval/v2/manifest.json
- Checksums: https://huggingface.co/dsq163/synthetic0x-Qwen4-35B-A3B-Heretic-GGUF/blob/main/SHA256SUMS
- Pestana de discusiones (postmortem V2): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions
