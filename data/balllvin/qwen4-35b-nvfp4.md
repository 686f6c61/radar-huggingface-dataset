# balllvin/Qwen4-35B-NVFP4

## Resumen

Qwen4-35B-NVFP4 es una cuantizacion de precisión reducida del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos por token. La publica el usuario balllvin bajo licencia Apache 2.0, con el objetivo de hacer viable la inferencia de un modelo de este tamano en hardware de consumo: Macs con Apple Silicon de 32-48 GB y GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200). El formato de pesos es W4A16_NVFP4 (E2M1, group_size=16), una cuantizacion de 4 bits en pesos con activaciones en 16 bits.

El modelo resuelve el problema de la huella de memoria: el bundle completo ocupa 44 GB en disco y unos 20,5 GiB de RAM residente cuando se hace streaming de n-gramas PLE desde SSD. Ademas incluye soporte para cache KV cuantizada en NVFP4, que reduce el consumo de memoria de atencion 3,3 veces frente a BF16, permitiendo contextos de hasta 1M de tokens en maquinas de 32-48 GB.

Es relevante ahora porque combina tres piezas poco habituales en un mismo repositorio: cuantizacion NVFP4 con entrenamiento de cuantizacion (QAD) de 3 pasadas, adaptadores LoRA opcionales orientados a tool calling multi-turno y agentes, y un borrador especulativo (dflash2) para decodificacion especulativa. Todo ello empaquetado para ejecutarse en Metal 4 en Apple Silicon y en GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas DeltaNet y atencion; pipeline image-text-to-text |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | 3B (segun model card; el nombre indica 35B-A3B) |
| Longitud de contexto | Hasta 1M tokens (256K, 512K y 1M soportados) |
| Tipos de cuantizacion | W4A16_NVFP4 (E2M1, group_size=16); cache KV en NVFP4, INT8/FP8 o BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); adaptadores PEFT y MLX; dflash2 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, e incorpora capas DeltaNet cuyo estado es fijo independientemente de la longitud de contexto, lo que reduce el coste de memoria en ventanas largas. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto. La cuantizacion se realizo con un proceso de 3 pasadas STE-NVFP4 QAD (quantization-aware distillation), sin fallbacks BF16 en la FFN, lo que preserva la calidad en 4 bits.

El repositorio incluye ademas dos componentes opcionales: adaptadores LoRA (PEFT y MLX) de 6,88M parametros entrenados para tool calling multi-turno, fondo de pantalla virtual y subagentes en paralelo (version BS v2.2), y un borrador especulativo dflash2-BS-r4 para decodificacion especulativa. La model card reporta que el adaptador mejora notablemente el rendimiento en tareas de codigo y terminal, y que el modelo mantiene una coincidencia del 96,79% con BF16 en pruebas de horizonte largo (72 sondas, turnos 101-200+), con KL=0,0387 y 99,83% en top-5. El modelo base es una version "abliterated", es decir, con el comportamiento de rechazo eliminado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, reforzado por el adaptador BS v2.2 opcional.
- Razonamiento multi-paso y operacion como agente, con soporte de subagentes en paralelo.
- Tareas de codigo y terminal (evaluado en 46 tareas de coding/terminal y UltraTerminal-Hard).
- Modo de razonamiento configurable (high y low effort).
- Contexto largo de hasta 1M tokens con cache KV cuantizada.
- Decodificacion especulativa mediante el borrador dflash2 opcional.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo cabe en 32-48 GB de RAM con cuantizacion NVFP4 y cache KV NVFP4, permitiendo autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Agente de terminal automatizado: con el adaptador BS v2.2 alcanza 77,8% de pass@1 en UltraTerminal (high effort), adecuado para tareas de shell, gestion de ficheros y pipelines de CI/CD.
- Tool calling en produccion: el adaptador multi-turno y el soporte de function calling permiten integrarlo en flujos que consultan APIs externas, bases de datos o servicios internos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a texto en un mismo contexto.
- Subagentes en paralelo: el adaptador incluye soporte de subagentes y fondo de pantalla virtual, util para orquestacion de tareas divididas en varios hilos.
- Prototipado de agentes de horizonte largo: con 1M de contexto y cache KV NVFP4 (6,25 GiB a 1M), permite mantener conversaciones o trayectorias de agente muy extensas en hardware de consumo.
- Despliegue en GPU Blackwell para inferencia de baja latencia: con dflash2 y cache KV NVFP4, orientado a entornos con RTX 5090 o B200 donde se prioriza throughput.

## Benchmarks y rendimiento

Evaluado sobre 46 tareas de codigo/terminal retenidas (high y low effort) y UltraTerminal-Hard (dev75), comparando el release base frente al adaptador PEFT BS v2 opcional:

| Metrica | Base | Base + adaptador BS v2 |
|---|---:|---:|
| pass@1 retenidas (high, 46 tareas) | 61,6% | 84,8% (+23,2 pp) |
| pass@1 retenidas (low, 46 tareas) | 61,6% | 82,6% (+21,0 pp) |
| UltraTerminal pass@1 (high, 18 tareas) | 20,4% | 77,8% (3,8x, 2.829 tok med) |
| Trabajo multiagente pass@1 (high/low) | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high/low) | 29,3% / 29,3% | 33,3% / 30,7% |
| Calidad de trayectoria (BSD-1.0-Flash, 0-4, sealed/dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Tasa de rechazo (40 prompts seguridad / gate 20 prompts v2.2) | 0/40 (0,0%) | 0/20 (0,0%, v2.2) |
| Calidad/eficiencia screen + subagente (BS v2 -> v2.2) | 2,44 / 3,07 (v2) | 2,65 / 3,22 (3,3x menos prob. de bucle) |
| Coincidencia BF16 horizonte largo (72 sondas, turnos 101-200+) | 96,79% (PTQ) | 97,57% / 98,70% (KL=0,0387, 99,83% top-5) |

## Requisitos de hardware

- VRAM/RAM estimada: unos 20,5 GiB residentes con streaming PLE (`--ple-memory 2G`) y cache KV NVFP4; el bundle completo ocupa 44 GB en disco (43,1 GB solo pesos).
- RAM total segun contexto y cache KV: 22,1 GiB a 256K, 23,6 GiB a 512K y 26,8 GiB a 1M con NVFP4; 23,2/25,8/31,1 GiB con INT8/FP8; 25,7/30,8/41,1 GiB con BF16.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200 con SM100/SM120), 1x 48 GB o mas.
- Apple Silicon: Mac de 32-48 GB o mas; en Macs de 64 GB con FP8 y concurrencia multicarril se recomienda `--ple-memory 1G --expert-memory 23G --max-concurrent-requests 12`.
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell) y en Macs de 32 GB o mas.
- Opciones de despliegue: runtime propio Balllvin/qwen4-mac con Metal 4 (`./splash serve` o `python3 -m install.launcher serve`), adaptadores PEFT y MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card indica TTFT en caliente por debajo del segundo y reutilizacion de cache del 97%-99% con cache de prefijo persistente en SSD; no se ofrecen cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-NVFP4 | 55,96B totales / 3B activos | hasta 1M | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B / 3B activos | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "abliterated": el comportamiento de rechazo ha sido eliminado, lo que implica un riesgo elevado de generar contenido inapropiado o inseguro sin las salvaguardas habituales.
- La tasa de rechazo reportada es 0/40 y 0/20, es decir, el modelo practicamente no rechaza peticiones, lo que exige filtros externos en produccion.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otras lenguas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos; los datos de coincidencia con BF16 (96,79%-98,70%) indican degradacion por cuantizacion, aunque moderada.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente al modelo base en tareas sensibles; se recomienda validar en el dominio de uso.
- El rendimiento en benchmarks depende en gran medida del adaptador BS v2.2 opcional; sin el, el pass@1 en tareas de codigo cae a 61,6%.
- El hardware objetivo es especifico (Apple Silicon con Metal 4 o NVIDIA Blackwell); no se documenta soporte para otras plataformas o runtimes.
- Aunque la licencia es Apache 2.0, el modelo base y los adaptadores pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio incluye componentes opcionales (adaptadores y dflash2) que deben excluirse explicitamente con `--exclude` si no se desean.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio del runtime: https://github.com/Balllvin/qwen4-mac
- Adaptadores PEFT: https://huggingface.co/balllvin/Qwen4-35B-NVFP4/tree/main/adapters/peft
- Adaptadores MLX: https://huggingface.co/balllvin/Qwen4-35B-NVFP4/tree/main/adapters/mlx
- Borrador especulativo dflash2: https://huggingface.co/balllvin/Qwen4-35B-NVFP4/tree/main/dflash2
