# abhinav0231/opssmith-eg-qwen3-4b-egpd-v3-8x8

## Resumen

OpsSmith-EG Qwen3-4B (EGPD v3, `8×8`, `step_0039`) es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, publicado por el autor abhinav0231, entrenado con la metodologia Evidence-Grounded Privileged Distillation (EGPD v3) para depuracion multi-fallo de sistemas Linux y DevOps dentro de contenedores Docker aislados. No es un modelo completo, sino un adaptador de rango `r=16` en `bf16` y configuración all-linear que modifica el comportamiento del base sin alterar su arquitectura de transformer.

El adaptador se orienta a agentes capaces de ejecutar comandos de shell y diagnosticar fallos en pilas como FastAPI, Nginx, PostgreSQL o Caddy. El entrenamiento se realizo sobre 300 tareas del dataset `abhinav0231/opssmith-eg` con 2.560 trayectorias repartidas en 40 pasos (`64` trayectorias por paso) sobre una unica GPU A100-SXM4-80GB. La relevancia actual reside en que demuestra una mejora medible sobre el modelo base en tareas de depuracion agente: `6,25 %` de aciertos justificados frente al `2,50 %` del base en la evaluacion de 80 tareas.

La ventana de contexto operativa indicada en la model card es de 16.384 tokens (`max_seq_len=16384`), con presupuestos de 4.096 y 2.048 tokens por turno y un maximo de 14 turnos por episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer subyacente de Qwen/Qwen3-4B con adaptador LoRA (`r=16`, all-linear, `bf16`) |
| Parametros totales | Qwen3-4B base (unos 4.000 millones) + adaptador LoRA r=16, all-linear (parametros del adaptador: no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens configurados en evaluacion; contexto nativo del base Qwen3-4B: no disponible en la informacion |
| Tipos de cuantizacion | Adapter en `bf16` (`adapter_model.safetensors`); cuantizaciones adicionales del adaptador: no disponibles |
| Idiomas soportados | Ingles (`en`) segun metadatos del autor; capacidades multilingues heredadas de Qwen3-4B: no verificadas |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA para `transformers` y `vLLM` con `--enable-lora`) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | peft / transformers; compatible con vLLM LoRA |
| Tamano del repositorio | 4,0 GB (incluye pesos raiz y checkpoints del paso 4 al 39) |
| Dataset de entrenamiento | abhinav0231/opssmith-eg (300 tareas) |

## Arquitectura y entrenamiento

El adaptador se apoya en Qwen3-4B, un transformer denso de 4.000 millones de parametros. Sobre el se entrena un LoRA `r=16` en `bf16` con todas las capas lineales adaptadas. El entrenamiento emplea EGPD v3 (Evidence-Grounded Privileged Distillation), una combinacion de destilacion con señal privilegiada de profesor y refuerzo por politica optimizada (GSPO) para tareas de depuracion de multiples fallos en contenedores Docker.

EGPD v3 introduce tres cambios sobre la version anterior: (1) normalizacion GSPO decoupled entre grupos binarios mixtos pass/fail y grupos `evidence_fallback` de tipo all-fail, evitando la dilucion de gradiente de 4x-8x; los grupos mixtos reciben gradiente binario al 1,0x y los all-fail actuan como ancla de evidencia con peso `eff_fallback_weight = 0.30` (bajando a 0.15 en fase RL pura). (2) Graduacion monotona de lambda en tres fases: arranque en frio a `0.30`, decaimiento coseno `0.30 → 0.12`, latch de graduacion en el paso 29 y descenso posterior a `0.000` fijado en el paso 41. (3) Batching `8×8` con 64 trayectorias por paso y escala de recompensa injustificada de 0.5 alineada con `opdvr_sign_gate`.

El entrenamiento completo documentado cubre del paso 0 al 39 (2.560 trayectorias), con learning rate 1,5e-5, decaimiento coseno a `min_lr_ratio=0.15`, 4 pasos de warmup y actividad de grupos binarios mixtos en 38 de los 40 pasos, incluidos 26 pasos consecutivos (pasos 14 a 39). El checkpoint evaluado (`step_0039`) corresponde a un valor de lambda de 0,008, justo antes de la fase de RL pura.

## Capacidades

- Generacion de comandos de shell y ejecucion de diagnosticos secuenciales en entornos Linux.
- Depuracion de fallos sobre pilas concretas: `fastapi_sqlite`, `nginx_upstream`, `postgres_api` y `caddy_sqlite`.
- Razonamiento de multiples fallos encadenados (`chain2`), aunque con tasa de exito baja (`0 %` en el checkpoint presentado).
- Modo de pensamiento activado (etiquetas think de Qwen3 ChatML) con historial completo entre turnos.
- Gestion de conversaciones multi-turno con presupuesto de hasta 14 turnos y 4.096/2.048 tokens por turno.
- Tareas de DevOps en general y de administracion de sistemas (los tags del autor lo orientan a linux, devops y agents).
- Habilidad de generacion de texto general heredada del base Qwen3-4B (no cuantificada en el adaptador).
- Capacidades especiales del base (codigo, matematicas, razonamiento general) no reentrenadas ni verificadas en esta ficha.

## Casos de uso

- Depuracion automatizada de servicios en produccion: el adaptador puede inspeccionar logs, ejecutar comandos de diagnostico y proponer cambios en pilas FastAPI, Nginx o PostgreSQL, aprovechando su entrenamiento especifico sobre tareas de fallos en aislamiento Docker.
- Generacion de comandos para operaciones SRE: ante un incidente, el modelo emite comandos verificables y justificados por evidencia recogida de la salida de comandos anteriores, lo que reduce las correcciones a ciegas (tasa de acierto injustificado del `0,0 %` en el checkpoint evaluado).
- Automatizacion de entornos de staging con Docker: util para pruebas de resistencia donde se inyectan fallos y se requiere un agente que intente recuperar la configuracion de manera reproducible.
- Formacion y evaluacion de agentes de shell: sirve como referencia para investigadores que quieren comparar politicas de agentes en tareas de depuracion multi-fallo con evaluacion limpia.
- Integracion via vLLM con enrutado por adaptador: puede cargarse junto al Qwen3-4B base y servirse mediante `--enable-lora` para abrir un endpoint de chat/agente, lo que resulta util para pipelines de chatops.
- Analisis de problemas de configuracion de proxies y servidores web: los casos `nginx_upstream` y `caddy_sqlite` están en el entrenamiento, por lo que es un uso realista incluso sin entorno aislado si se limita la interaccion a comandos de lectura.
- Asistencia a tareas de formacion Linux: el modo pensamiento junto con la baja tasa de comandos vacios (`1,89 %`) ayuda a construir demostraciones paso a paso para perfiles junior.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre `n=80` tareas (40 `id_test` + 40 `ood_test` de la pila no vista `caddy_sqlite`), con modo pensamiento activado, `temperature=0.6`, `top_p=0.95`, 14 turnos maximos, `max_seq_len=16384` y contenedores Docker limpios.

| Modelo | Overall Pass | Justified Pass | id / ood Pass | Multi-fault (chain2) | ev_cov (ID / OOD) | Fix conversion (pass con ev=1.0) | guess / unjustified | empty_cmd |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen/Qwen3-4B | 2,50 % (2/80) | 2,50 % (2/80) | 2,5 % / 2,5 % | 0 % | 38,1 % (17,5 % / 58,8 %) | 7,1 % (2/28) | 15,0 % / 0,0 % | 17,92 % |
| EGPD v2 step_0049 | 5,00 % (4/80) | 5,00 % (4/80) | 5,0 % / 5,0 % | 0 % | 65,6 % (48,8 % / 82,5 %) | 8,7 % (4/46) | 6,25 % / 0,0 % | 5,60 % |
| EGPD v2 step_0084 | 6,25 % (5/80) | 5,00 % (4/80) | 5,0 % / 7,5 % | 5,0 % (1/20) | 56,7 % (38,3 % / 75,0 %) | 10,5 % (4/38) | 10,0 % / 1,25 % | 2,86 % |
| EGPD v2 step_0099 | 2,50 % (2/80) | 2,50 % (2/80) | 2,5 % / 2,5 % | 0 % | 59,0 % (34,2 % / 83,8 %) | No disponible | 8,75 % / 0,0 % | 5,68 % |
| EGPD v3 step_0039 | 6,25 % (5/80) | 6,25 % (5/80) | 7,5 % / 5,0 % | 0 % | 58,1 % (38,8 % / 77,5 %) | 12,8 % (5/39) | 13,75 % / 0,0 % | 1,89 % |

Notas: la metrica `ev_cov` mide cobertura de evidencia; `id_test` corresponde a 40 tareas en distribucion y `ood_test` a 40 tareas de `caddy_sqlite` no vistas en entrenamiento. El autor reporta maximos historicos en `justified pass` (2,5x base), `id_test pass` (3,0x base), `fix conversion` y estabilidad de formateo.

## Requisitos de hardware

- VRAM para inferencia del modelo completo (base + adaptador): aproximadamente 8-10 GB en `bf16` para pesos del Qwen3-4B mas overhead de KV cache a 16.384 tokens; en cuantizacion 4 bits el conjunto baja a unos 2,5-3 GB (la ficha no documenta una cuantizacion oficial del adaptador, por lo que la cifra es estimada).
- GPUs recomendadas: A100-SXM4-80GB fue la usada en entrenamiento (1 unidad, `16 CPU / 80 GB RAM`); para inferencia con la ventana de 16.384 tokens son razonables A100 40/80GB, H100 o L40S.
- Cabe en GPU de consumo: si, por ejemplo RTX 4090 (24 GB) con margen amplio en `bf16`, y RTX 3090 (24 GB); una RTX 3080 Ti (12 GB) exige cuantizacion o recortar la ventana.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64` (paso de生产要素 recomendado en la model card); la integracion via `transformers`+`peft` tambien es valida; llama.cpp y Ollama no estan documentados por el autor, por lo que no hay garantia de conversion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo think | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen/Qwen3-4B (base) | ~4.000 M | 16.384 en configuracion de evaluacion (nativo Qwen3: no disponible) | Si (etiquetas think) | Apache-2.0 | Hugging Face / vLLM / Ollama |
| OpsSmith-EG EGPD v2 (paso 49/84/99) | 4.000 M + LoRA r=16 | 16.384 en evaluacion | Si (etiquetas think) | Apache-2.0 | Hugging Face (mismo autor) |
| OpsSmith-EG EGPD v3 step_0039 | 4.000 M + LoRA r=16 | 16.384 en evaluacion | Si (etiquetas think) | Apache-2.0 | Hugging Face (mismo autor) |

Comparativa contextual: dentro de la misma familia, EGPD v3 iguala el mejor `overall pass` de EGPD v2 (`6,25 %` en `step_0039` frente a `step_0084`) en menos pasos y mejora `justified pass` (`6,25 %` frente a `5,00 %`), `id_test` (`7,5 %` frente a `5,0 %`) y la conversion de arreglos (`12,8 %` frente a `10,5 %`). La cobertura de evidencia de v3 (`58,1 %`) es inferior a la de v2 en su mejor paso (`65,6 %`). Como referencia externa, no se dispone de resultados paritarios para otros modelos de agentes sobre el dataset `opssmith-eg`; la comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito baja en terminos absolutos: `6,25 %` de aciertos justificados en 80 tareas; no es un modelo para uso autonomo sin supervision.
- Fallos multi-fallo (`chain2`): `0 %` de exito en el checkpoint presentado; no resolver problemas con multiples causas encadenadas.
- Sobrerrepresentacion de ingles: la model card lo etiqueta como `en`; el comportamiento en castellano u otros idiomas de Qwen3-4B no esta evaluado.
- Riesgo de alucinacion de comandos: el modelo puede proponer correcciones plausibles pero injustificadas (`guess` del 13,75 % segun la metrica del autor); nunca deberia ejecutarse con privilegios de produccion sin validacion humana.
- Dependencia del modo pensamiento y del chat template ChatML: desactivar las etiquetas think del base probablemente degrada el rendimiento; no hay evaluacion sin modo pensamiento.
- Sesgos conocidos: al estar entrenado en un conjunto de 300 tareas limitado a cuatro pilas, puede sobreajustar a patrones de esas pilas y fallar en configuraciones novedosas.
- El adaptador requiere cargarse junto con Qwen/Qwen3-4B; no es un modelo autocontenido y no debe servirse sin el base.
- El repositorio incluye checkpoints intermedios ademas del peso raiz; conviene verificar que se carga el adaptador raiz (`adapter_model.safetensors`) y no un checkpoint intermedio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero esa licencia aplica al adaptador; el uso del base Qwen3-4B tambien debe cumplir su licencia Apache-2.0.
- Los datos de benchmarks son del autor, sin evaluacion independiente, y cubren solo 80 tareas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/abhinav0231/opssmith-eg-qwen3-4b-egpd-v3-8x8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/abhinav0231/opssmith-eg
- Repositorio de codigo y informe completo: https://github.com/theabhinav0231/Evidence-Grounded-Privileged-Distillation
- Version anterior (EGPD v2): https://huggingface.co/abhinav0231/opssmith-eg-qwen3-4b-egpd-v2
- Paper, blog y demos adicionales: no disponibles en la informacion proporcionada.
