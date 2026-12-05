# Jakevin/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una distribucion cuantizada en formato MLX de un modelo de lenguaje de tipo Mixture of Experts (MoE) de la familia Qwen4, publicada por el usuario Jakevin. El repositorio contiene unicamente pesos en safetensors optimizados para la libreria MLX de Apple, con cuantizacion afin de precision mixta y tamano de grupo 64, pensada para ejecucion eficiente en hardware Apple Silicon. El modelo base es multimodal en origen, pero esta release es exclusivamente de texto: no incluye pesos de vision ni de MTP (multi-token prediction).

La relevancia de esta ficha es doble. Por un lado, documenta una conversion MLX de un MoE de gran tamano con expertos enrutados a 4 bits, un formato poco habitual en el ecosistema. Por otro, el autor declara explicitamente que la puerta de validacion de calidad fue eximida manualmente ("gate waived by Kevin") tras fallar la regla estricta de pesos identicos (`CONTINUE_LAYERWISE`) y quedar incompleto el replay por bloques J8. Esto convierte al modelo en un artefacto experimental, no en una release validada para produccion.

El identificador del repositorio sugiere 35B de parametros con 3B activos, pero el recuento real de safetensors es de 55.518.002.048 parametros totales. Esa discrepancia entre nombre y contenido debe tenerse en cuenta antes de cualquier evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, pesos en formato MLX |
| Parametros totales | 55.518.002.048 (segun safetensors) |
| Parametros activos | no disponible (el nombre del repo indica 3B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible (prueba de carga hasta 2071 tokens en el smoke test) |
| Tipos de cuantizacion | Afin de precision mixta, group size 64; expertos enrutados a 4 bits en 40 capas; modulos de fondo: 16 a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 33,1 GB |
| Libreria | mlx |
| Revision BF16 de origen | `849378c8db0d4537b7c6731738147378729d8920` |
| Presupuesto de expertos | 18.119.393.280 bytes (payload igual al presupuesto compartido) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con expertos enrutados distribuidos en 40 capas, cuantizados de forma uniforme a 4 bits. Los modulos de fondo (atencion, embeddings y otras capas compartidas) siguen una asignacion mixta: 16 modulos a 4 bits, 192 a 8 bits y 559 sin cuantizar. La asignacion por capa y las excepciones de forma estan documentadas en el fichero `d3_allocation.json` del repositorio. El payload de expertos ocupa exactamente 18.119.393.280 bytes, igual al presupuesto compartido declarado, lo que sugiere una asignacion al limite del espacio disponible.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base. La model card no documenta innovaciones de decodificacion especulativa ni atencion lineal. El proceso de cuantizacion si incluye un historial de validacion cruzada entre backends: compresion KL de 0.011671 en J6, same-top del 95,12% y un intervalo de confianza del 90% para NLL pareado de [-0.00760, +0.00018]. Los tres criterios originales v3 se superaron, pero la regla estricta de pesos identicos fallo y el replay por bloques J8 quedo incompleto, lo que motivo la exencion manual de la puerta de calidad.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y codigo: capacidades esperables del modelo base Qwen4, aunque no verificadas en esta release.
- Sin soporte de vision: la release es solo texto y no incluye pesos de vision.
- Sin MTP (multi-token prediction): no se incluyen pesos de prediccion multi-token.
- Tool calling y function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking: no disponible.
- Carga estricta verificada: tres generaciones cortas y decodificacion incremental hasta 2071 tokens de contexto.

## Casos de uso

- Prototipado en Apple Silicon: el formato MLX permite cargar el modelo en un Mac con memoria unificada suficiente y probar generaciones sin GPU dedicada, gracias a la integracion nativa con el framework MLX.
- Experimentacion con cuantizacion mixta: util para investigadores que quieran estudiar el efecto de asignar 4 bits a expertos y 8 bits o sin cuantizar a modulos de fondo, con ficheros de asignacion y manifiesto incluidos.
- Evaluacion de robustez y rechazos: la model card reporta tasas de rechazo a peticiones daninas (72,5%) y a peticiones inofensivas (1,0%), lo que permite reproducir pruebas de seguridad con el renderizador Jinja offline.
- Generacion de texto offline en local: con 33,1 GB de pesos, encaja en flujos de trabajo que priorizan privacidad y no requieren conexion.
- Benchmarking de velocidad en MLX: las cifras declaradas (prefill 665,04 tok/s, decode 38,51 tok/s) sirven como referencia para comparar configuraciones de hardware Apple.
- Estudio de artefactos de validacion: el historial de puertas de calidad eximidas y el replay incompleto lo convierten en un caso de estudio sobre trazabilidad en releases cuantizadas, no en una base para produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (referencia GGUF comprimida, held-out) | 7,3898 |
| KL (referencia GGUF comprimida) | 0,075069 |
| Same-top (referencia GGUF comprimida) | 89,14% |
| PPL (KL completo contra BF16 misma rama) | 7,3898 |
| KL (contra BF16 misma rama) | 0,075001 |
| Same-top (contra BF16 misma rama) | 88,90% |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |
| Rechazos a peticiones daninas | 72,5% (145/200) |
| Rechazos a peticiones inofensivas | 1,0% (1/100) |
| Calibracion por profundidad: PPL / KL / same-top | 9,8479 / 0,152836 / 83,33% |
| Calibracion uniforme: PPL / KL / same-top | 9,5049 / 0,086451 / 89,31% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el pico de memoria MLX declarado es de 34.079.993.668 bytes (unos 34,1 GB), por lo que se necesita un Mac con memoria unificada de al menos 48 GB para operar con margen.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (familias M2 Pro/Max/Ultra, M3 Pro/Max/Ultra y M4 Pro/Max); no aplica a GPU NVIDIA o AMD por el formato MLX.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada suficiente, no una RTX 4090 (24 GB) ni similares.
- Opciones de despliegue: MLX y `mlx-lm`; no hay pesos GGUF en este repositorio, aunque la model card referencia una referencia GGUF comprimida usada para evaluacion.
- Latencia y throughput: prefill de 665,04 tok/s, decode de 38,51 tok/s y primera carga de 4,44 s, medidos en el entorno del autor.
- Almacenamiento: el repositorio ocupa 33,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX (este) | 55,5B totales | no disponible | Apache 2.0 | safetensors MLX | Release experimental con puerta de calidad eximida |
| Modelo base Qwen4 (BF16) | no disponible | no disponible | no disponible | safetensors | Referencia de calidad usada en la evaluacion (KL 0,075) |
| Referencia GGUF comprimida | no disponible | no disponible | no disponible | GGUF | Usada como referencia de PPL y KL en la model card |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria en parametros, contexto o rendimiento estandar.

## Limitaciones y advertencias

- La puerta de validacion de calidad fue eximida manualmente ("gate waived by Kevin") tras fallar la regla estricta de pesos identicos y quedar incompleto el replay J8; no es una release validada por el proceso automatico.
- La motivacion declarada del fallback es que la calibracion no confirmo el orden del limite final de asignacion, lo que introduce incertidumbre sobre la calidad de la cuantizacion.
- Discrepancia entre el nombre del repositorio (35B-A3B) y el recuento real de parametros (55,5B totales); conviene verificar el numero de parametros activos antes de planificar inferencia.
- La release es solo texto: no incluye vision ni MTP, aunque el modelo base pueda ser multimodal.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion mas alla de las pruebas de rechazo.
- El rendimiento medido (PPL 7,3898, same-top 88,90-89,14%) corresponde a la comparacion con referencias del propio autor, no a benchmarks estandar de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental de la release desaconseja su uso en produccion sin una validacion independiente.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX
- Fichero de asignacion por capa: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX/blob/main/d3_allocation.json
- Manifiesto de release: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX/blob/main/release_manifest.json
- Resumen de evaluacion: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX/blob/main/evaluation_summary.json
