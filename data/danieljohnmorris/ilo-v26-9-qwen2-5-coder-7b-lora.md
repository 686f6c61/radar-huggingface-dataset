# danieljohnmorris/ilo-v26.9-qwen2.5-coder-7b-lora

## Resumen

`ilo-v26.9-qwen2.5-coder-7b-lora` es un adaptador LoRA publicado por el usuario danieljohnmorris sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Su objetivo es que el modelo emita programas autonomos del lenguaje `ilo` (extension `.@`) sin incluir ninguna especificacion del lenguaje en el prompt de sistema, es decir, que el conocimiento del lenguaje quede absorbido en los pesos del adaptador. El adaptador se entrena para el compilador `ilo 26.9.0`, verificado como compatible con `ilo 26.10.0`.

El entrenamiento combina SFT enmascarado por prompt sobre un corpus verificado al 100 % por el compilador y RLVR con GRPO contra el binario Rust de `ilo`, seguido de una segunda fase de refresco con trazas de reparacion multi-turno a partir de diagnosticos JSON reales del compilador. Todo el entrenamiento se realizo en local sobre una NVIDIA DGX Spark GB10 en `bf16`, con un gasto externo de API de 0,00 USD.

Es relevante porque demuestra un caso de uso muy concreto: ensenar a un modelo de 7B un lenguaje de programacion propio mediante LoRA y refuerzo verificado por compilador, alcanzando 8/10 en un conjunto congelado de 10 tareas frente a 1/10 del mismo modelo base con una especificacion compacta del lenguaje. El adaptador ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `Qwen/Qwen2.5-Coder-7B-Instruct` |
| Parametros totales | No disponible (adaptador LoRA con rango `r=32`, `alpha=64` sobre todas las proyecciones de atencion y MLP; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador entrenado en `bf16`; el modelo base admite las cuantizaciones habituales de Qwen2.5-Coder-7B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 7B parametros (`Qwen2.5-Coder-7B-Instruct`). El LoRA tiene rango `r=32` y `alpha=64`, y afecta a todas las proyecciones de atencion y MLP, en precision `bf16`. El repositorio ocupa 0,3 GB, coherente con un adaptador de estas caracteristicas.

El entrenamiento se estructuro en dos fases. La fase 1 (Wave 1) consistio en SFT con mascara de prompt sobre un corpus de `ilo` verificado al 100 % por el compilador, seguido de GRPO/RLVR contra el binario Rust de `ilo` con prompts no vistos (`lora-sft-rlvr-v2`, 4/10 en held-out). La fase 2 (Wave 2 refresh) partio de la fase 1 con 165 pasos de optimizador, `lr=8e-5` y un pico de VRAM de 19,09 GB, sobre 1.328 secuencias verificadas al 100 % que combinan tareas de pipelines de datos multi-paso (256 tareas en 10 familias), trazas de reparacion multi-turno con diagnosticos JSON reales de `ilo 26.9.0` y planes de reparacion (`fix_plan`) para 12 clases de error, y ejemplos ancla de la fase 1. Se realizo una auditoria anti-fuga que excluyo estrictamente las 14 tareas congeladas de evaluacion (4 de `gold-pack-v1` y 10 de `feat/ilo-bench`) y sus casi-duplicados por frase y Jaccard, con 0 solapamiento con la evaluacion.

## Capacidades

- Generacion de codigo en el lenguaje `ilo` (`.@`) de forma autonoma, sin especificacion del lenguaje en el prompt de sistema.
- Generacion de programas completos y ejecutables verificados por el compilador `ilo 26.9.0` (compatible con `ilo 26.10.0`).
- Reparacion multi-turno de errores de compilacion a partir de diagnosticos JSON del compilador y planes de reparacion.
- Resolucion de tareas de pipelines de datos multi-paso (256 tareas en 10 familias en el conjunto de entrenamiento).
- Razonamiento de codigo heredado del modelo base Qwen2.5-Coder-7B-Instruct.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada (heredado del modelo base, no documentado para el adaptador).
- Capacidades de agente y razonamiento multi-paso: parcialmente, mediante trazas de reparacion multi-turno con el compilador.
- Modo de razonamiento con etiquetas think: no aplica (`thinking_tokens = 0` para Qwen2.5-Coder segun la model card).

## Casos de uso

- Generacion de programas `ilo` sin especificacion en el prompt: el adaptador permite que un modelo de 7B emita codigo `.@` valido sin cargar la especificacion del lenguaje en el contexto, reduciendo el consumo de tokens de prompt (la model card reporta 469,8 tokens medios en el esquema de 5 terminos frente a 2.119,0 del modelo base con `compact-spec.md`).
- Reparacion automatica de errores de compilacion: el adaptador se entreno con 258 trazas reales de reparacion sobre diagnosticos JSON de `ilo 26.9.0`, por lo que puede integrarse en un bucle de compilacion que reinyecte el error y solicite una correccion.
- Pipelines de transformacion de datos: las 256 tareas de entrenamiento en 10 familias cubren transformaciones multi-paso, adecuadas para generar scripts de procesamiento de datos en `ilo`.
- Evaluacion de modelos en lenguajes de programacion de nicho: sirve como referencia para medir la capacidad de un LoRA de 7B de aprender un lenguaje verificado por compilador frente a un modelo base con especificacion en el prompt.
- Integracion en flujos de CI/CD con verificacion por compilador: al emitir codigo verificable por el binario `ilo`, puede encadenarse a un paso de compilacion y reintento acotado (`retry_cap=2` en la evaluacion).
- Investigacion en RLVR aplicado a generacion de codigo: el recipe SFT + GRPO contra un compilador Rust es un ejemplo reproducible de refuerzo con recompensa verificable para lenguajes propios.
- Prototipado de asistentes de codigo para dominios especificos: el modelo puede adaptarse a otros lenguajes o DSL mediante el mismo esquema de LoRA y verificacion por compilador.

## Benchmarks y rendimiento

Evaluacion en 10 tareas congeladas (`temp=0`, `retry_cap=2`) sobre el mismo modelo base `Qwen/Qwen2.5-Coder-7B-Instruct` en `bf16`. Las 10 tareas se reparten en 4 de `gold-pack-v1` (`schedule-window`, `csv-sales-summary`, `record-normalize`, `typed-rollup`) y 6 de `feat/ilo-bench` (`simple-function`, `with-dependencies`, `data-transform`, `workflow-rollback`, `pipeline-report`, `grade-calculator`). Los tokens siguen el esquema de 5 terminos del Manifiesto `ilo` (spec + generacion + contexto + feedback de error + reintentos; `thinking_tokens = 0` para Qwen2.5-Coder).

| Brazo | Total 10 | Intento 1 | Recuperacion por reintento | `gold-pack-v1` (4) | `ilo-bench` (6) | Tokens medios 5 terminos (cacheados) | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Python (sin restricciones) | 9/10 | 6/10 | 3/4 | 4/4 | 5/6 | 367,1 | 15,74 s |
| Base `ilo` + `compact-spec.md` | 1/10 | 1/10 | 0/9 | 0/4 | 1/6 | 2.119,0 | 31,04 s |
| Wave 1 `ilo` SFT+RLVR (0-spec) | 4/10 | 4/10 | 0/6 | 0/4 | 4/6 | 665,5 | 31,17 s |
| Este adaptador (`lora-7b-wave2-sft`, 0-spec) | 8/10 | 7/10 | 1/3 | 3/4 | 5/6 | 469,8 | 24,69 s |

Veredicto de la puerta estricta Gate G (`gold-pack-v1`): FAIL (3/4 frente a 4/4 de Python; 617,0 frente a 478,2 tokens medios de 5 terminos cacheados). Donde supera al base Python: mayor precision en intento 1 (7/10 frente a 6/10) y menos tokens en `schedule-window` (174 frente a 406), `workflow-rollback` (145 frente a 228), `data-transform` (145 frente a 152), `with-dependencies` (117 frente a 119) y `simple-function` (110 frente a 111), y supero `pipeline-report` mediante recuperacion de error de compilador en el intento 3 (794 tokens), donde el base Python de 7B fallo. Donde falla: `record-normalize` (literales de mapa `mset` en linea largos) y `grade-calculator`.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB; el modelo base de 7B en `bf16` requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion 4 bits alrededor de 4-5 GB (estimacion no reportada en la informacion proporcionada).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA DGX Spark GB10 con pico de VRAM de 19,09 GB en `bf16`. Para inferencia, una RTX 4090 (24 GB) permite cargar el modelo base en `bf16` con el adaptador; GPUs de 16 GB o menos requieren cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 en `bf16`; en GPUs de 8-12 GB solo con cuantizacion del modelo base (el adaptador LoRA es compatible con cuantizacion del base).
- Opciones de despliegue: `transformers` + `peft` (ejemplo de uso en la model card con `PeftModel.from_pretrained`); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: tiempo medio de pared de 24,69 s en la evaluacion de 10 tareas con `temp=0` y `retry_cap=2`; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilo-v26.9-qwen2.5-coder-7b-lora` (este) | LoRA r=32 sobre 7B | No disponible | 8/10 en 10 tareas congeladas; 7/10 en intento 1 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen2.5-Coder-7B-Instruct` con `compact-spec.md` | 7B | No disponible | 1/10 en las mismas 10 tareas | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-Coder-7B-Instruct` (Python sin restricciones) | 7B | No disponible | 9/10 en las mismas 10 tareas (Python) | Apache 2.0 | Hugging Face |
| Wave 1 `ilo` SFT+RLVR (0-spec) | LoRA sobre 7B | No disponible | 4/10 en las mismas 10 tareas | No disponible | No disponible |

La comparativa se limita a los brazos evaluados en la propia model card; no se conocen adaptadores LoRA equivalentes para el lenguaje `ilo` en la informacion proporcionada.

## Limitaciones y advertencias

- Gate G estricto en `gold-pack-v1`: FAIL (3/4 frente a 4/4 de Python), por lo que el adaptador no iguala al modelo base generando Python sin restricciones en ese subconjunto.
- Fallos documentados en `record-normalize` (literales de mapa `mset` en linea largos) y `grade-calculator`.
- El adaptador esta especializado en `ilo 26.9.0` (compatible con `ilo 26.10.0`); cambios de sintaxis o semantica en versiones futuras del compilador pueden degradar el rendimiento.
- La recuperacion por reintento es baja (1/3 en el conjunto de 10 tareas), frente a 3/4 del base Python.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; el entrenamiento con verificacion por compilador reduce la generacion de codigo invalido, pero no se reportan tasas de alucinacion.
- Limitaciones de contexto o idioma: no disponibles; el contexto se hereda del modelo base.
- Restricciones de licencia para uso comercial: la licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `Qwen/Qwen2.5-Coder-7B-Instruct` y del compilador `ilo` (no detallada en la informacion proporcionada).
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026; no hay evidencia de validacion externa ni de mantenimiento continuado.
- El adaptador requiere cargar el modelo base (`Qwen/Qwen2.5-Coder-7B-Instruct`) y aplicar el LoRA con `peft`; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/danieljohnmorris/ilo-v26.9-qwen2.5-coder-7b-lora
- Repositorio del lenguaje `ilo`: https://github.com/ilo-lang/ilo
- Manifiesto `ilo` (esquema de contabilidad de 5 terminos): https://github.com/ilo-lang/ilo/blob/main/MANIFESTO.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
