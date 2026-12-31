# keepsloading/Linfer-9B

## Resumen

Linfer-9B es un checkpoint en cuantizacion IQ4_XS del modelo base Qwen/Qwen3.5-9B, publicado por el desarrollador keepsloading para su proyecto Linfer, una aplicacion de escritorio y Android de IA local con enfoque offline-first y comparticion de computo cifrada entre dispositivos. El modelo se distribuye como un unico archivo GGUF de 5,40 GB (4,6844 BPW) pensado para ejecutarse en llama.cpp y llama.cpp-compatible runtimes.

El problema que aborda es el de disponer de un modelo conversacional de 9B parametros afinado de forma especifica para la app, con un rendimiento equilibrado en razonamiento matematico, generacion de codigo, logica, salida JSON y seguimiento de instrucciones, y sin requerir conectividad externa. Su relevancia es doble: por un lado demuestra un flujo completo de fine-tuning con LoRA sobre 2x T4 de Kaggle seguido de merge exacto en FP32, calibracion imatrix y cuantizacion final a IQ4_XS; por otro, publica una evaluacion abierta de 84 prompts que permite comparar directamente contra checkpoints stock y modelos ternarios de 9B.

La arquitectura heredada es la de Qwen3.5-9B (transformer, parametros activos no disponibles en MoE no confirmada) con 9.197.093.888 parametros de pesos completos segun los metadatos del Hub. Los pesos se ofrecen unicamente como cuantizacion GGUF; no hay safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalle interno no disponible) |
| Parametros totales | 9.197.093.888 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ4_XS (4,6844 BPW; tensores `blk.32.*` MTP en Q4_K; imatrix con 16 chunks y 200 entradas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (sujeta ademas a la licencia upstream de Qwen/Qwen3.5-9B) |
| Formato de pesos | GGUF (archivo unico `linfer-9b-v4.IQ4_XS.gguf`, 5.396.284.288 bytes) |

Dato adicional: el repositorio ocupa 5,4 GB y solo contiene pesos de texto. El proyector de vision se toma de `unsloth/Qwen3.5-9B-GGUF` (`mmproj-F16.gguf`) y se carga de forma condicional.

## Arquitectura y entrenamiento

Linfer-9B mantiene la arquitectura del Qwen3.5-9B base y aplica un fine-tuning de tipo LoRA equilibrado: configuracion `r=16`, `alpha=32`, 1 epoca, 244 pasos, sobre 2x T4 de Kaggle con Unsloth, con `train_loss=0.6419`. El dataset de entrenamiento son 3.900 filas libres de fugas (generado con `build_dataset_v4.py`), de las cuales el 41,0 % son ejemplos de Python verificados por AST, lo que explica la orientacion del checkpoint hacia tareas de codigo y salida estructurada.

Tras el entrenamiento se realizo un merge exacto en FP32 shard a shard, seguido de calibracion imatrix (16 chunks, 200 entradas) y cuantizacion IQ4_XS. Como detalle tecnico, los tensores MTP `blk.32.*` se sobrescribieron a Q4_K dentro del archivo, una decision de empaquetado que afecta al tamano final y a la fidelidad numerica de esas capas. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (categoria `inst`, 14/14 en la evaluacion publicada).
- Razonamiento matematico: 14/14 en la categoria `math` del conjunto de evaluacion de 84 prompts.
- Generacion de codigo Python: 11/14 en la categoria `code`, pese a que el 41 % del dataset de entrenamiento es Python verificado por AST.
- Razonamiento logico: 13/14 en la categoria `logic`.
- Salida JSON estructurada: 14/14 en la categoria `json`.
- Capacidad multilingue: limitada al ingles segun la model card.
- Vision: no incluida en el checkpoint; la app Linfer carga aparte el proyector `mmproj-F16.gguf` de unsloth cuando hay una imagen adjunta.
- Modo thinking desactivado durante la evaluacion publicada del autor; las etiquetas think del base no se documentan para este checkpoint.
- Uso previsto en la app Linfer con comparticion de computo entre dispositivos y cifrado; no se detalla soporte de tool calling o function calling en la model card.

## Casos de uso

- Asistente local de escritorio en Linfer: el modelo es el flagship congelado de la app; se ejecuta via llama.cpp sobre el equipo del usuario sin conexion y atiende conversaciones de texto en ingles, con la ventaja de que el checkpoint esta afinado para el formato de prompts de la app.
- Generacion de Python asistida en el editor: el 41 % del dataset de entrenamiento son scripts verificados por AST; se usaria como autocompletado y generacion de funciones en un entorno local sin salida a red, con revision humana del resultado.
- Extraccion y validacion de JSON para automatizaciones: la categoria JSON obtiene 14/14 en la evaluacion abierta; el modelo es adecuado para convertir texto libre en objetos JSON consumidos por pipelines internos.
- Razonamiento matematico paso a paso en herramientas educativas o de calculo: obtiene 14/14 en la categoria de matematicas de la evaluacion del autor; encaja en cuadernos y asistentes de estudio en local.
- Ejecucion en Android y dispositivos de bajo presupuesto: el archivo IQ4_XS de 5,40 GB con 17,61 s de tiempo de carga y 45,42 tok/s de decodificacion en una T4 sugiere viabilidad en GPU consumer y en portatiles; en Android dependeria de la RAM disponible y de la implementacion de llama.cpp en la app.
- Evaluacion comparativa interna de checkpoints: el autor publica las 84 prompts (`prompts_v2.jsonl`) y las metricas de los baselines stock; el modelo sirve como referencia reproducible para medir mejoras de fine-tuning.
- Comparticion de computo entre dispositivos de una misma cuenta Linfer: el checkpoint unico y el formato GGUF facilitan replicarlo en varios nodos y repartir inferencia cifrada.

## Benchmarks y rendimiento

Evaluacion del autor sobre 84 prompts no vistas (`prompts_v2.jsonl`, T4 CUDA, `-ngl 99`, thinking off):

| Modelo | Tamano (GB) | Pass rate | Truncados | Decode tok/s | Prefill tok/s | Carga (s) | math | code | logic | json | inst | grd |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `stock-9b-q4km` | 5,68 | 71/84 (84,5 %) | 11 | 40,15 | 379,32 | 73,58 | 8/14 | 12/14 | 9/14 | 14/14 | 14/14 | 14/14 |
| `stock-bonsai-9b-q2_0` | 2,56 | 77/84 (91,7 %) | 6 | 70,78 | 414,70 | 40,71 | 13/14 | 12/14 | 10/14 | 14/14 | 14/14 | 14/14 |
| `linfer-9b-v4.IQ4_XS.gguf` | 5,40 | 80/84 (95,2 %) | 1 | 45,42 | 391,59 | 17,61 | 14/14 | 11/14 | 13/14 | 14/14 | 14/14 | 14/14 |

No hay cifras publicadas de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 5,40 GB en disco; con el overhead de llama.cpp, el proyector de vision `mmproj-F16.gguf` (si se usa) se suma aparte. Valores de memoria pico no publicados.
- GPU recomendadas: la referencia publicada es una NVIDIA T4 (16 GB) con `-ngl 99`, donde el modelo decodifica a 45,42 tok/s y precarga a 391,59 tok/s con 17,61 s de carga. GPUs de 12-16 GB o mas (RTX 3060 12 GB, RTX 4070, A10, L4) deberian encajar; cifras concretas no disponibles.
- Cabe en GPU consumer: si cabe en GPUs de 8-12 GB con cuantizacion Q4 compacta y offload parcial de capas; no hay medidas publicadas para ese caso. La comparacion con `stock-bonsai-9b-q2_0` de 2,56 GB sugiere que un modelo de 5,40 GB no es el mas adecuado para VRAM por debajo de 8 GB.
- Opciones de despliegue: llama.cpp (es el motor objetivo) y la app Linfer; el repo declara `library_name: gguf` y compatibilidad con endpoints. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput estimados: en T4, 45,42 tok/s de decodificacion, 391,59 tok/s de prefill y 17,61 s de carga; el modelo ternario Bonsai 2 9B es ~1,56x mas rapido en decodificacion y ~2,1x mas pequeno, segun el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Linfer-9B (`linfer-9b-v4.IQ4_XS.gguf`) | 9.197.093.888 | No disponible | 80/84 (95,2 %) en `prompts_v2.jsonl` | Apache-2.0 + upstream Qwen/Qwen3.5-9B | GGUF IQ4_XS |
| `stock-9b-q4km` (Qwen3.5-9B Q4_K_M) | 9.197.093.888 | No disponible | 71/84 (84,5 %), 11 truncados | Apache-2.0 (upstream) | GGUF Q4_K_M |
| `stock-bonsai-9b-q2_0` (Ternary-Bonsai-2-9B) | No disponible (afiliado) | No disponible | 77/84 (91,7 %), 6 truncados | No disponible | GGUF Q2_0 |
| Qwen/Qwen3.5-9B (base) | 9.197.093.888 | No disponible | No disponible | Licencia upstream Qwen3.5 | Safetensors (presumible) |

## Limitaciones y advertencias

- Fallos concretos publicados: 4 de 84 prompts fallan. `l2_05` sin la respuesta esperada `ANSWER: 7.5`, `c2_08` con `SyntaxError` (unico truncado), `c2_09` con `KeyError: 'dictionary is empty'` y `c2_10` con `IndexError: list index out of range`. No se indica su causa raiz.
- Solo ingles: la model card declara `language: en`; no hay evidencia de calidad en castellano u otros idiomas.
- Sin datos de contexto: no se publica la longitud de contexto efectiva de este checkpoint; planificar tareas con contexto largo sin medir antes.
- No apto para vision sin cargar el proyector externo: el GGUF solo contiene pesos de texto; la app carga `mmproj-F16.gguf` de `unsloth/Qwen3.5-9B-GGUF` de forma condicional.
- Licencia heredada: aunque el repo declare Apache-2.0, los pesos derivados siguen sujetos a la licencia de Qwen/Qwen3.5-9B; revisar terminos upstream antes de uso comercial.
- Cuantizacion agresiva: 4,6844 BPW y tensores MTP sobrescritos a Q4_K implican perdida de precision frente al FP16; no hay evaluacion numerica de esa perdida.
- Modelo con 0 descargas y 0 likes en el Hub, creado y actualizado el mismo dia; no hay historial de uso comunitario ni revision independiente.
- Dataset de entrenamiento pequeno (3.900 filas, 1 epoca, 244 pasos, `train_loss=0.6419`): riesgo de sobreajuste al formato de los prompts de la app y de alucinacion en dominios fuera de la distribucion.
- Evaluacion del propio autor en 84 prompts, sin conjunto de test independiente ni comparacion con benchmarks estandar; no debe usarse como unica base para decisiones de produccion.
- Sesgos conocidos: no se documenta analisis de sesgos.
- No se documenta soporte explicito de tool calling ni de agentes; verificar antes de integrarlo en flujos con herramientas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/keepsloading/Linfer-9B)
- [Repositorio Linfer en GitHub](https://github.com/keepsloading/Linfer)
- Modelo base: Qwen/Qwen3.5-9B (referenciado en metadatos, sin URL en la informacion disponible)
- Proyector de vision: unsloth/Qwen3.5-9B-GGUF (`mmproj-F16.gguf`, referenciado en la model card)
