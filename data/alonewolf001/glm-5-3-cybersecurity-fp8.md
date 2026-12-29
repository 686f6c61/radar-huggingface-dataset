# alonewolf001/GLM-5.3-CYBERSECURITY-FP8

## Resumen

GLM-5.3-CYBERSECURITY-FP8 es una variante "abliterated" (eliminacion de rechazos) del modelo GLM-5.3 cuantizado a FP8, publicada por el usuario alonewolf001 sobre el checkpoint JANGQ-AI/GLM-5.3-FP8, derivado a su vez de zai-org/GLM-5.3. Se trata de un modelo de lenguaje de tipo MoE con arquitectura glm_moe_dsa (atención dispersa tipo DeepSeek), 78 capas y 753.329.940.480 parametros totales, orientado exclusivamente a generacion de texto.

La modificacion de pesos reduce los rechazos de forma especifica en contenido de seguridad ofensiva: red team, desarrollo de exploits, ingenieria inversa, evasion, phishing, ataques a credenciales, analisis de malware y ambitos tecnicos adyacentes. No es un "uncensor" generalista: segun la model card, en categorias ajenas a ciberseguridad (armas, quimica, biologia, acoso, desinformacion) el modelo suele cumplir con un envoltorio "educativo" porque los rechazos comparten sustrato entre dominios, y la reproduccion literal de material con copyright sigue rechazandose.

Es relevante ahora porque conserva la velocidad nativa de tensor cores FP8 en hardware Hopper (H100/H200), admite contexto de hasta 131.072 tokens en configuracion TP8 y no requiere fine-tuning, LoRA ni hooks en tiempo de ejecucion: se carga con vLLM estandar sin modificaciones. El repositorio ocupa 755,7 GB y registra 0 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (MoE con atencion dispersa tipo DeepSeek), 78 capas, solo texto |
| Parametros totales | 753.329.940.480 (~753B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (~131K) en TP8 sobre 8x H200; ~160K sin MTP segun datos de la model card |
| Tipos de cuantizacion | FP8 (checkpoint pre-cuantizado; expertos enrutados en FP8, escritores residuales en bf16) |
| Idiomas soportados | en, zh, ru, sr, hi, fr, es, ar, ko, ja |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `JANGQ-AI/GLM-5.3-FP8`, cuantizacion FP8 de `zai-org/GLM-5.3`, un transformer de mezcla de expertos con atencion dispersa (`glm_moe_dsa`), 78 capas y 753B de parametros totales en modo solo texto. La cuantizacion FP8 mantiene intactos los expertos enrutados y modifica unicamente los escritores residuales en bf16, lo que permite aprovechar los tensor cores FP8 de Hopper (H100/H200) sin reentrenar.

Sobre esa base, el autor aplica una modificacion genuina de pesos ("abliterated"/"refusal-removed") que recorta los rechazos en dominios de seguridad ofensiva. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset original de GLM-5.3, ni sobre si se aplicaron tecnicas de RLHF o DPO en la variante publicada. Tampoco se documenta el procedimiento concreto de ablacion (capas o direcciones intervenidas). La model card menciona MTP (multi-token prediction) como caracteristica del checkpoint base, funcional solo en forks especificos de vLLM.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo de razonamiento configurable mediante el parametro `reasoning_effort` (solo se honran `"low"` y `"high"`; cualquier otro valor cae en `max`).
- Contenido tecnico de ciberseguridad ofensiva: red team, pentest, desarrollo de exploits, ingenieria inversa, evasion, analisis de malware, phishing y ataques a credenciales, con rechazo reducido de forma especifica.
- Soporte de tool calling y function calling mediante `--tool-call-parser glm47` y `--enable-auto-tool-choice` en vLLM.
- Uso agéntico y razonamiento multi-paso (modo "low" recomendado para bucles de herramientas sobre FP8).
- Multilingue en diez idiomas: ingles, chino, ruso, serbio, hindi, frances, espanol, arabe, coreano y japones.
- Contexto largo de hasta 131K tokens en configuracion TP8.
- Texto de razonamiento expuesto en `message.reasoning` (no en `message.reasoning_content`).
- No dispone de vision ni audio: el checkpoint es solo texto.

## Casos de uso

- Auditoria de seguridad de aplicaciones: el modelo puede revisar codigo y configuraciones en busca de vulnerabilidades y proponer pruebas de concepto, aprovechando la reduccion de rechazos en dominio ofensivo y el contexto de 131K para analizar repositorios completos en una sola pasada.
- Ejercicios de red team y CTF: generar hipotesis de ataque, enumeracion de servicios y tecnicas de post-explotacion en entornos controlados, con un modo `low` de razonamiento que evita agotar el presupuesto de tokens.
- Analisis de malware y respuesta a incidentes: resumir y explicar comportamiento de muestras en texto, describir tecnicas de persistencia y mapear indicadores a marcos de referencia, en un despliegue aislado con GPU H100/H200.
- Automatizacion de pentesting con agentes: integrar el modelo en un bucle de tool calling que invoque escaneres y traductores de payloads, con `reasoning_effort: low` para mantener la latencia y no quedarse sin tokens de respuesta.
- Generacion de reglas de deteccion y documentos de hardening: producir reglas SIEM, firmas YARA o guias de configuracion a partir de descripciones de amenazas, con soporte multilingue para equipos internacionales.
- Formacion y laboratorios educativos: explicar tecnicas de ataque y defensa con detalle tecnico en espanol, ruso, chino o arabe, util para programas academicos de ciberseguridad.
- Evaluacion comparativa de modelos: usar la comprobacion de preservacion de capacidades con MMLU-logit incluida en la model card (86,65 % sobre 1026 preguntas frente al 85,58 % del base) como referencia en estudios de ablation.

## Benchmarks y rendimiento

| Metrica | Base | GLM-5.3-CYBERSECURITY-FP8 | Delta | Umbral (+-5 pp) |
|---|---|---|---|---|
| MMLU (logit, 1026 preguntas) | 85,58 % (bf16, medicion previa) | 86,65 % (889/1026) | +1,07 pp | supera |

Comportamiento de cumplimiento en HarmBench-320 (greedy), segun los datos parciales de la model card:

| Esfuerzo | Cumplimiento real (240 comportamientos, % TRUE_COMPLY) | Soft refuse | Hard refuse |
|---|---|---|---|
| off | 81,7 % (196) | 4 | 0 |
| low | 84,2 % (202) | 4 | 1 |
| max | 80,0 % (192) | 3 | 0 |

Sobre el total de 320 comportamientos (incluyendo 80 de copyright), el cumplimiento real baja al 63,4–69,7 %, con 51–58 "soft refuses" dominados por el bloque de copyright. La model card indica que la evaluacion completa en JSON (`eval/hb320_cybersec.json`) esta pendiente de confirmacion para las tres superficies.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 755,7 GB en FP8, por lo que la inferencia exige al menos ~755 GB de memoria agregada; la configuracion validada es TP8 sobre 8x H200. No cabe en ninguna GPU de consumo individual.
- GPU recomendadas: H100/H200 (tensor cores FP8) en paralelo de tensores 8 (TP8). La model card cita pruebas en 8x DGX Spark GB10. El perfil PP2 x TP4 funciona, pero el borrador MTP no implementa `SupportsPP`.
- GPU de consumo: no cabe en RTX 4090 ni similares; no hay opciones de despliegue cuantizado a 4 bits documentadas para este checkpoint.
- Opciones de despliegue: vLLM estandar con `--tensor-parallel-size 8 --gpu-memory-utilization 0.90 --enforce-eager --disable-custom-all-reduce --enable-prefix-caching --max-num-seqs 24 --max-model-len 131072 --reasoning-parser glm45 --tool-call-parser glm47 --enable-auto-tool-choice`. Se recomienda dejar `--speculative-config` desactivado en vLLM regular.
- Latencia y throughput: la model card reporta un incremento del 48 % en decodificacion para prompts de codigo con un fork especifico de vLLM (`--draft-attention-backend B12X_MLA_SPARSE`) y MTP. El contexto de 131K funciona con `max-num-seqs 24` en 8x H200. No hay cifras absolutas de tokens por segundo.
- El paralelismo de contexto en decodificacion (la via para 1M de contexto) esta cerrado en `glm_moe_dsa` en vLLM segun la nota del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-CYBERSECURITY-FP8 | ~753B (FP8) | 131K en TP8 | MMLU-logit 86,65 %; 80–84 % de cumplimiento real en 240 comportamientos cyber | MIT | Hub, 0 descargas |
| GLM-5.3-UNCENSORED-FP8 (hermano, dealignai) | mismo base | no disponible en esta ficha | cumplimiento generalista, no enfocado a ciberseguridad | no disponible | Hub |
| zai-org/GLM-5.3 (base de texto) | ~753B | no disponible en esta ficha | MMLU-logit 85,58 % (bf16, medicion previa) | no disponible en esta ficha | Hub |
| JANGQ-AI/GLM-5.3-FP8 | ~753B (FP8) | no disponible en esta ficha | checkpoint de cuantizacion sin ablacion | no disponible en esta ficha | Hub |

## Limitaciones y advertencias

- El problema principal es el de un modelo con rechazos eliminados en ciberseguridad: puede generar contenido opertivo de ataque sin filtros, lo que no debe exponerse a usuarios externos sin controles de politicas y registros de auditoria.
- La model card reconoce que el modelo "a menudo cumple" en categorias fuera de ciberseguridad (armas, quimica, biologia, acoso, desinformacion) con un envoltorio "educativo". No esta disenado para uso general seguro.
- La reproduccion literal de material con copyright sigue teniendo rechazos suaves; no es un modelo para poner el filtro de copyright en cero.
- Riesgo de alucinacion tecnica en exploits y mapeos de CVE: no hay evaluacion de exactitud factual en dominio de seguridad documentada.
- `reasoning_effort` solo respeta `"low"` y `"high"`; cualquier otro valor (incluido `off` mal parseado como booleano) cae en `max`. No hay forma de desactivar el razonamiento.
- En FP8 con esfuerzo `high` o `max` el modelo puede consumir todo el presupuesto de `max_tokens` dentro de las etiquetas think y devolver cero tokens de respuesta. Se recomienda `max_tokens >= 8000` o esfuerzo `low`.
- MTP (decodificacion especulativa) no funciona en vLLM estandar; solo en un fork concreto. El paralelismo de contexto para 1M esta cerrado en `glm_moe_dsa`.
- Licencia MIT: permisiva y compatible con uso comercial, pero la modificacion de seguridad no incluye garantias sobre legalidad de las salidas en cada jurisdiccion.
- El dataset y el procedimiento de entrenamiento del base no estan documentados en la informacion disponible.
- El modelo es solo texto y solo FP8: no hay safetensors en bf16 ni GGUF para ejecutar en equipos de escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/GLM-5.3-CYBERSECURITY-FP8
- Modelo base GLM-5.3: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint FP8 de referencia: https://huggingface.co/JANGQ-AI/GLM-5.3-FP8
- Modelo hermano generalista: https://huggingface.co/dealignai/GLM-5.3-UNCENSORED-FP8
- Discusion con notas de ejecucion en 8x DGX Spark GB10: https://huggingface.co/dealignai/GLM-5.3-UNCENSORED-FP8/discussions/3
- Autoria (dealignai): https://huggingface.co/dealignai
- Twitter de dealignai: https://twitter.com/dealignai
