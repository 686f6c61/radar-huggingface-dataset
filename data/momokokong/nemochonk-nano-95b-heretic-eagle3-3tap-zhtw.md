# momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW

## Resumen

NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW es un drafter de decodificacion especulativa EAGLE-3 de 3 taps con HASS (drafting especulativo multi-cabeza) publicado por el usuario momokokong. No es un modelo generativo completo: es un conjunto de pesos auxiliares de 210 MB (25 tensores) que se acopla al modelo base NemoChonk-Nano-95B-A7B-Heretic (y es compatible con mistralai/NemoChonk-Nano-95B-A7B-Preview), un modelo MoE de 95 000 millones de parametros totales y 7 000 millones activos, para acelerar la inferencia mediante propuestas de tokens verificadas por el modelo principal.

El drafter esta afinado especificamente para tres objetivos: chino tradicional de Taiwan (zh-TW), trazas de razonamiento con etiquetas think y llamadas a herramientas en el formato Mistral v15 ([AVAILABLE_TOOLS], [TOOL_CALLS], [ARGS]). El resultado declarado por el autor es una mejora del 24,0 % en longitud media aceptada E[L]@K3 en un conjunto held-out de 74 892 anclas, pasando de 1,952 a 2,421 tokens aceptados por ciclo especulativo.

Su relevancia es de nicho pero concreta: permite acelerar despliegues en hardware de borde NVIDIA DGX Spark (GB10, sm_121a) con el runtime spark.cu v7, donde el ahorro en memoria (~210 MB frente a un drafter de miles de millones de parametros) es determinante. Fue entrenado en 2 horas y 25 minutos con 1,64 millones de tokens on-policy sobre dos nodos DGX Spark conectados por ConnectX-7 RoCE v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter EAGLE-3 de 3 taps (residual zero-init) con HASS, acoplado a un modelo base MoE |
| Parametros totales | 210 MB en pesos (25 tensores); el modelo base asociado es de 95B |
| Parametros activos | No aplica al drafter; el modelo base tiene 7B activos (A7B) |
| Longitud de contexto | No disponible para el drafter; el despliegue de referencia usa 262K max_seq y 2M KV |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | zh (chino tradicional, zh-TW), en |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license_name: mistral-5-ecosystem-open-weight`) |
| Formato de pesos | safetensors (`eagle3_v7_heretic_zhtw_oc.safetensors`, SHA-256 `64a6402e5509cba68dcdfcb7c4144fe4e8fd337affbcad0011805130dfd591b6`) |

## Arquitectura y entrenamiento

El componente es un drafter EAGLE-3 de tres taps con inicializacion residual a cero, combinado con HASS (Helmholtz/Aceptacion por Conjunto de Hipotesis, segun la nomenclatura del autor) con K=5. El modelo toma las representaciones intermedias del modelo base en los taps {2, 20, 39} con top-k=16 y genera propuestas de tokens que el modelo principal verifica en paralelo, con una perdida de divergencia KL del tronco (trunk KL delta) declarada de 0,0000, lo que significa que el drafter no altera la distribucion del modelo base.

El entrenamiento se ejecuto de extremo a extremo en dos nodos NVIDIA DGX Spark (GB10, sm_121a) sobre ConnectX-7 RoCE v2 con NCCL DDP en tres fases: generacion on-policy de 3200 secuencias x 512 tokens = 1,64 millones de tokens durante 70 minutos (composicion: 35 % zh-TW, 20 % tool calling, 20 % codigo/SQL/JSON, 15 % ingles, 10 % multilingue; el 69,66 % de las muestras contenian etiquetas think; 657 secuencias con tool calls; mezcla de temperatura 0,0 y temperatura 1,0 con min_p 0,005); volcado del profesor de 3 taps con `spark-cu --dump-teacher-3tap` (30,4 GB, ~10,5 minutos); y entrenamiento DDP de 65,9 minutos con warm start desde `eagle3_v7_blackfrost_wild_full3600.safetensors`, batch de 8 por acumulacion 1 y mundo 2 (16 secuencias por paso), 3 epocas (573 pasos), lr 6e-5, multiplicador 1,5 en fc3tap y muestreo programado de 0 a 0,25.

## Capacidades

- Aceleracion de decodificacion especulativa sobre el modelo base, con verificacion en paralelo de hasta K=5 tokens propuestos por paso.
- Buen desempeno de aceptacion en chino tradicional de Taiwan: E[L]@K3 pasa de 1,909 a 2,492 (+30,5 %).
- Buen desempeno en trazas de tool calling en formato Mistral v15: E[L]@K3 pasa de 1,340 a 2,005 (+49,6 %), la mayor mejora del conjunto.
- Soporte especifico del formato de llamadas a herramientas con marcadores [AVAILABLE_TOOLS], [TOOL_CALLS] y [ARGS].
- Soporte de trazas de razonamiento con etiquetas think.
- Soporte de emoji en el dominio zh-TW, medido en la prueba `openclaw_zh_emoji_t1`.
- Cobertura secundaria de ingles, frances/multilingue, codigo y JSON/matematicas.
- No genera texto por si mismo: es un componente auxiliar, no un modelo con capacidades propias de generacion.

## Casos de uso

- Despliegue de baja latencia en DGX Spark: el drafter ocupa solo 210 MB, lo que permite anadir decodificacion especulativa a un MoE de 95B en hardware GB10 (sm_121a) sin competir por memoria con el modelo principal. El author reporta 118,31 tokens/s agregados con 4 peticiones concurrentes en chino.
- Asistentes conversacionales en chino tradicional: la mejora del 30,5 % en E[L]@K3 en el dominio zh-TW y el aumento de la puntuacion de prosa zh de 69,20 a 76,64 en la prueba A/B (`zh_prose_low_t0`) justifican su uso en productos para el mercado taiwanes.
- Agentes con llamadas a herramientas: el 49,6 % de mejora en E[L]@K3 para ToolCall se traduce en menos ciclos especulativos cuando el agente encadena invocaciones [TOOL_CALLS]. Las pruebas `Tech2Wild C1` mantienen 100,7 puntos con json 115,8, format 115,5 y coding 105,2.
- Pipelines de codigo y SQL en produccion: la prueba `en_code_t0` sube de 75,38 a 80,02 y el conjunto Code mejora un 10,2 % en E[L]@K3; aplicable a generacion de codigo asistida sobre el modelo base.
- Atencion a clientes multi-turno con contexto largo: el despliegue de referencia configura 2M de KV y 262K de longitud maxima con 8 slots, de modo que el drafter acelera turnos largos sin limitar la ventana del modelo base.
- Post-procesado multimodal: la prueba `post_vision_decode` pasa de 72,07 a 77,40 tokens/s y la verificacion OCR con Pixtral Vision obtiene 4/4, asi que es util en flujos donde el modelo base recibe imagenes y continua generando texto.
- Entornos de evaluacion con trazas de razonamiento: el 69,66 % de las muestras de entrenamiento contenian etiquetas think, por lo que el drafter esta alineado con modos de razonamiento extendido.

## Benchmarks y rendimiento

Validacion held-out con 74 892 anclas, comparando el drafter previo (`blackfrost`) con esta version:

| Dominio | a0 previo -> actual | E[L]@K3 previo -> actual | E[L]@K5 previo -> actual | Mejora E[L]@K3 |
|---|---:|---:|---:|---:|
| ToolCall | 22,3 % -> 51,1 % (+28,8 pt) | 1,340 -> 2,005 | 1,382 -> 2,223 | +49,6 % |
| zh-TW | 49,9 % -> 68,2 % (+18,3 pt) | 1,909 -> 2,492 | 2,041 -> 2,934 | +30,5 % |
| French/Multilingual | 62,4 % -> 71,8 % | 2,217 -> 2,606 | 2,414 -> 3,107 | +17,5 % |
| English | 59,9 % -> 67,9 % | 2,166 -> 2,465 | 2,398 -> 2,889 | +13,8 % |
| Code | 62,2 % -> 68,2 % | 2,236 -> 2,465 | 2,501 -> 2,879 | +10,2 % |
| JSON/Math | 69,1 % -> 75,2 % | 2,479 -> 2,732 | 2,843 -> 3,290 | +10,2 % |
| OVERALL | 50,2 % -> 65,7 % (+15,5 pt) | 1,952 -> 2,421 | 2,124 -> 2,829 | +24,0 % |

Pruebas A/B en una unica DGX Spark con spark.cu v7 (v7-lossless, 2M KV, 262K max_seq, 8 slots):

| Prueba | Run 0 (base) | Run 1 (blackfrost) | Run 3 (esta version) | R3 vs R0 |
|---|---:|---:|---:|---:|
| zh_prose_low_t0 | 67,90 | 69,20 | 76,64 (pico 77,95) | +12,9 % |
| zh_prose_high_t0 | 60,14 | 62,73 | 65,98 | +9,7 % |
| openclaw_zh_emoji_t1 | 58,59 | 65,29 | 67,08 (pico 72,26) | +14,5 % |
| zh_code_t1 | 67,92 | 74,97 | 74,39 (pico 74,89) | +9,5 % |
| en_code_t0 | 76,32 | 75,38 | 80,02 (pico 80,05) | +4,8 % |
| ja_fallback_t0 | 66,25 | 65,03 | 62,09 | -6,3 % |
| conc_4_zh (4 concurrentes, agregado) | 96,44 | 107,95 | 118,31 tok/s | +22,7 % |
| post_vision_decode | 64,93 | 72,07 | 77,40 tok/s | +19,2 % |
| Tech2Wild C1 (10 categorias en) | 99,4 | 101,4 | 100,7 | +1,3 |
| Tasa de aceptacion total (/metrics) | 31,6 % | 29,3 % | 32,8 % | +1,2 pt |
| Pixtral Vision OCR | PASS | PASS | 4/4 (misses=[]) | igual |

No se han publicado resultados de MMLU, HumanEval ni GSM8K: el objeto evaluado es un drafter, no un modelo generativo, por lo que las metricas relevantes son la tasa de aceptacion y los tokens por segundo.

## Requisitos de hardware

- VRAM para el drafter: unos 210 MB en safetensors; en inferencia necesita ademas las activaciones de los taps {2, 20, 39} del modelo base, que dependen de la implementacion.
- Hardware objetivo declarado: NVIDIA DGX Spark con GB10 (sm_121a), CUDA 13, dos nodos para entrenamiento con ConnectX-7 RoCE v2.
- GPU recomendadas: DGX Spark (GB10); no se documentan pruebas en A100, H100 ni RTX 4090. Por su tamano, el drafter cabe en cualquier GPU consumer, pero el requisito de memoria viene dominado por el modelo base de 95B.
- Opciones de despliegue: el autor solo documenta spark.cu v7 (binario precompilado en momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark) y el script `launch_heretic_v7.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento medidos: 118,31 tokens/s agregados con 4 peticiones concurrentes en chino; 77,40 tokens/s tras decodificacion de vision; tasa de aceptacion total del 32,8 %.
- Configuracion de referencia: 2M de KV, 262K de longitud maxima de secuencia y 8 slots concurrentes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este drafter (zh-TW, 3 taps) | Drafter EAGLE-3 + HASS | 210 MB | No aplica (262K en despliegue) | E[L]@K3 2,421; 32,8 % aceptacion | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas, 0 likes |
| `andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap` | Drafter EAGLE-3 de 3 taps (base del warm start) | No disponible | No disponible | Punto de partida del entrenamiento | No disponible | Hugging Face |
| `eagle3_v7_blackfrost_wild_full3600.safetensors` | Drafter EAGLE-3 previo del mismo autor | No disponible | No disponible | E[L]@K3 1,952; 31,6 % aceptacion en Run 0 | Mistral 5 Ecosystem Open-Weight | Incluido en el repo de spark.cu v7 |
| `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | Modelo generativo MoE (no es drafter) | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa solo es posible frente a los drafters de la misma familia; el modelo base no es equivalente funcional porque genera texto mientras que este repositorio solo propone tokens.

## Limitaciones y advertencias

- El repositorio no contiene el modelo principal, solo los 210 MB del drafter: sin el modelo base y el runtime spark.cu v7 no es utilizable.
- Dependencia fuerte de la implementacion: el author documenta exclusivamente spark.cu v7 y el hardware GB10/sm_121a con CUDA 13; no hay garantias de funcionamiento en vLLM, llama.cpp ni TGI.
- Regresion en japones: la prueba `ja_fallback_t0` cae de 66,25 a 62,09 (-6,3 %) respecto a la linea base, pese a que el conjunto de entrenamiento incluye un 10 % de datos multilingues.
- Regresion leve en codigo en chino: `zh_code_t1` baja un 0,8 % respecto a la run anterior (74,97 a 74,39).
- El rendimiento es sensible al hardware y a la configuracion de KV (2M KV, 8 slots); las cifras A/B provienen de una unica DGX Spark.
- Riesgo de alucinacion: el drafter no altera el modelo base (KL delta 0,0000), por lo que el riesgo de alucinacion heredado es el del modelo base, no mitigado por este componente.
- Licencia "other" (Mistral 5 Ecosystem Open-Weight License): hay que revisar `LICENSE.md` antes de cualquier uso comercial; las condiciones no se detallan en la informacion disponible.
- Sesgos: no hay evaluacion de sesgos publicada; el entrenamiento esta muy sesgado hacia zh-TW y tool calling, lo que puede degradar dominios no representados (japones, como muestra la caida citada).
- Repositorio con 0 descargas y 0 likes y creado el 22 de diciembre de 2026: no hay validacion independiente de la comunidad ni resultados reproducidos por terceros.
- No se publican datos sobre cuantizacion; los pesos se distribuyen en safetensors sin versiones GGUF ni cuantizadas, lo que limita su uso en runtimes orientados a CPU o GPU de baja memoria.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Runtime spark.cu v7 y parches de vision/CJK: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v7-DGX-Spark
- Fork de spark.cu y scripts de entrenamiento: https://github.com/momokokong/spark.cu
- Modelo base Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base de preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter de partida (warm start): https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Licencia (archivo `LICENSE.md` en el repositorio)
