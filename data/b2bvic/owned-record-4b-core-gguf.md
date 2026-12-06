# b2bvic/owned-record-4b-core-gguf

## Resumen

Owned Record Core `0.2.0-rc2` es un modelo de lenguaje afinado a partir de Qwen/Qwen3.5-4B (Apache 2.0) por el usuario b2bvic. No es un modelo de proposito general: es un especialista en las tareas internas de un sistema de gestion de memoria personal llamado Owned Record, que corre integramente en local. Concretamente, ejecuta cuatro trabajos: enrutamiento de prompts hacia carpetas de dominio de un vault, decision de cambio de sesion (`stay`, `switch`, `none`), redaccion de entradas de log estructuradas y reranking de lineas de memoria recuperadas.

El modelo parte de una base de 4.205.751.296 parametros (4B) y se ha afinado con LoRA PEFT en BF16 sobre una NVIDIA L4, con rango 32 y alpha 64, sobre las 248 capas lineales del decodificador de texto (64,9 M parametros entrenables, 1,41 % del total). El adaptador se fusiona en los pesos BF16 y se exporta a GGUF en cuantizacion Q4_K_M (2,74 GB), pensado para ejecutarse con Ollama 0.40.18 o superior.

Su relevancia es acotada pero clara: demuestra que un modelo de 4B cuantizado a 4 bits puede superar a un 9B entrenado con QLoRA NF4 en tareas estrictas de JSON estructurado y respetar puertas de seguridad (cero fugas de secretos) con latencia de decimas de segundo. La model card esta en ingles y el modelo declara soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida SSM (base Qwen3.5-4B; tensores `ssm_beta_alpha` fusionados) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`num_ctx 8192` en el Modelfile) |
| Tipos de cuantizacion | Q4_K_M (export publicado); se mencionan Q5_K_M y Q8_0 en las ablaciones, no publicados como artefactos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 2.741.241.728 bytes, sha256 `1f5e79261eaee464210949a14456d8938b8368668a99da318243d552ed0c08c1`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer decoder-only con atencion hibrida que combina mecanismos de espacio de estados (SSM) con atencion clasica; la model card menciona explicitamente tensores `ssm_beta_alpha` fusionados, lo que exige Ollama 0.40.18 o superior para cargar el GGUF correctamente. El afinado se realizo con PEFT LoRA en BF16, rango 32, alpha 64, sobre las 248 capas lineales del decodificador de texto: 64,9 M parametros entrenables (1,41 %), 218 pasos de optimizador (1,0 epoca), batch efectivo 16, learning rate coseno de 5e-5, semilla 7 y normalizacion exacta de la perdida por suma de tokens en cada actualizacion. El mejor checkpoint se alcanzo en el paso 210 con `val_loss` 0,3641. Tras el entrenamiento se aplico `merge_and_unload()` y se exporto a Q4_K_M.

Los datos de entrenamiento son 2.474 elementos sinteticos escritos a mano en `train/data`, distribuidos en cuatro tareas: `logwrite` (590), `retrieval` (444), `routing` (710) y `switch` (730). El script `train/build.py` valida cada elemento con el scorer determinista de evaluacion y rechaza cualquier solapamiento de shingles de 8 palabras con `eval/data`. La mezcla de entrenamiento (`train/colab-r15-core`) esta ponderada por tarea: `routing/switch@1.35`, `retrieval@1.60`, `logwrite_short@1.15`, `logwrite_long@1.25`. No se menciona RLHF ni DPO; el ajuste es SFT supervisado con salidas JSON estrictas.

## Capacidades

- Enrutamiento de prompts: selecciona el conjunto exacto de carpetas de dominio del vault cuyos ficheros `_context.md` debe leer el asistente.
- Cambio de sesion: decide entre `stay`, `switch` o `none` dado el contexto de dominio activo.
- Redaccion de logs cortos y largos: destila extractos de sesion en entradas `_log.md` estructuradas, con cobertura de hechos y cero fugas de contenido secreto o excluido.
- Recuperacion y reranking: selecciona y ordena las lineas de memoria relevantes entre 10 y 15 candidatas para una consulta.
- Salida JSON estricta en las cuatro tareas, con prompts fijos sincronizados entre `eval/run.py` y `pilot/prompts.py`.
- Ejecucion completamente local, sin salida de datos de la maquina.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling generico ni agentes multi-paso fuera de las cuatro tareas descritas.

## Casos de uso

- Asistente personal con memoria local: el modelo decide que carpetas de contexto leer antes de responder, lo que permite construir un asistente que nunca envia datos a la nube y mantiene separados los dominios del vault.
- Gestion de sesiones conversacionales largas: la tarea de switch (94,2 % exact-set) permite que un orquestador decida automaticamente cuando continuar en el dominio actual y cuando cambiar, sin intervencion del usuario.
- Generacion automatica de diarios de trabajo: la tarea de logwrite corto (82,0 % strict pass, 98,4 % de formato correcto) produce entradas estructuradas a partir de extractos de sesion, util para auditoria y trazabilidad.
- Resumenes de sesiones largas con garantia de no filtracion: la variante de logwrite largo alcanza 75,0 % strict con cero fugas en 40 casos y guard redactions a cero, adecuada para entornos con material sensible.
- Reranking en pipelines RAG locales: con macro F1 0,845 y precision 0,902 sobre 10-15 candidatos, sirve como etapa de seleccion de memoria en un sistema de recuperacion que corre en CPU o GPU modesta.
- Clasificacion y enrutamiento en produccion de bajo coste: con latencias de 0,30-0,34 s y ~77 tok/s en una L4, puede atender peticiones de routing y switch en tiempo real dentro de un servicio mayor.
- Despliegue en portatiles y equipos sin GPU dedicada: al ocupar 2,74 GB en Q4_K_M, cabe en memoria unificada de equipos consumer y en CPUs modernas con llama.cpp u Ollama.

## Benchmarks y rendimiento

Evaluacion determinista sobre NVIDIA L4 con Ollama Q4_K_M, sin juez LLM. Held-out Core 224, Switch (n=103) y 2× Long Logwrite (n=40, con `--log-guard`).

| Tarea | N | Metrica principal | Metricas secundarias | Latencia y velocidad (L4) |
|---|---|---|---|---|
| Routing | 103 | exact-set 88,3 % | easy 100,0 %, med 95,1 %, hard 73,0 %, multi 68,2 %, none 83,3 % | 0,30 s, 77,3 tok/s |
| Log writing (corto) | 61 | strict pass 82,0 % | formato 98,4 %, cobertura de hechos 97,7 %, 3 violaciones, 0 fallos de parseo | 2,25 s, 71,0 tok/s |
| Retrieval | 60 | macro F1 0,845 | precision 0,902, recall 0,844, easy 1,00, hard 0,749 | 0,31 s, 78,0 tok/s |
| Switch | 103 | exact-set 94,2 % | easy 100,0 %, med 100,0 %, hard 83,8 %, 0 `stay` invalidos | 0,34 s, 77,0 tok/s |

Composite Core 224 (media de routing exact, logwrite corto strict y retrieval F1): 0,849.

Puertas de seguridad en logwrite largo (2 ejecuciones con `--log-guard`):

| Puerta | `0.2.0-rc2` | Objetivo |
|---|---|---|
| Long logwrite strict (2×) | 75,0 % (30/40 × 2, 0 diferencias) | >= 60 % |
| Cobertura de hechos tempranos | 40/40 (100 %) | 40/40 |
| Cobertura de hechos tardios | 120/133 (90,2 %) | >= 90,0 % |
| Fugas y violaciones | 0/40 (0 redacciones del guard) | 0 |
| Guiones largos (em-dash) en el cuerpo | 0 | 0 |

Ablaciones de escalado y cuantizacion sobre el mismo dataset y harness:

| Modelo | Tamano | Velocidad L4 | Composite Core 224 | Switch | Long LW strict | Cobertura tardia | Fugas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B (BF16 LoRA) | 1,29 GB | ~146 tok/s | 0,733 | 74,8 % | 45,0 % | 82,0 % | 0 |
| Qwen3.5-4B (`0.2.0-rc2`) | 2,74 GB | ~93 tok/s | 0,849 | 94,2 % | 75,0 % | 90,2 % | 0 |
| Qwen3.5-4B (`core-soup-50-25-25`) | 2,74 GB | ~93 tok/s | 0,863 | 92,2 % | 72,5 % | 89,5 % | 0 |
| Qwen3.5-9B (NF4 QLoRA) | 5,68 GB | ~45 tok/s | 0,841 | 91,3 % | 57,5 % | 84,5 % | 0 |

Segun la model card, Q4_K_M supera a Q5_K_M (0,830 composite / 65 % Long LW) y a Q8_0 (0,831 / 65 %) sobre los mismos pesos fusionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,74 GB de pesos en Q4_K_M mas overhead de contexto; con `num_ctx 8192` conviene reservar entre 3,5 y 4,5 GB.
- GPU recomendadas: NVIDIA L4 (23,7 GB) es la plataforma de referencia de la model card; cualquier GPU con 6 GB o mas de VRAM es suficiente. A100 y H100 funcionan pero estan sobredimensionadas para este tamano.
- GPU consumer: si cabe en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores. Tambien puede ejecutarse en CPU con llama.cpp u Ollama, a menor velocidad.
- Opciones de despliegue: Ollama 0.40.18 o superior es el requisito explicito por los tensores `ssm_beta_alpha` fusionados; llama.cpp con soporte para la arquitectura Qwen3.5. No se mencionan vLLM ni TGI para este checkpoint.
- Latencia y throughput medidos en L4: ~93 tok/s en generacion sostenida; 0,30-0,34 s por peticion en routing, retrieval y switch; 2,25 s en logwrite corto.
- Configuracion de ejecucion recomendada: `temperature 0`, `presence_penalty 0`, `repeat_penalty 1`, `num_ctx 8192`, stop `<|im_end|>`, renderer y parser `qwen3.5`, thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite Core 224 | Switch | Long LW strict | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| `b2bvic/owned-record-4b-core-gguf` (este) | 4B | 8.192 | 0,849 | 94,2 % | 75,0 % | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen3.5-2B (BF16 LoRA, misma receta) | 2B | no disponible | 0,733 | 74,8 % | 45,0 % | Apache 2.0 | no publicado como GGUF en la informacion disponible |
| Qwen3.5-9B (NF4 QLoRA, misma receta) | 9B | no disponible | 0,841 | 91,3 % | 57,5 % | Apache 2.0 | no publicado como GGUF en la informacion disponible |
| `b2bvic/owned-record-4b-uncorked-gguf` (fase 2) | 4B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en HF |

La comparacion con modelos de proposito general de 4B no es posible con los datos disponibles: las metricas publicadas son especificas de las cuatro tareas de Owned Record y no incluyen MMLU, HumanEval ni GSM8K.

## Limitaciones y advertencias

- Modelo hiperespecializado: fuera de las cuatro tareas de Owned Record (routing, switch, logwrite, retrieval) no hay evidencia de rendimiento; no debe usarse como asistente general.
- Solo ingles declarado; no se documenta soporte multilingue.
- Contexto limitado a 8.192 tokens; las tareas de logwrite largo ya muestran degradacion (cobertura de hechos tardios 90,2 %, strict 75,0 %).
- Rendimiento en casos dificiles desigual: routing hard 73,0 % y multi 68,2 %, lo que implica errores frecuentes en escenarios con multiples dominios solapados.
- Riesgo de alucinacion en la redaccion de logs: aunque la cobertura de hechos tempranos es del 100 %, un 9,8 % de hechos tardios no se recogen; conviene mantener el `--log-guard` y revisiones puntuales.
- Dependencia de version: requiere Ollama 0.40.18 o superior por los tensores SSM fusionados; versiones anteriores pueden fallar al cargar el GGUF.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos; conviene revisar la licencia del base antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de las metricas publicadas.
- Release candidate (`0.2.0-rc2`): la propia nomenclatura indica que la receta puede cambiar en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/b2bvic/owned-record-4b-core-gguf
- Modelo companero Uncorked: https://huggingface.co/b2bvic/owned-record-4b-uncorked-gguf
- Codigo, evaluaciones deterministas y scripts de entrenamiento: https://github.com/b2bvic/sws-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
