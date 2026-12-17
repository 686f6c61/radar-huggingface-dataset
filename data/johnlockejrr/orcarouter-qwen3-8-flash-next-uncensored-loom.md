# johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom

## Resumen

`orcarouter-Qwen3.8-Flash-Next-Uncensored-loom` es un paquete de inferencia para AMD Loom (runtime `hrx-loom`) que sirve el modelo multimodal `orcarouter/Qwen3.8-Flash-Next-Uncensored`, una version "abliterated/uncensored" de la arquitectura Qwen3.8-Flash-Next de Qwen. El paquete lo publica el usuario `johnlockejrr` y combina los pesos GGUF cuantizados en UD-Q4_K_XL (cinco shards) con un proyector multimodal F16, un drafter MTP compartido para decodificacion especulativa y un grafo de programas Loom (IR) injertado del catalogo `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`.

El objetivo es doble: por un lado, ofrecer una variante sin los filtros de rechazo del modelo original; por otro, exprimir el hardware integrado AMD Strix Halo (Radeon 8060S) mediante un runtime especifico con lanes de prefill para expertos, decodificacion GDN fusionada y cache PLE. Segun las mediciones del autor frente a llama.cpp con el mismo GGUF, Loom alcanza entre +20 % y +32 % en decodificacion y entre +187 % y +252 % en prefill, con una tasa de aceptacion del drafter MTP del 65,5 %.

Es relevante ahora porque ejemplifica una tendencia concreta: paquetes de inferencia empaquetados por terceros, atados a un runtime y a un SoC especificos, con optimizaciones de decodificacion especulativa y cuantizacion no uniforme (UD), pensados para ejecutar modelos grandes en memoria unificada en lugar de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.8-Flash-Next (familia Qwen); el paquete Loom menciona lanes de prefill para expertos y decodificacion GDN fusionada, lo que sugiere componentes MoE y de atencion lineal/GDN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; las mediciones de rendimiento cubren hasta 32k tokens de contexto y documentos de hasta 32k |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (5 shards) para texto; F16 para el proyector multimodal (`mmproj`); Q8_0 para el drafter MTP compartido |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto, mmproj y drafter MTP) + paquete Loom (`model.json`, `program/**`, `tokenizer.json`, `llm_config.json`, `config.json`, `info.json`) |

## Arquitectura y entrenamiento

La arquitectura base es la de `Qwen/Qwen3.8-Flash-Next`, un modelo multimodal de tipo image-text-to-text con pipeline `text-generation`. El paquete Loom no documenta el numero de parametros ni de tokens de entrenamiento; si detalla que el IR (`93d2bc98`, 2026-12-02) incluye "expert prefill lanes", "fused GDN decode" y "PLE cache", lo que apunta a una arquitectura con capas MoE y mecanismos de atencion lineal del tipo gated delta network, ademas de una cache de embeddings posicionales o de prompt (PLE).

El modelo es un derivado "abliterated/uncensored": los pesos originales de Qwen han sido modificados por `orcarouter` para eliminar los comportamientos de rechazo. No se documenta el metodo exacto de ablacion, ni si hubo etapas de RLHF, DPO o SFT adicionales, ni la composicion del dataset. La innovacion tecnica destacable del paquete es la decodificacion especulativa con un drafter MTP compartido (`mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf`, profundidad 3) que acepta el 65,5 % de los tokens redactados, y la integracion de vision mediante un `mmproj` F16 servido por el mismo runtime.

## Capacidades

- Generacion de texto en formato chat con plantilla de conversacion y control de modo pensamiento (`enable_thinking`).
- Entrada multimodal imagen-texto: acepta partes `image_url` al estilo OpenAI usando el `mmproj` incluido.
- Decodificacion especulativa con drafter MTP compartido, con hasta 3 tokens redactados por pasada.
- Servidor compatible con la API `/v1/chat/completions` de OpenAI, con soporte de multiples streams concurrentes (medido con 4 streams).
- Razonamiento multi-turno y contexto largo: el benchmark cubre contextos de hasta 32k tokens con degradacion moderada de la decodificacion (41,6 tok/s a 32k frente a 45,5 tok/s en prompt corto).
- Capacidades de codigo, matematicas y tool calling: no documentadas en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo se sirve con `loom-serve` sobre la iGPU Radeon 8060S con memoria unificada, ofreciendo 41-45 tok/s de decodificacion y 1.300-1.600 tok/s de prefill, suficiente para chat interactivo con multiples usuarios concurrentes (72,2 tok/s agregados con 4 streams).
- Procesamiento de documentos largos en local: el prefill de 1.592 tok/s en documentos de 8k y 1.522 tok/s en 32k permite resumir o extraer informacion de contratos, informes o articulos sin salir del equipo, con un coste de latencia de unos pocos segundos por documento.
- Analisis de imagenes y capturas de pantalla: el `mmproj` F16 habilita entrada de imagen junto con texto, util para OCR asistido, descripcion de graficos o extraccion de datos de capturas en un flujo todo-en-uno con el mismo servidor.
- Generacion de contenido sin filtros de rechazo: la variante uncensored esta orientada a casos donde el modelo original rechaza peticiones legitimas (ficcion, seguridad ofensiva autorizada, analisis de contenido sensible), siempre bajo responsabilidad del operador.
- Investigacion sobre ablacion y alineacion: al ser un derivado abliterated de un modelo conocido, sirve para estudiar el efecto de eliminar los filtros de rechazo sobre calidad, sesgos y tasas de alucinacion, comparando contra los pesos originales de Qwen.
- Despliegue de bajo coste energetico: el benchmark se ejecuta con el preset de Strix Halo a 85 W, lo que lo hace adecuado para entornos donde no hay GPU dedicada y el consumo es un factor limitante.
- Evaluacion de runtimes de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp (ROCm b12588) con la misma cuantizacion, util como referencia para comparar backends en hardware AMD integrado.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a llama.cpp con el mismo GGUF UD-Q4_K_XL y el mismo drafter MTP, en Strix Halo / Radeon 8060S, Pop!_OS 24.04, con thinking desactivado, medianas de 3 sesiones y sin cache de prefijo:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline (Loom) |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 34,6 | 45,5 | +32 % | 106,7 | 43 % |
| Decode tok/s, contexto 2k | 32,7 | 41,0 | +25 % | 105,9 | 39 % |
| Decode tok/s, contexto 32k | 25,9 | 41,6 | +61 % | 105,6 | 39 % |
| Prefill tok/s, documento 1k | 465,4 | 1.336,4 | +187 % | 3.584,9 | 37 % |
| Prefill tok/s, documento 2k | 496,9 | 1.547,3 | +211 % | 3.541,7 | 44 % |
| Prefill tok/s, documento 8k | 508,3 | 1.592,4 | +213 % | 3.452,9 | 46 % |
| Prefill tok/s, documento 16k | 480,4 | 1.538,8 | +220 % | 3.449,5 | 45 % |
| Prefill tok/s, documento 32k | 432,6 | 1.522,3 | +252 % | 3.442,9 | 44 % |
| 4 streams, decode agregado tok/s | 60,1 | 72,2 | +20 % | 143,4 | 50 % |
| Decodificacion especulativa, tokens aceptados | no aplica | 65,5 % | no aplica | no disponible | no disponible |

Metodologia declarada: `loom-benchmark` `perf.py` + `c4_steady.py` (2026-12-03), IR `93d2bc98`, MTP compartido con profundidad 3, `hrx-loom` 0.3.0, espera activa (`completion_spin_ns=4294967295`) y `pool_backing=fixed`. Los techos de decode son "drafted" (`tokens_per_pass = 1 + 0,655×3`); prefill y 4 streams usan techos simples. Roofline: Strix Halo a 85 W (228 GB/s, 43,8 TFLOP/s).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita. El paquete se compone de 5 shards UD-Q4_K_XL de texto, un `mmproj` F16 y un drafter MTP Q8_0; el tamano total no se indica en la model card (el repo de la ficha marca 0,0 GB, lo que no refleja los pesos reales, que se descargan de otro repositorio).
- GPU objetivo: AMD Strix Halo con iGPU Radeon 8060S y memoria unificada. El autor indica explicitamente que el paquete esta construido para `hrx-loom 0.3.0` sobre Strix Halo.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas ni documentadas; el runtime es especifico de AMD Loom.
- Consumer GPU: no aplica; el modelo esta pensado para APU con memoria unificada, no para GPUs discretas de consumo.
- Despliegue: `pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch huggingface:johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom:vision-mtp` y `loom-serve --model=./model.json '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. No se debe anadir `--parameter_mode=preload` en `hrx-loom` 0.3.x y solo debe ejecutarse un servidor con uso de GPU a la vez en Strix Halo.
- Latencia y throughput: 45,5 tok/s de decode en prompt corto, 41,6 tok/s a 32k de contexto, 1.336-1.592 tok/s de prefill entre 1k y 32k, y 72,2 tok/s agregados con 4 streams (datos del propio autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `orcarouter-Qwen3.8-Flash-Next-Uncensored-loom` | no disponible | no disponible (medido hasta 32k) | 45,5 tok/s decode y 1.592 tok/s prefill en Strix Halo (Loom) | MIT | Hugging Face, runtime `hrx-loom` |
| `johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF` | no disponible | no disponible | Mismo GGUF; en llama.cpp 34,6 tok/s decode y 508 tok/s prefill | MIT | Hugging Face, llama.cpp/Ollama |
| `Qwen/Qwen3.8-Flash-Next` (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| `unsloth/Qwen3.8-Flash-Next-GGUF` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa relevante es entre el paquete Loom y el mismo modelo servido con llama.cpp: mismo GGUF y mismo drafter, con ventajas de Loom del 25-61 % en decode y del 187-252 % en prefill, a cambio de depender de un runtime y un SoC concretos. No se dispone de datos para comparar calidad con el modelo base de Qwen ni con otras variantes uncensored.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un derivado abliterated, es esperable que los filtros de rechazo esten reducidos o eliminados, lo que aumenta el riesgo de generar contenido danino o inapropiado sin aviso.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni tasas de alucinacion; el proceso de ablacion puede degradar la calidad respecto al modelo base.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el rendimiento de decode cae de 45,5 a 41,6 tok/s al pasar de prompt corto a 32k de contexto, y no se especifica la longitud maxima real de contexto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base de Qwen y los pesos derivados pueden tener condiciones adicionales no reflejadas en la model card.
- Dependencia de runtime y hardware: el paquete solo funciona con `hrx-loom` 0.3.x sobre AMD Strix Halo; no es portable a CUDA, a GPUs dedicadas ni a llama.cpp sin usar el repositorio GGUF companero.
- Restricciones operativas: no usar layouts Q8_0 o no-UD en Strix Halo para esta familia; no anadir `--parameter_mode=preload`; ejecutar un solo servidor con uso de GPU a la vez.
- Caveat de rendimiento: las cifras son del propio autor, con roofline calculado a partir de un preset de 85 W y techos de decode "drafted"; el porcentaje de roofline alcanzado (37-50 %) indica margen de optimizacion.
- El modelo declara `inference: false` en la model card y el repo de la ficha no contiene los pesos (0,0 GB), que se descargan de repositorios externos mediante `loom-fetch`.

## Enlaces

- Paquete Loom: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom
- GGUF companero: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF
- Pesos uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Catalogo Loom IR: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Drafter MTP compartido: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
- loom-skills: https://github.com/loom-fun/loom-skills
