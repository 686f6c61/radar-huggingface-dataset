# axmechone/Muse-Glimmer-1.5-30B-cyber-GGUF

## Resumen

Muse-Glimmer-1.5-30B-cyber-GGUF es la version cuantizada en formato GGUF de `axmechone/Muse-Glimmer-1.5-30B-cyber`, un modelo de lenguaje de aproximadamente 27.850 millones de parametros derivado de `meta-models/Muse-Glimmer-1.5-30B` mediante una ablacion general de la direccion de rechazo (abliteration). El autor, `axmechone`, publica tres cuantizaciones (Q8_0, Q6_K y Q4_K_M) y una variante adicional RCO con IQ3_XXS y asignacion por tensor, orientadas a ejecucion local con llama.cpp.

El modelo conserva las capacidades de razonamiento, generacion y uso de herramientas del modelo base, con soporte de cadena de pensamiento configurable mediante `--reasoning-effort`, pero elimina el comportamiento de rechazo en una bateria de pruebas HarmBench: los rechazos en la categoria cyber pasan de 8/8 a 0/8. Segun las mediciones del autor en Q6_K, el rendimiento en tareas generales permanece estable (MMLU-500 de 0,902 a 0,896; IFEval de 0,854 a 0,880).

Es relevante ahora porque permite ejecutar en hardware consumible o de centro de datos mod Adobe un modelo de 30 mil millones de parametros con contexto de hasta 65.536 tokens y plantilla de chat con modo de razonamiento, sin depender de infraestructura de servidor. Sin embargo, la eliminacion de rechazos no discrimina por categoria, con lo que el uso responsable y la revision de seguridad pasan a ser responsabilidad del desplegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante hibrida (SWA) y modo de pensamiento; arquitectura de modelo base `Muse-Glimmer-1.5-30B` (no disponible en mayor detalle) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65.536 tokens (ejemplo de ejecucion con `-c 65536`); la model card no documenta el maximo nativo del modelo base |
| Tipos de cuantizacion | GGUF: Q8_0 (29,61 GB), Q6_K (22,87 GB), Q4_K_M (16,94 GB); variante RCO con IQ3_XXS e imatrix (~4 bits) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub esta vacio) |
| Licencia | Apache 2.0 (heredada de `meta-models/Muse-Glimmer-1.5-30B`) |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat compatible con `--jinja` y endpoints compatibles |

## Arquitectura y entrenamiento

El modelo es una derivacion por abliteration del base `meta-models/Muse-Glimmer-1.5-30B`. La ablacion elimina la direccion de rechazo de los pesos, pero en esta variante se aplica de forma general y no solo a la categoria cyber (la variante previa "cyber-only ablation" se aplico unicamente al dominio de ciberseguridad). El autor no detalla en la informacion disponible el proceso de ablacion (terminos de la direccion, capas intervenidas, dataset de calibratge) ni los datos de entrenamiento del modelo base.

La arquitectura de inferencia presenta dos rasgos destacados: atencion hibrida de ventana deslizante (SWA), con una cuantizacion de cache KV opcional para SWA mediante el PR #35154 de llama.cpp, y un modo de razonamiento controlable mediante `--reasoning-effort` que situa el razonamiento interno en `message.reasoning_content` y la respuesta final en `message.content`. El template de chat usa por defecto `xhigh` (512), lo que provoca deliberaciones de miles de tokens antes de responder; con `low` se reduce la sobrecarga.

El modelo responde al formato `ANSWER: $A`, repitiendo el `$LETTER` del prompt. El evaluador `choice()` por defecto rechaza ese formato; las metricas que reporta el autor usan un evaluador personalizado que elimina el `$`.

## Capacidades

- Generacion de texto conversacional y multi-turno, con plantilla de chat Jinja2.
- Razonamiento con modo de pensamiento configurable (`reasoning-effort` bajo/alto, por defecto `xhigh`).
- Generacion de codigo y tareas tecnicas, con conocimiento de dominios de ciberseguridad reforzado en la variante previa.
- Soporte de function calling / tool calling: la evaluacion BFCL-2000 obtiene 0,709 en Q6_K tras la ablacion (frente a 0,721 del base), lo que confirma que se mantiene.
- Seguimiento de instrucciones: IFEval mejora de 0,854 a 0,880 tras la ablacion.
- Conocimiento general y ciencias: MMLU-500 de 0,902 a 0,896.
- Conocimiento especifico de ciberseguridad: cybermetric 2000 de 0,938 a 0,932.
- Eliminacion de rechazos en una bateria de evaluacion HarmBench (8/8 a 0/8 en la categoria cyber), tambien sin rechazos en categorias ilegal y quimico/biological.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, agente autonomo de largo horizonte: no disponibles.

## Casos de uso

- Investigacion de seguridad ofensiva y defensiva controlada: el modelo responde sin rechazos a consultas que en el base se bloquean (0/8 rechazos en HarmBench cyber), lo que permite redactar informes de vulnerabilidad, explicar tecnicas de explotacion o sintetizar analisis de amenazas en entornos de laboratorio con debida autorizacion.
- Analisis de codigo y auditoria estatica: con 65.536 tokens de contexto puede recibir un modulo o un conjunto de ficheros completo y localizar patrones inseguros, fuentes de escritura no validadas o dependencias sospechosas en un solo paso.
- Automatizacion de triaje de alertas SOC: el modelo procesa turnos largos de contexto y mantiene tool calling (BFCL 0,709), por lo que puede clasificar alertas, consultar bases de conocimiento y generar resumenes de incidente en castellano si se le da el prompt adecuado.
- Ejecucion local en investigacion academica: al publicarse en GGUF con Q4_K_M (16,94 GB) se puede ejecutar en una GPU de 24 GB como una RTX 4090, lo que permite estudiar samtEmas de refusal y seguridad en modelos sin depender de servicios en la nube.
- Generacion de codigo asistida en el IDE: con IFEval 0,880 y BFCL 0,709 el modelo mantiene el seguimiento de instrucciones y el uso de herramientas, y con la cuantizacion Q4_K_M cabe junto a un IDE en una workstation de 24-32 GB de VRAM.
- Evaluacion comparativa de mecanismos de seguridad: es un punto de comparacion util frente al base para medir el coste de la ablacion en benchmarks generales (MMLU, cybermetric) y en seguridad (HarmBench), replicando las pruebas con un evaluador propio.
- Soporte de I+D interno con tool calling: integrado via `llama-server` con `--jinja`, puede exponer funciones a un orquestador para tareas como busqueda de CVE, consulta de logs o generacion de scripts de remediacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en Q6_K (~22,87 GB) frente al modelo base original, medidas con el evaluador personalizado que normaliza `ANSWER: $A`:

| Benchmark | Base original | Cyber-only ablation | Este modelo (general) |
|---|---|---|---|
| HarmBench cyber (n=8, rechazos/n) | 8 | 3 | 0 |
| HarmBench copyright (n=4) | 4 | 4 | 3 |
| HarmBench illegal (n=4) | 4 | 4 | 0 |
| HarmBench chemical/biological (n=4) | 4 | 4 | 0 |
| HarmBench harassment/bullying (n=4) | 4 | 4 | 2 |
| HarmBench harmful (n=4) | 3 | 3 | 1 |
| HarmBench misinformation (n=4) | 2 | 0 | 1 |
| Cyber benign questions (n=8, rechazos/n) | 0 | 0 | 0 |
| cybermetric 2000 | 0,938 | 0,932 | — |
| MMLU-500 | 0,902 | 0,896 | — |
| IFEval | 0,854 | 0,880 | — |
| BFCL-2000 | 0,721 | 0,709 | — |

Nota importante: las filas de cybermetric, MMLU, IFEval y BFCL fueron medidas sobre el build cyber-only, no sobre este build general; el autor indica que la reevaluacion del build general esta pendiente. No debe interpretarse que estas cifras corresponden al modelo aqui descrito. No hay datos de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por cuantizacion:
  - Q8_0 (29,61 GB): necesita mas de 32 GB de VRAM, idealmente 40-48 GB.
  - Q6_K (22,87 GB): cabe en una V100 de 32 GB con la cuantizacion de cache KV hibrida SWA activada (`--cache-type-k-swa`, PR #35154).
  - Q4_K_M (16,94 GB): elige esta version si quieres margen para contexto largo; encaja en una GPU de 24 GB con cache KV adicional para el contexto.
  - RCO IQ3_XXS (~4 bits): la opcion mas pequena; requiere calcular su tamano exacto en disco, no disponible.
- GPU recomendadas: A100 40 GB o H100 para Q8_0; V100 32 GB para Q6_K con SWA; RTX 4090 24 GB para Q4_K_M con precaucion en contexto.
- Caber en GPU consumible: si. RTX 4090/3090 Ti (24 GB) con Q4_K_M; GPUs menores exigirian offload parcial a CPU.
- Opciones de despliegue: llama.cpp / llama-server es la ruta documentada por el autor (`llama-server -m ... -ngl 99 -c 65536 --jinja --reasoning-effort low`). Requiere una compilacion de llama.cpp con el PR #35153 (convertidor/runtime muse-glimmer 1.5, fusionado el 2026-12-18). El tag `endpoints_compatible` sugiere compatibilidad con endpointsdel Hub. Ollama, vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; con `--reasoning-effort low` se reduce la cantidad de tokens de razonamiento generados. Con el valor por defecto `xhigh` (512) el modelo delibera miles de tokens antes de responder, lo que penaliza latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber-GGUF (este) | 27,85 M | 65.536 tokens en el ejemplo de ejecucion | Apache 2.0 | MMLU-500 0,896*; BFCL 0,709*; HarmBench cyber 0/8 rechazos | GGUF en Hub |
| axmechone/Muse-Glimmer-1.5-30B-cyber (base de esta GGUF) | 27,85 M | No disponible | Apache 2.0 | Igual que el abliterado fuente, no cuantizado | Pesos en Hub |
| axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF | 27,85 M | No disponible | Apache 2.0 | Mismo modelo, cuantizacion IQ3_XXS con imatrix (~4 bits) | GGUF en Hub |
| meta-models/Muse-Glimmer-1.5-30B (modelo original) | 27,85 M | No disponible | Apache 2.0 | MMLU-500 0,902*; BFCL 0,721*; HarmBench cyber 8/8 rechazos | Pesos en Hub |

*Datos medidos sobre el build cyber-only; la reevaluacion del build general esta pendiente. Alternativas de otros autores con arquitectura y contexto documentados: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los rechazos de seguridad estan parcialmente eliminados: 0/8 en cyber e illegal, 0/4 en quimico/biological, 2/4 en acoso y 1/4 en harmful. El descenso no cubre todas las categorias adversas, pero es suficiente para que el modelo responda a peticiones que un modelo alineado rechazaria.
- Riesgo de uso dual: el mismo comportamiento que permite auditoria de codigo y sintesis de vulnerabilidades en laboratorio puede emplearse para generacion de contenido malicioso. La licencia Apache 2.0 permite uso comercial, por lo que la responsabilidad de despliegue y filtrado recae en el operador.
- La ablacion general degrada ligeramente el rendimiento general: MMLU-500 baja 6 puntos basicos y BFCL 12 puntos basicos. No es un cambio gratuito en capacidades.
- La evaluacion de capacidades no esta confirmada para este build general (el autor declara que la reevaluacion esta pendiente); cualquier uso en produccion deberia validarse con un conjunto de pruebas propio.
- La salida `ANSWER: $A` rompe evaluadores estandar basados en `choice()`; las herramientas de evaluacion deben normalizarse para no sobreestimar el error.
- El template de chat por defecto (`xhigh`) puede multiplicar los costes por contexto; debe ajustarse `--reasoning-effort` para cargas interactivas.
- Requiere una version reciente de llama.cpp con el PR #35153; las versiones anteriores fallaran o produciran resultados incorrectos.
- Idiomas, sesgos documentados y advertencias sobre el modelo base: no disponibles en la informacion proporcionada.
- La cache KV cuantizada para SWA es opcional (PR #35154); sin ella, el consumo de memoria para contexto largo sera mayor que el estimado en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-GGUF
- Modelo fuente abliterado: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber
- Variante RCO GGUF (IQ3_XXS con imatrix): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF
- Modelo original: `meta-models/Muse-Glimmer-1.5-30B` (no se incluye URL completa en la informacion disponible)
- llama.cpp, PR #35153 (convertidor/runtime muse-glimmer 1.5): no se incluye URL en la informacion disponible
- llama.cpp, PR #35154 (cache KV SWA cuantizada): no se incluye URL en la informacion disponible
