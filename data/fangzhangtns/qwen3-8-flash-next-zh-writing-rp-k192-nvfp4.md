# FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-NVFP4

## Resumen

Qwen3.8-Flash-Next-ZH-Writing-RP-K192-NVFP4 es un ajuste fino derivado de Qwen/Qwen3.8-Flash-Next, publicado por el usuario FangZhangTNS, especializado en escritura creativa en chino y roleplay (RP). El modelo parte del checkpoint base de Qwen y aplica una poda de mezcla de expertos (MoE) de 512 a 192 expertos, manteniendo top-10 en el enrutamiento, junto con un parche de los componentes no-expertos procedente de la variante abliterated de huihui-ai. El resultado se cuantiza en NVFP4 (W4A16) para su despliegue con vLLM 0.34.0.

La arquitectura declarada es Qwen4ExpForConditionalGeneration, con 48 capas, 192 expertos enrutados y top-10, y un total de unos 53.600 millones de parámetros según los safetensors publicados. El autor posiciona el modelo exclusivamente como especialista vertical en literatura china y RP, advirtiendo explícitamente de una degradación severa fuera de dominio: código con Pass@1 del 0,0 %, conocimiento enciclopédico chino del 23,3 % y LogiQA2 del 66,7 %.

La relevancia de esta ficha radica en que documenta un caso de poda MoE agresiva orientada a reducir requisitos de hardware (unos 33,7 GiB de VRAM para el tronco en GPU, con la tabla de embeddings PLE descargada a memoria del sistema) manteniendo calidad en una tarea concreta. No es un modelo de propósito general y su licencia comunitaria de Qwen impone restricciones al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (MoE, 48 capas, 192 expertos enrutados, top-10) |
| Parametros totales | 53.606.672.531 (~53,6 mil millones) |
| Parametros activos | no disponible (top-10 sobre 192 expertos; el autor no publica el recuento activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 NVFP4 (group-16, E2M1 con escalas E4M3); capas sensibles en BF16 byte-exacto |
| Idiomas soportados | chino (zh); el autor advierte de errores ortograficos en ingles |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (21 fragmentos, 112.252 tensores, 60,579 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 48 capas y 192 expertos enrutados con top-10, derivado del checkpoint Qwen/Qwen3.8-Flash-Next mediante una poda de 512 a 192 expertos con la mascara v3_M2d. Los componentes no-expertos se parchean con la variante abliterated de huihui-ai. La cuantizacion es NVFP4 con calibracion ponderada por activaciones, en formato W4A16 con grupo 16, compartiendo weight_scale_2 en FP32 para gate_proj y up_proj, una decision tecnica que evita el conflicto de divisibilidad de group-128 con moe_intermediate_size=640 bajo TP4/TP8. Las capas sensibles se conservan en BF16 byte-exacto: lm_head, embed_tokens, model.visual.*, hyper_connection, linear_attn (GDN), self_attn (QSA), mlp.gate y shared_expert.

La tabla de embeddings PLE/Engram se cuantiza tambien en NVFP4 nativo de vLLM 0.34.0, reduciendo de 95,37 GiB a 26,822 GiB, y se mantiene en memoria paginada de CPU con cpu_offload=True. El autor no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; unicamente menciona el uso de una mascara de poda y un parche abliterated. Como innovacion operativa destaca la integracion con un MTP512-BF16 independiente para decodificacion especulativa heterogenea sin parchear vLLM, y una auditoria completa de SHA-256 por fragmento con comparacion byte a byte de las capas no cuantizadas.

## Capacidades

- Escritura creativa en chino: prosa literaria, narrativa larga y estilismo, con muestreo recomendado de temperature 0.7, top_p 0.8, top_k 20, min_p 0.1 y repetition_penalty 1.1.
- Roleplay (RP) multi-turno en chino: mantiene personajes y contexto conversacional.
- Capacidad multimodal heredada de la arquitectura base (model.visual.* conservado en BF16), aunque el autor no documenta su calidad tras la poda.
- Razonamiento logico basico en chino: LogiQA2 del 66,7 % segun el autor.
- No soporta de forma fiable generacion de codigo (Pass@1 0,0 %), conocimiento enciclopedico general (23,3 %) ni tareas en ingles.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de ficcion y novela por entregas en chino: el modelo esta ajustado para prosa literaria y mantiene coherencia estilistica en textos largos, adecuado para autores que necesitan borradores o continuaciones.
- Roleplay conversacional con personajes persistentes: su ajuste especifico en RP permite mantener voz y registro de personaje en dialogos multi-turno.
- Asistencia a guionistas de narrativa interactiva: generacion de ramas argumentales y dialogos para videojuegos o ficcion interactiva en chino.
- Prototipado de chatbots de entretenimiento en chino: gracias a su tamano contenido y cuantizacion NVFP4, puede desplegarse en un servidor con una sola GPU de 48 GiB (tronco ~33,7 GiB) para entornos de bajo trafico.
- Investigacion sobre poda MoE: sirve como caso de estudio reproducible de poda 512 a 192 expertos con evaluacion de degradacion fuera de dominio.
- Creacion de contenido editorial asistida: generacion de descripciones, dialogos y variaciones estilisticas en chino para equipos editoriales, siempre con revision humana.
- Experimentacion con decodificacion especulativa: su integracion con MTP512-BF16 permite medir ganancias de throughput en vLLM 0.34.0 sin modificar el servidor.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del propio autor (misma mascara que la variante GGUF v1a) y no de un banco independiente.

| Benchmark | Resultado | Referencia indicada por el autor |
|---|---|---|
| Elo de escritura en chino (ciega) | 1784 | 1500 (base 512 expertos IQ3_S) |
| Puntuacion literaria | 7,69 | no disponible |
| Elo de RP en chino | 1643 | no disponible |
| Puntuacion RP | 8,35 | no disponible |
| Coding Pass@1 | 0,0 % | no disponible |
| Chinese-SimpleQA | 23,3 % | no disponible |
| LogiQA2 | 66,7 % | no disponible |
| Throughput en prueba de hardware | 34,68 tok/s (RTX 5070 Ti 16 GiB WSL2, 3 capas + MTP512-BF16) | no disponible |

## Requisitos de hardware

- VRAM del tronco en GPU: aproximadamente 33,7 GiB con la tabla PLE descargada a memoria del sistema; anadir 7,2 GiB si se usa el MTP512-BF16 independiente.
- Memoria del sistema: la tabla PLE NVFP4 ocupa 26,822 GiB en memoria paginada de CPU (cpu_offload=True, por defecto en Linux con UVA).
- GPU recomendadas: A100 80 GiB, H100 80 GiB o L40S 48 GiB para el tronco completo; el autor valido el arranque en una RTX 5070 Ti de 16 GiB con solo 3 capas del tronco y el MTP completo.
- Cabe en GPU de consumo solo de forma parcial: la validacion real se hizo con 3 capas y consumio 9,38 GiB de VRAM.
- Despliegue: vLLM 0.34.0 con backend Marlin (--moe-backend marlin), transformers >= 5.22.2 y compressed-tensors >= 0.17.0. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34,68 tok/s y 103,8 s de arranque en la configuracion de validacion descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ZH-Writing-RP-K192-NVFP4 | ~53,6 mil millones | no disponible | Escritura y RP en chino, poda MoE | qwen-community-1.0 | Hugging Face y ModelScope |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | Proposito general | qwen-community-1.0 | Hugging Face |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible | no disponible | Base sin censura, proposito general | no disponible | Hugging Face |
| Variante GGUF v1a del mismo autor | no disponible | no disponible | Misma mascara, formato GGUF | qwen-community-1.0 | Hugging Face |

## Limitaciones y advertencias

- Degradacion severa fuera de dominio: codigo con Pass@1 del 0,0 %, Chinese-SimpleQA del 23,3 % y errores ortograficos en ingles; el autor prohibe explicitamente su uso para programacion, enciclopedias tecnicas o tareas generales en ingles.
- Riesgo de alucinacion elevado en conocimiento factual, coherente con el 23,3 % en Chinese-SimpleQA.
- El ajuste abliterated del parche no-experto puede reducir los mecanismos de rechazo del modelo base.
- La licencia qwen-community-1.0 exige autorizacion adicional de Qwen para MaaS comercial y para productos comerciales de asistencia a la programacion u ofimatica; el uso local personal y la investigacion estan permitidos conservando los avisos de copyright.
- Requiere vLLM 0.34.0 y versiones concretas de transformers y compressed-tensors; no hay soporte documentado para otros motores de inferencia.
- La validacion en hardware real se limita a 3 capas del tronco, por lo que el rendimiento con el modelo completo no esta verificado por el autor.
- Solo se documenta chino como idioma soportado; no hay datos sobre longitud de contexto efectiva tras la poda.
- El repositorio tiene 165 descargas y 0 likes, sin evaluacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-NVFP4
- GitHub del proyecto: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- Documentacion tecnica en ingles: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP/blob/main/README_EN.md
- ModelScope (espejo): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Parche abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2
