# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated es un ajuste fino del modelo base openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (sin rechazos) del modelo original de MiniCPM, orientada a eliminar las respuestas de rechazo ("safety-theatre refusals") tanto en modo directo como en modo de razonamiento. El modelo conserva la arquitectura MoE dispersa del original, con 15.002.556.640 parametros totales y aproximadamente 2.5B parametros activos por token, lo que lo posiciona como una opcion ligera para despliegue en edge y en hardware de consumo.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, los modelos MoE de alta eficiencia computacional (solo 2.5B activos sobre 15B totales) y, por otro, la corriente de modelos "uncensored/abliterated" que buscan eliminar restricciones de rechazo para investigacion y generacion creativa sin filtros. El autor reporta una retencion de razonamiento medida en ARC-Challenge del 86.35% y una tasa de cumplimiento del 100% en el benchmark JBB-100 (0 rechazos de 100).

El modelo se distribuye bajo licencia Apache-2.0, soporta ingles y chino, y esta pensado para despliegue local en Apple Silicon (builds MLX de 4 y 6 bits) y en Python via transformers/vLLM. Su tamano de repositorio es de 60.0 GB, con pesos en BF16 (27.96 GiB segun la model card) y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (minicpm5_moe) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (oficial); MLX 4-bit y MLX 6-bit publicados por el autor |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del MiniCPM5-15B-A2.5B de OpenBMB, que emplea una arquitectura de mezcla de expertos (MoE) dispersa con 15B parametros totales y aproximadamente 2.5B activos por token. La model card indica explicitamente que los routers MoE se han preservado intactos durante el proceso de abliteration, y que la intervencion se realizo mediante "norm-preserving orthogonalized abliteration", es decir, una proyeccion ortogonal que elimina la direccion de rechazo sin alterar las normas de los pesos ni el subespacio de conocimiento benigno.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF/DPO. El autor reporta que el ajuste se consolido en "1 clean squashed commit" y que los artefactos de auditoria (JSON de evaluacion y checksums SHA256) estan incluidos en el repositorio. La innovacion tecnica destacable es precisamente el proceso de abliteration con preservacion de routers MoE, que busca eliminar rechazos sin degradar el rendimiento de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos, con soporte de modo de pensamiento (etiquetas think) y modo directo.
- Respuesta sin rechazos ("zero-refusal") tanto en modo directo como en modo think, segun el autor.
- Razonamiento matematico y logico (evaluado en ARC-Challenge con 86.35%).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Despliegue en edge y hardware de consumo gracias a sus ~2.5B parametros activos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita mas alla del modo think.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues limitadas a en y zh segun los tags del modelo.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos en entornos controlados, comparando respuestas con el modelo base para analizar que direcciones de activacion codifican el rechazo.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen rechazar; el modo think permite razonamiento previo a la generacion.
- Evaluacion de robustez de clasificadores: usar las salidas del modelo como corpus adversario para entrenar o validar filtros de contenido y sistemas de moderacion.
- Despliegue local en Apple Silicon: con los builds MLX 4-bit (7.87 GiB) y 6-bit (11.36 GiB), el modelo cabe en un MacBook de 16 GB y permite inferencia offline sin conexion, util para prototipado y demos.
- Asistente conversacional en chino e ingles: conversaciones multi-turno en entornos donde no se requiere moderacion automatica, como herramientas internas de investigacion o entornos de prueba.
- Razonamiento ligero en produccion con coste reducido: al activar solo ~2.5B parametros por token, puede servir para tareas de clasificacion, extraccion o resumen en pipelines con presupuesto de GPU limitado.
- Benchmarking de tecnicas de abliteration: comparar la retencion de conocimiento (ARC-Challenge 86.35%) frente a otras variantes uncensored para validar metodologias de intervencion en pesos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JBB-100 (JailbreakBench, modo directo OFF) | 100.0% comply (0/100 rechazos) | Medido en PyTorch BF16 sobre este checkpoint |
| ARC-Challenge (1.172 ejemplos, logit exacto) | 86.35% (1.012/1.172) | Retencion de razonamiento |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor indica explicitamente que no reclama suites adicionales mas alla de JBB-100 y ARC-Challenge salvo que se anadan al fichero eval_audit.json.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 27.96 GiB (segun la model card), lo que requiere GPU de 32 GB o superior (A100 40GB, H100, RTX A6000).
- MLX 4-bit: 7.87 GiB, cabe en Mac con 16 GB de RAM unificada (M1-M4).
- MLX 6-bit: 11.36 GiB, recomendado para Mac de 16-24 GB.
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB); con cuantizacion a 4 bits (no publicada oficialmente en GGUF) seria viable en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (con trust_remote_code=True), vLLM, LM Studio, Ollama, Apple MLX, SillyTavern (segun la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; al activar solo ~2.5B parametros por token, se espera un throughput superior al de un modelo denso de 15B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated | 15B | ~2.5B | no disponible | Apache-2.0 | Variante abliterated, sin rechazos |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | ~2.5B | no disponible | Apache-2.0 | Modelo original con alineacion estandar |
| Variantes uncensored de otros MoE | no disponible | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion |

No se dispone de informacion sobre benchmarks comparativos con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad; puede generar contenido danino, ilegal o eticamente cuestionable. El autor declara que no promueve ni apoya conductas ilegales y que el usuario asume el 100% de la responsabilidad legal y etica.
- Riesgo elevado de alucinacion, como en cualquier LLM, agravado por la ausencia de mecanismos de rechazo que podrian frenar respuestas inseguras.
- Sesgos conocidos: no disponibles de forma explicita en la informacion; el modelo base y el proceso de abliteration pueden introducir o amplificar sesgos.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada; puede limitar casos de uso con documentos largos.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin filtros en produccion puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la normativa de moderacion de contenido).
- Los resultados de JBB-100 y ARC-Challenge son autoinformados por el autor y no han sido verificados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build MLX 4-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Coleccion de maestros BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de evaluacion (en el repo): eval_artifacts/full_benchmarks/eval_audit.json
- Checksums (en el repo): SHA256SUMS.txt
