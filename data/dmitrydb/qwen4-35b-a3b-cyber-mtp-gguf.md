# DmitryDB/Qwen4-35B-A3B-Cyber-MTP-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-MTP-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-Cyber, un ajuste fino orientado a ciberseguridad y red-teaming del modelo base Qwen4-35B-A3B de Alibaba. Lo publica el usuario independiente DmitryDB y su aportacion principal no es el ajuste en si, sino la restauracion de la capa de prediccion multi-token (MTP) que el exportador GGUF original habia omitido, junto con cuantizaciones calibradas con imatrix en formato IQ4_NL e IQ4_XS.

El modelo subyacente es un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, arquitectura identificada como qwen4exp, que incorpora atencion hibrida con Gated DeltaNet (SSM) y modulos Hyper-Connections. La ficha tecnica de Hugging Face reporta 395.158.784 parametros en safetensors, un dato que no concuerda con el tamano nominal del modelo y que probablemente refleja solo un subconjunto de tensores; el tamano real del repo es de 68,3 GB.

La relevancia de esta publicacion es doble: por un lado, recupera la decodificacion especulativa nativa MTP que el GGUF upstream habia perdido, lo que mejora el throughput en inferencia local; por otro, ofrece un modelo con el comportamiento de rechazo reducido en dominios de seguridad ofensiva, algo util para investigacion autorizada pero arriesgado en produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet SSM), Hyper-Connections y MTP |
| Parametros totales | 35B (nominal); 395.158.784 reportados en safetensors (no concordante) |
| Parametros activos | ~3B (MoE, 120 tensores de expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (4,80 BPW), IQ4_XS (4,65 BPW); capas densas y MTP en Q8_0/BF16/F32 |
| Idiomas soportados | en, es, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file), mmproj BF16 para vision, drafter DFlash2 Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 bloques principales mas un bloque MTP adicional (blk.40), con 41 capas efectivas y nextn_predict_layers = 1. Combina atencion clasica con capas Gated DeltaNet de tipo SSM, modulos Hyper-Connections y una tabla de Per-Layer Embedding (PLE/Engram) de 20,5B parametros que actua como memoria n-gram. El ajuste Cyber modifica 84 tensores de escritura de bloque en las capas 8 a 35, dejando intactas las capas 0 a 7, 36 a 39, embeddings, PLE, vision y MTP. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el ajuste Cyber.

La innovacion tecnica de esta publicacion es la restauracion del bloque MTP oficial (30 tensores, commit c93e56b887 de Qwen/Qwen4-35B-A3B) que el GGUF upstream habia eliminado, recuperando la metadata completa de 912 tensores. Se preservan 791 de 912 tensores en Q8_0/BF16/F32, incluidos atencion, SSM, expertos compartidos, Hyper-Connections, embeddings, lm_head y todo el bloque MTP, y solo se cuantizan a 4 bits los 120 tensores de expertos enrutados y la tabla PLE (a IQ4_NL, 11,52 GB). La calibracion usa la imatrix BF16 post-abliteration del autor original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, castellano, chino y ruso.
- Razonamiento tecnico en dominios de ciberseguridad: investigacion de vulnerabilidades, reproduccion de exploits y tareas de red-teaming.
- Capacidades de vision: pipeline image-text-to-text con proyector qwen3vl_merger de 334 tensores en BF16.
- Decodificacion especulativa nativa mediante MTP, ademas de soporte para n-gram y drafter externo DFlash2.
- Compatibilidad con llama.cpp (llama-cli, llama-server) y frontends GGUF como Unsloth.
- Comportamiento de rechazo reducido intencionadamente en prompts tecnicos de seguridad ofensiva.
- Soporte de modo lazy (--lazy-mode auto) para carga eficiente de la tabla PLE.

## Casos de uso

- Investigacion de vulnerabilidades en entornos controlados: el modelo reproduce y analiza tecnicas de explotacion con rechazo reducido, adecuado para laboratorios de seguridad con autorizacion explicita.
- Red-teaming de aplicaciones propias: generacion de payloads y escenarios de ataque contra sistemas del propio equipo para validar defensas antes de produccion.
- Analisis de malware y ingenieria inversa asistida: el modelo puede razonar sobre tecnicas, mitigaciones y patrones de comportamiento malicioso en un contexto de analisis defensivo.
- Formacion y concienciacion en seguridad: generacion de ejercicios y explicaciones tecnicas para programas internos de capacitacion, apoyandose en el contexto multilingue (en, es, zh, ru).
- Inferencia local en hardware de consumo: con 31-32 GB en IQ4_NL/IQ4_XS y decodificacion especulativa MTP, es viable en estaciones con 32 GB de VRAM o configuraciones CPU con suficiente RAM.
- Procesamiento de capturas y documentacion tecnica con vision: el proyector BF16 permite interpretar diagramas de red, capturas de terminal o esquemas de arquitectura junto con texto.
- Prototipado de asistentes especializados en seguridad: integrable via llama-server con API compatible, util para validar flujos antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

La model card incluye unicamente benchmarks de humo de decodificacion especulativa ejecutados en CPU (llama.cpp b13171, -ngl 0, 24 hilos, greedy, temp 0), disenados para verificar integridad de tensores y aceptacion del drafter. La tabla de resultados esta truncada en la informacion disponible y no se proporcionan cifras completas de velocidad, speedup ni aceptacion media. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 31,49 GiB (IQ4_NL) o 30,55 GiB (IQ4_XS) para el modelo principal, mas 0,84 GiB del proyector de vision y 0,40 GiB del drafter DFlash2 si se usa.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB; en consumer, RTX 4090 24 GB no es suficiente para el modelo completo en una sola GPU, pero si para despliegues con offload parcial o en configuracion multi-GPU.
- Configuraciones CPU: viable con --lazy-mode auto y suficiente RAM del sistema (los benchmarks de humo se ejecutaron en CPU-only con 24 hilos).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Unsloth y frontends GGUF compatibles.
- Latencia y throughput: no disponibles; la model card solo confirma que la decodificacion especulativa MTP funciona tras la restauracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MTP-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | MTP restaurado, cuantizado IQ4_NL/IQ4_XS, vision |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF upstream sin capa MTP; sin decodificacion especulativa nativa |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache-2.0 | Modelo base oficial, con rechazo estandar y MTP completo |

## Limitaciones y advertencias

- El ajuste Cyber reduce intencionadamente el comportamiento de rechazo en seguridad ofensiva; no debe exponerse sin filtros a usuarios finales no confiables.
- Riesgo elevado de alucinacion en detalles tecnicos de exploits y vulnerabilidades; requiere verificacion manual en cualquier uso serio.
- La cifra de parametros en safetensors (395.158.784) no concuerda con el tamano nominal de 35B y con el repo de 68,3 GB; conviene tratar ese dato con cautela.
- Longitud de contexto no documentada en la informacion disponible.
- Solo se declaran cuatro idiomas (en, es, zh, ru); el rendimiento fuera de ellos no esta garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el uso del modelo para actividades ofensivas sin autorizacion puede infringir normativa local (por ejemplo, en la UE, directivas de ciberseguridad y proteccion de datos).
- La tabla de benchmarks de la model card esta truncada; no hay evidencia publicada de rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DmitryDB/Qwen4-35B-A3B-Cyber-MTP-GGUF
- Modelo base ajustado: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF upstream sin MTP: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial con MTP (via Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
