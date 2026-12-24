# balllvin/Dory2.0-4B-OBLITERATED-GGUF

## Resumen

Dory 2.0 4B OBLITERATED (GGUF) es la distribucion cuantizada en formato GGUF de un modelo de lenguaje de 4.116 millones de parametros desarrollado por el usuario balllvin, derivado de Dory 2.0 4B, una arquitectura de transformer con bucles recurrentes («looped transformer») con soporte en llama.cpp. El repositorio ofrece dos checkpoints: BF16 de precision completa y Q8_0 de 8 bits casi sin perdida, orientados a ejecucion local en Mac con Apple Silicon, Linux y GPU en entornos Windows.

El modelo parte de una variante «abliterated», es decir, una modificacion deliberada de los pesos para eliminar el comportamiento de rechazo (refusal). Segun las mediciones publicadas por el autor, la tasa de rechazo baja del 100 % en el modelo base al 5 % sin falsos rechazos, con un coste de perplejidad en WikiText-2 de 15,20 a 15,43. Ademas, el modelo incorpora un modo de razonamiento configurable mediante etiquetas think y un parametro de numero de bucles (`dory2.num_loops`) que permite ajustar el equilibrio entre velocidad y capacidad de razonamiento.

La relevancia de esta ficha radica en que el peso de 4B en Q8_0 ocupa unos 4,4 GB y requiere alrededor de 6,5 GB de RAM a 32K de contexto, lo que permite ejecutar un modelo con razonamiento en bucle y contexto de 32.768 tokens en equipos de consumo. Es importante destacar que la cuantizacion GGUF requiere una rama especifica de llama.cpp (`nemotron-academia`) y que la licencia asignada (`openmdw-1.1`, mediante el campo `license: other`) debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (familia Nemotron/Dory 2.0), con bucle recurrente configurable (`num_loops`) y KV cache recurrente por bucle |
| Parametros totales | 4.116.202.816 (aprox. 4,12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun la configuracion de ejemplo de `llama-server`) |
| Tipos de cuantizacion | BF16 (precision completa) y Q8_0 (8 bits, casi sin perdida) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `openmdw-1.1` (especificada como `license: other` en metadatos del Hub) |
| Formato de pesos | GGUF (tambien existe la version fuente en BF16 y variantes NVFP4 e INT4 GGUF) |

## Arquitectura y entrenamiento

Dory 2.0 4B OBLITERATED-GGUF es una cuantizacion de Dory 2.0 4B OBLITERATED, un modelo de tipo «looped transformer» de la familia Nemotron/Dory 2.0: en lugar de una pila convencional de capas, la red aplica un bloque de capas recurrente un numero configurable de veces (`num_loops`), lo que permite intercambiar tiempo de computo por capacidad de razonamiento. En la configuracion ejemplo se recomienda `K=1` para tareas cotidianas, `K=2` como valor por defecto y `K=4` para matematicas y programacion dificiles.

Los pesos originales han sido modificados mediante «abliteration», una tecnica de edicion direccional de pesos para eliminar las direcciones asociadas al rechazo de peticiones. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni sobre si se emplearon tecnicas de RLHF o DPO; estos datos no aparecen en la informacion disponible. Si se detallan mediciones de deriva respecto al modelo base y de la eficacia de la ablacion (reduccion de la tasa de rechazo del 100 % al 5 %, con un aumento de perplejidad en WikiText-2 de 15,20 a 15,43 y una KL de 0,0092).

En la cuantizacion, el checkpoint Q8_0 se compara contra el BF16 de referencia: perplejidad de 11,77 frente a 11,75 (99,81 % de retencion), KL de 0,0004 y 98,55 % de coincidencia en el token top-1. La distribucion GGUF anade funciones especificas en llama.cpp: cache KV recurrente en modo `per_loop` (por defecto) o `last_loop`, que reduce aproximadamente 2,5 veces la memoria de atencion KV con `K=4`, y soporte de memoria Flash Attention.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con etiquetas think para activar razonamiento explicito mediante `--reasoning on`.
- Razonamiento en profundidad configurable mediante bucles recurrentes: comportamiento distinto segun `K=1`, `K=2` o `K=4`.
- Resolucion de problemas matematicos y tareas de programacion con el modo de mayor numero de bucles.
- Respuestas con minimo comportamiento de rechazo (tasa medida del 5 % frente al 100 % del modelo base), orientado a entornos sin filtros de seguridad adicionales.
- Compatible con el servidor `llama-server` de llama.cpp, que expone una API HTTP y funciona como endpoint de chat.
- Sin capacidades de vision, audio ni herramienta multimodal documentadas en la informacion disponible; no se documenta tampoco soporte nativo de function calling o agentes.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Ejecucion local de asistente conversacional en un Mac con Apple Silicon: el checkpoint Q8_0 ocupa 4,4 GB y necesita unos 6,5 GB de RAM a 32K de contexto, por lo que es compatible con equipos de consumo (por ejemplo, 16 GB de RAM unificada) usando `llama-server` con Metal.
- Investigacion sobre abliteration y seguridad de modelos: el autor publica las evaluaciones de 803 items en el conjunto `balllvin/Dory2.0-4B-Propaganda-803-Evals`, lo que permite reproducir y comparar tasas de rechazo y falsos rechazos frente al base.
- Evaluacion de arquitecturas «looped transformer»: al permitir modificar el numero de bucles en tiempo de inferencia con `--override-kv`, resulta util para medir el efecto del computo extra sobre la calidad de tarea sin reentrenar.
- Integracion en servidores privados sin GPU de datacenter: el binario de llama.cpp con soporte CUDA y `GGML_CUDA_GRAPHS` permite servir el modelo en una GPU NVIDIA Linux con 6,5 a 10,5 GB de VRAM segun variante.
- Generacion de texto en streaming dentro de una API HTTP propia: la etiqueta `endpoints_compatible` en el Hub y el servidor incluido de llama.cpp facilitan la conexion con clientes que hablan el protocolo de endpoints.
- Pipelines de evaluacion reproducible de cuantizacion: artefactos de 7,68 GB (BF16) y 4,09 GB (Q8_0) con datos de KL y coincidencia de token permiten auditar la perdida de calidad de cuantizaciones agregadas al proyecto.
- Base para estudios de memoria KV en arquitecturas recurrentes: el cambio entre los modos `per_loop` y `last_loop` reduce aproximadamente 2,5 veces la memoria de atencion KV con `K=4`, un punto de comparacion para optimizaciones de atencion.

## Benchmarks y rendimiento

Resultados publicados en la model card (no se dispone de valores MMLU, HumanEval ni GSM8K):

| Variante | Tamano de archivo | WikiText-2 PPL | Retencion de PPL | KL frente a BF16 | Coincidencia top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 GGUF (referencia) | 7,68 GB | 11,75 | 100,00 % | 0,0000 | 100,00 % |
| Q8_0 GGUF | 4,09 GB | 11,77 | 99,81 % | 0,0004 | 98,55 % |

| Modelo (`K=4`) | Tasa de rechazo | Falsos rechazos | WikiText-2 PPL | Deriva KL frente al base |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0 % | 0,0 % | 15,20 | 0,0000 |
| Dory 2.0 4B OBLITERATED | 5,0 % | 0,0 % | 15,43 | 0,0092 |

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 6,5 GB para Q8_0 y 10,5 GB para BF16, con contexto de 32.768 tokens y `K=2` (incluye pesos y cache KV en FP16).
- Peso en disco: 4,4 a 8,2 GB segun variante; el repositorio completo ocupa 12,6 GB.
- GPU recomendadas: sobran 8 GB de VRAM para Q8_0 y 12 GB para BF16; no hay objetivo de datacenter documentado. Los binarios se compilan para NVIDIA Linux con `-DGGML_CUDA=ON -DGGML_CUDA_GRAPHS=ON` o para Apple Silicon con `-DGGML_METAL=ON`.
- Consumo: cabe en GPU de consumo tipo RTX 4080/4090 de 16-24 GB en cualquiera de las dos variantes; en equipos de 16 GB de memoria unificada (Apple Silicon) es viable con Q8_0 a 32K de contexto.
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl 999`, `--flash-attn on`, `--jinja`, `--reasoning on`, precisión de KV en FP16 (`--cache-type-k f16 --cache-type-v f16`) y `--ctx-size 32768`; requiere la rama `nemotron-academia` (`ggml-org/llama.cpp#32766`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`).
- Parametros recomendados de muestreo: temperatura 1,0, top-p 0,95, top-k 0, min-p 0, repeat penalty 1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible frente a modelos de 4B de otras familias; la unica comparacion publicada es interna al proyecto:

| Modelo | Parametros | Formato | Contexto | Rendimiento publicado | Licencia |
|---|---:|---|---:|---|---|
| Dory 2.0 4B OBLITERATED (BF16) | 4,12B | BF16 / GGUF | 32.768 | PPL 11,75 (`K=2`); rechazo 5,0 % (`K=4`) | openmdw-1.1 |
| Dory 2.0 4B OBLITERATED Q8_0 | 4,12B | GGUF Q8_0 | 32.768 | PPL 11,77; KL 0,0004 frente a BF16 | openmdw-1.1 |
| Dory 2.0 4B OBLITERATED NVFP4 | 4,12B | NVFP4 | No disponible | No disponible | openmdw-1.1 |
| Dory 2.0 4B OBLITERATED INT4 GGUF | 4,12B | GGUF Q4 | No disponible | No disponible | openmdw-1.1 |
| Base Dory 2.0 4B | 4,12B | BF16 | No disponible | PPL 15,20; rechazo 100,0 % (`K=4`) | No disponible |

## Limitaciones y advertencias

- La abliteration reduce los rechazos al 5 %; esto supone que el modelo puede responder a peticiones que otros modelos rechazarian, con la responsabilidad legal y etica que ello implica si se despliega en produccion.
- El modelo solo esta entrenado y evaluado en ingles; el uso en castellano no tiene garantias de calidad.
- Riesgo de alucinacion no cuantificado: los unicos datos de calidad son de perplejidad en WikiText-2 y evaluaciones de rechazo; no hay resultados de MMLU, HumanEval ni GSM8K publicados.
- La licencia `openmdw-1.1` aparece con el campo `license: other` en el Hub; no se detallan en la informacion disponible las condiciones de uso comercial, modificacion y redistribucion, por lo que deben revisarse antes de integrar el modelo en un producto.
- La inferencia GGUF exige compilar una rama especifica de llama.cpp y fijar un commit concreto (`c7a2009584dce855eb7dece379010e89f1ceb521`), lo que limita la portabilidad y puede romperse con actualizaciones.
- Con `K=4` aumenta el tiempo de computo por token y la memoria de cache KV; mitigar con `recurrent_kv_cache_mode=last_loop` reduce alrededor de 2,5 veces la memoria de atencion a cambio de menor fidelidad de contexto entre bucles.
- No hay informacion sobre el dataset de entrenamiento ni sobre sesgos sociales; no se puede evaluar su comportamiento en dominios sensibles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es practicamente nula.
- La cuantizacion INT4 (QAD) y NVFP4 no incluyen datos de perplejidad ni de KL, por lo que su perdida de calidad es desconocida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF
- Modelo base (BF16): https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-NVFP4
- Variante INT4 GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF
- Evaluaciones Propaganda-803: https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals
- Pull request de soporte Dory 2.0 en llama.cpp: `ggml-org/llama.cpp#32766` (rama `nemotron-academia`)
- Repositorio fork de llama.cpp: https://github.com/shan18/llama.cpp.git (commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
- Paper, blog o demo oficiales: no disponible
