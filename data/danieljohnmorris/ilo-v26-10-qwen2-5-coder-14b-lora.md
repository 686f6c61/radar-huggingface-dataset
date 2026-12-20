# danieljohnmorris/ilo-v26.10-qwen2.5-coder-14b-lora

## Resumen

`ilo-v26.10-qwen2.5-coder-14b-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-14B-Instruct` por el autor danieljohnmorris. Su objetivo no es mejorar la generacion de codigo general, sino especializar al modelo en el lenguaje de programacion `ilo` (sintaxis de superficie `.@`, version `26.10.0`), un lenguaje experimental con compilador propio. El adaptador se entrena con QLoRA de 4 bits en formato NF4 y un rango `r=32` con `lora_alpha=64`, e incorpora una segunda fase de RLVR con GRPO sobre recompensas deterministas de compilacion y ejecucion.

La relevancia del adaptador radica en que es, segun la model card, el primer adaptador de esta serie que supera un criterio pre-registrado de calidad (`Gate G PASS`) frente a Python sin restricciones sobre el mismo modelo base, evaluado en un conjunto congelado de cuatro tareas (`gold-pack-v1`). Ademas, el entrenamiento se realizo integramente en local sobre una NVIDIA DGX Spark (GB10) con un pico de VRAM de 19,85 GB y coste de API de 0,00 USD.

El repositorio ocupa 0,6 GB y solo contiene los pesos del adaptador, no el modelo base. Para usarlo hay que cargar primero `Qwen/Qwen2.5-Coder-14B-Instruct` y despues aplicar el adaptador con `peft`. La licencia declarada es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct; `r=32`, `lora_alpha=64` |
| Parametros totales | No disponible (adaptador de 0,6 GB; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para entrenamiento; el adaptador se puede aplicar sobre el base en bf16 o cuantizado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-14B-Instruct`, un transformer decoder-only de 14 mil millones de parametros. El entrenamiento se estructura en dos fases. La primera es un SFT balanceado de la "Wave 3" con 140 pasos y `lr=4e-5`, usando 1.123 secuencias `.@` verificadas por compilador y stdout sin avisos, que cubren las 10 familias multi-paso de la Wave 2, 8 familias nuevas de la Wave 3 (registros sucios, coercion segura, puntuacion ponderada) y 199 trazas multiturno de reparacion de compilador con retroalimentacion `ilo check --json`. La segunda fase es un RLVR con GRPO de 40 pasos, `G=4`, `kl_beta=0.08` y `lr=1.5e-5`, sobre 883 prompts estrictamente no vistos en SFT, puntuados de forma determinista por el compilador nativo `ilo 26.10.0` en Linux ARM64 con recompensas de `+1.0` por compilacion correcta, `+2.0` por stdout exacto y `+0.2` por brevedad condicionada a aprobar.

El punto de partida (warm start) fue el adaptador anterior `danieljohnmorris/ilo-v26.9-qwen2.5-coder-14b-lora`, que obtenia 7/10 en el conjunto de 10 tareas y 3/4 en GP4. El autor declara controles anti-fuga: 0 fugas en las 14 tareas congeladas retenidas (4 de `gold-pack-v1` y 10 de `feat/ilo-bench`), auditadas por coincidencia exacta, literales prohibidos, Jaccard de palabras, solapamiento y comprobaciones de 5-gramas, y 0 solapamiento entre prompts de SFT y RLVR.

## Capacidades

- Generacion de codigo en el lenguaje `ilo` (sintaxis `.@`), con enfasis en programas autonomos que imprimen una salida exacta mediante `prnt`.
- Reparacion iterativa de codigo a partir de errores de compilador (`ilo check --json`), gracias a las trazas multiturno de reparacion incluidas en el SFT.
- Razonamiento multi-paso dentro del dominio del lenguaje `ilo`, con familias de tareas como registros sucios, coercion segura y puntuacion ponderada.
- Generacion de codigo Python como capacidad heredada del modelo base Qwen2.5-Coder-14B-Instruct.
- Soporte de conversacion multiturno mediante plantilla de chat (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Capacidad multilingue limitada: el adaptador declara solo ingles; no hay evidencia de soporte para otros idiomas en el dominio `ilo`.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de programas `ilo` a partir de una especificacion en lenguaje natural: el adaptador produce codigo `.@` que el compilador `ilo 26.10.0` valida de forma determinista, lo que permite integrarlo en un bucle de compilacion y ejecucion automatica.
- Reparacion automatica de codigo `ilo` roto: el modelo aprovecha las trazas de reparacion con `ilo check --json` para corregir errores de compilacion en uno o dos intentos, reduciendo la intervencion manual.
- Evaluacion comparativa de lenguajes: el adaptador sirve como brazo experimental para comparar el coste en tokens y la tasa de acierto de `ilo` frente a Python sobre el mismo modelo base, con contabilidad de cinco terminos.
- Educacion y demostraciones del lenguaje `ilo`: el modelo puede generar ejemplos verificados de sintaxis `.@` para documentacion, tutoriales o pruebas del compilador.
- Generacion de codigo asistida en entornos sin conexion: al ser un adaptador pequeno (0,6 GB) aplicable sobre un base cuantizado en 4 bits, se puede desplegar en una estacion de trabajo local con una sola GPU de consumo.
- Pipeline de sintesis de datos para el lenguaje `ilo`: el modelo puede generar candidatos de codigo que despues se filtran con el compilador y se usan para ampliar conjuntos de entrenamiento o pruebas de regresion.
- Integracion en un asistente de programacion especializado: mediante la plantilla de chat y un mensaje de sistema que fuerza salida de codigo sin markdown, el adaptador se puede exponer como endpoint de generacion de codigo `ilo` en un IDE o bot interno.

## Benchmarks y rendimiento

Evaluacion honesta en 10 tareas congeladas retenidas (4 de `gold-pack-v1` y 6 de `feat/ilo-bench`), `temp=0`, `retry_cap=2`, prompt de especificacion de 0 tokens y contabilidad de cinco terminos. Todas las variantes usan el mismo base `Qwen2.5-Coder-14B-Instruct` en 4-bit NF4.

| Brazo | All-10 pass | Att-1 pass | Retry rec | Mean 5t cached | Mean 5t billed | GP4 pass | GP4 5t cached | GP4 5t billed | Mean wall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `base_python` (control) | 9/10 | 6/10 | 3/4 | 325,8 | 459,4 | 3/4 | 489,5 | 785,2 | no disponible |
| `base_ilo_compact_spec` (sin entrenar) | 3/10 | 3/10 | 0/7 | 2.283,0 | 5.152,9 | 0/4 | 2.542,2 | 6.663,0 | no disponible |
| `lora_14b_wave2_rlvr` (v26.9) | 7/10 | 6/10 | 1/4 | 521,5 | 925,6 | 3/4 | 686,8 | 1.197,2 | 16,63 s |
| `lora_14b_wave3_sft` (v26.10, pre-RLVR) | 9/10 | 7/10 | 2/3 | 373,8 | 512,7 | 4/4 | 467,2 | 548,0 | 10,29 s |
| `lora_14b_wave3_rlvr` (este adaptador) | 9/10 | 7/10 | 2/3 | 374,0 | 513,0 | 4/4 | 467,0 | 547,8 | 10,29 s |

Veredicto `Gate G` sobre `gold-pack-v1` (4 tareas congeladas): 4/4 (100 %) frente a 3/4 (75 %) de `14B Base Python`. El coste en cinco terminos sobre `gold-pack-v1` es de 467,0 tokens en cache (-4,6 % frente a Python, 489,5) y 547,8 tokens facturados (-30,2 % frente a Python, 785,2). El autor senala como caveat que en el conjunto completo de 10 tareas empata con `14B Base Python` en 9/10 (aunque mejora en aciertos a primer intento, 7/10 frente a 6/10) y que el base Python sigue siendo algo mas barato en tokens medios en All-10 (325,8 frente a 374,0 en cache) porque el adaptador gasto tres intentos fallidos (860 tokens en cache) en `pipeline-report`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14B en 4-bit NF4 ocupa aproximadamente 8-9 GB de pesos, mas overhead de activaciones y contexto; el adaptador anade 0,6 GB. El propio entrenamiento se realizo en una NVIDIA DGX Spark (GB10) con un pico de 19,85 GB de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10) para entrenamiento y pruebas; para inferencia, GPUs con al menos 16 GB de VRAM en cuantizacion 4-bit (por ejemplo RTX 4080/4090, RTX 5000 Ada, A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, en configuraciones de 16-24 GB con cuantizacion 4-bit NF4 y contexto moderado; en 8 GB no es viable con el base de 14B completo.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` y `peft` (flujo documentado en la model card); vLLM y TGI pueden servir el base con adaptadores LoRA dinamicos; llama.cpp y Ollama requieren fusionar el adaptador en el base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput estimados: el autor reporta un tiempo medio de pared de 10,29 s por tarea en su entorno de evaluacion (DGX Spark GB10, 4-bit NF4, `temp=0`, `retry_cap=2`). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilo-v26.10-qwen2.5-coder-14b-lora` (este) | Adaptador sobre 14B | No disponible | 9/10 All-10, 4/4 GP4, 467,0 tokens cache en GP4 | Apache 2.0 | Hugging Face, 8 descargas |
| `Qwen/Qwen2.5-Coder-14B-Instruct` (base, control Python) | 14B | No disponible | 9/10 All-10, 3/4 GP4, 489,5 tokens cache en GP4 | Apache 2.0 | Hugging Face |
| `danieljohnmorris/ilo-v26.9-qwen2.5-coder-14b-lora` (adaptador previo) | Adaptador sobre 14B | No disponible | 7/10 All-10, 3/4 GP4, 686,8 tokens cache en GP4 | Apache 2.0 | Hugging Face |
| `lora_14b_wave3_sft` (v26.10 pre-RLVR, no publicado como repo independiente) | Adaptador sobre 14B | No disponible | 9/10 All-10, 4/4 GP4, 467,2 tokens cache en GP4 | Apache 2.0 | No disponible como artefacto separado |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de otros adaptadores o modelos especializados en el lenguaje `ilo`. Frente al base sin adaptar, este adaptador mejora la tasa de acierto a primer intento (7/10 frente a 6/10) y el coste en tokens facturados sobre `gold-pack-v1`, pero no supera al base en tokens medios del conjunto completo de 10 tareas.

## Limitaciones y advertencias

- El adaptador esta especializado en un lenguaje experimental (`ilo` 26.10.0) con muy poca adopcion; fuera de ese dominio su comportamiento es el del base Qwen2.5-Coder-14B-Instruct y no aporta mejoras.
- Solo declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas para el dominio `ilo`.
- Riesgo de alucinacion de sintaxis: el modelo puede generar construcciones `.@` que no compilan; el autor mitiga esto con reintentos (`retry_cap=2`) y verificacion por compilador, pero en produccion conviene mantener siempre un paso de validacion con `ilo 26.10.0`.
- El adaptador depende de la version exacta del compilador (`ilo 26.10.0`); cambios de sintaxis o de comportamiento del compilador pueden degradar la tasa de acierto.
- En el conjunto completo de 10 tareas, el adaptador empata con Python en tasa de acierto y es ligeramente mas caro en tokens medios en cache (374,0 frente a 325,8), debido a intentos fallidos en `pipeline-report`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el compilador `ilo` tienen sus propias condiciones que deben revisarse por separado.
- El repositorio tiene 8 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- No se documenta el proceso de fusion del adaptador con el base ni la conversion a GGUF, por lo que el despliegue en llama.cpp u Ollama requiere trabajo adicional no cubierto por la model card.
- El adaptador se entreno con un conjunto pequeno (1.123 secuencias de SFT y 883 prompts de RLVR); la cobertura de casos limite fuera de las familias entrenadas es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/danieljohnmorris/ilo-v26.10-qwen2.5-coder-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Adaptador previo (warm start): https://huggingface.co/danieljohnmorris/ilo-v26.9-qwen2.5-coder-14b-lora
- Compilador `ilo`: https://github.com/ilo-lang/ilo
