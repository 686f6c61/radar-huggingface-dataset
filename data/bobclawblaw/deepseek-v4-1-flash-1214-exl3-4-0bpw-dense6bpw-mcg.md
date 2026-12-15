# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg es una cuantizacion de referencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario BobClawblaw. Se trata de un checkpoint EXL3 (ExLlamaV3) con codebook `mcg` y `halves=8` para los expertos MoE enrutados, cuantizados a 4,0 bits por peso, mientras que las proyecciones densas se mantienen a 6,0 bpw y la LM head a 8,0 bpw con `mul1_16`. El objetivo declarado es ejecutar el modelo en Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) con una ventana de contexto de 1.048.576 tokens bajo el runtime TensorFold `dsv41_metal` (Metal 4 NAX Wave 5+).

La relevancia de esta publicacion radica en que reduce el checkpoint de 475,3 GiB (FP8+FP4 nativo) a 270,0 GiB con una degradacion de perplejidad de solo +0,081 % en la evaluacion FP64 de vocabulario completo (129.280 tokens, 65.472 tokens evaluados), manteniendo un 94,56 % de Top-1 global y un 97,24 % de Top-1 en codigo. El modelo base es un MoE con 384 expertos enrutados y top-6, e incluye torre de vision, tablas Engram externas y modulos DSpark de decodificacion especulativa.

La licencia declarada es MIT. No se dispone de informacion sobre el numero total de parametros del modelo base ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados, top-6) con torre de vision, tablas Engram externas y DSpark (MTP 0..2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3: 4,0 bpw `mcg_8` (expertos MoE), 6,0 bpw `mcg_12` (proyecciones densas), 8,0 bpw `mul1_16` (LM head); embeddings, norms, routers, torre de vision y DSpark sin modificar en nativo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados y seleccion top-6 por token. La cuantizacion EXL3 aplica un codebook `mcg` con `halves=8` a los expertos enrutados (4,0 bpw) y `halves=12` a las proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`) a 6,0 bpw. La LM head se cuantiza a 8,0 bpw con `mul1_16` (42,99 dB SNR). Los embeddings, normas, routers, la torre de vision (259 tensores consolidados en el shard 1) y los modulos `mtp.0..2` DSpark se mantienen en su formato nativo BF16/FP8+FP4. Las tablas Engram externas (L1, L14) se conservan sin modificar como tablas empaquetadas en SSD (0 GiB de RAM cableada).

La calibracion se realizo con Hessianos en cascada completos sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El checkpoint incluye decodificacion especulativa mediante DSpark (modulos MTP) y un runtime Metal especifico (`dsv41_metal`) que soporta atencion con ventana de 1M tokens y cache KV de 8 x 1M. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en prosa narrativa, ensayo tecnico, codigo y JSON (verificado en benchmarks de throughput).
- Razonamiento de multiples pasos con modo "thinking" activable y desactivable (verificado con Logic Gate 10/10 en ambos modos).
- Matematicas: GSM8K-50 con 50/50 (100 %) en modo thinking off.
- Conocimiento general: MMLU-57 estratificado con 47/57 (82,5 %) en modo thinking off.
- Vision integrada: torre de vision con 6/6 PASS (100 %) a 123,4 tok/s.
- Soporte de tool calling / function calling (test `tools` 1/1 PASS).
- Comportamiento agentico multi-turno (test Hermes de 12K a 22K con 4/4 modulos PASS, 0 lecturas repetidas).
- Decodificacion especulativa con DSpark (1,94x de aceleracion, 65 % de aceptacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno de hasta 1M tokens gracias a su ventana de contexto, manteniendo coherencia en hilos extensos con historial completo de interacciones.
- Generacion de codigo en produccion: con 97,24 % de Top-1 en codigo y 120,8 tok/s en generacion de codigo, es adecuado para autocompletado, generacion de tests y refactorizacion asistida en pipelines de CI/CD con tool calling.
- Razonamiento matematico y resolucion de problemas: el 100 % en GSM8K-50 y el modo thinking permiten usarlo en tutoria automatica, verificacion de calculos y generacion de explicaciones paso a paso.
- Agentes autonomos multi-paso: el soporte de tool calling y el comportamiento agentico verificado (Hermes 4/4) lo hacen apto para orquestacion de tareas con acceso a herramientas externas y lectura de URLs.
- Analisis de documentos e imagenes: la torre de vision integrada (6/6 PASS) permite procesar capturas, diagramas y documentos escaneados junto con texto en un mismo flujo.
- Despliegue local en Apple Silicon de alta gama: con 262,3 GiB de pesos en residencia Metal y 27,3 GiB de KV para 8 x 1M, es viable en M3 Ultra / M5 Ultra de 512 GB para inferencia privada sin dependencia de la nube.
- Generacion de JSON estructurado: 171,1 tok/s en salida JSON lo hacen adecuado para extraccion de datos estructurados y rellenado de formularios en pipelines de datos.

## Benchmarks y rendimiento

Evaluacion FP64 de vocabulario completo (129.280 tokens, 65.472 tokens evaluados) frente al nativo FP8+FP4:

| Split | PPL nativo | PPL 4.0 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 7,202 | 7,208 | +0,081 % | 0,0288 | 94,56 % | 99,72 % |
| Code | 2,225 | 2,224 | -0,052 % | 0,0229 | 97,24 % | 99,78 % |
| C4 | 13,519 | 13,480 | -0,287 % | 0,0313 | 93,33 % | 99,69 % |
| Technical | 12,552 | 12,585 | +0,262 % | 0,0285 | 93,86 % | 99,71 % |
| Wiki | 7,123 | 7,152 | +0,404 % | 0,0325 | 93,80 % | 99,70 % |

Resultados de cualificacion en Apple M5 Ultra 512 GB (Wave 5+, contexto 1M):

| Prueba | Resultado | Throughput |
|---|---|---|
| Logic Gate 10 preguntas (thinking off) | 10/10 PASS | 58,3 tok/s |
| Logic Gate 10 preguntas (thinking on) | 10/10 PASS | 47,3 tok/s |
| GSM8K-50 (thinking off) | 50/50 (100 %) | 61,2 tok/s |
| MMLU-57 estratificado (thinking off) | 47/57 (82,5 %) | 45,0 tok/s |
| Vision integrada | 6/6 PASS | 123,4 tok/s |
| Agente Hermes (12K a 22K) | PASS (4/4 modulos) | 3.429 tok/s turno 1 |
| Decodificacion especulativa DSpark | 1,94x | 99,7 vs 51,3 tok/s |
| Prefill en frio 32K | — | 4.197 tok/s |
| Concurrencia 8 streams (codigo) | — | 409,9 tok/s (51,2/stream) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 262,3 GiB de pesos en residencia Metal + 5,4 GiB de NAX + 27,3 GiB de KV (8 x 1M) + 8,1 GiB de DSpark. Checkpoint en disco: 270,0 GiB (repo de 290,2 GB).
- GPU recomendadas: Apple M3 Ultra o M5 Ultra con 512 GB de memoria unificada (objetivo declarado). No se documenta soporte para GPU NVIDIA/AMD en la informacion proporcionada.
- Cabe en consumer GPU: no en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del checkpoint. Existen variantes hermanas de menor bitrate: 3,5 bpw, 3,0 bpw y 2,5 bpw (esta ultima orientada a 256 GB).
- Opciones de despliegue: TensorFold `dsv41-metal-serve` con variables de entorno `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`, `TF_DSV41_DRAFT_PLAIN_STREAMS=9`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caliente de 4 ms; prefill en frio de 3.097 tok/s (4K) a 4.197 tok/s (32K); decodificacion de 67,6 a 171,1 tok/s segun tarea (c=1); 409,9 tok/s agregados con 8 streams concurrentes y 512 ms de TTFT maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw (este) | no disponible | 1.048.576 | MIT | EXL3 safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw | no disponible | 1.048.576 | MIT | EXL3 safetensors | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw | no disponible | 1.048.576 | MIT | EXL3 safetensors | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw | no disponible | 1.048.576 | MIT | EXL3 safetensors | Hugging Face (mismo autor) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | FP8+FP4 nativo | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado y cualificado exclusivamente para Apple Silicon con Metal 4 NAX Wave 5+; no hay evidencia de funcionamiento en otras plataformas.
- Requiere el runtime TensorFold `dsv41_metal` y las tablas Engram empaquetadas en SSD; sin ellos el modelo no es desplegable de forma estandar.
- La cuantizacion EXL3 no es compatible con formatos GGUF, vLLM ni llama.cpp, lo que limita las opciones de integracion en infraestructura convencional.
- Los benchmarks publicados son del autor de la cuantizacion, no de evaluaciones independientes; deben interpretarse con cautela.
- El rendimiento en tareas fuera de las evaluadas (prosa, codigo, matematicas, JSON, vision) no esta verificado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- La licencia MIT se declara en el repositorio de la cuantizacion; no se confirma la licencia del modelo base en la informacion proporcionada.
- El contexto de 1M tokens requiere 27,3 GiB adicionales de cache KV para 8 streams; en configuraciones de menor memoria habra que reducir la ventana o el numero de streams.
- El checkpoint ocupa 270,0 GiB en disco y 290,2 GB de repo; el almacenamiento y la transferencia son requisitos significativos.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier de telemetria: https://recipes.c21r.com/target/dsv41-1214-exl3-4bpw-mcg-m5-ultra/20261215-102129-quick/
- Logic Gate 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-exl3-4bpw-mcg-m5-ultra/
- Repositorio GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Variante 3.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg
- Variante 3.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Variante 2.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
