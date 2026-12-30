# Emansec/Hy4.1-Flash-GSQ-RCO-Q3_K_S-AgentFT-GGUF

## Resumen

Hy4.1-Flash-GSQ-RCO-Q3_K_S-AgentFT v1.4 es un fine-tune de tipo LoRA fusionado en BF16 sobre el checkpoint cuantizado `ISTA-DASLab/Hy4.1-flash-GSQ-RCO-Q3_K_S`, distribuido en formato GGUF por el usuario Emansec. El modelo se presenta como una variante orientada a agentes y razonamiento con contexto largo (hasta 500K tokens), con especial enfasis en reducir la verbosidad de las etiquetas think y en mejorar la ejecucion de tareas de depuracion y generacion de codigo.

La arquitectura declarada es un transformer con mezcla de expertos (MoE) y atencion MLA (multi-head latent attention), segun la nomenclatura de tensores de la model card (`attn_q_a`, `attn_kv_a_mqa`, `attn_k_b`, `attn_v_b`), con 512 expertos enrutados. Es relevante ahora como ejemplo de un flujo de ajuste sin recuantizacion sobre pesos ya cuantizados en Q3_K_S, combinando imatrix, LoRA en BF16 y fusion determinista en menos de dos segundos.

El autor reporta mejoras medibles frente a la base en perplejidad, reduccion de tokens de razonamiento (entre un 14% y un 38% segun la prueba) y mayor rendimiento en decodificacion especulativa con el drafter DFly2.1. El repositorio publica 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y con validacion externa limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA; etiqueta `hy4`, `moe`, `gsq-rco`, `strata` |
| Parametros totales | no disponible (la model card no declara el recuento de parametros del modelo base) |
| Parametros activos | no disponible (se mencionan 512 expertos enrutados sin cifra de parametros activos) |
| Longitud de contexto | hasta 524.288 tokens (500K, segun `--context 524288` en el ejemplo de uso) |
| Tipos de cuantizacion | Q3_K_S (pesos base) con KV cache `q8_0`; tensores seleccionados en BF16; drafter DFly en Q8_0; shard Enram en Q4_K_M |
| Idiomas soportados | ingles, portugues y chino |
| Licencia | other |
| Formato de pesos | GGUF (`Hy4.1-Flash-GSQ-RCO-Q3_K_S-AgentFT-v1.4.gguf`, 63,95 GiB) y adaptadores LoRA en safetensors (BF16, 26,4 MB cada uno) |

## Arquitectura y entrenamiento

El modelo parte de `ISTA-DASLab/Hy4.1-flash-GSQ-RCO-Q3_K_S` y aplica un ajuste fino con LoRA (`r=16`, `max_rel_norm=0.006193`) exclusivamente sobre 64 tensores MLA en BF16: `attn_q_a`, `attn_kv_a_mqa`, `attn_k_b` y `attn_v_b` de los bloques `blk.17` a `blk.32`. Los 512 expertos MoE enrutados, los routers, los bloques `blk.0..16` y `blk.33..41`, y `output.weight` permanecen sin modificar. La fusion del adaptador se realiza en BF16 mediante el script `merge_bf16_lora_gguf.py`, descrito como determinista y con un tiempo inferior a dos segundos, sin recuantizar el checkpoint Q3_K_S.

Se publican dos adaptadores alternativos: `hy4_q3ks_candA_bf16_mla_s1_ep2.safetensors` (la variante ganadora, fusionada con `alpha=1.00` en el GGUF principal) y `hy4_q3ks_candA_bf16_mla_s2_simpo.safetensors`, entrenado con S1 mas SimPO y orientado a reducir la longitud de las etiquetas think en la prueba Sky Island (un 62,5% menos segun el autor). El despliegue requiere el runtime `strata-hy4 0.1.97`, un segundo shard de engramas (`Hy4.1-flash-Q4_K_M-00002-of-00002.gguf` de `AngelSlim/Hy4.1-flash-GGUF`) y, opcionalmente, el drafter `dfly-Hy4.1-flash-Q8_0.gguf` para decodificacion especulativa. La cuantizacion usa imatrix, segun las etiquetas del repositorio.

## Capacidades

- Generacion de texto conversacional y de codigo multi-lenguaje (los benchmarks mencionan pruebas en Python, TypeScript, Rust, SQL y Bash).
- Razonamiento en modo extendido con etiquetas think, con una reduccion reportada de tokens de razonamiento de entre un 14,2% y un 38,4% frente a la base segun la tarea.
- Soporte de tool calling y function calling, incluidos escenarios de abstencion dura (`hard_abstention`) y llamadas paralelas.
- Comportamiento orientado a agentes con razonamiento multi-paso y ejecucion real de depuracion (prueba Real-Exec Debug de 64K con 15/15 aciertos y 0 bucles).
- Contexto muy largo: la prueba de estres de 500K con prompt de 488K arroja 4/4.
- Capacidades de renderizado de codigo frontend: la prueba Sky Island genera Three.js con 0 errores estaticos ni de consola y render valido.
- Multilingue limitado a ingles, portugues y chino.
- Decodificacion especulativa opcional mediante drafter DFly2.1.

## Casos de uso

- Depuracion automatica de codigo en produccion: encaja en pipelines que ejecutan pruebas reales sobre Python, TypeScript, Rust, SQL o Bash, ya que el autor reporta 15/15 en la puerta Real-Exec Debug de 64K con 0 bucles de reproduccion.
- Agentes de herramientas con llamadas paralelas: el modelo obtiene 5/5 en la prueba `parallel` y 6/6 en `hard_abstention`, lo que lo hace adecuado para orquestadores que deben decidir si llamar, abstenerse o paralelizar funciones.
- Analisis de repositorios y documentos extensos: su ventana de 500K tokens permite cargar arboles de codigo completos o corpus documentales largos sin troceado, con KV cache cuantizada en q8_0.
- Generacion de interfaces web en Three.js: la prueba Sky Island produce un render valido con 0 errores y 10.293 tokens de razonamiento frente a los 15.538 de la base, lo que reduce coste y latencia en generacion frontier.
- Asistentes tecnicos multilingues para mercados lusofonos y sinofonos: el soporte declarado de portugues y chino cubre atencion tecnica y soporte documental en esos idiomas.
- Evaluacion de cadenas largas de razonamiento con coste controlado: la reduccion reportada de tokens de razonamiento (un 23,6% en la puerta de depuracion y un 14,2% en Overthink) permite acortar presupuestos de inferencia en cargas de trabajo puras de razonamiento.
- Experimentacion en investigacion sobre ajuste sin recuantizacion: los adaptadores safetensors y el script de fusion permiten reproducir y auditar exactamente que tensores se modificaron (64 de MLA) frente al checkpoint base.

## Benchmarks y rendimiento

Resultados reportados por el autor con `strata-hy4 0.1.97` y `dfly-Hy4.1-flash-Q8_0.gguf`, salida sin limite de 64K tokens, sobre una RTX PRO 6000 de 96 GB:

| Prueba | Base GSQ-RCO Q3_K_S | AgentFT v1.4 (s1_ep2 @ 1.0) | Variacion |
|---|---:|---:|---:|
| OpenFrontier-10K PPL (2.168 posiciones) | 2,6759 | 2,4091 | -0,2668 |
| Real-Exec Debug 64K (Py/TS/Rust/SQL/Bash) | 12/15 (pre-rustc), 14.995 tokens think | 15/15 (0 bucles), 11.459 tokens think | -23,6% tokens think (`ho_dbg_15` -66,4%) |
| Overthink 64K (0 bucles) | 11.134 tokens think (H10=3.821) | 9.558 tokens think (H10=1.764 a 243,8 t/s) | -14,2% tokens think (H10 -53,8%) |
| Sky Island 64K (Three.js, T=0,6) | Lienzo negro (fallo de `MERGE_GEOMETRIES`), 15.538 tokens think, 200,9 t/s, DFly 57,9% | 0 errores estaticos ni de consola, render valido, 10.293 tokens think, 239,2 t/s, DFly 62,9% | -33,8% tokens think, +19,1% t/s, +5,0 pp DFly |
| Tool Calling (`hard_abstention` / `parallel`) | 6/6 (2.411 tokens think) / 5/5 | 6/6 (1.484 tokens think) / 5/5 | -38,4% tokens think en abstencion |
| Estres de contexto 500K (prompt de 488K) | 4/4 (118,7 t/s, DFly 69,2%) | 4/4 (127,5 t/s, DFly 75,5%) | +8,8 t/s, +6,3 pp DFly |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Tamano del GGUF principal: 63,95 GiB, mas el shard de engramas Q4_K_M y, opcionalmente, el drafter DFly en Q8_0. El repositorio completo ocupa 68,7 GB.
- VRAM estimada: no disponible de forma oficial; el checkpoint de 63,95 GiB exige, como minimo, memoria de GPU o sistema equivalente del orden de decenas de GiB, y la prueba de 500K con KV cache q8_0 solo se reporta en una RTX PRO 6000 de 96 GB.
- GPU recomendadas: RTX PRO 6000 de 96 GB (configuracion usada en los benchmarks publicados); H100 o A100 de 80 GB son candidatas razonables por capacidad, aunque no hay datos publicados que las validen.
- GPU de consumo: no cabe en tarjetas de consumo tipo RTX 4090 (24 GB) con los pesos publicados; el desglose de capas por encima de memoria no esta documentado.
- Despliegue: requiere el runtime `strata-hy4 0.1.97` con los argumentos `--native`, `--engram`, `--dfly`, `--context 524288` y `--kv q8_0`. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI, y las etiquetas incluyen `endpoints_compatible` sin instrucciones asociadas.
- Rendimiento: las cifras reportadas con decodificacion especulativa van de 118,7 a 127,5 t/s en el test de estres de 500K y de 200,9 a 243,8 t/s en las pruebas de 64K. No hay cifras sin drafter ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-GSQ-RCO-Q3_K_S-AgentFT v1.4 (este) | no disponible | 500K | PPL OpenFrontier-10K 2,4091; Real-Exec 15/15; Tool Calling 6/6 y 5/5 | other | GGUF y adaptadores LoRA en este repo |
| ISTA-DASLab/Hy4.1-flash-GSQ-RCO-Q3_K_S (base) | no disponible | 500K | PPL 2,6759; Real-Exec 12/15 o 14/15; Tool Calling 6/6 y 5/5 | other | Checkpoint base GGUF |
| AngelSlim/Hy4.1-flash-GGUF | no disponible | no disponible | no disponible | no disponible | Shards GGUF; el shard 2 Q4_K_M es requisito para los engramas |
| dfly-Hy4.1-flash-Q8_0 (drafter especulativo) | no disponible | no disponible | Aceleracion DFly 57,9% a 75,5% de aceptacion en las pruebas del autor | no disponible | Drafter GGUF Q8_0 |

Las alternativas comparables de la misma categoria (MoE de contexto largo en GGUF) no estan documentadas en la informacion disponible, por lo que la comparativa se limita a los artefactos de la misma familia Hy4.1-Flash.

## Limitaciones y advertencias

- Licencia `other`: no se detallan en la informacion disponible las condiciones de uso comercial ni las obligaciones derivadas de la licencia del modelo base.
- Cero descargas y cero likes en el repositorio: el fine-tune carece de validacion independiente; todas las cifras de mejora son autoinformadas por el autor.
- Dependencia estricta del runtime `strata-hy4 0.1.97`: no hay garantia de que el GGUF funcione en runtimes GGUF convencionales, y requiere ademas un segundo shard de engramas de otro repositorio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual, tasa de alucinacion ni pruebas de seguridad; las pruebas publicadas son PPL, tareas ejecutables y tool calling.
- Sesgos: no hay informacion disponible sobre composicion del dataset de ajuste, filtros de toxicidad ni evaluaciones de sesgo.
- Contexto: la ventana de 500K solo se valida en un test de estres de 4 preguntas; el comportamiento en prompts reales de esa longitud no esta medido con benchmarks estandar.
- Idiomas: solo se declaran ingles, portugues y chino; no hay evaluacion para castellano.
- El ajuste solo modifica 64 tensores MLA de los bloques 17 a 32, por lo que las mejoras reportadas se limitan a capas intermedias y pueden no generalizar fuera de las tareas evaluadas.
- La cuantizacion Q3_K_S introduce perdida de precision inherente al checkpoint base; no se publica comparacion frente al modelo en BF16 completo.
- La fusion reportada como determinista en menos de dos segundos no ha sido verificada de forma externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/Hy4.1-Flash-GSQ-RCO-Q3_K_S-AgentFT-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-Q3_K_S
- Repositorio de engramas y shards GGUF: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Papers, blogs, repositorios de codigo y demos adicionales: no disponible en la informacion proporcionada.
