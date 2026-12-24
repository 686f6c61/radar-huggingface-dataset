# cfeng3744/DS-V4.1-Flash-DFly2-B6-1214

## Resumen

DS-V4.1-Flash-DFly2-B6-1214 es un drafter de decodificacion especulativa en bloque, de tipo DFly2 y tamano de bloque 6 (1 token ancla + 5 tokens borrador), entrenado para el modelo objetivo `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` a partir del checkpoint `AngelSlim/DS-V4.1-Flash-DFly2-B6`. Lo publica el usuario `cfeng3744` en Hugging Face bajo licencia Apache 2.0, con un repositorio de 8,8 GB y el checkpoint servible en formato nativo `DFlyDeepseekV41DraftModel` (expertos enrutados en MXFP4, escalas UE8M0 y capas de atencion/densas en BF16).

El modelo no genera respuestas por si mismo: acelera la inferencia del modelo objetivo prediciendo varios tokens que el modelo grande verifica despues en paralelo. Su relevancia tecnica esta en que reutiliza la cache KV comprimida y los indices dispersos DSA Top-512 del modelo objetivo en las capas [28, 32, 36], de modo que anade 0 B de cache KV propia y 0 coste de prefill, frente a los +3,4 KiB/token del drafter integrado DSPARK. El entrenamiento se realizo en 6 rondas continuas de 10.000 muestras (60.000 en total, secuencias de 32K) sobre un nodo de 8x H20 (141 GB).

Los datos de evaluacion publicados muestran una reduccion del 30,5 % de la perdida macro promedio frente al drafter DFly2-B6 sin entrenar y del 24,5 % frente al DSPARK integrado, con un incremento del numero medio de tokens aceptados (tau) de +22,5 % y +7,5 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa en bloque tipo DFly2 (`DFlyDeepseekV41DraftModel`), basado en DeepSeek V4.1; tamano de bloque 6 (1 ancla + 5 borradores) |
| Parametros totales | No disponible (el recuento de parametros de la ficha de Hugging Face es sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K durante entrenamiento; acceso global a 646 claves (512 claves globales seleccionadas por consulta + 128 locales) con independencia de la longitud, citado para 32K-128K+ |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 4 bits en punto flotante), escalas UE8M0, BF16 en atencion y capas densas; etiquetado como 8-bit / fp8 en los tags del repositorio |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; formato nativo `DFlyDeepseekV41DraftModel` (2.392 tensores, 8,24 GiB) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo que opera en paralelo por bloques: propone un bloque de 6 posiciones (1 token ancla y 5 borradores) que el modelo objetivo verifica de forma codiciosa. A diferencia de otros drafters, no mantiene cache KV propia ni ejecuta prefill de borrador: reutiliza la cache KV comprimida del objetivo y sus indices dispersos DSA Top-512 en las capas 28, 32 y 36. El mecanismo de atencion selecciona 512 tokens globales y 128 locales en cualquier longitud de secuencia. Los pesos se publican en MXFP4 para expertos enrutados con escalas UE8M0 y BF16 para atencion y capas densas, con un conversor bidireccional MXFP4 <-> BF16 incluido en el repositorio.

El entrenamiento consistio en 6 rondas continuas de 10.000 muestras cada una (60.000 muestras totales, secuencias de 32K) sobre un nodo de 8x H20 de 141 GB, con una pipeline de 4 GPU `vLLM` TP4 como profesor, un anillo de RAM `Mooncake` y 4 GPU `FSDP2` DP4 para el estudiante, sin E/S a disco. Se emplearon `Muon` compilado con coagulacion, kernels fusionados Sparse-MLA de `TileLang` para SM90 y un objetivo hibrido D-PACE + Hybrid LK + TV de extremo a extremo en 6 pasos. La tasa de aprendizaje decayo de 8,0e-5 (ronda 1) hasta 1,1e-5 (ronda 5). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Decodificacion especulativa en bloque de 6 posiciones (1 ancla + 5 borradores) para el modelo objetivo DeepSeek V4.1 Flash 1214 UNCENSORED.
- Reutilizacion de la cache KV comprimida y de los indices DSA Top-512 del objetivo sin cache KV adicional ni coste de prefill.
- Acceso a contexto global de coste constante (646 claves) frente a la ventana deslizante local de 128 tokens y 3,4 KiB/token de cache del drafter DSPARK integrado.
- Evaluado especificamente en tareas agénticas de una o varias vueltas con llamadas a herramientas en contexto largo (hasta 32K), generacion JSON estructurada sin modo pensamiento y seguimiento general de instrucciones, matematicas, codigo y dialogo multiturno.
- No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes, vision o audio: no disponible como capacidades propias; la evaluacion de tool use se refiere a la verificacion con el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion del modelo objetivo: desplegar el drafter junto a deepseekai/DeepSeek-V4.1-Flash-1214-UNCENSORED para reducir la latencia por token mediante verificacion codiciosa de bloques de 6 posiciones, con un tau medio de 3,06 tokens aceptados por paso frente a 2,85 del drafter DSPARK integrado.
- Aumento de la concurrencia en servidores con ventana de contexto larga: al no anadir cache KV (0 B/token frente a +3,4 KiB/token de DSPARK), la capacidad de contexto concurrente aumenta unas 1,73 veces con el mismo presupuesto de memoria.
- Servicios de atencion al cliente y agentes multiturno: el drafter fue entrenado y evaluado en tareas de function calling de varias vueltas con contexto de hasta 32K, donde obtiene tau de 3,4738 y una perdida de 1,5078 frente a 3,45 y 1,8191 del DSPARK integrado.
- Generacion de JSON y salidas estructuradas en pipelines de datos: en la evaluacion de salida estructurada sin pensamiento obtiene tau de 2,9576 frente a 2,5700 del DSPARK (+24,7 % de tokens borrador aceptados).
- Servicios de asistencia de codigo y matematicas: la evaluacion general (seguimiento de instrucciones, matematicas, codigo y dialogo) registra tau de 2,7582 y perdida de 2,4661, con mejoras del 16,0 % en perdida y del 11,2 % en tau respecto al drafter sin entrenar.
- Evaluacion rapida de alternativas de drafter en I+D: el repositorio incluye el script de evaluacion reproducible, la progresion completa Step 0 a Ronda 6 y la comparacion frente a DSPARK, util para decidir que drafter desplegar en un pipeline vLLM concreto.
- Integracion en infraestructura de inferencia con vLLM: la pipeline de entrenamiento usa vLLM TP4 y FSDP2; el checkpoint se sirve en formato nativo DFly2 y el repositorio aporta el conversor MXFP4 <-> BF16 y los parches AngelSpec.

## Benchmarks y rendimiento

Evaluacion con verificacion codiciosa (T = 0.0) del profesor `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` sobre tres conjuntos disjuntos (320 muestras en total: `eval_tool_use` con 64, `eval_structured_output` con 128 y `eval_general` con 128):

| Drafter | Bloque | Cache KV extra | `eval_tool_use` perdida / tau | `eval_structured_output` perdida / tau | `eval_general` perdida / tau | Macro perdida / tau |
|---|---|---|---|---|---|---|
| DFly2-B6 sin entrenar (base V4.1-Flash) | 6 (1+5) | 0,0 KiB/tok (1,00x) | 3,0130 / 2,5200 | 2,4177 / 2,5000 | 2,9371 / 2,4800 | 2,7893 / 2,5000 |
| DSPARK integrado (1214, mtp.0..2) | 5 (1+4) | +3,4 KiB/tok (1,76x KV) | 1,8191 / 3,4500 | 2,7052 / 2,5700 | 3,1721 / 2,5300 | 2,5655 / 2,8500 |
| DS-V4.1-Flash-DFly2-B6-1214 (Ronda 6) | 6 (1+5) | 0,0 KiB/tok (1,73x capacidad) | 1,5078 / 3,4738 | 1,8385 / 2,9576 | 2,4661 / 2,7582 | 1,9374 / 3,0632 |

Mejoras declaradas: frente al DFly2-B6 sin entrenar, -30,5 % de perdida macro y +22,5 % de tau; frente al DSPARK integrado, -24,5 % de perdida macro y +7,5 % de tau, con ahorro de 3,4 KiB/token de cache KV y una capacidad 1,73x mayor.

Progresion del entrenamiento (perdida / tau por conjunto):

| Etapa | Muestras acumuladas | `eval_tool_use` | `eval_structured_output` | `eval_general` |
|---|---|---|---|---|
| Step 0 (sin entrenar) | 0 | 3,0130 / 2,5200 (GT 51,14 %) | 2,4177 / 2,5000 (GT 50,97 %) | 2,9371 / 2,4800 (GT 50,80 %) |
| Ronda 1 | 10.000 | 1,6482 / 3,3304 (70,93 %) | 2,0175 / 2,8001 (62,20 %) | 2,5925 / 2,6735 (60,83 %) |
| Ronda 2 | 20.000 | 1,5780 / 3,3966 (72,04 %) | 1,9289 / 2,8749 (63,67 %) | 2,5257 / 2,7130 (61,74 %) |
| Ronda 3 | 30.000 | 1,5470 / 3,4389 (72,69 %) | 1,8918 / 2,9096 (64,38 %) | 2,5034 / 2,7300 (62,10 %) |
| Ronda 4 | 40.000 | 1,5281 / 3,4603 (72,98 %) | 1,8638 / 2,9343 (64,84 %) | 2,4810 / 2,7461 (62,41 %) |
| Ronda 5 | 50.000 | 1,5150 / 3,4712 (73,16 %) | 1,8470 / 2,9484 (65,08 %) | 2,4713 / 2,7515 (62,51 %) |
| Ronda 6 | 60.000 | 1,5078 / 3,4738 | 1,8385 / 2,9576 | 2,4661 / 2,7582 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: el repositorio ocupa 8,8 GB y el checkpoint servible 8,24 GiB (2.392 tensores, MXFP4 en expertos, UE8M0 en escalas, BF16 en atencion y densas). No se dispone de desglose de VRAM por cuantizacion para pesos en BF16.
- Memoria adicional en inferencia: 0 B/token de cache KV para el drafter (reutiliza la cache del objetivo), frente a +3,4 KiB/token del drafter DSPARK; los indices DSA Top-512 consultan 646 claves por posicion (512 globales + 128 locales).
- GPU recomendadas: el entrenamiento se ejecuto en 8x H20 de 141 GB (4 GPU vLLM TP4 para el profesor y 4 GPU FSDP2 DP4 para el estudiante). No se especifican GPU recomendadas para inferencia del drafter.
- GPU de consumo: no disponible.
- Despliegue: el checkpoint esta en formato nativo DFly2; la pipeline de entrenamiento usa vLLM (TP4) con anillo Mooncake. No se indica soporte de llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no se publican valores absolutos; las metricas de aceptacion de borradores (tau) se indican en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Bloque | Cache KV extra | Perdida macro / tau | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DS-V4.1-Flash-DFly2-B6-1214 (Ronda 6) | 6 (1+5) | 0,0 KiB/tok, 1,73x capacidad | 1,9374 / 3,0632 | Apache 2.0 | Hugging Face, checkpoint nativo DFly2 |
| DFly2-B6 (AngelSlim/DS-V4.1-Flash-DFly2-B6) | 6 (1+5) | 0,0 KiB/tok | 2,7893 / 2,5000 | No disponible | Hugging Face, checkpoint base |
| DSPARK integrado en DeepSeek-V4.1-Flash-1214 (mtp.0..2) | 5 (1+4) | +3,4 KiB/tok, 1,76x KV | 2,5655 / 2,8500 | No disponible | Incluido en el modelo objetivo |

La comparativa se limita a los drafters evaluados en el propio model card; no se dispone de datos de otros drafters externos para esta arquitectura.

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo: solo resulta util emparejado con `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` y verificado por el; no produce respuestas por si mismo.
- La model card se corta en la fila de la Ronda 6 de la tabla de progresion y no muestra el valor final de `avg_acc_tgt` de esa ronda.
- El modelo deriva de un base checkpoint etiquetado como UNCENSORED y de un checkpoint de cuantizacion AngelSlim; la alineacion de seguridad del modelo objetivo no se describe en la informacion disponible.
- Los datos de evaluacion se limitan a 320 muestras en tres conjuntos, con verificacion codiciosa (T = 0.0); no hay evaluaciones con muestreo ni con longitudes superiores a 32K.
- No se declaran idiomas soportados ni comportamiento multilingue.
- Los parametros totales no estan verificados; no deben usarse como referencia para estimar VRAM.
- La licencia Apache 2.0 se aplica al repositorio del drafter; las condiciones del modelo base `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` no se detallan en la informacion disponible.
- Posibles sesgos: no disponibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cfeng3744/DS-V4.1-Flash-DFly2-B6-1214
- Modelo objetivo: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Checkpoint base del drafter: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
