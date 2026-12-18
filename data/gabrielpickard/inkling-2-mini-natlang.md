# gabrielpickard/Inkling-2-Mini-natlang

## Resumen

Inkling-2-Mini-natlang es un adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de arquitectura MoE con 26.400 millones de parametros totales y 3.400 millones activos por token. El adaptador, desarrollado por el usuario gabrielpickard, especializa el modelo base para ejecutar y autorar programas de NatLang, un framework de lenguaje recursivo tipado para computacion semantica en JavaScript y TypeScript. El entrenamiento combina un calentamiento supervisado de 300 pasos sobre trazas verificadas de ejecucion multi-turno con aprendizaje por refuerzo online GSPO (Group Sequence Policy Optimization) de mas de 600 pasos.

La relevancia del modelo reside en su enfoque de "campeon vivo": el repositorio publica revisiones etiquetadas (`champion-step-XXXXXX`) que reflejan la mejora continua del checkpoint a medida que avanza el RL online. En el benchmark retenido de 24 tareas NatLang con dos semillas emparejadas (48 episodios), el adaptador alcanza una tasa de exito del 75,0% frente al 62,5% del modelo base, una mejora de 12,5 puntos porcentuales. El adaptador ocupa 1,38 GiB con 434 tensores LoRA de rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pases en bucle (recursive language model) |
| Parametros totales | 26,4 B (modelo base) |
| Parametros activos | 3,4 B por token; 5,4 B efectivos en 3 pases en bucle |
| Longitud de contexto | 65.536 tokens (ventana usada durante el entrenamiento RL) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (434 tensores, 1,38 GiB) |
| Biblioteca | `peft` |
| Rango LoRA | `r=32`, `lora_alpha=32`, `target_modules="all-linear"` |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Tamano del repositorio | 8,9 GB |
| Checkpoint actual | `champion-v10-step-000640` (paso RL 640, promovido el 2026-12-15) |
| Revision fuente | `1db88687f` |
| SHA-256 de pesos | `02539da53e06682f...` |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` emplea una arquitectura MoE de 26,4 B de parametros totales con 3,4 B activos por token. El adaptador aprovecha un mecanismo de pases en bucle (recursive language model) que eleva los parametros activos efectivos a 5,4 B repartidos en tres pases. El adaptador LoRA se aplica sobre todas las capas lineales con rango 32, lo que supone 434 tensores y 1,38 GiB de pesos adicionales.

El entrenamiento se estructura en dos fases. Primero, un calentamiento supervisado de 300 pasos sobre trazas verificadas de ejecucion multi-turno en NatLang. Despues, RL online multi-turno con GSPO (Group Sequence Policy Optimization) sobre el harness de ejecucion verificable de NatLang, usando Thinking Machines Tinker y una ventana de contexto de 65.536 tokens. El historial de versiones documenta diez iteraciones (`v1_gspo` a `v10_cognitive`) que escalan la tasa de exito del 32,2% inicial al 76,8% en la version v10, con un total de mas de 600 pasos RL y mas de 16.000 episodios acumulados. La version v10 emplea una tasa de aprendizaje de 7e-7 y un 20% de co-programacion cognitiva contrastada emparejada.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-turno dentro del harness NatLang.
- Autoria idiomatica de programas NatLang: funciones `.nl` tipadas, carpetas invocables y orquestadores TypeScript que pasan suites de confirmacion automatizadas.
- Ejecucion multi-turno de herramientas y REPL: resolucion de extraccion en contexto largo, investigacion multi-documento y analisis de repositorios dentro del REPL JavaScript persistente de NatLang y su runtime de herramientas tipadas.
- Descomposicion recursiva y delegacion: division de tareas complejas en llamadas hijas focalizadas, transferencia de notas privadas compactas (Neuralese) entre etapas y decision de escalado.
- Terminacion estructurada fiable: contratos `return_result` con estados `success`, `blocked` y `failed`, evitando bucles redundantes.
- Soporte de tool calling y function calling a traves del runtime tipado de NatLang.
- Capacidades de agente con razonamiento multi-paso y refinamiento iterativo acotado (`iterateOn`, `escalate`, `semanticRepair`).
- Idiomas: solo ingles.

## Casos de uso

- Automatizacion de pipelines de extraccion de datos: el modelo ejecuta funciones NatLang tipadas con `readout: json` sobre documentos no estructurados, aprovechando la ventana de 65.536 tokens para procesar lotes de documentos en una sola pasada.
- Analisis de repositorios de codigo: dentro del REPL JavaScript persistente de NatLang, el modelo navega arboles de directorios, lee ficheros y produce informes estructurados en tareas de tipo `repo_swe`, donde obtiene un 72,5% de exito en el rubric online.
- Atencion al cliente con clasificacion y enrutamiento: el modelo puede actuar como funcion `nl` con `readout: decision` para clasificar solicitudes y decidir escalados mediante `escalate` cuando la confianza es baja.
- Generacion de codigo asistida por contrato: en pipelines de CI/CD, el modelo autora funciones NatLang que pasan suites de confirmacion automatizadas, con una tasa del 80,8% en la tarea `program_authoring`.
- Investigacion multi-documento con descomposicion recursiva: el modelo divide consultas complejas en llamadas hijas, transmite notas compactas entre etapas y consolida resultados con contratos de terminacion estructurados.
- Orquestacion de agentes en produccion: integrado via endpoint compatible con OpenAI (vLLM o SGLang con `--enable-lora`), el adaptador puede servir como cerebro de agentes que ejecutan programas NatLang con `npx natlang run`.
- Refinamiento iterativo de salidas semanticas: mediante los combinadores `iterateOn` y `semanticRepair`, el modelo corrige salidas que no cumplen el esquema tipado sin intervencion humana.

## Benchmarks y rendimiento

### Benchmark retenido emparejado (split NatLang held-v3 de 24 tareas estratificadas, 2 semillas, 48 episodios)

| Modelo | Tasa de exito | Aprobados / Total | Recompensa media graduada | Turnos medios | Fallos de infraestructura |
|---|---:|---:|---:|---:|---:|
| `thinkingmachines/Inkling-2-Mini` (base) | 62,5% | 30 / 48 | 0,625 | 8,35 | 0 |
| `champion-v10-step-000640` (adaptador) | 75,0% (+12,5 pts) | 36 / 48 | 0,797 | 8,67 | 0 |

### Progresion del entrenamiento RL

| Etapa | Pasos RL | Pasos actualizados | Episodios | Tasa global | Tasa ultimos 20 pasos | Turnos entrenados |
|---|---:|---:|---:|---:|---:|---:|
| v1_gspo | 1-40 | 32 | 640 | 32,2% | 30,9% | 2.832 |
| v2_gspo | 1-120 | 106 | 1.920 | 38,9% | 42,8% | 7.748 |
| v3_idiomatic | 121-300 | 196 | 3.184 | 47,0% | 54,7% | 11.875 |
| v4_stretch | 301-391 | 90 | 1.472 | 39,7% | 40,6% | 11.442 |
| v5_balanced | 391-450 | 55 | 960 | 47,3% | 47,5% | 8.145 |
| v6_clean | 431-464 | 31 | 544 | 50,5% | 48,1% | 3.423 |
| v7_active_band | 451-550 | 103 | 1.936 | 60,3% | 63,1% | 10.679 |
| v8_v6pool_lowlr | 491-550 | 57 | 1.136 | 62,7% | 58,1% | 7.108 |
| v9_balanced | 551-610 | 57 | 1.440 | 64,9% | 61,3% | 7.715 |
| v10_cognitive | 611-656 | 39 | 1.104 | 76,8% | 78,8% | 4.168 |

### Tasas de exito del rubric online en los ultimos 20 pasos (`champion-v10-step-000640`, 378/480 episodios)

| Tarea | Tasa de exito | Aprobados / Total |
|---|---:|---:|
| natlang_grpo | 79,9% | 278 / 348 |
| program_authoring | 80,8% | 42 / 52 |
| repo_swe | 72,5% | 58 / 80 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 26,4 B de parametros; en FP16 requeriria aproximadamente 53 GB, en cuantizacion de 8 bits unos 26 GB y en 4 bits unos 13-14 GB, mas el adaptador LoRA de 1,38 GiB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo base en precision completa requiere GPU de clase A100 80 GB o H100; en cuantizacion 4 bits podria caber en RTX 4090 (24 GB) o similares.
- Cabe en GPU consumer: probablemente en configuraciones cuantizadas a 4 bits en GPU de 24 GB, aunque no se confirma en la documentacion disponible.
- Opciones de despliegue: `transformers` + `peft`, vLLM con `--enable-lora`, SGLang, y endpoint compatible con OpenAI para conectar NatLang via `NATLANG_OPENAI_BASE_URL`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (held-out NatLang) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4 B totales / 3,4 B activos | No disponible | 62,5% | Apache 2.0 | Hugging Face |
| `gabrielpickard/Inkling-2-Mini-natlang` (este) | 26,4 B + LoRA 1,38 GiB | 65.536 tokens | 75,0% | Apache 2.0 | Hugging Face (83 descargas, 1 like) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el harness NatLang; fuera de ese contexto su comportamiento puede degradarse respecto al modelo base.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Es un adaptador PEFT: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` (26,4 B), con el coste de VRAM asociado.
- El repositorio es un "campeon vivo": los pesos se actualizan a medida que avanza el RL online. Aunque las revisiones se etiquetan, el checkpoint por defecto puede cambiar; en produccion conviene fijar una revision concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base (Apache 2.0 segun la model card).
- El benchmark retenido es pequeno (48 episodios), por lo que las diferencias de 12,5 puntos porcentuales tienen intervalos de confianza amplios.
- Requiere el runtime NatLang (JavaScript/TypeScript) y un endpoint compatible con OpenAI para el despliegue completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrielpickard/Inkling-2-Mini-natlang
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto NatLang en GitHub: https://github.com/werg/natlang
- Documentacion de NatLang: https://werg.github.io/natlang/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
