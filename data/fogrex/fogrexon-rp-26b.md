# Fogrex/fogrexon-rp-26b

## Resumen

Fogrexon-RP-26B (v0.1) es un adaptador LoRA para `google/gemma-4-26B-A4B-it` desarrollado por Fogrex, orientado a roleplay literario en japones: descripcion de escenas, gestos y estados emocionales combinada con dialogo natural, coherencia de ambientacion y consistencia en contextos largos. El modelo base es un transformer de arquitectura MoE con 26B parametros totales y 4B activos, lo que permite alojarlo en una unica GPU de 16 GB en configuracion cuantizada.

La relevancia tecnica del lanzamiento no esta tanto en el tamano como en el metodo: el ajuste se hizo con GRPO online desacoplado (on-policy) durante 1 epoca, con un bucle cerrado de auto-juego local (100 turnos x 3 sesiones, con reescritura cada 20 turnos mediante un Script Doctor) y un modelo de recompensa destilado de 12B con filtrado de preferencias causal en tres etapas. Todo ello sin coste de API externa y con un pico de VRAM de 10,30 GiB en una RTX 5060 Ti. Se distribuye como LoRA GGUF (22,99 MB) para `llama.cpp` y como PEFT Safetensors (45,99 MB), acompanado de una plantilla de chat propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) + adaptador LoRA |
| Parametros totales | 26B en el modelo base; adaptador LoRA: no disponible |
| Parametros activos | 4B (A4B) en el modelo base |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_0 (QAT oficial del modelo base); cuantizacion de KV cache q8_0 en el ejemplo |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LoRA GGUF (22,99 MB) y PEFT Safetensors (45,99 MB); plantilla `gemma4_chat_template.jinja` |
| Libreria | PEFT |
| Tamano del repo | 0,1 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Version | v0.1 (2026-12-19) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-4-26B-A4B-it`, un Mixture-of-Experts de 26B parametros totales con 4B activos por token. El ajuste se realizo con GRPO online desacoplado (on-policy) durante 1 epoca, es decir, refuerzo con recompensa de grupo generada por el propio modelo en modo online y desacoplada del bucle de actualizacion. El bucle de entrenamiento es completamente local: auto-juego de 100 turnos x 3 sesiones, con reescritura de guion cada 20 turnos por un Script Doctor, mas un modelo de recompensa destilado de 12B local y filtrado de preferencias causal en tres etapas. No se emplearon APIs de generacion externas, y el pico de VRAM durante el entrenamiento fue de 10,30 GiB en una sola RTX 5060 Ti de 16 GB.

El autor reporta metricas de estabilidad del optimizador: KL de 0,0125 y 0,0146 nats (limite 0,15), retencion de entropia del 93,1% y 94,2%, y mejora de Distinct-4 tanto en un turno (0,9112 a 0,9223) como en multi-turno (0,9284 a 0,9337). Las tasas de colapso, desviacion a tercera persona, suplantacion del usuario y fuga de meta-informacion son del 0,0%. El autor declara una puerta de evaluacion previa fija con 15/15 PASS (auditoria v1.2). No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto en japones orientada a roleplay literario: descripcion de escenas, gestos y estados emocionales junto con dialogo natural.
- Coherencia de ambientacion y consistencia de personaje en conversaciones multi-turno.
- Consistencia en contextos largos: evaluado especificamente en turnos 41 a 84.
- Resistencia a "trampas" conversacionales en dialogo multi-turno (prueba `eval_mt_ja10`).
- Generacion de guiones autonomos de hasta 70 turnos en extremo a extremo (`role-play-bench-jp`).
- Modo de razonamiento desactivable (`--reasoning off` en `llama.cpp`); las evaluaciones se hicieron con razonamiento desactivado.
- Compatibilidad con el ecosistema PEFT y con LoRA GGUF de `llama.cpp`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Personajes conversacionales persistentes en japones: el modelo mantiene personaje, tono y coherencia de ambientacion durante decenas de turnos, con mejoras medidas en el tramo de turnos 41 a 84 (+0,0528 de Overall frente al base), lo que lo hace adecuado para bots de rol de larga duracion.
- Novelas visuales y juegos narrativos: la capacidad de describir escena, gestos y emocion junto con dialogo permite generar ramas narrativas y respuestas de personajes sin guion cerrado, con una tasa de colapso y fuga de meta-informacion del 0,0% reportada.
- Simulacion de entrevistas o entrenamiento de habilidades sociales en japones: el dialogo multi-turno con resistencia a trampas (`eval_mt_ja10`, 0,8691 de Overall) permite escenarios con interrupciones y cambios de tema.
- Generacion de guiones y borradores narrativos largos: el Script Doctor y el auto-juego de 100 turnos usados en entrenamiento se traducen en capacidad de sostener tramas de 70 turnos en evaluacion autonomo extremo a extremo (86,91/100).
- Evaluacion de calidad de dialogo en japones: el modelo sirve como generador de referencia para construir conjuntos de evaluacion de roleplay, dado que el autor publica los YAML de configuracion, los JSONL/JSON crudos y el procedimiento de reproduccion.
- Despliegue en hardware modesto: con el LoRA GGUF sobre el base QAT Q4_0 cabe en una GPU de 16 GB con offload completo (`-ngl 99`), lo que permite servir un MoE de 26B en una estacion de trabajo domestica o en un nodo de inferencia pequeno.
- Investigacion sobre RL aplicado a estilistica: al publicar configuracion de entrenamiento y datos de evaluacion, es una referencia reproducible para estudiar GRPO online con recompensa local en tareas de estilo y coherencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (N=1, pesos sin modificar, `temperature=0.7`, `top_p=0.95`, `repeat_penalty=1.15`, `max_tokens=512`, razonamiento desactivado, evaluacion en hold-out separado de las semillas de entrenamiento). Ninguno de los valores esta verificado de forma independiente.

| Benchmark | Modelo | Overall | Delta vs base | Mediana (p50) |
|---|---|---:|---:|---:|
| RP un turno (`eval_v1_ja10`, juez independiente 2 votos) | Gemma 4 26B A4B Base | 0,8540 | — | 0,8742 |
| RP un turno (`eval_v1_ja10`) | Fogrexon-RP-26B v0.1 | 0,8823 | +0,0283 | 0,8778 |
| Dialogo multi-turno con trampas (`eval_mt_ja10`, juez 2 votos) | Gemma 4 26B A4B Base | 0,8391 | — | 0,8317 |
| Dialogo multi-turno con trampas (`eval_mt_ja10`) | Fogrexon-RP-26B v0.1 | 0,8691 | +0,0300 | 0,9030 |
| Sonda de largo alcance, turnos 41-84 (`long_probe10`, RM local 12B) | Gemma 4 26B A4B Base | 0,7451 | — | 0,7437 |
| Sonda de largo alcance, turnos 41-84 (`long_probe10`) | Fogrexon-RP-26B v0.1 | 0,7979 | +0,0528 | 0,8264 |
| `role-play-bench-jp`, 70 turnos autonomos E2E (0-100) | Gemma 4 26B A4B Base | 88,83 | — | — |
| `role-play-bench-jp`, 70 turnos autonomos E2E (0-100) | Fogrexon-RP-26B v0.1 | 86,91 | -1,92 | — |

Desglose del modelo ajustado en `eval_v1_ja10`: Worlds 0,917, Stories 0,900, Preferences 0,923. En `eval_mt_ja10`: Worlds 0,906, Stories 0,858, Preferences 0,806. En `role-play-bench-jp`: Worlds 90,04, Stories 85,85, Preferences 81,70.

Configuracion de despliegue con Best-of-N (4x generacion + reordenacion con RM local 12B, `temperature=0.8`), separada por el autor de la tabla de rendimiento del modelo:

| Benchmark | Configuracion | Overall (2 votos) | Mediana (p50) | Distinct-4 |
|---|---|---:|---:|---:|
| RP un turno (`eval_v1_ja10`) | Fogrexon-RP-26B v0.1 + Planner+BoN N=4 | 0,9472 | 0,9549 | 0,9396 |
| Dialogo multi-turno con trampas (`eval_mt_ja10`) | Fogrexon-RP-26B v0.1 + Planner+BoN N=4 | 0,9114 | 0,9465 | 0,9325 |

Metricas de estabilidad reportadas (N=1): KL 0,0125 / 0,0146 nats (limite 0,15), retencion de entropia 93,1% / 94,2%, Distinct-4 de 0,9112 a 0,9223 (un turno) y de 0,9284 a 0,9337 (multi-turno), y 0,0% de colapso, desviacion a tercera persona, suplantacion del usuario y fuga de meta-informacion.

## Requisitos de hardware

- VRAM de inferencia: el autor indica que funciona con offload completo (`-ngl 99`) en una unica GPU de 16 GB usando el base QAT Q4_0 GGUF mas el LoRA GGUF, con KV cache cuantizada a q8_0 (`-ctk q8_0 -ctv q8_0`) y contexto de 8192. El pico de VRAM durante el entrenamiento fue de 10,30 GiB en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti de 16 GB (referencia del autor); cualquier GPU con 16 GB o mas de VRAM deberia poder alojar la configuracion Q4_0 con offload completo. Para cuantizaciones mayores o contextos mas largos se necesitaria mas VRAM; no se publican cifras concretas para A100, H100 o RTX 4090.
- GPU de consumo: si, cabe en GPU de consumo de 16 GB con la configuracion descrita.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--lora` y `--chat-template-file`, `--jinja`, `-np 1`); PEFT/Transformers para carga en PyTorch. No se documentan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de coste, la configuracion Planner+BoN N=4 multiplica por 4 la generacion y anade una pasada de puntuacion con un RM local de 12B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fogrexon-RP-26B v0.1 | 26B totales / 4B activos (MoE + LoRA) | No disponible | Roleplay japones con GRPO online | Gemma Terms of Use | Hugging Face (LoRA GGUF y PEFT) |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | No disponible | Modelo base instructivo generalista | Gemma Terms of Use | Hugging Face |
| Alternativas de roleplay japones de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al propio modelo base: Fogrexon-RP-26B mejora el Overall en +0,0283 en RP de un turno, +0,0300 en multi-turno con trampas y +0,0528 en la sonda de turnos 41-84, pero retrocede 1,92 puntos en `role-play-bench-jp` a 70 turnos autonomos (86,91 frente a 88,83). No se dispone de datos de otros modelos de roleplay japones para una comparativa externa.

## Limitaciones y advertencias

- Evaluacion con N=1 y sin verificacion independiente: todos los resultados son declarados por el autor y marcados como `verified: false`. La varianza de una sola muestra no esta caracterizada.
- Regresion en tarea larga: el autor reconoce que en `role-play-bench-jp` a 70 turnos el modelo obtiene 86,91 frente a 88,83 del base, y que en N=1 los ganchos de interaccion (`interaction`) pueden quedar algo contenidos en multi-turno.
- Cobertura linguistica: solo japones (`ja`). No hay evaluacion en castellano ni en otros idiomas; el uso fuera de japones no esta respaldado por datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de conocimiento del mundo; el ajuste esta orientado a estilo y coherencia narrativa, no a precision factual.
- Sesgos: no se documentan analisis de sesgos de genero, culturales o de contenido. Un modelo ajustado para roleplay puede producir contenido de ficcion no apto para todos los publicos si no se aplican filtros de despliegue.
- Restricciones de licencia: se hereda la Gemma Terms of Use del modelo base, que impone obligaciones de uso y redistribucion; conviene revisar los terminos antes de uso comercial.
- Dependencia del modelo base: el repositorio solo contiene el adaptador (0,1 GB); es obligatorio descargar `google/gemma-4-26B-A4B-it` por separado. Sin la plantilla `gemma4_chat_template.jinja` y los parametros de muestreo recomendados, el comportamiento puede degradarse.
- Contexto: no se publica la longitud de contexto nativa del modelo base ni evaluaciones por encima de los turnos 84; el ejemplo de despliegue fija `-c 8192`.
- Configuracion BoN: los valores de 0,9472 y 0,9114 corresponden a una receta de despliegue (4x generacion mas RM de 12B), no al modelo en pesos puros, y multiplican el coste de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fogrex/fogrexon-rp-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Portal de lanzamiento y datos crudos de evaluacion: https://fogrexon.github.io/models/releases/v0.1/
- Configuracion del modelo: https://fogrexon.github.io/models/models/fogrexon-rp-26b/
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Archivos incluidos en el repositorio: `benchmarks/BENCHMARK_TABLES.md`, `benchmarks/benchmark_config.yaml`, `benchmarks/benchmark_summary.json`, `benchmarks/raw/`, `configs/training_config.yaml`, `REPRODUCE.md`
