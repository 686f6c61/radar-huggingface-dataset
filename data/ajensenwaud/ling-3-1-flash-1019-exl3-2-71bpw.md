# ajensenwaud/Ling-3.1-flash-1019-exl3-2.71bpw

## Resumen

Ling-3.1-flash-1019-exl3-2.71bpw es una cuantizacion EXL3 del modelo Ling-3.1-flash-1019, desarrollado originalmente por inclusionAI. Se trata de un modelo de mezcla de expertos (MoE) de 560 mil millones de parametros totales con aproximadamente 25 mil millones activos por token, comprimido a una media de 2,71 bits por peso. El resultado ocupa 197 GB en 29 shards y esta disenado especificamente para ejecutarse en dos NVIDIA DGX Spark (GB10) mediante paralelismo tensorial, conservando la ventana de contexto completa de 1.048.576 tokens.

La relevancia de este pack reside en que demuestra que un MoE de 560B puede servirse en hardware de escritorio de gama alta (dos unidades GB10) manteniendo calidad cercana al original FP8: en MMLU-Pro obtiene 153/200 (76,5%) y en GSM8K 488/500 (97,6%), practicamente identico al pack de referencia de 3,03 bpw. El autor, ajensenwaud, publica tambien LingSpark, el motor de inferencia (basado en TensorFold y un port del soporte Ling de exllamav3) que se usa para servirlo.

La arquitectura subyacente es `BailingMoeV3ForCausalLM`, con atencion hibrida que combina KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention), capas densas iniciales y una capa MTP (multi-token prediction). La licencia es MIT, tanto para el modelo base como para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (`BailingMoeV3ForCausalLM`), atencion KDA + MLA, con capa MTP |
| Parametros totales | 98.419.678.016 (98,4B segun safetensors del pack); el modelo base se describe como 560B MoE |
| Parametros activos | Aproximadamente 25B (modelo base) |
| Longitud de contexto | 1.048.576 tokens (YaRN por encima de los 262.144 nativos) |
| Tipos de cuantizacion | EXL3 a 2,71 bits por peso de media: expertos enrutados a 3 bits (primeras y ultimas 17 capas MoE) y 2 bits (34 capas centrales), proyecciones down a 3, atencion KDA a 4, atencion MLA/expertos compartidos/head a 6, capas densas 0-3 a 4, capa MTP a 3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 29 shards, 197 GB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.1-flash-1019 emplea una arquitectura MoE con atencion hibrida: capas con KDA (Kimi Delta Attention) y capas con MLA (Multi-head Latent Attention), cuatro capas densas iniciales y una capa de multi-token prediction (MTP). El pack cuantizado conserva esa estructura y aplica una politica de bits no uniforme: los expertos enrutados de las capas MoE centrales se comprimen a 2 bits, mientras que las capas perifericas, las proyecciones down, la atencion y los expertos compartidos mantienen mas precision. La atencion KDA se requantizo de 5 a 4 bits manteniendo el resto de tensores byte a byte.

La conversion se realizo con exllamav3 v1.6.6 (codebook mul1, 250 x 2.048 filas de calibracion) a partir del release FP8 de inclusionAI en el commit `dddfee4b`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni las etapas de alineamiento (RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable del pack es la combinacion de cuantizacion EXL3 con paralelismo tensorial (TP=2) sobre dos GB10 para sostener la ventana de 1M tokens, junto con el uso del loop guard de TensorFold para mitigar los bucles de razonamiento del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 1.048.576 tokens.
- Razonamiento con modo thinking (la evaluacion se hizo con thinking activado).
- Codigo: el autor reporta velocidades de decodificacion especificas para tareas de codigo y agentes.
- Matematicas: rendimiento alto en GSM8K (97,6%).
- Uso como agente: el pack esta pensado para servir agentes, con recomendacion de fijar `max_tokens` bajo por los bucles de razonamiento.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens de ventana puede mantener conversaciones con historiales extensos o documentos completos sin truncar, aunque el primer token tras un prompt de 128K tarda unos 268 s.
- Analisis de repositorios y codebases: la ventana de 1M tokens permite cargar arboles de codigo completos; el autor mide 33,6 tok/s de decodificacion en tareas de codigo.
- Agentes autonomos multi-paso: el modelo esta disenado para flujos de agente (35,2 tok/s medidos en ese perfil), con loop guard activado por defecto para evitar razonamiento ciclico.
- Generacion de informes largos: perfil de "report" medido a 33,1 tok/s; util para sintesis de documentos extensos con contexto cacheado entre turnos.
- Razonamiento matematico y resolucion de problemas: GSM8K al 97,6% lo hace adecuado para tutoria o verificacion de calculos en pipelines.
- Despliegue en laboratorio o small office con dos DGX Spark: permite servir un MoE de 560B en hardware de sobremesa sin depender de clústeres de A100/H100.
- Evaluacion e investigacion de cuantizacion extrema: el pack incluye metricas de divergencia KL y perplejidad frente al FP8 original, util como referencia para estudiar el impacto de 2,71 bpw.

## Benchmarks y rendimiento

Calidad (64K de ventana, thinking activado, sampling de inclusionAI, presupuesto de 32K tokens por respuesta):

| Metrica | Este pack (2,71 bpw) | Bertholomus 3,03 bpw |
|---|---|---|
| MMLU-Pro (200 preguntas) | 153 (76,5%) | 152 (76,0%) |
| GSM8K (500 preguntas) | 488 (97,6%) | 485 (97,0%) |
| Divergencia KL vs FP8 original (WikiText-2) | 0,150 | 0,092 |
| Mismo token top que el FP8 original | 89,8% | 92,2% |
| Perplejidad vs FP8 original | +6,6% | +1,6% |

Velocidad (dos DGX Spark, ventana de 1M, una conversacion, respuestas de 512 tokens, thinking desactivado):

| Metrica | Valor |
|---|---|
| Decodificacion greedy (chat / code / agent / report) | 32,2 / 33,6 / 35,2 / 33,1 tok/s |
| Decodificacion con sampling (temp 1.0, top_p 0.95, top_k 20) | 31,0 / 35,2 / 33,6 / 31,7 tok/s |
| Lectura de prompt a 4K / 16K / 64K / 128K | 639 / 622 / 552 / 479 tok/s |
| Primer token tras prompt de 4K / 16K / 64K / 128K | 6,3 / 25,7 / 116 / 268 s |
| Decodificacion tras prompt de 4K / 16K / 64K / 128K | 27,4 / 28,9 / 26,7 / 25,9 tok/s |
| Ventana de 256K (CONTEXT=262144) | 34,3 / 36,5 / 39,1 / 35,4 tok/s (una conversacion); 37-43 tok/s con dos |

## Requisitos de hardware

- VRAM/almacenamiento: 197 GB de pesos en 29 shards; con TP=2 se reparte aproximadamente la mitad en cada DGX Spark (unos 98-99 GB por unidad).
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con paralelismo tensorial; es el unico escenario validado por el autor.
- Consumer GPU: no cabe en una sola GPU de consumo; requiere el par de GB10 o hardware con memoria agregada equivalente.
- Opciones de despliegue: LingSpark (motor TensorFold en Zig + port Ling de exllamav3), con scripts `prepare.sh`, `fetch_pack.sh` y `start.sh`. El pack es una conversion estandar de exllamav3 v1.6.6, pero el autor solo lo evaluo con LingSpark, no con exllamav3 directamente.
- Latencia: primer token de 6,3 s (4K) a 268 s (128K); lectura de prompts largos lenta (unos 2 min a 64K, 4,5 min a 128K, 85 min a 900K). Los turnos de seguimiento reutilizan cache y arrancan en 7-8 s incluso a 900K.
- Throughput: 31-35 tok/s en decodificacion con una conversacion; 37-43 tok/s combinados con dos conversaciones a ventana de 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-1019-exl3-2.71bpw (este) | 560B MoE (~25B activos) | 1.048.576 | EXL3 2,71 bpw, 197 GB | MIT | Hugging Face, motor LingSpark |
| Bertholomus AI 3.03 bpw (pack de referencia) | 560B MoE (~25B activos) | no especificado en la info | EXL3 3,03 bpw | no disponible | Hugging Face |
| Ling-3.1-flash-1019 FP8 (original) | 560B MoE (~25B activos) | 262.144 nativo (1M con YaRN) | FP8 | MIT | Hugging Face (inclusionAI) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de razonamiento: Ling tiende a iterar en su cadena de pensamiento hasta agotar el limite de tokens; el pack activa el loop guard de TensorFold por defecto y recomienda fijar `max_tokens` bajo en agentes.
- Mayor divergencia respecto al FP8 original que el pack de 3,03 bpw: 89,8% de coincidencia en token top y +6,6% de perplejidad, frente a 92,2% y +1,6% del pack de referencia. Es el precio de encajar la ventana de 1M.
- Primer token muy lento con prompts largos: 268 s a 128K y 85 min a 900K para una lectura nueva; solo los turnos cacheados son rapidos.
- Evaluacion limitada al motor LingSpark: no se valido con exllamav3 estandar, lo que reduce la portabilidad del pack a otros stacks.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, presente y no medido en este pack.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de evaluacion tienen sus propias atribuciones (ver CREDITS.md de LingSpark); conviene revisar el texto de licencia de inclusionAI incluido en `LICENSE`.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ajensenwaud/Ling-3.1-flash-1019-exl3-2.71bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
- Proyecto LingSpark (motor de servicio): https://github.com/ajensenwaud/lingspark-2dgx
- Creditos de LingSpark: https://github.com/ajensenwaud/lingspark-2dgx/blob/main/CREDITS.md
