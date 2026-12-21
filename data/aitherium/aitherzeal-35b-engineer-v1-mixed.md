# Aitherium/AitherZeal-35B-Engineer-v1-Mixed

## Resumen

AitherZeal-35B-Engineer-v1-Mixed es una cuantizacion de precision mixta en formato GGUF del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Aitherium como "trunk" de codificacion de mayor precision dentro de su familia Tier 2. El modelo combina capas en Q4_K con capas intermedias en PTQ1_0 ternario (Hadamard-512), logrando un peso efectivo de 3.217 bpw para el bloque MoE y un total de 14.31 GiB en GPU, lo que permite ejecutarlo en una unica GPU de 24-32 GB (RTX 5090) o en una estacion de memoria unificada como DGX Spark GB10.

El repositorio distribuye tres artefactos: el GGUF autocontenido (27.43 GiB, con Per-Layer Embeddings Q5_0 en RAM de host), un GGUF "body-only" (14.32 GiB) pensado para compartir sidecars PLE externos entre varios trunks, y un LoRA de tool-reach "mfl08-v2" de 25.3 MiB. Segun la model card, el modelo alcanza un 75.42% en el benchmark propietario AitherBench (345 tareas, 23 dimensiones) y 56.58 tok/s con 99.2 ms de TTFT en DGX Spark a batch=1.

Su relevancia actual reside en demostrar que un MoE de 35B puede servirse en hardware de escritorio con cuantizacion agresiva por capas y LoRAs de bajo rango no enrutados, sin renunciar a un rendimiento de codificacion competitivo segun las metricas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con modulos QSA y DeltaNet segun la descripcion del LoRA asociado |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible para este build (la model card menciona 1M de contexto para el modelo hermano v2-PTQ1_0-MoTE) |
| Tipos de cuantizacion | GGUF mixto: Q4_K en 40 capas ffn_down_exps y 12 capas gate/up criticas; PTQ1_0 ternario (Hadamard-512, 1.75 bpw) en 28 capas intermedias; PLE en Q5_0; sidecars PLE externos Q8_0/BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | orrl-1.0 (licencia "other", enlazada en LICENSE del repo) |
| Formato de pesos | GGUF (autocontenido y body-only) + LoRA GGUF mfl08-v2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos. Sobre esa base, Aitherium aplica una cuantizacion post-entrenamiento (PTQ) de precision mixta: promueve a Q4_K todas las capas ffn_down_exps y las capas gate/up de los bloques iniciales y finales (L00-L03 y L32-L39), consideradas criticas para tareas de codigo, mientras mantiene las 28 capas intermedias en PTQ1_0 ternario con transformada de Hadamard de tamano 512. El resultado es un peso efectivo de 3.217 bpw en el bloque MoE.

La model card menciona tambien componentes QAT (quantization-aware training) y LoRA, y describe el LoRA "mfl08-v2" como un adaptador no enrutado de tipo attn_norm_only con 100 pares (10x4 QSA + 30x2 DeltaNet) y 13.97M parametros entrenables, que no toca expertos enrutados y aporta +2.24 puntos en AitherBench. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El LoRA se asocia al paper arXiv:2612.17333 (Mini-Frontier-Lab).

## Capacidades

- Generacion de texto en ingles, orientada a tareas de programacion ("coding" en los tags del repositorio).
- Razonamiento multi-paso y resolucion de problemas tecnicos, segun las metricas de AitherBench (23 dimensiones, 345 items).
- Soporte de tool calling / function calling mediante el LoRA "tool-reach" mfl08-v2, que segun el autor mejora el rendimiento en 2.24 puntos (6.2x MDE).
- Capacidad de agentes con LoRAs intercambiables en caliente (hot-swap) segun la descripcion de la familia Aither.
- Multilingue: no disponible; la model card solo declara ingles.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: no disponible para este build (el modelo hermano v2-PTQ1_0-MoTE si la incluye).
- MTP (multi-token prediction): no disponible para este build (el hermano v2 lo incluye).

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el modelo cabe en una RTX 5090 (14.31 GiB de pesos en GPU) y permite autocompletado, generacion de funciones y refactorizacion sin salida a la nube, con 56.58 tok/s en DGX Spark a batch=1.
- Integracion en pipelines de CI/CD: con el LoRA tool-reach y el formato GGUF, puede servirse mediante servidores compatibles con endpoints para tareas de revision de codigo o generacion de tests automatizados.
- Agentes de codigo multi-paso: el LoRA mfl08-v2 esta disenado especificamente para tool calling, lo que lo hace adecuado para flujos donde el modelo debe invocar herramientas (compiladores, linters, APIs) de forma iterativa.
- Despliegue multi-modelo con PLE compartido: el GGUF body-only (14.32 GiB) permite cargar varios trunks de 35B compartiendo una unica tabla PLE en disco via mmap, util en servidores con varios modelos de la misma familia.
- Evaluacion de cuantizacion mixta en investigacion: el modelo sirve como referencia para estudiar el impacto de PTQ1_0 ternario frente a Q4_K en capas criticas de un MoE, con metricas publicadas en AitherBench.
- Prototipado en hardware de memoria unificada: en DGX Spark GB10 el modelo se ejecuta con 99.2 ms de TTFT, adecuado para entornos de desarrollo donde se prioriza la capacidad de codigo sobre la latencia minima.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 75.42% | Metrica del autor, sin LoRA |
| AitherBench con LoRA mfl08-v2 | +2.24 puntos (6.2x MDE) | Mejora reportada en la model card |
| Throughput DGX Spark GB10 | 56.58 tok/s (batch=1) | TTFT 99.2 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 14.31 GiB de pesos en GPU para el GGUF autocontenido; el PLE Q5_0 reside en RAM de host. El GGUF body-only ocupa 14.32 GiB.
- GPU recomendadas: RTX 5090 (24-32 GB) para carga completa en una sola tarjeta; DGX Spark GB10 (memoria unificada) con 56.58 tok/s a batch=1.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; no cabe en 12 GB ni 16 GB sin offload adicional.
- Opciones de despliegue: runtime propietario awzeal-d (con soporte de --ple-file y --ple-mode mmap), y en general servidores compatibles con GGUF (llama.cpp, Ollama, vLLM con backend GGUF); la model card no detalla compatibilidad con cada uno.
- Latencia y throughput estimados: 99.2 ms de TTFT y 56.58 tok/s a batch=1 en DGX Spark GB10; no hay datos para RTX 5090 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-Engineer-v1-Mixed | 35B (3B activos) | no disponible | 75.42% AitherBench | orrl-1.0 | GGUF en HF |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B | 1M | 73.8% AitherBench, 148-179 tok/s RTX 5090 | orrl-1.0 | GGUF en HF |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B | no disponible | 0.8894 en 65 items (k=16) | orrl-1.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache-2.0 (segun la tabla de familia) | HF |

El modelo Engineer-v1-Mixed se posiciona como la variante de mayor precision del Tier 2 de Aitherium, con un peso de 14.31 GiB frente a los 8.81 GiB de los modelos Orchestrator v2 y v2.1, a cambio de un mayor rendimiento en AitherBench (75.42% frente a 73.8%). No se dispone de comparativas con otros modelos MoE de 35B de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no cuantificado; las metricas publicadas son del autor y no hay evaluaciones independientes.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto de este build no esta especificada (el modelo hermano soporta 1M, pero no se confirma para este).
- Restricciones de licencia: licencia orrl-1.0 (categoria "other"), distinta de la Apache-2.0 del modelo base Qwen4; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Caveat de produccion: el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; las metricas de rendimiento (AitherBench, tok/s) proceden del autor y no de terceros.
- El modelo depende del runtime awzeal-d para aprovechar el PLE externo y el LoRA tool-reach; el soporte en otros servidores GGUF puede no incluir esas optimizaciones.
- El LoRA mfl08-v2 es un adaptador separado; sin el, el rendimiento en tool calling puede ser inferior al reportado.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo Orchestrator v2: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Paper Mini-Frontier-Lab: arXiv:2612.17333
- Aither Model Forge: https://app.aitherium.com/forge/models
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache
