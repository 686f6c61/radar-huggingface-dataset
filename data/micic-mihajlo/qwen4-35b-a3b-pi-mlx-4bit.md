# micic-mihajlo/Qwen4-35B-A3B-pi-mlx-4bit

## Resumen

Qwen4-35B-A3B-pi-mlx-4bit es una cuantizacion en 4 bits para MLX de Qwen4-35B-A3B-pi, un ajuste fino del modelo base Qwen/Qwen4-35B-A3B realizado por micic-mihajlo mediante EntroPO-DPO verificado sobre ejecucion, orientado especificamente al harness de agente de codigo Pi (v1.8.0) con herramientas read, write, edit y bash. El objetivo es ofrecer un agente de codigo local que funcione de forma nativa en Macs con Apple Silicon y 48 GB o mas de memoria unificada, preservando la arquitectura completa del modelo base.

El modelo base es un MoE de tipo qwen4_moe con 40 capas hibridas Gated DeltaNet y QSA, 256 expertos enrutados mas un experto compartido, una tabla PLE n-gram de nivel 2 y un codificador de vision. El repositorio safetensors declara 55.964.637.075 parametros totales, aunque la nomenclatura comercial del modelo es 35B-A3B (35 mil millones de parametros con aproximadamente 3 mil millones activos por token). La cuantizacion MLX emplea 4 bits con group_size=64, lo que resulta en 4,594 bits por peso y un peso en disco de aproximadamente 29,96 GiB (32,2 GB de repositorio).

La relevancia actual reside en que permite ejecutar un agente de codigo con tool calling canonico, edicion por lotes y modo thinking de Qwen4 en hardware de consumo Apple, sin GPU dedicada, manteniendo una validez de esquema de herramientas del 100% en las 110 tareas de la suite de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (qwen4_moe): 40 capas hibridas Gated DeltaNet + QSA, 256 expertos enrutados + 1 experto compartido, tabla PLE n-gram de nivel 2, codificador de vision |
| Parametros totales | 55.964.637.075 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la denominacion A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX con group_size=64 (4,594 bits/peso); existe adaptador LoRA en BF16 como contrapartida |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados para MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 40 capas hibridas que combinan Gated DeltaNet y QSA, 256 expertos enrutados mas un experto compartido y una tabla PLE n-gram de nivel 2 de 128 shards. Conserva tambien el cabezal MTP y el codificador de vision del modelo base, ademas del tokenizador Qwen4Tokenizer (encoding_qwen4.py). El ajuste fino se realizo mediante EntroPO-DPO con verificacion de ejecucion on-policy, es decir, entrenamiento por preferencias con senal derivada de la ejecucion real de las herramientas del harness Pi.

La exportacion a MLX se hizo fusionando a nivel de shard en BF16 los 250 pesos LoRA adaptados sobre 7 de los 33 shards de safetensors, dejando los 26 shards restantes (tabla PLE n-gram, cabezal MTP, torre de vision y expertos enrutados) intactos bit a bit. Posteriormente se aplico mlx_vlm.convert con q-bits=4 y group-size=64 usando mlx 0.32.5 y mlx-vlm 0.8.3. El adaptador LoRA BF16 original esta disponible en micic-mihajlo/Qwen4-35B-A3B-pi-lora.

## Capacidades

- Generacion de texto y razonamiento en modo thinking de Qwen4 (reasoning_effort high o low), con decodificacion recomendada temperature=1.0, top_p=0.95, top_k=20.
- Agente de codigo para el harness Pi v1.8.0: herramientas read, write, edit (edicion por lotes con edits: [{oldText, newText}]) y bash.
- Tool calling / function calling con esquemas canonicos de Pi; 100% de validez de esquema en las 110 tareas evaluadas y 0 llamadas a herramientas alucinadas.
- Razonamiento multi-paso y recuperacion de errores: mejora de +12,0 pp en error_recovery_to_pass en PiHard-30.
- Edicion multi-archivo: +22,2 pp en tareas feature de PiHard-30 (13/18 a 17/18).
- Capacidades de vision heredadas del modelo base (codificador de vision preservado en la exportacion).
- Multilingue: solo ingles declarado.

## Casos de uso

- Agente de codigo local en Mac: servir el modelo con mlx_vlm.server en el puerto 8080 y conectarlo al harness Pi para tareas de lectura, escritura y edicion de repositorios sin salir del equipo, aprovechando los 48 GB de memoria unificada.
- Edicion multi-archivo asistida: el modelo aplica ediciones por lotes con precision de edicion del 99,03% en PiBench-40 (high), adecuado para refactorizaciones que tocan varios ficheros en una sola pasada.
- Depuracion interactiva: con reasoning_effort low para iteraciones rapidas y correccion de errores en bucles cortos, reduciendo turnos medios a 9,0 en PiBench-40 (high) frente a 9,5 del base.
- Automatizacion de tareas de shell: uso de la herramienta bash con menos lecturas de fichero via cat/head/tail/sed (-11,5% en 70 tareas de alto esfuerzo), util en pipelines de scripts y comprobaciones.
- Prototipado de agentes en investigacion: el par LoRA BF16 permite reproducir el ajuste y comparar contra el base en vLLM, mientras que la version MLX 4 bits sirve para validacion local.
- Asistente de codigo con vision: al conservar el codificador de vision, puede razonar sobre capturas o diagramas junto al codigo en flujos de revision.
- Evaluacion de harness y esquemas de herramientas: sirve como referencia para probar la conformidad de tool schemas en pipelines de agentes, dado su 100% de validez reportada.

## Benchmarks y rendimiento

Resultados de la suite de 110 tareas del autor, en BF16 con vLLM y decodificacion en modo thinking de Qwen4:

| Benchmark | Modelo | Pass rate | Validez de herramientas | Precision de edicion | Lazy overwrite | Turnos medios | Tokens de salida medios |
|---|---|---:|---:|---:|---:|---:|---:|
| PiHard-30 (high) | Base Qwen4-35B-A3B | 22/30 (73,3%) | 100,0% | 93,22% | 13,2% | 11,5 | 12.645 |
| PiHard-30 (high) | Qwen4-35B-A3B-pi | 23/30 (76,7%, +3,3 pp) | 100,0% | 96,55% (+3,33 pp) | 15,9% | 10,0 (-1,5) | 13.414 |
| PiBench-40 (high) | Base Qwen4-35B-A3B | 36/40 (90,0%) | 98,87% | 96,40% | 27,9% | 9,5 | 8.505 |
| PiBench-40 (high) | SFT off-policy (ablation) | 34/40 (85,0%) | 99,83% | 97,89% | 35,4% | 10,5 | 11.457 |
| PiBench-40 (high) | Qwen4-35B-A3B-pi | 35/40 (87,5%) | 100,0% (0 alucinaciones) | 99,03% (102/103) | 33,6% | 9,0 (-0,5) | 7.887 (-7,3%) |
| PiBench-40 (low) | Base Qwen4-35B-A3B | 34/40 (85,0%) | 100,0% | 98,00% | 33,3% | 8,0 | 6.794 |
| PiBench-40 (low) | Qwen4-35B-A3B-pi | 33/40 (82,5%) | 100,0% | 98,32% (117/119) | 30,8% (-2,5 pp) | 9,0 | 6.258 (-7,9%) |

Mejoras adicionales reportadas: precision de edicion del 98,21% en las 110 tareas (275/280) y 100% de validez de esquema en todas ellas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 29,96 GiB de pesos en disco; se recomienda Mac con 48 GB o mas de memoria unificada (por ejemplo, M4 Pro 48 GB, M3 Max o M4 Max).
- GPU: no aplica GPU dedicada; esta pensado para Apple Silicon. Para el modelo base BF16 se requeriria hardware mucho mayor (no detallado).
- Cabe en GPU de consumo: no en el sentido tradicional; si en Macs de gama alta con memoria unificada de 48 GB o superior.
- Despliegue: mlx_vlm.server (API compatible con OpenAI) con mlx>=0.32.5, mlx-vlm>=0.8.3, transformers>=5.26.0, tiktoken>=0.14.0 y xgrammar>=0.2.9; el par LoRA BF16 puede servirse en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate PiBench-40 (high) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-mlx-4bit | 55,96B totales (aprox. 3B activos) | No disponible | 87,5% (35/40) | Apache 2.0 | Hugging Face (MLX 4 bits) |
| Qwen4-35B-A3B (base) | 55,96B totales (aprox. 3B activos) | No disponible | 90,0% (36/40) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-pi-lora | 55,96B totales (aprox. 3B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face (LoRA BF16) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- El ajuste esta especializado en el harness Pi v1.8.0 y sus esquemas de herramientas; fuera de ese contrato de tool calling el rendimiento puede degradarse.
- En PiBench-40 (low) el pass rate baja ligeramente frente al base (82,5% frente a 85,0%) y el lazy overwrite empeora 2,5 pp; el ajuste no mejora en todos los regimenes.
- En PiHard-30 (high) el lazy overwrite sube al 15,9% frente al 13,2% del base.
- Riesgo de alucinacion en texto general no cuantificado; los benchmarks se centran en tareas de agente y no cubren conocimiento factual.
- La cuantizacion a 4 bits puede introducir degradacion respecto al BF16; los benchmarks reportados son en BF16 con vLLM, no en la version MLX 4 bits.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento del ajuste.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- La longitud de contexto no esta publicada en la model card, lo que dificulta planificar tareas con repositorios grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA BF16: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Harness Pi: https://github.com/earendil-works/pi
