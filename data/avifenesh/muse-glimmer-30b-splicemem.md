# Avifenesh/Muse-Glimmer-30B-SpliceMem

## Resumen

Muse-Glimmer-30B-SpliceMem es un adaptador LoRA de rango 64 publicado por el usuario Avifenesh sobre el modelo multimodal `meta-models/Muse-Glimmer-30B`. Su propósito no es mejorar las capacidades generales del modelo base, sino enseñarle a operar correctamente cuando se le alimentan únicamente los 13 cachés KV de las capas de atención global (NoPE) de documentos prefijados de forma independiente, en lugar de los 52 cachés completos. Esto permite reducir el almacenamiento de caché por bloque unas 4 veces y acelerar el time-to-first-token en decenas de veces.

El modelo base emplea 52 capas de lenguaje: 39 capas con RoPE de ventana deslizante (`sliding_window=2048`) y 13 capas de atención global sin codificación posicional rotatoria. Cuando se descartan los cachés locales, el modelo base pierde drásticamente su capacidad de razonamiento multi-salto (de 85,87% a 25,07% en el benchmark propio del autor). El adaptador SpliceMem recupera gran parte de esa capacidad (hasta 80,93%) manteniendo la ventaja de eficiencia.

Se trata de una contribución de competición (White Circle Halo Competition) con licencia Apache 2.0, orientada a cargas de trabajo de contexto largo con memoria fragmentada, no a un uso generalista. El repositorio contiene además un adaptador complementario de control causal de contexto largo (`v15_gold_c300`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal con atención híbrida: 39 capas sliding-window RoPE + 13 capas globales NoPE |
| Parametros totales | No disponible (modelo base de 30B; el adaptador ocupa 838.462.672 bytes en safetensors) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible explícitamente; se evalúa hasta ~95K tokens en AA-LCR y 32K-128K en LongBench-v2 |
| Tipos de cuantizacion | No disponible (el adaptador se publica y fusiona en BF16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, rank-64, alpha-128) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 que actúa sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `self_attn.gate_proj`, `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj` en las 52 capas de lenguaje del modelo base. La innovación clave no está en el adaptador en sí, sino en el mecanismo que habilita: la concatenación de cachés KV de bloques prefijados independientemente, conservando solo los 13 cachés de capas globales NoPE. Esto elimina la necesidad de reindexar posiciones RoPE al concatenar y reduce el almacenamiento de caché de 53,2 KB/token a 13,3 KB/token (factor 4,0x).

El entrenamiento se realizó en Halo 1.3.0 con `DistributedSelfDistillationTrainer` y FSDP2, sobre el dataset `Avifenesh/splicemem-muse-glimmer-data`. El checkpoint principal es `v12-Gold checkpoint-250`. Se incluye un adaptador secundario (`v15_gold_c300`) entrenado con ejemplos de contexto largo verificados para aislar si la degradación en documentos múltiples de ~95K tokens proviene del olvido del adaptador o del enrutamiento entre bloques independientes. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento multi-salto sobre bloques de memoria prefijados de forma independiente.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Razonamiento sobre documentos largos mediante concatenación de cachés KV de capas globales NoPE.
- Recuperación de información multi-documento en escenarios de 2 a 4 saltos, con precisión variable según el benchmark.
- Soporte de orden de bloques reversible (81,20% con orden invertido y 96,40% de acuerdo en la reversión de orden).
- Eficiencia de prefill: aceleraciones de TTFT en caliente de 21,41x a 143,6x según la tarea.
- Capacidad completa de 52 capas cuando se usan los cachés completos (86,53% en el suite propio frente a 85,87% del base).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Memoria de agente con bloques independientes: el adaptador permite prefijar cada bloque de memoria o documento por separado y concatenar solo los 13 cachés globales, reduciendo el almacenamiento de caché 4x y acelerando el arranque en decenas de veces, adecuado para agentes que acumulan memoria a lo largo de sesiones.
- Recuperación multi-documento en 2 saltos: en `2wikimqa` el adaptador alcanza 73,36% con splice de 13 capas frente a 71,75% del base completo, por lo que es viable para QA sobre varios documentos cuando las consultas requieren dos saltos de evidencia.
- QA sobre hotpot y preguntas encadenadas: con 66,04% en `hotpotqa` (frente a 55,20% del base completo) y 48,5x de aceleración de TTFT, encaja en pipelines de respuesta rápida sobre corpus fragmentados.
- Análisis de documentos largos en 32K-128K: en LongBench-v2 Multi-Doc alcanza 51,79% con 13 capas (frente a 44,64% del base completo) y 143,6x de aceleración, útil para resúmenes y extracción sobre lotes de documentos.
- Control de regresión en modelos multimodales: el adaptador mantiene y mejora ligeramente las métricas VLM (68,0% a 70,0% en HO9), por lo que puede desplegarse en tareas image-text-to-text sin degradar la parte visual.
- Investigación sobre caché KV y atención híbrida: sirve como referencia reproducible para estudiar el impacto de descartar cachés locales en arquitecturas con ventana deslizante y capas globales NoPE.
- Escenarios de agregación financiera y legal de ~90K-95K tokens: solo recomendable con la variante Two-Tier Splice-Zoom (54,0%-55,0%), no con splice ingenuo de 13 capas (23,0%).

## Benchmarks y rendimiento

| Benchmark | Base 13L Splice | Base Full 52L | v12-Gold 13L Splice | v12-Gold Full 52L |
|---|---|---|---|---|
| Suite propio ho250 (3 semillas) | 25,07 ± 1,01% | 85,87% | 80,93 ± 2,05% | 86,53% |
| LongBench 2wikimqa (n=200) | 3,92% | 71,75% | 73,36% | 82,93% |
| LongBench hotpotqa (n=200) | 19,79% | 55,20% | 66,04% | No disponible |
| LongBench multifieldqa_en (n=150) | 42,21% | 46,06% | 49,90% | No disponible |
| LongBench-v2 Multi-Doc 32K-128K (n=56) | No disponible | 44,64% | 51,79% | No disponible |
| HO9 general + VLM (n=899) | No disponible | 65,63% | 69,52% | No disponible |
| AA-LCR (~90K-95K, n=100) | 23,0% | 80,0% | 54,0% (Two-Tier k=14) | No disponible |

Aceleraciones de TTFT en caliente reportadas: 21,41x (ho250), 27,4x (2wikimqa), 48,5x (hotpotqa), 25,3x (multifieldqa_en), 143,6x (LongBench-v2 Multi-Doc) y 36,4x end-to-end en caliente en LongBench-v2. En AA-LCR, Two-Tier Splice-Zoom logra 3,47x de reducción de prefill con k=14 y 7,3x de TTFT más rápido con k=20 en `v15-Gold`.

## Requisitos de hardware

- El adaptador se fusiona en BF16 sobre el modelo base de 30B, por lo que la inferencia requiere el peso completo del base más el adaptador (838 MB).
- VRAM estimada: no disponible de forma explícita; para un modelo de 30B en BF16 se necesita aproximadamente 60 GB solo en pesos, sin contar caché KV ni activaciones.
- GPU recomendadas: la evaluación se ejecutó en `halo:blackwell-1.3.0` con vLLM 0.32.0, lo que sugiere GPUs de la generación Blackwell (B200 o similar); no se detallan modelos concretos.
- No cabe en GPU de consumo convencionales en BF16; se requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: carga y fusión vía `peft` + `transformers` con `AutoModelForImageTextToText` y `attn_implementation="sdpa"`; evaluación con vLLM 0.32.0; el script `artifacts/splicemem/eval_submission.sh` reproduce el pipeline.
- Latencia y throughput: solo se reportan aceleraciones relativas de TTFT (21x-143x) y de prefill (3,47x-7,3x), no valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-SpliceMem (este) | 30B base + LoRA r64 | Hasta ~95K evaluado | 80,93% ho250; 73,36% 2wikimqa | apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | No disponible | 85,87% ho250; 71,75% 2wikimqa | No disponible | Hugging Face |
| v15_gold_c300 (adaptador compañero) | 30B base + LoRA r64 | Hasta ~95K | 55,0% AA-LCR con Two-Tier k=20 | apache-2.0 | Incluido en el repo |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma competición en la documentación proporcionada.

## Limitaciones y advertencias

- Brecha de síntesis entre bloques de 3 a 4 saltos: en cadenas con atributos colisionantes de AdvKV-120 la precisión cae al 45,0%-55,0%.
- Degradación severa en agregación multi-documento de ~95K tokens: el splice ingenuo de 13 capas baja al 23,0% en AA-LCR frente al 80,0% del base completo; solo la variante Two-Tier recupera hasta 54,0%-55,0%.
- El adaptador queda 9,57 pp por debajo del base completo con 52 capas en 2wikimqa (73,36% vs 82,93%), por lo que no sustituye al modelo completo en tareas densas de múltiples documentos.
- El prefill independiente de bloques impide la atención cruzada entre documentos; el enlace entre bloques solo ocurre al leer los 13 cachés globales.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; deben evaluarse por separado para cada despliegue.
- El adaptador está pensado para un modo de inferencia concreto (splice de 13 capas NoPE); usarlo con los 52 cachés completos no aporta la ganancia de eficiencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-30B` tiene su propia licencia no detallada aquí y debe verificarse antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-30B-SpliceMem
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Writeup: https://huggingface.co/spaces/Avifenesh/muse-splicemem
- Rama de envío en GitHub: https://github.com/avifenesh/halo/tree/ft-meta-splicemem
- Manifiesto de la competición: https://github.com/avifenesh/halo/blob/ft-meta-splicemem/competition/submission.yaml
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Avifenesh/splicemem-muse-glimmer-data
- Benchmark LongBench: https://huggingface.co/THUDM/LongBench
