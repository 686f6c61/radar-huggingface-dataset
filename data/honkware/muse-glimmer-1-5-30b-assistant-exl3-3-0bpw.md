# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw es una cuantizacion EXL3 de 3,0 bits por peso (2,99 bpw efectivos) publicada por Honkware el 20 de diciembre de 2026. No es un modelo autonomo: es un "drafter" o modelo borrador de decodificacion especulativa con arquitectura DFlash-2 (`DFlash2DraftModel`, bloque de 16 tokens, 5 capas) destinado a acelerar la inferencia de los modelos objetivo Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-Unbound cuantizados en EXL3.

El repo ocupa 1,4 GB (frente a los 5,2 GB del BF16 de referencia) y se genera cargandolo como `draft_model` en ExLlamaV3 (>= 1.7.6) o TabbyAPI, junto a cualquier objetivo EXL3 de la familia Muse-Glimmer-1.5-30B. Su relevancia practica es directa: reducir el coste de memoria del borrador en un factor cercano a 4 sin perdida medible de aceptacion, lo que lo hace util para despliegues en GPUs de consumo.

Segun la model card, acepta una media de 4,12 tokens por paso en modo greedy (100,1 % del tau del BF16) y 3,79 con temperatura 0,6 (99,2 % del BF16) sobre una suite de 50 prompts multidisciplinares (12.800 tokens por modo: codigo, matematicas, razonamiento, chat y estructurado) emparejado con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (`DFlash2DraftModel`), bloque de 16 tokens, 5 capas |
| Parametros totales | 693.981.440 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (`mul1` codebook), 3,0 bpw objetivo / 2,99 bpw efectivos; asignacion k/v=5, fc/q/o=4, down=3, up/gate=2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors), biblioteca `exllamav3` |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-assistant |
| Rol | Drafter de decodificacion especulativa (`draft_model`), no autonomo |
| Tamano del repo | 1,4 GB |
| Version de ExLlamaV3 | 1.7.5 (requiere >= 1.7.6 en runtime para draft model) |

## Arquitectura y entrenamiento

La arquitectura es `DFlash2DraftModel`, un borrador de decodificacion especulativa con `block_size=16` y 5 capas, cuantizado en formato EXL3 con codebook `mul1`. El proceso de cuantizacion describe un metodo de "target-coupled exact-masked OAS Hessians + YAQA hout_diag", con una asignacion mixta de bits por tensor (k/v=5, fc/q/o=4, down=3, up/gate=2). El repo incluye `recipe.yaml` y `pack_llama.yaml` para reproducibilidad, y la herramienta de empaquetado es pack-llama.

No se dispone de datos sobre el entrenamiento del borrador (tokens, composicion del dataset, uso de RLHF o DPO). El modelo base Muse-Glimmer-1.5-30B-assistant es un modelo de la familia Qwen3 (tag `qwen3`), pero la informacion proporcionada no detalla su arquitectura interna, contexto ni regimen de entrenamiento. El drafter debe emparejarse con un target EXL3 de la misma familia; cargarlo con un objetivo distinto invalida las garantias de aceptacion publicadas.

## Capacidades

- Decodificacion especulativa: genera bloques de hasta 16 tokens candidatos que el modelo objetivo verifica, acelerando la generacion agregada sin alterar la distribucion del target.
- Integracion nativa en ExLlamaV3 (>= 1.7.6) y TabbyAPI como `draft_model`.
- Compatible con los objetivos Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-Unbound cuantizados en EXL3.
- Rendimiento de aceptacion medido en cinco dominios: codigo, matematicas, razonamiento, chat y salida estructurada.
- No es capaz de generar texto por si solo ni de sustituir al modelo objetivo.
- Soporte de tool calling, agentes, vision o audio: no disponible (no es funcion del drafter).

## Casos de uso

- Acelerar servidores TabbyAPI: cargar este EXL3 de 1,4 GB como `draft_model` junto a un objetivo Muse-Glimmer-1.5-30B en EXL3 reduce el coste de memoria del borrador aproximadamente 4x frente al BF16 (5,2 GB) manteniendo tau de 4,12 en greedy.
- Despliegue en GPU de consumo de 24 GB: el par (drafter 1,4 GB + target EXL3 4,0 bpw) deja margen para pesos, cache KV y contexto en tarjetas como RTX 4090 o RTX 3090 sin renunciar a decodificacion especulativa.
- Generacion de codigo en produccion: el tau medido sobre prompts de codigo en la suite de 50 prompts indica que la verificacion multiple de tokens es rentable en salidas largas de codigo estructurado.
- Salida estructurada y JSON: la suite evaluada incluye modo "structured", por lo que el drafter es adecuado para pipelines que exigen formato estricto y quieren bajar latencia por token.
- Razonamiento y matematicas: aunque el drafter no razona, acelera el modo de respuesta del target en prompts de matematicas y razonamiento, donde la generacion es larga y la aceptacion especulativa compensa el coste de verificacion.
- Chat multiusuario de baja concurrencia: al liberar VRAM respecto al BF16, permite ampliar la cache KV (mas contexto por peticion) en instancias self-hosted pequenas.
- Experimentacion con decodificacion especulativa: servir de referencia para medir tau con distintas asignaciones de bpw comparando frente a las variantes 2,8 / 4,0 / 6,0 / 8,0 bpw del mismo autor.

## Benchmarks y rendimiento

La model card publica metricas de aceptacion (`tau`, tokens aceptados por paso) de la familia de drafters, no de benchmarks estandar del modelo base. Se reproducen a continuacion.

| Build | Tamano | Greedy tau (% BF16) | t=0,6 tau (% BF16) | Asignacion |
|---|---|---|---|---|
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) | fc=5, k/v=5, q/o=3, mlp=2, conv=16 |
| 3,0 bpw (este) | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) | k/v=5, fc/q/o=4, down=3, up/gate=2 |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | 3,82 (100,0 %) | k/v=6, fc/q/o=5, down=4, up/gate=3 |
| 6,0 bpw | 2,2 GB | 4,13 (100,2 %) | 3,84 (100,3 %) | k/v=8, fc/q/o/up/down=6, gate=5 |
| 8,0 bpw | 2,8 GB | 4,12 (100,0 %) | 3,83 (100,1 %) | uniform 8 bpw |
| BF16 (referencia) | 5,2 GB | 4,12 (100,0 %) | 3,82 (100,0 %) | bf16 |

Mediciones sobre 50 prompts en cinco dominios (12.800 tokens por modo) emparejados con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible, y el repo no reporta throughput absoluto (tokens/s) ni latencia.

## Requisitos de hardware

- Drafter: 1,4 GB de repo y aproximadamente 1,3 GB de pesos en VRAM en formato EXL3 3,0 bpw, frente a 5,2 GB del BF16 equivalente.
- El consumo total depende del target (Muse-Glimmer-1.5-30B en EXL3 4,0 bpw o variantes Unbound) mas la cache KV; no hay cifras cerradas en la informacion disponible.
- GPU compatibles: el drafter no impone requisitos propios mas alla de que la GPU soporte EXL3; el conjunto debe dimensionarse para el target, por lo que tarjetas de 24 GB (RTX 4090, RTX 3090) y superiores son candidatas razonables siempre que el target quepa junto al drafter.
- Cabe en GPU de consumo (RTX 4090 / 3090 de 24 GB) si el target se cuantiza a 4,0 bpw o menos y se limita el contexto.
- Opciones de despliegue: ExLlamaV3 >= 1.7.6, TabbyAPI. No es utilizable con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 y la integracion de draft model son especificos de ExLlamaV3.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo (drafter) | Tamano | BPW | Greedy tau | t=0,6 tau | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3 2,8 bpw | 1,3 GB | 2,8 | 4,13 | 3,74 | Apache-2.0 |
| **Muse-Glimmer-1.5-30B-assistant-exl3 3,0 bpw (este)** | **1,3 GB** | **3,0** | **4,12** | **3,79** | **Apache-2.0** |
| Muse-Glimmer-1.5-30B-assistant-exl3 4,0 bpw | 1,6 GB | 4,0 | 4,11 | 3,82 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3 6,0 bpw | 2,2 GB | 6,0 | 4,13 | 3,84 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3 8,0 bpw | 2,8 GB | 8,0 | 4,12 | 3,83 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant BF16 | 5,2 GB | 16 | 4,12 | 3,82 | Apache-2.0 |

Comparativa con otros borradores de otras familias (EAGLE, Medusa, etc.) o con drafters de modelos de 30B distintos: no disponible en la informacion proporcionada. Dentro de la familia, la variante 3,0 bpw se situa en la frontera de mejor relacion tamano/tau: iguala al 6,0 y 8,0 bpw en greedy con menos de la mitad de memoria, y supera ligeramente al 2,8 bpw en t=0,6 (3,79 frente a 3,74) con el mismo tamano.

## Limitaciones y advertencias

- No es un modelo autonomo: no genera respuestas por si solo. Cargado sin un target compatible, el fallo es inmediato o la calidad se degrada.
- Dependencia estricta del emparejamiento: las metricas tau solo son validas con objetivos Muse-Glimmer-1.5-30B o Unbound en EXL3 (referencia medida con 4,0 bpw). Emparejarlo con otros targets o con el modelo sin cuantizar invalida los datos.
- Requiere ExLlamaV3 >= 1.7.6 en runtime (cuantizado con 1.7.5): versiones anteriores no soportan el draft model.
- Licencia Apache-2.0 del artefacto, pero el uso comercial depende tambien de la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`, que no aparece detallada en la informacion disponible.
- No se detallan sesgos, riesgo de alucinacion ni cobertura idiomatica; el drafter hereda las limitaciones del target, no las mitiga ni las anula.
- Adopcion muy baja (434 descargas, 1 like) y publicacion reciente (20-25 de diciembre de 2026): existen pocas validaciones independientes.
- El tag de la model card `inference: false` indica que el repo no es directamente servible como modelo completo.
- No se han publicado mediciones de throughput en hardware concreto ni largo de contexto soportado; las cifras de tau son independientes del hardware, no de la aceleracion final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Modelo base (assistant): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo base sin asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion de pares Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Variante 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Variante 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
