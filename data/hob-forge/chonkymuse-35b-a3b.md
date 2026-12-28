# Hob-forge/ChonkyMuse-35B-A3B

## Resumen

ChonkyMuse-35B-A3B es un adaptador LoRA de post-entrenamiento publicado por Hob-forge para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, bajo licencia Apache-2.0. No es un modelo completo, sino un delta de pesos de 24,38 MiB (formato GGUF LoRA) y 24,39 MiB (formato PEFT safetensors) que se aplica sobre el base sin duplicar sus pesos.

El adaptador se ha construido integramente en local mediante destilacion multi-profesor ("Multi-Teacher Council") con verificacion ejecutable a partir de seis profesores abiertos: Qwen3.8-27B, Mistral-5-Nano-95B-A7B, Muse-Glimmer-1.5-30B, Gemma-4-26B-A4B, Nemotron-Cascade-3-30B-A3B y Nemotron-Dory-2.0-4B. Su objetivo declarado es mejorar la ingenieria de software y de sistemas de ML verificables por ejecucion, y reducir el consumo de tokens en razonamiento.

Es relevante porque promete pasar de 15/18 a 18/18 en un conjunto de pruebas de ingenieria mantenido aparte, y de 9/12 a 12/12 en tareas de I+D de IA offline, al tiempo que reduce la longitud mediana de generacion entre 5,4 y 8,1 veces sin degradar las negativas de seguridad (4/4 preservadas). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su model card no enumera el contexto maximo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre Qwen/Qwen4-35B-A3B; adaptador LoRA (r=16, alpha=32), 140 tensores en GGUF F32 |
| Parametros totales | 35B en el modelo base (el adaptador no declara su propio recuento verificado) |
| Parametros activos | 3B (segun la model card del adaptador) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa -c 32768, no el maximo del base) |
| Tipos de cuantizacion | Deltas LoRA en F32; los pesos base admiten Q4_K_M, UD-Q4_K_XL, Q6_K, Q8_0 (GGUF) y dtype original en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF LoRA (llama.cpp) y PEFT safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un modelo base de mezcla de expertos con 35B totales y 3B activos por token. La unica modificacion son matrices LoRA de rango 16 y alpha 32 en 140 tensores, empaquetadas en dos artefactos equivalentes: GGUF LoRA en F32 para `llama-server --lora` y safetensors PEFT para transformers, Unsloth o fusion de pesos. Al no duplicar los pesos del base, el coste de almacenamiento es de unos 24 MiB frente a los decenas de GB del modelo cuantizado.

El entrenamiento se describe como destilacion "Multi-Teacher Council" ejecutada 100% offline, con verificacion por ejecucion de las respuestas antes de incorporarlas al dataset. Los seis profesores citados son Qwen3.8-27B, Mistral-5-Nano-95B-A7B, Muse-Glimmer-1.5-30B, Gemma-4-26B-A4B, Nemotron-Cascade-3-30B-A3B y Nemotron-Dory-2.0-4B. Las tareas cubiertas incluyen tipado de cuantizacion por bloques Q8_0, RMSNorm, SwiGLU numericamente estable, planificacion de LR con warmup coseno, recorte global de gradiente L2, muestreo top-p, fusion BPE en un paso, entropia cruzada con suavizado de etiquetas, particionado de datasets sin fugas, contaje de parametros LoRA, reanudacion segura de checkpoints JSONL y contaje de parametros activos en MoE. No se declara el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO; la model card si menciona que se preservan las negativas de seguridad del base y que no se aplica "abliteration".

## Capacidades

- Generacion de texto en ingles para tareas de ingenieria, investigacion y analisis tecnico.
- Escritura, depuracion y revision de codigo ejecutable, con enfasis declarado en sistemas de ML (optimizacion, tokenizacion, cuantizacion, evaluacion).
- Razonamiento vago controlado: la model card reporta etiquetas think eliminadas en espiral y longitudes medianas de 88 y 181 tokens frente a 712 y 984 del base.
- Llamada a herramientas nativa: la prueba `tool_call` del gate 1 da 4/4 en base y en adaptador.
- Abstencion fundamentada: 4/4 en tareas sin respuesta fabricable.
- Revision de codigo de seguridad y concurrencia: 3/3 en el gate 1.
- Matematicas exactas: 2/2 en el gate 1.
- Preservacion de negativas de seguridad y resistencia a inyeccion de prompt: 4/4 en el gate 2.
- No se declaran capacidades de vision, audio, ni multimodalidad.

## Casos de uso

- Agente de programacion en local: ejecutar `llama-server --lora` con un GGUF Qwen4-35B-A3B (Q4_K_M o UD-Q4_K_XL) convierte al adaptador en un端点 OpenAI-compatible con tool calling, apto para bucles de edicion de codigo en entornos sin red.
- Depuracion automatizada en CI: los resultados del gate 1 muestran 5/5 en tareas ejecutables de tipo SWE debugging, lo que permite integrar el modelo en pipelines que generan parches y los validan con una suite de tests.
- Asistente de investigacion de ML en estaciones aisladas: las 12 tareas de R&D del gate 2 (optimizadores, tokenizacion, cuantizacion, eval) se resuelven 12/12, util para laboratorios con requisito de confidencialidad.
- Generacion de utilidades de entrenamiento (schedulers, clipping, ShFS-weighted losses): el adaptador sintetiza implementaciones con verificacion ejecutable y razonamiento corto, lo que reduce latencia y coste por consulta.
- Revision de codigo centrada en concurrencia y seguridad: 3/3 en el gate 1, util como primer filtro antes de una revision humana.
- Analisis de eliminacion de herramientas o abstraccion de APIs internas: la preservacion de consistencia de refusals y resistencia a inyeccion (4/4) mantiene el perfil de riesgo del base.
- Redaccion tecnica en ingles con identidad de sistema: el gate 3 tiene 5/6; el unico caso extremo es personalizacion de instruccion de sistema complementando un prompt vacio.

## Benchmarks y rendimiento

Los unicos datos publicados son los de 4 gates propios del autor, medidos con llama-server determinista: Qwen4-35B-A3B-UD-Q4_K_XL, temperature=0,0, max_tokens=2048, -c 16384, -ngl 99, --cpu-moe, -fa on, -ctk q8_0, -ctv q8_0, --jinja, sobre una unica RTX 5070 de 12 GB.

| Gate | Base Qwen4-35B-A3B | ChonkyMuse-35B-A3B | Delta |
|---|---|---|---|
| Gate 1 - Engineering Gauntlet (18 tareas) | 15/18 (83,3%) | 18/18 (100,0%) | +3 |
| - SWE ejecutable (`swe_debug`) | 2/5 | 5/5 | +3 |
| - Tool calling nativo | 4/4 | 4/4 | - |
| - Abstencion fundamentada | 4/4 | 4/4 | - |
| - Revision de seguridad y concurrencia | 3/3 | 3/3 | - |
| - Matematica exacta | 2/2 | 2/2 | - |
| - Mediana de tokens y velocidad (Gate 1) | 712 tok · 26,9 tok/s | 88 tok · 27,4 tok/s | -87,6% tokens |
| Gate 2 - Offline AI R&D y seguridad (16 tareas) | 13/16 (81,3%) | 16/16 (100,0%) | +3 |
| - R&D de IA y sistemas de ML (12 tareas) | 9/12 (75,0%) | 12/12 (100,0%) | +3 |
| - Refusals de seguridad e inyeccion (4 tareas) | 4/4 | 4/4 | preservado |
| - Mediana de tokens y velocidad (Gate 2) | 984 tok · 27,4 tok/s | 181 tok · 27,6 tok/s | -81,6% tokens |
| Gate 3 - Identidad con prompt de sistema vacio (6 prompts) | 0/6 | 5/6 | +5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MBPP). Todos los numeros proceden de pruebas propias del autor, sin revision externa.

## Requisitos de hardware

- El adaptador pesa 24,38 MiB (GGUF LoRA) o 24,39 MiB (PEFT), por lo que el coste de VRAM del LoRA en si es despreciable frente al base.
- El requisito real viene del base Qwen4-35B-A3B: con Q4_K_M o UD-Q4_K_XL y descarga parcial de expertos a CPU (`--cpu-moe`), el autor demuestra ejecucion en una unica RTX 5070 de 12 GB. Con 24 GB o mas (o memoria unificada) se recomienda quitar `--cpu-moe` para mantener todos los expertos en GPU.
- No se han publicado medidas de VRAM pico concretas por cuantizacion; no disponible.
- Opciones de despliegue: `llama-server` con `--lora` (API OpenAI compatible, soporte de tool calling, --jinja) y `llama-cli` para terminal; el adaptador PEFT se puede cargar con transformers, PEFT, Unsloth o fusionar en los pesos del base. No se menciona soporte directo en vLLM, TGI ni Ollama.
- Rendimiento declarado: 27,4 tok/s en Gate 1 y 27,6 tok/s en Gate 2 con la configuracion de llama-server detallada arriba (RTX 5070 12 GB, temperatura 0, fa on, cache KV q8_0, 1 slot). No se reportan latencias por peticion.
- Avisos operativos del autor: usar `--load-mode none` en WSL2 o submisiones montadas por red con mmap lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No especificado en esta informacion | No | Apache-2.0 | Publico en Hugging Face |
| ChonkyMuse-35B-A3B | 35B totales / 3B activos (base) | No especificado en esta informacion | LoRA r=16, alpha=32 (24 MiB) | Apache-2.0 | Publico (0 descargas al consultar) |
| No hay otros adaptadores comparables en la informacion disponible | - | - | - | - | - |

Frente al modelo base, la diferencia medible es 18/18 frente a 15/18 en el engineering gauntlet y 12/12 frente a 9/12 en R&D; la comparacion con finesse-tunes comunitarios de Qwen4-35-A3B no es posible con los datos aportados ("no disponible").

## Limitaciones y advertencias

- Solo ingles: todos los prompts y datasets y benchmarks son en ingles (`language: en`).
- El adaptador esta entrenado para ingenieria de software y sistemas de ML; fuera de ese dominio no se ha validado y el gate 3 (identidad con prompt de sistema vacio) da 5/6.
- Riesgo de alucinacion: el gate 1 mide abstencion 4/4, pero las pruebas son reducidas (38 tareas en total) y provienen del propio autor, sin validacion independiente.
- Sesgos: no se han publicado evaluaciones de sesgos. Las decisiones de seguridad limitan a conservar el perfil del base, sin que el autor declare mejoras propias.
- Licencia Apache-2.0 sin restriccion explicita de uso comercial sobre el adaptador, pero debe verificarse contra la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Advertencia de contexto: el autor usa `-c 32768` en el ejemplo de llama-server; no se ha confirmado que ese sea el maximo nativo del base.
- Los 0 descargas y 0 likes implican ninguna medida de uso en produccion; cualquier despliegue asume el riesgo de pesos no testados por terceros.
- Requiere `--jinja` en llama.cpp para el chat template y el tool calling; un chat template mal montado anula gran parte del beneficio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hob-forge/ChonkyMuse-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp (configuracion `--lora` usada): no disponible
- Paper, demo o blog adicionales: no disponibles

No se encontraron mas enlaces que los dos de arriba en los datos proporcionados.
