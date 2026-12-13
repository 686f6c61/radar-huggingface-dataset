# gizai/Qwen4-35B-A3B-gizstack

## Resumen

Qwen4-35B-A3B-gizstack es un paquete de pesos cuantizados del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetado por gizai para su uso con el motor de inferencia GizStack (construido sobre el runtime open source Gizlang). El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento, codigo y comprension de imagen y video.

La particularidad de este paquete no es el modelo en si, sino el formato: gizstack no es un checkpoint estandar NVFP4, FP8 ni GGUF. vLLM, Transformers y llama.cpp no pueden cargarlo directamente porque el `config.json` declara `quant_method: gizstack`. Esta pensado para servirse con el comando `giz serve` desde GizStack, que gestiona automaticamente la memoria VRAM/RAM entre GPUs NVIDIA CUDA, AMD ROCm, Apple Metal y CPU, desde portatiles con 8 GB de VRAM hasta configuraciones multi-GPU.

El interes practico reside en que ofrece un paquete preconvertido (34,15 GB en FP4, 49,79 GB en FP8) que escala desde equipos de consumo hasta H100, con decodificacion especulativa incluida (DFlash 2 y MTP nativo de Qwen4), proteccion contra filtrado de caracteres chinos activada por defecto y endpoints compatibles con OpenAI, Anthropic y MCP. La licencia de los pesos es Apache-2.0, aunque la herramienta `@giz/llm` es de codigo cerrado y gratuita en las versiones actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con decodificacion especulativa DFlash 2 y MTP nativo |
| Parametros totales | 35B (nominal); 20.212.075.520 parametros reales en safetensors |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 262K (segun hardware; 77K verificado en prueba NIAH) |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3) en rama `main`; FP8 E4M3 en rama `fp8`; KV seleccionable `--kv 16\|8\|4\|2\|nv4` |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos); `@giz/llm` codigo cerrado bajo GizStack Inference Free License |
| Formato de pesos | gizstack safetensors (no compatible con vLLM, Transformers ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. Es multimodal (pipeline `image-text-to-text`), con soporte de imagen y video multi-frame. El paquete gizstack anade dos mecanismos de decodificacion especulativa sin perdida: DFlash 2 (396 MB) por defecto y el MTP nativo de Qwen4 (503 MB, activable con `--draft mtp`), ademas de un modo autoregresivo puro (`--drafts 0`) y drafting por recall de contexto. Incluye un pool KV paginado compartido con reutilizacion de prefijo en RAM y disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO, ya que la model card del paquete se centra en el formato y el motor de inferencia, no en el entrenamiento del modelo original. La conversion a gizstack preserva los valores NVFP4 (E2M1 con escalas de bloque E4M3) en un orden de carriles propio, con una escala por fila. El paquete incluye ademas `visual.safetensors` para el codificador visual y `ngrams.safetensors` en Q4_0 para el drafting por recall.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (heredadas de Qwen4-35B-A3B).
- Vision-language: entrada de imagenes y video multi-frame bajo demanda.
- Tool calling / function calling, con endpoints compatibles con OpenAI y Anthropic (Claude Code).
- Soporte de agentes y razonamiento multi-paso mediante MCP (Model Context Protocol).
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Modo thinking con etiquetas think, preservado por la proteccion `--script-guard`.
- Decodificacion especulativa (DFlash 2 y MTP) para acelerar la generacion.
- Gestion dinamica de VRAM/RAM y liberacion instantanea de VRAM (sleep/unload).
- Endpoint `/monitor` en localhost y reporte de capacidades via `/v1/models`.
- Cero telemetria y ejecucion verificable offline.

## Casos de uso

- Servicio local de asistente multimodal en portatiles de 8 GB: el preset `--slots 2 --context 8192 --kv 4 --rows 512 --reserve 0` permite ejecutar el modelo en una RTX 4060 Laptop a 114,5 tok/s, util para prototipos y demos sin depender de la nube.
- Despliegue de agentes con tool calling: los endpoints compatibles con OpenAI, Anthropic y MCP permiten integrar el modelo en frameworks de agentes existentes (Claude Code, orquestadores propios) sin adaptadores adicionales.
- Atencion al cliente automatizada multi-turno: la ventana de contexto larga (hasta 262K, con reutilizacion de prefijo KV) permite mantener conversaciones extensas y reanudar sesiones con cache en RAM o disco.
- Analisis de documentos e imagenes: la entrada image-text-to-text admite extraccion de informacion de capturas, facturas o graficos, combinando vision y razonamiento en un solo paso.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten usarlo como revisor o generador de parches dentro de flujos automatizados.
- Inferencia de alta concurrencia en una sola GPU: con `--slots 64 --kv 8` en una RTX 5090 se alcanzan 9.170 tok/s a 32x de concurrencia, adecuado para servir a un equipo pequeno desde una unica maquina.
- Investigacion con modelos afinados: `giz llm convert` permite convertir finetunes propios de Qwen4 en formato HF o GGUF al formato gizstack, manteniendo el mismo motor de inferencia.
- Despliegue en hardware no NVIDIA: los presets para AMD Strix Halo (ROCm UMA) y Apple Silicon (M4 Pro 48 GB, Metal) habilitan el modelo en estaciones de trabajo sin CUDA.

## Benchmarks y rendimiento

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput solo | 439,1 tok/s | RTX 5090 |
| Throughput a 32x concurrencia | 9.170 tok/s | RTX 5090 |
| Throughput en portatil | 114,5 tok/s | RTX 4060 Laptop 8 GB |
| NIAH 77K (warm) | 251 ms | no especificado |
| Contexto maximo verificado | 262K | H100 |
| Reduccion de filtrado de script | 6/11 a 0/11 (15/15 total) | Radeon 8060S, NVFP4 |

Las cifras de velocidad estan verificadas con GizBench frente a Basalt, llama.cpp, vLLM, SGLang, Strata y MLX. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: 32 GB o mas.
- Descarga: 34,15 GB (31,8 GiB) para FP4; 49,79 GB para FP8.
- VRAM estimada: desde 8 GB (FP4, preset de portatil con contexto reducido) hasta 48-96 GB para FP8 (RTX PRO 6000, H100/H200, L40S, multi-GPU).
- GPU de consumo compatibles: RTX 4060 Laptop (8 GB), RTX 4070 Ti SUPER y 5080 (16 GB), RTX 4090 (24 GB), RTX 5090 (32 GB).
- GPU de datacenter: H100, H200, L40S, RTX PRO 6000.
- Otras plataformas: AMD Strix Halo (ROCm UMA), Apple Silicon M4 Pro 48 GB (Metal), CPU y multi-GPU.
- Opciones de despliegue: exclusivamente `giz serve` de GizStack. No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Presets de concurrencia y KV: `--slots` de 2 a 64 y `--kv` de 16 a nv4 segun hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos compatibles |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-gizstack | 35B | ~3B | hasta 262K | Apache-2.0 (pesos) | gizstack (solo GizStack) |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache-2.0 | safetensors, GGUF, NVFP4 |
| Alternativas MoE de ~30-40B (generico) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. El paquete se posiciona frente a motores de inferencia (llama.cpp, vLLM, SGLang, MLX, Basalt, Strata) mas que frente a modelos, y su principal diferenciador es el formato propietario y la gestion automatica de memoria.

## Limitaciones y advertencias

- El formato gizstack no es estandar: vLLM, Transformers y llama.cpp no pueden cargarlo. La portabilidad queda atada al motor GizStack.
- `@giz/llm` es de codigo cerrado, aunque gratuito en las versiones actuales; conviene revisar los terminos de la GizStack Inference Free License antes de un uso comercial.
- El filtrado de caracteres chinos (`--script-guard`) esta activado por defecto y puede alterar la salida si se esperan caracteres chinos fuera de contexto; desactivable pero con posible regresion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de calidad en la informacion disponible.
- Idiomas soportados limitados a en, zh, ko, ja y multilingual; el rendimiento en castellano no esta verificado.
- El contexto maximo depende del hardware: 262K solo verificado en H100; en GPUs de consumo el contexto practico es mucho menor.
- Requiere 32 GB de RAM del sistema incluso en configuraciones de 8 GB de VRAM.
- Sesgos conocidos del modelo base no documentados en la model card del paquete.
- El rendimiento de la decodificacion especulativa depende de la coincidencia entre el drafter y el modelo; en dominios muy especializados la ganancia puede reducirse.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-gizstack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- GizStack Inference: https://gizstack.com/inference
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Paquetes GizStack: https://gizstack.com/packages
- GizBench del modelo: https://bench.gizstack.com/models/qwen4-35b-a3b
- Demo en video: https://youtu.be/SxB13uQ-HUg
