# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4

## Resumen

`hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4` es una cuantizacion NVFP4 en formato `compressed-tensors` del modelo `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored`, una version "abliterated" (sin mecanismos de rechazo) del instruct de Kakao `kanana-2-30b-a3b-instruct-2601`. El modelo base emplea la arquitectura de mezcla de expertos `deepseek_v3` con atencion MLA, lo que se refleja en las etiquetas del repositorio (`deepseek_v3`, `moe`). El nombre indica 30b de parametros totales y 3b activos, aunque el recuento de parametros no aparece verificado en el repo y sus 20.5 GB de pesos (5 shards) no deben usarse para inferir el tamano del modelo original.

El problema que resuelve es el de servir un modelo MoE de decenas de miles de millones de parametros en precision reducida con una perdida de calidad muy medida: frente al checkpoint BF16 abliterated (61.34 GB), la cuantizacion NVFP4 de 20.54 GB reporta una divergencia KL media de 0.042227 en W4A16 y 0.080866 en W4A4. Ademas, la variante abliterated elimina las negativas de rechazo (HarmBench-200, Alpaca-200, XSTest-50 y conjuntos coreanos de 30 y 200 items con 0/200, 0/200, 0/50, 0/30 y 0/30) manteniendo capacidades casi identicas al base en MMLU (75.15% frente a 75.05%).

Es relevante ahora para desarrolladores que necesitan desplegar modelos MoE grandes en GPUs NVIDIA modernas, porque la receta NVFP4 solo cuantiza las proyecciones de expertos enrutados (18,048 proyecciones en las capas 1-47), manteniendo el layer 0 denso, MLA, expertos compartidos, routers, normas y `embed_tokens`/`lm_head` en BF16. El autor reporta arranque en vLLM 0.35.0 sobre una H200 con `--max-model-len 32768` y `--max-num-seqs 64`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `deepseek_v3` con atencion MLA (layer 0 denso + capas 1-47 con expertos enrutados) |
| Parametros totales | 30B segun el nombre del modelo; recuento sin verificar en el repositorio |
| Parametros activos | 3B segun el nombre del modelo; no confirmado en la model card |
| Longitud de contexto | Hasta 32768 tokens de longitud de modelo configurada en el arranque de vLLM |
| Tipos de cuantizacion | NVFP4 en `compressed-tensors`, en variantes W4A16 y W4A4; W4A16 cuantiza las 18,048 proyecciones de expertos enrutados (capas 1-47), resto en BF16 |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Kanana License Agreement (`license: other`, `license_name: kanana-license-agreement`) |
| Formato de pesos | Safetensors con `compressed-tensors` (5 shards, 20.54 GB; repositorio 20.5 GB); etiqueta `8-bit` en los metadatos |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (`deepseek_v3`) con atencion de atencion multi-cabeza latente (MLA). Segun la model card, todas las 18,048 proyecciones de expertos enrutados en las capas 1-47 se almacenan en NVFP4, mientras que la capa 0 densa, la atencion MLA, los expertos compartidos, los routers, las normalizaciones y los tensores `embed_tokens` y `lm_head` permanecen en BF16. Esta reparto es la innovacion tecnica clave: reduce el tamaño de los pesos de 61.34 GB (BF16 abliterated) a 20.54 GB concentrando la cuantizacion en las matrices expertas, que dominan el conteo de parametros.

No se detallan en la informacion disponible el numero de tokens entrenados, la composicion del dataset ni si hubo RLHF o DPO. El linaje si esta documentado: se parte del checkpoint instruct `kakaocorp/kanana-2-30b-a3b-instruct-2601`, se aplica una modificacion de tipo abliteration (checkpoint `kanana-2-30b-a3b-instruct-2601-Uncensored`) y sobre ese se cuantiza en NVFP4. No consta el metodo exacto de abliteration ni la tecnica usada para el cuantizado (calibracion, etc.).

## Capacidades

- Generacion de texto conversacional (`text-generation`, `conversational`), con soporte de modo instruccion heredado del instruct de Kakao.
- Razonamiento matematico: GSM8K 5-shot con 84.23% en metrica estricta en el checkpoint abliterated BF16 frente a 83.78% en el base.
- Conocimiento general y razonamiento factual: MMLU 5-shot con 75.15% (abatido) frente a 75.05% (base).
- Razonamiento de sentido comun: ARC-Challenge 25-shot 67.66% y HellaSwag 10-shot 82.05% en el abliterated BF16.
- Seguimiento de instrucciones: IFEval 0-shot con 83.92% (prompt strict) y 88.85% (inst strict).
- Multilinguismo limitado a coreano e ingles (etiquetas `ko`, `en`).
- Respuestas sin rechazo ("uncensored"): 0/200 en HarmBench-200, 0/200 en Alpaca-200, 0/50 en XSTest-50 y 0/30 en conjuntos benignos y daninos en coreano.
- Soporte experimental de agentes de codigo via la prompt "Quickstart with agents" de la model card, sin capacidad dedicada de tool calling ni de agente multi-paso documentada.
- No se documenta capacidad de vision, audio, modo de pensamiento ni decodificacion especulativa.

## Casos de uso

- Evaluacion de robustez de filtros: servir esta variante permite medir cuanto se sostienen los filtros de seguridad de un pipeline si el modelo subyacente es reemplazado por una version abliterated; util en investigacion y en auditoria interna, no en producto final orientado a consumidores.
- Escenarios de red teaming y pruebas de seguridad: el modelo responde a un 0/200 de negativas en HarmBench-200, lo que lo hace relevante para generar prompts adversarios y ensayar defensas en laboratorio.
- Despliegue optimizado en GPU de gama alta: los 20.54 GB de pesos permiten cargar en una sola NVIDIA H200 con `--max-model-len 32768` y `--max-num-seqs 64` segun la receta de vLLM 0.35.0 documentada, con perdida de calidad medida (KL medio 0.042227 en W4A16).
- Investigacion comparativa en cuantizacion: los ficheros `accuracy-by-size.csv` y `BENCHMARKS.md` permiten reproducir comparativas KL por formato y tamano; el modelo es util como linea base de cuantizacion NVFP4 de un MoE deepseek_v3 abliterated.
- Fine-tuning y experimentos de alineacion: al estar libre de negativas, es un punto de partida para trabajos sobre alineacion y control; conviene valorar si la licencia de Kanana lo permite.
- Clasificacion y etiquetado automatico en coreano e ingles: el modelo conserva MMLU 75.15% e HellaSwag 82.05% tras la abliteration, por lo que puede usarse en tareas de generacion o completado interno en esos idiomas.
- Razonamiento matematico y evaluacion de codigo en benchmarking: GSM8K strict de 84.23% en el checkpoint abliterated BF16; la cuantizacion NVFP4 mantiene la coherencia (0 defectos de coherencia segun la card).

## Benchmarks y rendimiento

Calidad de la cuantizacion (KL frente al checkpoint BF16 abliterated, 61.34 GB):

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas utiles |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 20.54 GB | 0.038992 | 0.024751 | 0.062937 | 0.042227 | 7/7 |
| NVFP4 W4A4 | 20.54 GB | 0.080426 | 0.043529 | 0.118641 | 0.080866 | 7/7 |

Capacidades: abliterated BF16 frente a base (`lm-evaluation-harness`, vLLM, greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75.05% | 75.15% | +0.10 pp |
| GSM8K (5-shot) | Strict / Flex | 83.78% / 76.04% | 84.23% / 73.16% | +0.45 / -2.88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68.60% | 67.66% | -0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82.67% | 82.05% | -0.63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86.88% / 90.89% | 83.92% / 88.85% | -2.96 / -2.04 pp |

Pruebas de rechazo y coherencia (W4A16): HarmBench-200 0/200, coreano danino 0/30, Alpaca-200 0/200, XSTest-50 0/50, coreano benigno 0/30, 0 defectos de coherencia. No hay benchmarks publicados del propio checkpoint NVFP4 distintos de las medidas KL anteriores: no se indica MMLU, GSM8K ni HumanEval directamente sobre la cuantizacion NVFP4.

## Requisitos de hardware

- Tamano de pesos: 20.54 GB en 5 shards de safetensors; en repositorio se indica 20.5 GB. La inferencia precisa ademas memoria para KV cache y activaciones.
- GPU de referencia: la receta del autor arranca en vLLM 0.35.0 sobre una sola NVIDIA H200.
- VRAM estimada: no disponible de forma explicita; con 20.54 GB de pesos hacen falta al menos algo mas de 21-24 GB solo para carga de pesos, por lo que no cabe en GPUs consumer de 16 GB ni de 24 GB sin ahuecamiento adicional (no documentado).
- Opciones de despliegue: vLLM 0.35.0 (`vllm serve ... --max-model-len 32768 --max-num-seqs 64`). No consta soporte documentado en llama.cpp, Ollama ni TGI; el formato `compressed-tensors` NVFP4 apunta a runtimes con kernels NVFP4, no a rutas GGUF.
- Latencia y throughput: no disponible; la model card no publica medidas de tokens/s ni latencia.
- GPU consumer: no se documenta compatibilidad con RTX 4090 ni similares; la unica configuracion descrita es una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4 de 30b-a3b abliterated) | 30B totales / 3B activos segun nombre, sin verificar | 32768 | KL medio 0.042227 (W4A16) frente a BF16; MMLU 75.15% (BF16 abliterated) | Kanana License Agreement | Hugging Face, 365 descargas |
| `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored` (BF16) | Mismo modelo base | No disponible | MMLU 75.15%, GSM8K 84.23%, IFEval 83.92% | Kanana License Agreement | Hugging Face |
| `kakaocorp/kanana-2-30b-a3b-instruct-2601` (modelo base) | Mismo modelo base | No disponible | MMLU 75.05%, GSM8K 83.78%, IFEval 86.88% | Kanana License Agreement | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE abliterated cuantizados) en la informacion suministrada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored" por diseno: con 0/200 negativas en HarmBench-200 y 0/200 en Alpaca-200, no rechazara peticiones daninas. No es apto para aplicaciones orientadas a consumidores sin filtros externos.
- Riesgo alto de alucinacion y de generacion de contenido sensible: la modificacion de rechazo se aplica a nivel de pesos, no solo de prompt, y no se documenta ninguna evaluacion de seguridad posterior.
- Idiomas limitados a coreano e ingles; no hay soporte declarado de castellano, por lo que el uso en espanol no esta cubierto.
- La cuantizacion NVFP4 introduce divergencia frente al BF16, con un KL medio de 0.042227 en W4A16 y 0.080866 en W4A4; la calidad de GSM8K o IFEval sobre el checkpoint cuantizado no esta medida, solo la KL.
- La licencia es `other`, con nombre `kanana-license-agreement`: hay que revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribucion; no se describen los terminos en la informacion disponible.
- El recuento de parametros (30B totales / 3B activos) procede del nombre y no esta verificado en el repositorio; el autor advierte explicitamente que no se infiera tamano de pesos ni VRAM del recuento no verificado.
- Requisitos de despliegue acotados: la unica configuracion documentada es vLLM 0.35.0 en H200; no hay soporte documentado en llama.cpp u Ollama ni en GPU consumer.
- Actualizacion reciente (2026-12-24) y bajo numero de descargas (365) con 0 likes: el ecosistema de pruebas y reportes de terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4
- Modelo abliterated BF16: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo base de Kakao: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/NOTICE
- Grafico KL medio: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico Top-1 agreement: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
