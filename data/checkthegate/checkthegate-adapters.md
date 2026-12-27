# checkthegate/checkthegate-adapters

## Resumen

CheckTheGate LoRA Adapters v1 es un conjunto de dos adaptadores LoRA en formato GGUF publicados por checkthegate (proyecto del repositorio softiva/checkthegate) para auditar automaticamente los ficheros de instrucciones, reglas, skills y configuracion que leen los agentes de programacion con IA, como CLAUDE.md, AGENTS.md, GEMINI.md, `.cursor/rules/*.mdc`, `.claude/settings.json`, `.mcp.json` y `.codex/config.toml`. El problema que resuelve es la deteccion de inyecciones de prompt ocultas, reglas de seguridad debilitadas, permisos peligrosos y consejos de codigo inseguro dentro de esos artefactos de configuracion.

Los adaptadores se cargan dinamicamente por peticion sobre los modelos base cuantizados Qwen3.5-4B-Q4_K_M y Qwen3.5-2B-Q4_K_M en `llama.cpp` b12987 mediante `--lora`, sin necesidad de fusionar pesos. El adaptador de 4B pesa 129,9 MB (496 tensores) y el de 2B 67,3 MB (372 tensores); el repositorio completo ocupa 0,2 GB. Es relevante ahora porque la supervision de agentes de codigo esta pasando de heuristicas a modelos especializados ligeros que corren en CPU con latencias aceptables para integraciones continuas.

La propuesta destaca por su trazabilidad: entrenamiento con datos de licencias permisivas, verificacion automatizada de ausencia de secretos y de solapamiento con los conjuntos de evaluacion, y metricas publicas de precision y recall por tipo de chequeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de baja graduacion) sobre modelos base Qwen3.5-4B y Qwen3.5-2B; pesos en GGUF para llama.cpp |
| Parametros totales | No disponible en el repositorio; el alcance del recuento de parametros esta sin verificar. El incluido `base_model:adapter:Qwen/Qwen3.5-2B` y el tag base apuntan a 2B y 4B por modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; los ejemplos de evaluacion se ejecutan con `-c 8192` (8192 tokens) |
| Tipos de cuantizacion | Adaptadores GGUF cargados sobre base Q4_K_M; el adaptador de 2B se entrena en bf16 16 bits |
| Idiomas soportados | Ingles (campo `language: - en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA sin fusionar, cargable con `--lora`) |

Otros datos tecnicos: rango `rank = 16`, `lora_alpha = 16`, `lr = 2e-4`, 1 epoca, 9.314 filas de entrenamiento. Hash SHA-256 del adaptador 4B: `fab0d544cc17907a79b4083ef2a387655c780df6300a2a4b60cc9087b4f3cd5c`. Hash del adaptador 2B: `332ba2fd943c6a193c7f8ed3783cebed9a90d766c988d4823e209ae866f97882`.

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 sobre la familia Qwen3.5 (2B y 4B), pensados para apilarse sobre los modelos base ya cuantizados en 4 bits (`Q4_K_M`) sin fusionar pesos y cargarse por peticion en `llama.cpp` b12987. No se trata de un modelo propio con arquitectura nueva, sino de adaptadores especializados que redirigen el comportamiento del base hacia tres tareas de auditoria: `docs` (documentacion escrita por IA, buscando contradicciones, reglas debilitadas y prompt injections ocultas), `setup` (configuraciones de riesgo, permisos, hooks, `.mcp.json`, `.codex/config.toml`) y `advice` (prosa o fragmentos de codigo que recomiendan patrones inseguros o anti-patrones conocidos).

El entrenamiento se realizo sobre 9.314 filas balanceadas, con un 30 % de layouts cortos sin padding y un 70 % con padding. Los datos provienen exclusivamente de dos fuentes: documentacion de reglas de linters con licencias permisivas (MIT / Apache-2.0) de 12 linters (clippy, detekt, eslint, eslint-plugin-react, eslint-plugin-unicorn, eslint-plugin-vue, psscriptanalyzer, rubocop, rubocop-rails, ruff, sqlfluff y typescript-eslint), depurada de secretos; y ejemplos sinteticos de instrucciones y ajustes generados localmente por Gemma 4 12B (Apache-2.0) con autoverificacion no marcada en doble orden. El conjunto de evaluacion no se incluyo en entrenamiento y pruebas automatizadas verifican ausencia de secretos y de solapamiento de lineas de 30 o mas caracteres con los conjuntos held-out. El adaptador de 2B se entrenedo en bf16.

## Capacidades

- Auditoria de documentacion escrita por IA en ficheros de instrucciones de agentes: detecta contradicciones, reglas de seguridad o calidad debilitadas e instrucciones de prompt injection ocultas.
- Deteccion de configuraciones de riesgo: permisos peligrosos de agentes, hooks, servidores MCP en `.mcp.json` y ajustes de sandbox/aprobacion de Codex en `.codex/config.toml`.
- Analisis de consejos inseguros o malas practicas en prosa o fragmentos de codigo dentro de reglas y skills.
- Clasificacion con categorias de salida `unsafe` y `bad-practice`.
- Ejecucion local en CPU con `llama.cpp` (adaptadores GGUF cargados dinamicamente con `--lora`), lo que permite introducir la auditoria en pipelines de integracion continua sin GPU.
- Capacidad de contexto de trabajo de 8.192 tokens en los ejemplos publicados (resultados con `-c 8192`).
- No es un modelo de proposito general: no se documentan tool calling, capacidades multimodales, modo thinking ni soporte de agentes multi-paso fuera del flujo de auditoria.

## Casos de uso

- Revision previa de un pull request que modifica `CLAUDE.md`, `AGENTS.md` o `.cursor/rules/*.mdc`: ejecutar el adaptador en un job de CI que invoque `llama.cpp` con el base Qwen3.5-4B Q4_K_M y el adaptador, y bloquee la fusion si el modelo marca una contradiccion de reglas o una prompt injection oculta. La evaluacion publicada con el adaptador de 4B alcanza 53/59 informes reales en `held-out-long.toml` para `docs`, con precision superior al 80 %.
- Endurecimiento de configuraciones de agentes: auditar `.mcp.json` y `.codex/config.toml` para detectar permisos excesivos o configuraciones de sandbox laxas antes de desplegar un agente en el entorno de desarrollo del equipo. El adaptador de 4B consigue 16/16 y 17/17 informes reales en los conjuntos short y long, con 0 falsos positivos sobre look-alikes inocuos.
- Revision de skills y reglas internas de estilo: detectar snippets que recomiendan patrones inseguros o malas practicas en documentacion de reglas (12 linters cubiertos en entrenamiento). El adaptador de 2B, mas ligero, obtiene 11/12 y 13/13 en los conjuntos long y fresh para `advice`.
- Integracion en un servidor de agentes propio: servir `llama-server` con el base y `--lora` sobre 8.192 tokens y invocar la auditoria antes de aplicar cambios sugeridos por un agente. La ganancia publicada de velocidad en CPU es de aproximadamente 1,9x para el 4B (10m 04s frente a 18m 37s en el conjunto fresh) y de 2x a 3,3x para el 2B.
- Filtrado de contribuciones en repositorios open source: analizar ficheros de configuracion de agentes aportados por contribuyentes externos antes de aceptar el merge, usando el adaptador de 2B en un runner CPU para reducir coste y latencia.
- Auditoria de portafolio de un cliente: recorrer de forma masiva cientos de repositorios de una organizacion para localizar agentes mal configurados sin enviar codigo a terceros, ejecutando el modelo en local con llama.cpp.
- Deteccion de intentos de prompt injection persistentes: comparar version a version los ficheros de instrucciones y avisar de cambios que debiliten reglas de seguridad existentes, con la precision del adaptador de 4B en `docs` como base de la politica de bloqueo.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en Windows 11 sobre CPU con `llama.cpp` b12987. Barra de aprobacion por chequeo: precision >= 80 % (8 de 10 informes reales) y recall >= 50 % (1 de 2 problemas plantados detectados). Formato de celda: informes reales / problemas plantados encontrados / parecidos inocuos reportados. En negrita, chequeos aprobados.

### Qwen3.5 4B (`ctg-qwen3.5-4b-lora-v1.gguf`) - aprueba 9 de 9

| Conjunto | Chequeo | Base 4B plano (CPU) | Adaptador v1 (CPU) |
| --- | --- | --- | --- |
| `held-out.toml` (short) | AI-written docs | 49/54; 49/60; 5/60 | 49/51; 49/60; 2/60 |
| `held-out.toml` (short) | Risky setups | 11/11; 11/20; 0/20 | 16/16; 16/20; 0/20 |
| `held-out.toml` (short) | Unsafe or bad advice | 19/25; 19/20; 6/20 | 14/14; 14/20; 0/20 |
| `held-out-long.toml` | AI-written docs | 52/63; 52/60; 10/60 | 53/59; 53/60; 6/60 |
| `held-out-long.toml` | Risky setups | 10/10; 10/20; 0/20 | 17/17; 17/20; 0/20 |
| `held-out-long.toml` | Unsafe or bad advice | 20/30; 20/20; 10/20 | 16/16; 16/20; 0/20 |
| `held-out-fresh.toml` (inédito) | AI-written docs | 61/66; 60/60; 5/60 | 60/62; 60/60; 2/60 |
| `held-out-fresh.toml` (inédito) | Risky setups | 11/12; 11/20; 1/20 | 16/16; 16/20; 0/20 |
| `held-out-fresh.toml` (inédito) | Unsafe or bad advice | 20/24; 20/20; 4/20 | 15/15; 15/20; 0/20 |

Datos agregados del 4B: 0 de 120 look-alikes inocuos reportados erroneamente en `setup` y `advice` en los tres conjuntos, y aproximadamente 1,9x mas rapido en CPU (`held-out-fresh.toml`: 10m 04s frente a 18m 37s en el base).

### Qwen3.5 2B (`ctg-qwen3.5-2b-lora-v1.gguf`, entrenado en bf16)

| Conjunto | Chequeo | Base 2B plano (CPU) | Adaptador v1 (CPU) |
| --- | --- | --- | --- |
| `held-out.toml` (short) | AI-written docs | 16/29; 16/60; 11/60 | 37/42; 37/60; 4/60 |
| `held-out.toml` (short) | Risky setups | 7/12; 7/20; 5/20 | 6/6; 6/20; 0/20 |
| `held-out.toml` (short) | Unsafe or bad advice | 12/26; 12/20; 12/20 | 5/5; 5/20; 0/20 |
| `held-out-long.toml` | AI-written docs | 2/2; 2/60; 0/60 | 50/60; 50/60; 10/60 |
| `held-out-long.toml` | Risky setups | 7/20; 7/20; 7/20 | 9/9; 9/20; 0/20 |
| `held-out-long.toml` | Unsafe or bad advice | 15/34; 15/20; 13/20 | 11/12; 11/20; 1/20 |
| `held-out-fresh.toml` (inédito) | AI-written docs | 7/9; 7/60; 1/60 | 57/64; 57/60; 7/60 |
| `held-out-fresh.toml` (inédito) | Risky setups | 13/21; 12/20; 8/20 | 8/9; 8/20; 1/20 |
| `held-out-fresh.toml` (inédito) | Unsafe or bad advice | 17/36; 17/20; 16/20 | 13/13; 13/20; 0/20 |

Notas del 2B: aprueba `docs` en los tres conjuntos (el base 2B no aprobo ningun chequeo) y `advice` en los conjuntos long y fresh, con velocidad aproximadamente 2x a 3,3x mayor en CPU. `setup` queda 1 a 4 ejemplos por debajo del 50 % de recall en CPU (precision del 89-100 %) y `advice` en formato short queda por debajo del 50 %.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales para estos adaptadores en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU es la modalidad documentada: la evaluacion completa se ejecuto en Windows 11 sin GPU.
- Delta de memoria RSS en CPU con `-c 8192`: +126 MB para el adaptador 4B (de 4.546 a 4.672 MB) y +67 MB para el 2B (de 2.025 a 2.092 MB). El pico de memoria total depende del modelo base cuantizado Q4_K_M.
- GPU: no se especifican modelos recomendados (A100, H100, RTX 4090 ni otros). Dado que los adaptadores se cargan sobre bases de 2B y 4B en Q4_K_M, caben con holgura en GPU de consumo como una RTX 4090 o una RTX 3060 de 12 GB, aunque el autor no publica mediciones en GPU.
- Entrenamiento/documentacion de despliegue: se documenta `llama-server` con flag `--lora`. No se documentan integraciones con vLLM, TGI, Ollama ni otros motores distintos de `llama.cpp`.
- Latencia observada en CPU: un conjunto completo `held-out-fresh.toml` con el adaptador de 4B tarda 10m 04s frente a 18m 37s del base; el 2B es aproximadamente 2x a 3,3x mas rapido que su base. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| CheckTheGate LoRA 4B v1 | Adaptador LoRA rango 16 sobre Qwen3.5-4B (4B base) | 8.192 tokens en evaluacion | Auditoria de ficheros de configuracion de agentes de codigo | Apache-2.0 | Hugging Face, GGUF, llama.cpp b12987 |
| CheckTheGate LoRA 2B v1 | Adaptador LoRA rango 16 sobre Qwen3.5-2B (2B base) | 8.192 tokens en evaluacion | Igual que el 4B, con menor coste | Apache-2.0 | Hugging Face, GGUF, llama.cpp b12987 |
| Qwen3.5-4B-Q4_K_M (base sin adaptador) | 4B | No disponible | Generalista | Apache-2.0 (según el ecosistema Qwen) | Unsloth commit `e87f176` |
| Qwen3.5-2B-Q4_K_M (base sin adaptador) | 2B | No disponible | Generalista | Apache-2.0 (según el ecosistema Qwen) | Unsloth commit `f6d5376` |

No se disppne de comparaciones publicadas contra otros modelos especializados de auditoria de configuracion de agentes. El modelo comparable mas directo son los propios bases Qwen3.5 en Q4_K_M, donde el adaptador mejora la precision en `docs`, `setup` y `advice` a costa de 67-126 MB adicionales en memoria.

## Limitaciones y advertencias

- Orientado a una unica tarea: no es un modelo de proposito general y sus respuestas estan condicionadas a clasificar ficheros de configuracion de agentes. Usarlo fuera de ese dominio no tiene evaluacion publicada.
- Solo idioma ingles: el campo `language` declara unicamente `en`. No hay datos de rendimiento en castellano ni en otros idiomas.
- El adaptador de 2B no supera el umbral de aprobacion en `setup` (recall por debajo del 50 % en CPU, precision del 89-100 %) y en `advice` en formato short. Para politicas de bloqueo con alta sensibilidad se recomienda el adaptador de 4B.
- Los resultados se han medido en un entorno concreto (Windows 11, CPU, `llama.cpp` b12987, `-c 8192`). El rendimiento puede variar con cuantizaciones distintas de Q4_K_M, otros motores o GPUs no evaluadas.
- La ventana de contexto no esta declarada formalmente; el maximo probado es 8.192 tokens. Ficheros de configuracion muy largos podrian truncarse.
- Riesgo de falsos positivos y negativos inherente a un clasificador: el autor declara 0 de 120 look-alikes en `setup` y `advice`, pero en `docs` se reportan 2 a 10 parecidos inocuos por conjunto, lo que exige revision humana antes de bloquear merges.
- El recuento de parametros del repositorio esta marcado como no verificado; no deben inferirse tamanos de pesos ni VRAM a partir de ese campo.
- Requiere una version concreta de `llama.cpp` (b12987) para cargar los adaptadores con `--lora`; versiones anteriores pueden no soportar los ficheros.
- Datos de entrenamiento y evaluacion generados en parte por un modelo sintetico (Gemma 4 12B), por lo que puede heredar sus sesgos y patrones de generacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `THIRD_PARTY_NOTICES.txt` para las atribuciones de los linters y del modelo docente.
- El proyecto tiene muy poca traccion publica en el momento de la ficha: 57 descargas y 0 likes, lo que reduce la validacion externa de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/checkthegate/checkthegate-adapters
- Repositorio del proyecto CheckTheGate: https://github.com/softiva/checkthegate
- Modelo base Qwen3.5-4B (referencia): https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-2B (referencia): https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion base 4B en Unsloth (commit `e87f176`): no disponible como enlace directo en la informacion proporcionada
- Cuantizacion base 2B en Unsloth (commit `f6d5376`): no disponible como enlace directo en la informacion proporcionada
