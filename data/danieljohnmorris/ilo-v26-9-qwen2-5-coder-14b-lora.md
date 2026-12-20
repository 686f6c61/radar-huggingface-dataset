# danieljohnmorris/ilo-v26.9-qwen2.5-coder-14b-lora

## Resumen

`ilo-v26.9-qwen2.5-coder-14b-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-14B-Instruct` por el usuario danieljohnmorris. Su objetivo es enseñar al modelo a emitir programas independientes del lenguaje `ilo` (extensión `.@`) sin necesidad de incluir la especificación del lenguaje en el prompt de sistema, algo que el modelo base no consigue de forma fiable.

El entrenamiento combina una primera fase de SFT (1 época, 200 pasos, 1.628 secuencias verificadas que incluyen reparaciones multi-turno del compilador `ilo 26.9.0`) con una segunda fase de GRPO/RLVR (60 pasos, G=4) verificada contra el binario nativo de `ilo` en Linux ARM64. El adaptador tiene rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP, y se entrenó en 4 bits NF4 con `bitsandbytes`.

Es relevante como ejemplo de ajuste fino con recompensas verificables (RLVR) aplicado a un lenguaje de programación de nicho, y porque documenta de forma transparente sus resultados en un benchmark congelado de 10 tareas, incluyendo los casos en los que falla. El repositorio ocupa 0,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 (bitsandbytes, double quant, compute bfloat16); el adaptador en si es safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r=32, alpha=64 (todas las proyecciones de atencion y MLP) |
| Modelo base | Qwen/Qwen2.5-Coder-14B-Instruct |
| Compilador objetivo | ilo 26.9.0 (compatible con 26.10.0) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-14B-Instruct`, un transformer decoder-only de 14.000 millones de parametros orientado a generacion de codigo. El ajuste se realizo con QLoRA en 4 bits NF4 (`bitsandbytes`, doble cuantizacion, computo en `bfloat16`) con rango 32 y alpha 64 en todas las proyecciones de atencion y MLP. El entrenamiento se ejecuto en una NVIDIA DGX Spark GB10 local con un pico de VRAM de hasta 19,83 GB y sin gasto en APIs externas.

El recipe tiene dos fases. La fase 1 de SFT (1 epoca, 200 pasos de optimizacion, `lr=1.5e-4`) uso 1.628 secuencias verificadas al 100%, que incluyen pipelines de datos multi-paso, trazas de reparacion multi-turno del compilador `ilo 26.9.0` cubriendo 12 clases de error y fundamentos basicos. La fase 2 de GRPO/RLVR (60 pasos, G=4, `lr=8e-6`, `kl_beta=0.08`) verifico las respuestas directamente contra el binario nativo de `ilo 26.9.0` en Linux ARM64, con una funcion de recompensa que suma +1,0 por `ilo check` correcto, +2,0 por `stdout` exacto, +0,2 por brevedad condicionada y -0,5 por regurgitacion en tareas de reparacion. Se usaron 467 prompts estrictamente no vistos en SFT (352 prompts nuevos fuera de plantilla y 115 anclas no vistas), con 26 de 60 actualizaciones no nulas, una tasa de reparacion del 94,6% en test y cero regurgitaciones. Se realizo una auditoria anti-fuga que excluyo las 14 tareas congeladas de evaluacion y sus casi-duplicados.

## Capacidades

- Generacion de codigo en el lenguaje `ilo` (`.@`) a partir de instrucciones en lenguaje natural, sin especificacion del lenguaje en el prompt de sistema.
- Reparacion de programas `ilo` a partir de errores del compilador, en trazas multi-turno que cubren 12 clases de error.
- Generacion de programas independientes que imprimen una salida exacta mediante `prnt`.
- Cumplimiento de restricciones de formato estrictas (salida solo de codigo, sin fences de Markdown ni explicaciones).
- Razonamiento de varios pasos para pipelines de datos y tareas de composicion.
- Capacidad de codigo general heredada del modelo base Qwen2.5-Coder-14B-Instruct.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de programas `ilo` desde cero: el adaptador permite pedir al modelo un programa `.@` funcional sin inyectar la especificacion del lenguaje, reduciendo el coste en tokens del prompt en produccion.
- Reparacion automatica de codigo `ilo`: dado un programa y la salida de error del compilador `ilo`, el modelo puede generar una version corregida en un bucle multi-turno, aprovechando que fue entrenado con trazas de reparacion de 12 clases de error.
- Pipelines de datos reproducibles: el modelo puede emitir programas que transforman y resumen ficheros CSV o registros, un caso evaluado en el benchmark con `csv-sales-summary` y `schedule-window`.
- Integracion en herramientas de CI para validacion de codigo `ilo`: el adaptador puede servir como generador de candidatos que despues se verifican con `ilo check` antes de aceptarse, un patron compatible con RLVR.
- Evaluacion de tecnicas RLVR: el adaptador y su recipe documentado sirven como referencia para investigadores que quieran aplicar GRPO con recompensas verificables a lenguajes de programacion de nicho.
- Generacion de codigo en entornos con VRAM limitada: al ser un adaptador LoRA sobre un modelo cuantizado en 4 bits NF4, se puede cargar en GPUs de consumo con suficiente memoria (el pico de entrenamiento fue de 19,83 GB).

## Benchmarks y rendimiento

El autor publica resultados en un benchmark congelado de 10 tareas (4 de `gold-pack-v1` y 6 de `ilo-bench`), con `temp=0` y `retry_cap=2`, evaluando las 4 variantes sobre los mismos pesos base en 4 bits NF4:

| Variante | Total (10) | Intento 1 | Recuperacion en reintento | `gold-pack-v1` (4) | `ilo-bench` (6) | Tokens medios (5-term) | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Python (4-bit NF4) | 9/10 | 6/10 | 3/4 | 3/4 | 6/6 | 325,8 | 8,30 s |
| Base `ilo` + `compact-spec.md` | 3/10 | 3/10 | 0/7 | 0/4 | 3/6 | 2.283,0 | 31,52 s |
| 14B Wave 2 SFT only (0-spec) | 5/10 | 4/10 | 1/6 | 1/4 | 4/6 | 644,1 | 22,88 s |
| Este adaptador (0-spec) | 7/10 | 6/10 | 1/4 | 3/4 | 4/6 | 516,8 | 16,62 s |

El adaptador supera al modelo base con especificacion compacta (3/10) y a la variante solo SFT (5/10), y empata en tasa de acierto al intento 1 con el modelo base en Python (6/10). El autor reporta que el adaptador gana al base Python en `schedule-window` (acierto al intento 1, 174 tokens, 2,8 s frente a fallo en Python con 214 tokens) y en `csv-sales-summary` (acierto al intento 1, 352 tokens, 11,3 s frente a acierto al intento 2 en Python, 553 tokens, 16,8 s). Falla en `record-normalize`, `pipeline-report` y `grade-calculator`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el entrenamiento alcanzo un pico de 19,83 GB en 4 bits NF4, por lo que la inferencia en 4 bits deberia situarse por debajo de esa cifra.
- GPU recomendadas: el autor uso una NVIDIA DGX Spark GB10 para entrenar; para inferencia en 4 bits son razonables GPUs con al menos 16-24 GB de VRAM (por ejemplo RTX 4090, A100 o H100), aunque no se documentan mediciones concretas.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de 24 GB como la RTX 4090 con cuantizacion 4 bits; no se aportan datos de latencia especificos por GPU.
- Opciones de despliegue: carga mediante `transformers` + `peft` + `bitsandbytes` (el ejemplo de la model card usa `AutoModelForCausalLM`, `BitsAndBytesConfig` en 4 bits NF4 y `PeftModel.from_pretrained`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el benchmark reporta tiempos medios por tarea de 16,62 s para el adaptador frente a 8,30 s del base Python y 31,52 s del base con especificacion compacta, medidos en el entorno del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-14B) | 14B base + LoRA r=32 | no disponible | 7/10 (intento 1: 6/10) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-Coder-14B-Instruct base (Python) | 14B | no disponible | 9/10 (intento 1: 6/10) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct base + `compact-spec.md` | 14B | no disponible | 3/10 (intento 1: 3/10) | Apache 2.0 | Hugging Face |
| 14B Wave 2 SFT only (0-spec) | 14B base + LoRA | no disponible | 5/10 (intento 1: 4/10) | no disponible | no disponible |

La comparativa se limita a las variantes evaluadas por el autor sobre el mismo modelo base; no se dispone de datos frente a otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- El autor declara un veredicto `FAIL` en el criterio estricto Gate G (`gold-pack-v1`): empata en tasa de acierto con el base Python (3/4 frente a 3/4), pero no alcanza el umbral de tokens medios (681,5 frente a 489,5) porque 3 intentos fallidos en `record-normalize` consumieron 1.801 tokens.
- Falla de forma consistente en tres tareas del benchmark: `record-normalize`, `pipeline-report` y `grade-calculator`.
- La tasa de recuperacion en reintentos es inferior a la del base Python (1/4 frente a 3/4), lo que indica menor robustez ante correcciones iterativas.
- El adaptador esta especializado en un lenguaje de nicho (`ilo 26.9.0`) y puede degradar el rendimiento en otras tareas de codigo respecto al modelo base; no se aportan mediciones fuera del benchmark de `ilo`.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el uso en produccion deberia acompanarse de verificacion con `ilo check`.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen2.5-Coder-14B-Instruct deben respetarse por separado.
- El adaptador se entreno y evaluo en 4 bits NF4; el comportamiento en otras precisiones no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/danieljohnmorris/ilo-v26.9-qwen2.5-coder-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio del lenguaje ilo: https://github.com/ilo-lang/ilo
- Manifiesto de ilo (contabilidad de tokens): https://github.com/ilo-lang/ilo/blob/main/MANIFESTO.md
