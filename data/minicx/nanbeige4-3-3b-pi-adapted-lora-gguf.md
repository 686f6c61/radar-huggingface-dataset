# minicx/Nanbeige4.3-3B-pi-adapted-lora-GGUF

## Resumen

Nanbeige4.3-3B-pi-adapted-lora-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario minicx a partir del adaptador harness-hub/Nanbeige4.3-3B-pi-adapted, pensado para cargarse sobre el modelo base Nanbeige/Nanbeige4.3-3B mediante la opción `--lora` de llama.cpp. No es un modelo completo, sino un delta de pesos de rango 32 y precisión F16 (91,46 MiB) que modifica las capas de atención y de feed-forward del transformer base.

El adaptador se entrenó con GRPO asíncrono (TRL) sobre el dataset harness-hub/UltraTerminal para operar detrás del agente de código pi con el modo de razonamiento activado. Según la model card del origen, mejora el rendimiento del base en tareas de agente de terminal y de resolución de incidencias de software, lo que lo hace relevante para quienes despliegan agentes de código locales con llama.cpp sobre hardware modesto.

El modelo base es un transformer con bucles (`num_loops = 2`, 22 bloques ejecutados dos veces), una arquitectura poco común que reutiliza pesos en dos pasadas. El adaptador contiene un único conjunto de 22 bloques y llama.cpp lo aplica a los pesos compartidos en ambos bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre transformer con bucles (`nanbeige`, `num_loops = 2`, 22 bloques) |
| Parametros totales | 47,9 M parámetros entrenables en el adaptador (modelo base: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | F16 (adaptador); el base se carga aparte, por ejemplo en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA, 308 tensores, `adapter.lora.alpha = 64.0`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con `alpha = 64` que cubre 154 matrices objetivo en las capas 0 a 21: `attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_gate`, `ffn_up` y `ffn_down`. En total son 308 tensores (`lora_a` / `lora_b`) convertidos a GGUF con `convert_lora_to_gguf.py` de llama.cpp v1.0.0. El modelo base emplea una arquitectura de transformer con bucles: 22 bloques que se ejecutan dos veces (`num_loops = 2`), y el adaptador se aplica a los pesos compartidos en ambas pasadas.

El entrenamiento del adaptador original se realizó con GRPO asíncrono mediante TRL sobre el dataset harness-hub/UltraTerminal, con el modo de razonamiento activado (`enable_thinking=true`, `preserve_thinking=true`) para uso detrás del agente de código pi. La model card del origen reporta mejoras sobre el base en Terminal-Bench 2.1 Pass@1 (46,0% a 58,0%) y en SWE-bench Pro (hard 51) (35,3% a 43,1%) bajo su arnés de evaluación. No se detallan el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable o desactivable (`reasoning_effort: "none"` o `--reasoning off`).
- Ejecución de tareas de agente de código en terminal, orientada al agente pi.
- Uso de herramientas y flujo multi-paso dentro de un arnés de agente (el adaptador se entrenó específicamente para ese escenario).
- Razonamiento con etiquetas think preservadas entre turnos (`preserve_thinking=true`).
- Compatibilidad con llama.cpp mediante `llama-server` y la opción `--lora`.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de código en terminal: el adaptador está entrenado para operar detrás del agente pi con razonamiento activado, de modo que puede encadenar comandos, leer salidas y corregir errores en un bucle multi-paso sobre llama.cpp.
- Resolución de incidencias de software en local: con el base cuantizado en Q4_K_M y el adaptador F16, se puede montar un asistente de parcheo de repositorios en una máquina sin GPU dedicada, usando `llama-server` con `--jinja` y `--reasoning auto`.
- Automatización de tareas de shell: el adaptador mejora el rendimiento en Terminal-Bench 2.1 según la model card de origen, por lo que encaja en pipelines que ejecutan comandos y verifican resultados.
- Integración en CI/CD: el servidor llama.cpp expone una API compatible con OpenAI que permite invocar el modelo desde scripts de integración para tareas de triaje o generación de parches.
- Evaluación comparativa de adaptadores LoRA: al ser un GGUF de 91,46 MiB, se puede intercambiar el adaptador sobre el mismo base para medir el efecto de distintos fine-tunes sin recargar el modelo completo.
- Prototipado de agentes con presupuesto de VRAM reducido: el base de 3B en Q4_K_M más el adaptador cabe en GPU de consumo, lo que permite iterar sobre prompts y configuración de razonamiento antes de escalar a modelos mayores.
- Despliegue en CPU: llama.cpp carga el adaptador en CPU (con un aviso de fallback `CPU_REPACK` a `CPU` por tensor), lo que habilita entornos sin acelerador.

## Benchmarks y rendimiento

Datos reportados en la model card del adaptador de origen (harness-hub/Nanbeige4.3-3B-pi-adapted), no verificados de forma independiente:

| Benchmark | Base | Con adaptador |
|---|---|---|
| Terminal-Bench 2.1 Pass@1 | 46,0% | 58,0% |
| SWE-bench Pro (hard 51) | 35,3% | 43,1% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este adaptador.

## Requisitos de hardware

- VRAM del adaptador: 91,46 MiB en F16, independiente del tamaño del base.
- VRAM total: la del modelo base Nanbeige4.3-3B en la cuantización elegida (por ejemplo Q4_K_M); no se dispone de cifras exactas en la información proporcionada.
- GPU recomendadas: no disponible; al ser un base de 3B, es plausible su ejecución en GPU de consumo como RTX 4090, pero no hay datos confirmados.
- CPU: soportada por llama.cpp; se registra un aviso `cannot use buft 'CPU_REPACK', fallback to CPU` por tensor al cargar el adaptador, que aun así se aplica.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), versión con soporte de arquitectura `nanbeige` (la model card del base pide >= v0.4.0; conversión y pruebas con v1.0.0).
- Latencia y throughput: no disponibles.
- Ejemplo de carga: `llama-server -m Nanbeige4.3-3B-Q4_K_M.gguf --lora Nanbeige4.3-3B-pi-adapted-lora-F16.gguf -c 16384 -fa on --jinja --reasoning auto`.
- Muestreo recomendado: `--temp 1.0 --top-p 0.95 --top-k 20` para uso agéntico y de herramientas; `--temp 0.6 --top-p 0.95 --top-k 20` para razonamiento y chat.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-pi-adapted-lora-GGUF (este) | Adaptador LoRA GGUF sobre Nanbeige4.3-3B | 47,9 M entrenables | no disponible | Apache-2.0 | Entrenado para el agente pi con razonamiento activado |
| harness-hub/Nanbeige4.3-3B-pi-adapted | Adaptador LoRA original (formato no GGUF) | 47,9 M entrenables | no disponible | Apache-2.0 | Fuente de esta conversión; requiere cargarlo con el framework de origen |
| Nanbeige/Nanbeige4.3-3B | Modelo base | no disponible | no disponible | Apache-2.0 | Transformer con bucles, 22 bloques ejecutados dos veces |
| Nanbeige/Nanbeige4.3-3B-GGUF | Base cuantizado en GGUF | no disponible | no disponible | Apache-2.0 | Necesario para cargar este adaptador en llama.cpp |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar el base Nanbeige4.3-3B en GGUF con una versión de llama.cpp que soporte la arquitectura `nanbeige`.
- El adaptador se entrenó con el modo de razonamiento activado; desactivarlo (`--reasoning off` o `reasoning_effort: "none"`) puede degradar su rendimiento.
- Los benchmarks reportados (Terminal-Bench 2.1 y SWE-bench Pro) provienen de la model card del adaptador de origen y no han sido verificados de forma independiente; dependen del arnés de evaluación empleado.
- En llama.cpp sobre CPU se emite un aviso de fallback `CPU_REPACK` a `CPU` por tensor; el adaptador se aplica, pero el rendimiento en CPU no está cuantificado.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este adaptador.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar también las condiciones del modelo base y del adaptador original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minicx/Nanbeige4.3-3B-pi-adapted-lora-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base cuantizado GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/harness-hub/UltraTerminal
- Agente pi: https://github.com/earendil-works/pi
- llama.cpp: https://github.com/ggml-org/llama.cpp
