# minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF

## Resumen

`minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF` es un adaptador LoRA en formato GGUF (F16, 45,74 MiB) que se aplica sobre el modelo base `Nanbeige/Nanbeige4.3-3B`, un transformer en bucle (looped transformer) de 3.000 millones de parametros con 22 bloques que se ejecutan dos veces (`num_loops = 2`). El adaptador es una conversion del LoRA original de `verycoololiver`, entrenado como destilacion de razonamiento a partir de trazas de modelos tipo Claude Opus 4.6/4.7, y esta pensado para cargarse con `llama.cpp` mediante el flag `--lora`.

Su relevancia practica es acotada pero concreta: permite anadir un modo de razonamiento (thinking) a un modelo pequeno de 3B sin duplicar pesos, ya que el adaptador ocupa menos de 46 MiB y se combina con cualquier cuantizacion oficial del base (por ejemplo `Q4_K_M`). El autor reporta mejoras de 70,0% a 80,0% en exact-match de GSM8K y de 65,0% a 70,0% en cumplimiento de etiqueta de cierre limpia respecto al modelo base.

Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 17 de diciembre de 2026, por lo que debe tratarse como experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer en bucle `nanbeige` con `num_loops = 2` y 22 bloques |
| Parametros totales | No disponible para el adaptador; el base es de 3B (no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | Adaptador en F16; el base admite cuantizaciones GGUF (ejemplo: `Q4_K_M`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA; 308 tensores, 154 pares `lora_a`/`lora_b`) |

## Arquitectura y entrenamiento

El adaptador modifica 154 pesos objetivo en las capas 0 a 21: `attn_q`, `attn_k`, `attn_v`, `attn_output`, `ffn_gate`, `ffn_up` y `ffn_down`, con rango 16 y `alpha = 32`. Como el modelo base es un looped transformer que ejecuta sus 22 bloques dos veces, el adaptador almacena un unico conjunto de bloques (`blk.0..21`) y `llama.cpp` lo aplica a los pesos compartidos en ambas iteraciones del bucle. El fichero GGUF declara `general.architecture = nanbeige`, `adapter.type = lora` y `adapter.lora.alpha = 32.0`.

El entrenamiento del LoRA original es una destilacion de razonamiento sobre tres datasets: `lordx64/reasoning-distill-claude-opus-4-7-max`, `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` y `nohurry/Opus-4.6-Reasoning-3000x-filtered`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La conversion a GGUF se realizo con `convert_lora_to_gguf.py` de `ggml-org/llama.cpp` v1.0.0, y el autor indica que el base requiere una version de `llama.cpp` con soporte de la arquitectura `nanbeige` (el card del base pide `>= v0.4.0`).

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) activado por defecto; el adaptador esta entrenado para razonar con las etiquetas think habilitadas.
- Desactivacion del razonamiento mediante `reasoning_effort: "none"` en la peticion o `--reasoning off` en `llama-server`.
- Cumplimiento mejorado de la etiqueta de cierre de razonamiento (65,0% a 70,0% segun el autor del LoRA original).
- Razonamiento matematico de nivel escolar: GSM8K exact-match de 70,0% a 80,0% respecto al base.
- Compatibilidad con `llama.cpp` (`llama-server`, `--lora`) y apilamiento de multiples LoRA mediante flags `--lora` repetidos, con escalas por peticion en el campo `lora` del cuerpo de la solicitud.
- Soporte de plantilla de chat Jinja (`--jinja`) en `llama-server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: cargando el base `Q4_K_M` con el adaptador en `llama.cpp` se obtiene un modelo de 3B con modo thinking que resuelve problemas aritmeticos de tipo GSM8K, adecuado para entornos sin GPU dedicada donde no se quiere depender de una API externa.
- Prototipado de pipelines de razonamiento en CPU: el adaptador anade menos de 46 MiB al modelo base, por lo que es viable experimentar con destilacion de razonamiento en portatiles o servidores sin acelerador, aceptando el aviso de `CPU_REPACK` que el autor documenta.
- Comparacion de tecnicas de destilacion: al ser un LoRA aislado y apilable, permite medir el efecto de un adaptador de razonamiento sobre el base sin reentrenar ni reempaquetar el modelo completo, util en investigacion sobre destilacion de trazas de modelos grandes a modelos pequenos.
- Evaluacion de cumplimiento de formato de razonamiento: el autor reporta metricas de etiqueta de cierre limpia (65% a 70%), de modo que el adaptador sirve para estudiar la fiabilidad de la estructura thinking en modelos de 3B antes de integrarlos en un agente.
- Servidor de chat ligero con `llama-server`: con `-c 16384 -fa on --jinja --reasoning auto` y los parametros de muestreo del base (`--temp 0.6 --top-p 0.95 --top-k 20`) se puede desplegar un endpoint de generacion con razonamiento conmutable por peticion.
- Composicion con otros LoRA: el soporte de multiples `--lora` con escalas por peticion permite combinar este adaptador de razonamiento con otros adaptadores de dominio sobre el mismo base, ajustando el peso de cada uno en tiempo de inferencia.

## Benchmarks y rendimiento

Datos reportados por el autor del LoRA original (no verificados de forma independiente):

| Metrica | Base | Con adaptador |
|---|---|---|
| GSM8K test exact-match | 70,0% | 80,0% |
| Cumplimiento de etiqueta de cierre limpia | 65,0% | 70,0% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; el autor advierte explicitamente que el recuento de parametros sin verificar no debe usarse para inferir tamano de pesos ni VRAM.
- El adaptador ocupa 45,74 MiB (47.960.768 bytes) en F16 y se suma al peso del base cuantizado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor documenta explicitamente el funcionamiento en CPU con `llama.cpp` (con el aviso `cannot use buft 'CPU_REPACK', fallback to CPU` por tensor, aunque el adaptador carga y se aplica).
- Opciones de despliegue: `llama.cpp` con soporte de arquitectura `nanbeige` (`llama-server`, `--lora`, `--jinja`, `--reasoning auto`), probado con v1.0.0. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Nanbeige4.3-3B) | LoRA rank 16 sobre base 3B | No disponible (ejemplo con 16384) | GSM8K 80,0% con adaptador | Apache-2.0 | GGUF, 0 descargas |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | GSM8K 70,0% | Apache-2.0 | GGUF oficial |
| verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA | LoRA sobre el mismo base | No disponible | Mismo LoRA en formato PEFT | Apache-2.0 | PEFT |

No se dispone de datos comparativos con otros modelos de 3B de razonamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: 0 descargas y 0 likes en el momento de la consulta, con creacion y actualizacion en el mismo minuto; no hay evidencia de uso en produccion.
- El tamano de parametros del base figura como no verificado; no debe inferirse VRAM ni tamano de pesos a partir de ese recuento.
- Requiere una version de `llama.cpp` con soporte de la arquitectura `nanbeige`; versiones anteriores no cargaran el base ni el adaptador.
- En `llama.cpp` solo CPU se registra `cannot use buft 'CPU_REPACK', fallback to CPU` por tensor al cargar el adaptador, lo que implica una ruta de ejecucion mas lenta.
- Las metricas de GSM8K y de cumplimiento de etiqueta de cierre provienen del autor del LoRA original y no han sido verificadas de forma independiente.
- El adaptador esta orientado a razonamiento con thinking habilitado; desactivarlo con `reasoning_effort: "none"` o `--reasoning off` puede degradar el comportamiento esperado.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el LoRA original tienen su propia atribucion que debe conservarse.
- Al ser un adaptador, no es autocontenido: necesita el base `Nanbeige/Nanbeige4.3-3B` en GGUF y la version correcta de `llama.cpp`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF
- LoRA original: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base en GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de destilacion: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset de destilacion: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset de destilacion: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
