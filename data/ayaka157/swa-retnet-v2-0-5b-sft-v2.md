# Ayaka157/SWA-RetNet-v2-0.5B-SFT-v2

## Resumen

SWA-RetNet-v2-0.5B-SFT-v2 es un checkpoint intermedio de ajuste supervisado (SFT) bilingue chino-ingles de 513 millones de parametros, desarrollado por el autor independiente Ayaka157. Se construye sobre el modelo base SWA-RetNet-v2-0.5B-Base y se conserva como linea base de comparacion frente a su sucesor Tide (SFT v3). El modelo emplea una arquitectura hibrida poco habitual: 24 capas compuestas por 19 capas de retencion delta con compuertas multi-escala y 5 capas de atencion local con sliding window (SWA) y GQA.

La relevancia de este checkpoint es principalmente experimental y de investigacion: demuestra que una arquitectura de retencion (RetNet) con estado recurrente de coste constante O(1) puede sostener conversaciones multi-turno con actualizacion de hechos, correccion de rol y abtencion, obteniendo 14/14 en la suite de comparacion local del autor frente a 4/14 de un modelo legacy y 9/14 del sucesor Tide. Su ventana de contexto es de 4096 tokens y su vocabulario BPE bilingue de 32.768 entradas.

No obstante, el propio autor documenta un defecto conocido en este checkpoint (repeticion en chino en turnos cortos durante cambios rapidos de tema) y recomienda usar Tide SFT v3 para chat general. Por tanto, esta ficha debe interpretarse como referencia tecnica de un hito intermedio, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida RetNet v2: 24 capas (19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA en capas [4, 9, 14, 19, 23], W=512) |
| Parametros totales | 513.081.852 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor recomienda cargar en bf16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, fp32) + tokenizer_32k.json + codigo custom (modeling_retnet_v2) |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de tipo RetNet v2 con retencion delta (delta-retention) multi-escala y compuertas. De las 24 capas, 19 son capas de retencion delta con estado recurrente de coste constante, y 5 son capas de atencion local con sliding window de W=512 y GQA, intercaladas en las posiciones [4, 9, 14, 19, 23]. Esta combinacion busca combinar la eficiencia de decodificacion de las capas recurrentes (cache O(1) mas un ring buffer de 512 posiciones, 14,79 MiB por secuencia) con la capacidad de modelado local de la atencion por ventana. El vocabulario es un BPE bilingue de 32.768 entradas y el contexto maximo es de 4.096 tokens.

El entrenamiento consiste en un SFT en dos etapas sobre el modelo base SWA-RetNet-v2-0.5B-Base. El autor reporta metricas de validacion retenida para SFT v2: weighted 1,7775, dialogue 1,9534, memory 0,0043 y lm 2,5359. Tambien documenta una ganancia marginal de contexto mas alla de la ventana SWA en las ultimas 256 tokens comparando 512 frente a 4096: en ingles Δ_marginal = +0,0501 (IC 95% [+0,0315, +0,0747]) y en chino Δ_marginal = +0,0330 (IC 95% [+0,0166, +0,0547]). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno bilingue (chino e ingles).
- Actualizacion de hechos a lo largo de la conversacion (fact-update) y correccion de rol, segun la suite de comparacion del autor (14/14).
- Abtencion (abstention) ante preguntas no respondibles, dentro de la misma suite.
- Memoria conversacional de contexto largo con decodificacion de estado constante.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.
- Capacidad de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre arquitecturas RetNet: el checkpoint sirve como referencia reproducible para comparar retencion delta multi-escala frente a atencion clasica en tareas de conversacion, dado que el autor publica el codigo en github.com/Ayaka157/RetNet.
- Evaluacion de abtencion en asistentes: util para estudiar como un modelo de 0,5B decide no responder cuando falta informacion, gracias a la suite local de 14 casos del autor.
- Seguimiento de hechos en dialogos largos: adecuado para experimentos de memoria conversacional donde el usuario actualiza datos a lo largo de varios turnos, aprovechando el estado recurrente O(1).
- Despliegue en entornos con VRAM muy limitada: al tener 513M parametros y cargarse en bf16 (aproximadamente 1 GB de pesos), cabe en GPUs de consumo para pruebas de concepto.
- Linea base de comparacion en articulos tecnicos: su condicion de checkpoint preservado lo hace idoneo como referencia frente a Tide SFT v3 en estudios de ablacion.
- Prototipado de asistentes bilingues zh/en de bajo coste en fase de investigacion, siempre que se asuma el defecto de repeticion documentado y no se use en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la suite local del autor y las metricas de validacion SFT v2, no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Evaluacion | SWA-RetNet-v2-0.5B-SFT-v2 | Legacy v21.3-chat | Tide SFT v3 |
|---|---|---|---|
| Suite local multi-turno (14 casos) | 14/14 | 4/14 | 9/14 |
| Validacion SFT v2: weighted | 1,7775 | no disponible | no disponible |
| Validacion SFT v2: dialogue | 1,9534 | no disponible | no disponible |
| Validacion SFT v2: memory | 0,0043 | no disponible | no disponible |
| Validacion SFT v2: lm | 2,5359 | no disponible | no disponible |

Ganancia marginal de contexto mas alla de SWA (ultimas 256 tokens, 512 vs 4096): EN +0,0501 (IC 95% [+0,0315, +0,0747]); ZH +0,0330 (IC 95% [+0,0166, +0,0547]).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos en bf16 (513M parametros); el fichero se publica en fp32, lo que ocupa unos 2 GB antes de convertir.
- Cache de decodificacion: 14,79 MiB por secuencia (estado constante mas ring buffer de W=512), muy inferior al KV cache de un transformer equivalente con contexto de 4096.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para pruebas lentas.
- Opciones de despliegue: al requerir codigo custom (modeling_retnet_v2), no es compatible de serie con vLLM, llama.cpp, Ollama o TGI; el autor proporciona un script de carga con PyTorch y la libreria tokenizers, con flags use_fla, use_liger y use_flex_swa desactivados por defecto.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el estado de decodificacion es O(1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-SFT-v2 | 513M | 4.096 | Hibrida RetNet v2 (delta-retention + SWA GQA) | MIT | Hugging Face, codigo custom |
| SWA-RetNet-v2-0.5B-Tide (SFT v3) | 513M | 4.096 | Hibrida RetNet v2 | MIT | Hugging Face, sucesor recomendado |
| SWA-RetNet-v2-0.5B-Base | 513M | 4.096 | Hibrida RetNet v2 | MIT | Hugging Face, modelo base |
| Legacy v21.3-chat | no disponible | no disponible | no disponible | no disponible | Referencia interna del autor |

No se dispone de datos de benchmarks estandar para comparar con modelos de proposito general del mismo tamano (por ejemplo, Qwen2.5-0.5B o SmolLM2-360M); no disponible.

## Limitaciones y advertencias

- Defecto conocido documentado por el autor: en SFT v2 los turnos de relleno reciclados en trayectorias de memoria de contexto largo quedaron supervisados con wcode=4, lo que provoca repeticion en chino en turnos cortos durante cambios rapidos de tema.
- El autor recomienda explicitamente usar Tide SFT v3 para chat general y thinking de 5 modos; este checkpoint es solo una linea base de comparacion.
- Ventana de contexto limitada a 4.096 tokens; las ganancias mas alla de la ventana SWA son marginales y con intervalos de confianza estrechos.
- Solo soporta chino e ingles; no se documenta cobertura de otras lenguas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 0,5B, la fiabilidad factologica es limitada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el defecto de repeticion y la falta de benchmarks estandar desaconsejan su uso en produccion sin evaluacion adicional.
- Requiere codigo custom (modeling_retnet_v2) y no es compatible con los runners de inferencia habituales, lo que complica el despliegue estandarizado.
- Creado en diciembre de 2026 y sin descargas ni likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-SFT-v2
- Modelo base: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Sucesor Tide (SFT v3): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Codigo fuente: https://github.com/Ayaka157/RetNet
