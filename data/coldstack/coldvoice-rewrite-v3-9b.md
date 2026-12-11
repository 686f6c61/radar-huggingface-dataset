# Coldstack/coldvoice-rewrite-v3-9b

## Resumen

ColdVoice Rewrite v3 (9B) es un adaptador LoRA de 64,5 MB publicado por Coldstack bajo licencia Apache 2.0, disenado para reescribir borradores generados por IA y convertirlos en prosa humana natural, preservando hechos y cifras exactas. Se aplica sobre el modelo base Qwen/Qwen3.5-9B y se distribuye en formato GGUF para su uso con llama.cpp, lo que permite ejecutarlo en hardware de consumo con cuantizacion Q4_K_M o superior.

El adaptador se entrena exclusivamente con prosa humana escrita antes de 2022 y con licencia abierta (ensayos largos, periodismo, libros, escritura tecnica y textos breves), sin solapamiento con los escenarios de evaluacion ni con datos privados de usuarios. Su propuesta de valor es reducir los patrones tipicos de texto generado por IA (plantillas, muletillas, ritmo uniforme) manteniendo la fidelidad semantica del original.

La relevancia del modelo radica en su posicion en The Slop Index, un banco de pruebas deterministico de 560 salidas donde obtiene la puntuacion global mas baja (10,5) frente a modelos frontera como Opus 5.5 (36,7) o Sonnet 5.5 (37,3). Conviene senalar que los datos de parametros del repositorio (32,2 millones en safetensors) corresponden al adaptador LoRA, no al modelo base completo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (base Qwen3.5-9B) |
| Parametros totales | 32.243.712 (adaptador LoRA); modelo base de 9B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF Q4_K_M o superior (requisito del autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LoRA (safetensors para el adaptador) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (64,5 MB) que se acopla al transformer decoder-only Qwen3.5-9B. No introduce cambios arquitectonicos en el modelo base: la innovacion reside en el ajuste fino supervisado sobre prosa humana pre-2022 de licencia abierta, con especial enfasis en eliminar patrones de "slop" (plantillas repetitivas, conectores genericos, ritmo uniforme). El autor declara cero solapamiento entre el dataset de entrenamiento y los escenarios de The Slop Index, cero solapamiento con el benchmark de 33 textos de diciembre de 2026, cero recompensa por evadir detectores de IA y cero datos privados.

El pipeline de inferencia recomendado por el autor incluye una extraccion de "beats" en dos pasadas, una reescritura con contexto limpio y un mecanismo Fact-Lock que preserva cifras exactas. El adaptador no emite etiquetas think, segun los resultados declarados (cero tokens de razonamiento). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reescritura de prosa: transforma borradores rigidos o repetitivos en texto natural con ritmo y concision mejorados.
- Preservacion de hechos y cifras exactas mediante el mecanismo Fact-Lock.
- Reduccion de patrones tipicos de IA (plantillas, muletillas, conectores genericos) medida en The Slop Index.
- Adaptacion a registros diversos: correo electronico, ensayo, mensajeria tipo Slack y redes sociales.
- Generacion sin etiquetas think (cero tokens de razonamiento declarados).
- Integracion con llama.cpp y llama-server mediante el comando `cold-cartridge try`.
- Soporte de multiples detectores de IA: tasa humana del 69,7 % de media en cinco detectores (RAID-8K, CV-Large y otros).
- No se declaran capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Edicion de textos generados por IA en redaccion periodistica: el adaptador reescribe borradores de modelos frontera para eliminar plantillas y muletillas, manteniendo cifras y nombres exactos gracias al Fact-Lock, con una tasa humana del 72,7 % en RAID-8K.
- Humanizacion de correos corporativos: aplicado sobre borradores de email, reduce el tono acartonado y los conectores repetitivos; obtiene 13,8 en el eje Email de The Slop Index (puesto 1 de 90).
- Preparacion de ensayos y articulos largos: con 3,0 en el eje Essay (puesto 1 de 90), es adecuado para pulir textos de opinion o divulgacion antes de publicacion.
- Mensajeria interna y comunicaciones de equipo: con 13,4 en el eje Slack (puesto 2 de 90), mejora la naturalidad de mensajes en herramientas colaborativas.
- Publicaciones en redes sociales: con 11,7 en el eje Social (puesto 1 de 90), genera textos breves con ritmo humano y sin patrones reconocibles por detectores.
- Despliegue local en estaciones de trabajo: al ser un GGUF de 64,5 MB sobre Qwen3.5-9B en Q4_K_M, puede ejecutarse con llama.cpp en equipos sin GPU dedicada de gama alta, integrado en un flujo de trabajo editorial offline.
- Pipeline de control de calidad editorial: el harness deterministico de The Slop Index permite puntuar salidas de forma reproducible (sin juez LLM) e integrar la reescritura en un proceso de revision automatizada.

## Benchmarks y rendimiento

The Slop Index (capa mecanica determinista del 60 %, 112 escenarios x 5 = 560 salidas, menor es mejor, 0 = humano pre-IA):

| Modelo | Email | Essay | Slack | Social | Global (de 90) |
|---|---:|---:|---:|---:|---:|
| ColdVoice Rewrite v3 (9B, LoRA) | 13,8 (#1) | 3,0 (#1) | 13,4 (#2) | 11,7 (#1) | 10,5 (#1) |
| Prose (mejor upstream publicado) | 20,0 (#5) | 14,5 (#5) | 18,9 (#40) | 12,2 (#2) | 16,4 (#2) |
| Motif 3 | 15,5 (#2) | 17,2 (#13) | 14,9 (#8) | 18,7 (#8) | 16,6 (#3) |
| Inkling 2 Mini | 20,7 (#7) | 16,4 (#10) | 12,6 (#1) | 17,9 (#5) | 16,9 (#4) |
| Qwen3.5-9B stock (sin LoRA) | 19,4 (#3) | 13,4 (#3) | 16,8 (#20) | 20,2 (#11) | 17,5 (#5) |
| ColdVoice Rewrite v2 | 19,9 (#4) | 8,5 (#2) | 20,3 (#49) | 24,7 (#23) | 18,3 (#7) |
| GPT-6.2 Astra Pro | 29,7 (#35) | 22,1 (#34) | 26,9 (#77) | 23,4 (#17) | 25,5 (#40) |
| Gemini 4 Neon | 30,8 (#38) | 23,6 (#45) | 22,1 (#57) | 36,6 (#75) | 28,3 (#59) |
| GPT-6.2 Sol | 32,1 (#51) | 29,2 (#69) | 26,1 (#74) | 31,8 (#58) | 29,8 (#66) |
| Opus 5.5 | 41,3 (#84) | 35,2 (#87) | 26,9 (#77) | 43,4 (#86) | 36,7 (#85) |
| Sonnet 5.5 | 48,1 (#89) | 31,9 (#81) | 26,9 (#77) | 42,3 (#83) | 37,3 (#87) |

Desglose por ejes de ColdVoice Rewrite v3: AI Tells 18,2 (#1 de 90), Anti-Templating 14,0 (#2 de 90, por detras de v2 con 12,2), Conciseness 5,5 (#30 de 90), Rhythm 8,7 (#35 de 90). Sensibilidad estable en el 100 % de 500 reponderaciones aleatorias de ejes.

Prueba de reescritura de 33 textos (diciembre de 2026, llama-server por defecto, prompt de sistema vacio):

| Metrica | ColdVoice v3 | blader/humanizer | stop-slop |
|---|---:|---:|---:|
| Tasa humana RAID-8K | 72,7 % | 0,0 % | 0,0 % |
| Tasa humana CV-Large | 78,8 % | 0,0 % | 0,0 % |
| Media de 5 detectores | 69,7 % | 10,9 % | 12,1 % |
| Similitud semantica (coseno) | 0,9462 | no disponible | no disponible |

El autor indica que esta prueba de 33 textos nunca se ha ejecutado contra Claude ni GPT, y que ambos benchmarks no se combinan.

## Requisitos de hardware

- El adaptador LoRA ocupa 64,5 MB; el modelo base Qwen3.5-9B en Q4_K_M requiere aproximadamente 5-6 GB de VRAM o RAM unificada (estimacion estandar para 9B en Q4_K_M, no confirmada en la informacion disponible).
- Cabe en GPU de consumo con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070 y superiores), aunque el autor no publica una lista oficial.
- Despliegue mediante llama.cpp y llama-server; el comando `cold-cartridge try` automatiza la descarga de pesos, el lanzamiento del servidor y la apertura del banco de trabajo web local.
- No se publican datos de latencia ni throughput.
- Para cuantizaciones superiores a Q4_K_M se necesita mas VRAM proporcionalmente; el autor exige Q4_K_M o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Slop Index global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Rewrite v3 | LoRA 32,2 M sobre 9B | no disponible | 10,5 (#1 de 90) | Apache 2.0 | Hugging Face, GGUF |
| ColdVoice Rewrite v2 | LoRA sobre 9B | no disponible | 18,3 (#7 de 90) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B stock | 9B | no disponible | 17,5 (#5 de 90) | no disponible | Hugging Face |
| Prose | no disponible | no disponible | 16,4 (#2 de 90) | no disponible | no disponible |
| blader/humanizer | no disponible | no disponible | tasa humana 10,9 % (5 detectores) | no disponible | Hugging Face |
| stop-slop | no disponible | no disponible | tasa humana 12,1 % (5 detectores) | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Entrenado para reescritura, no como modelo de proposito general: no se documentan tool calling, agentes, codigo ni matematicas.
- Los benchmarks son autoinformados por el autor y se basan en una capa mecanica determinista del 60 %; no incluyen juicio semantico completo.
- La prueba de 33 textos no se ha ejecutado contra modelos frontera de Claude o GPT, por lo que la comparacion con esos sistemas no es directa.
- Riesgo de alteracion sutil de significado en reescrituras agresivas; el Fact-Lock protege cifras exactas, pero no se detalla su cobertura sobre otros tipos de hechos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El numero de parametros del repositorio (32,2 M) corresponde al adaptador, no al modelo completo; no debe interpretarse como un modelo de 32 M.
- No se publican datos sobre sesgos, tasa de alucinacion ni comportamiento fuera del dominio de reescritura.
- El modelo se creo y actualizo en diciembre de 2026; el ecosistema y los benchmarks pueden haber evolucionado desde entonces.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/coldvoice-rewrite-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del loader Coldstack: https://github.com/coldstack-dev/coldstack
- The Slop Index (harness y benchmark): https://github.com/hgaddipati1118/slop-index
- Evidencia de salidas (en el repo): slop_index_coldvoice_v3_3arm_outputs.jsonl.gz
- Recibo de evaluacion (en el repo): slop_index_coldvoice_v3_3arm_receipt.json
