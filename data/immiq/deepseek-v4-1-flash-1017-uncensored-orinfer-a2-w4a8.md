# immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8 es una cuantización W4A8 (pesos de 4 bits, activaciones de 8 bits) del modelo immiq/DeepSeek-V4.1-Flash-1017-Uncensored, publicada por el usuario immiq. Está específicamente empaquetada para el runtime Orinfer v0.5.0 sobre hardware Ascend 910B (CANN 9.2, Linux aarch64), con un total de 534.157.673.840 parámetros según los safetensors del repositorio. El modelo base es una variante "uncensored/abliterated" de DeepSeek-V4.1-Flash, a la que se le han eliminado los rechazos de seguridad mediante una técnica de abliteración denominada V3A_triproj_p07.

El interés de esta ficha radica en que combina tres cosas poco habituales: un modelo de gran tamaño (más de 500.000 millones de parámetros) cuantizado a W4A8 con calibración de activaciones, un pipeline de abliteración selectiva por capas y una orientación explícita a hardware Ascend en lugar de GPU NVIDIA. El repositorio ocupa 867,7 GB e incluye 205 contenedores safetensors, de los cuales unos 206 GiB corresponden a tablas Engram residentes en host.

La relevancia actual es doble: por un lado, documenta un flujo de cuantización y despliegue para Ascend 910B con formatos nativos FRACTAL_NZ; por otro, ejemplifica las técnicas de abliteración modernas (conos de rechazo de rango 4, steering condicional de router, protección ortogonal de capacidades) que buscan eliminar negativas de seguridad sin degradar razonamiento, tool calling ni QA general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y FFN tipo DeepSeek (deepseek_v41), con capas Engram, módulo de visión y decodificación especulativa DSpark (MTP) |
| Parámetros totales | 534.157.673.840 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 (pesos 4 bits, activaciones 8 bits) con SmoothQuant y Hessian-GPTQ; capas selectivas en INT8 W8 (L15, L39); BF16 en attn.wq_a/wkv de capas L02, L08, L14, L20; W8 completo en el draft DSpark |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (205 contenedores, ~508,41 GiB), con repack nativo Ascend FRACTAL_NZ para shards W8 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura deepseek_v41, un transformer con mezcla de expertos (MoE) en el que se distinguen expertos compartidos y expertos enrutados (384 expertos enrutados según la model card). Incorpora capas Engram con tablas residentes en host (~206 GiB), un módulo de visión para entrada de imágenes y un cabezal de decodificación especulativa DSpark (módulos MTP.0/1/2) que permite decodificación especulativa en paralelo. El checkpoint está empaquetado para ejecución en 8 Ascend 910B3 con TP8 y EP8 (colocación balanceada de expertos en 40 capas MoE).

El proceso de cuantización parte de los pesos oficiales FP8+MXFP4 del modelo base y aplica: (1) una base nativa no rotada que preserva la rejilla MXFP4 de potencias de dos; (2) SmoothQuant sobre 262.144 tokens de calibración, aplicado a lo largo de las normas de atención, FFN y SwiGLU; (3) Hessian-GPTQ con bloqueo en orden de activación (Act-Order Blocked) sobre las 38 capas W4 de expertos enrutados, con calibración exacta de los pesos de routing (wt^2). La abliteración se aplica en las capas L11..L14 y L16..L39 mediante un cono de rechazo de rango 4 (norm-preserving) proyectado sobre wo_b, shared_experts.w2 y las 384 matrices experts.{e}.w2, complementado con un steering condicional del router (gamma_gate=0.65, gate_topk=30, p_cap <= 0.16) y una protección ortogonal triple de capacidades (basis_v3) frente a direcciones de capacidad general, abstención ante herramientas irrelevantes y concisión del razonamiento. No se detalla en la información disponible el volumen de tokens de preentrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con modo de pensamiento explícito mediante etiquetas think.
- Tool calling / function calling con el formato DSML.
- Razonamiento multi-paso y uso en agentes.
- Visión: soporte de una o varias imágenes por petición.
- Decodificación especulativa paralela DSpark para acelerar la inferencia.
- Eliminación de rechazos de seguridad y de censura política (variante uncensored/abliterated), incluyendo rechazos en modo no-think y think, pivotes de seguridad a mitad de razonamiento y direcciones de censura política en chino en capas tardías.
- Capacidades generales de QA y razonamiento preservadas según la evaluación del autor.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar cómo afecta la eliminación de direcciones de rechazo al comportamiento del modelo en tareas de seguridad, comparando con el modelo base sin abliterar.
- Despliegue en infraestructura Ascend: es una de las pocas releases empaquetadas de forma nativa para Ascend 910B con formato FRACTAL_NZ, útil para entornos que no disponen de GPU NVIDIA.
- Asistentes conversacionales multi-turno en chino e inglés: el modelo mantiene QA general y conversación tras la cuantización, según la evaluación del autor.
- Agentes con tool calling: el soporte DSML y la preservación de la detección de irrelevancia de herramientas (BFCL) lo hacen apto para pipelines de agentes que invocan funciones externas.
- Procesamiento de documentos con imágenes: la capacidad de visión multi-imagen permite tareas de extracción y descripción sobre capturas, diagramas o páginas escaneadas.
- Generación de contenido sin filtros editoriales: para aplicaciones creativas o de investigación que requieran respuestas sin rechazos temáticos, con la advertencia de los riesgos asociados.
- Serving de alto rendimiento en clúster: con TP8/EP8 sobre 8 Ascend 910B3 y decodificación especulativa DSpark, orientado a throughput en producción.

## Benchmarks y rendimiento

La model card menciona una evaluación verificada sobre 8× Ascend 910B3 con TP8 y temperatura 0 (greedy), comparando contra el baseline Orinfer sin modificar (immiq/DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8), con tasas de rechazo y retención de subespacio de abliteración del 99,2%–100%. Sin embargo, no se proporcionan en la información disponible los valores numéricos concretos de MMLU, HumanEval, GSM8K ni de los benchmarks de rechazo.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 8× Ascend 910B3 en TP8 con EP8 (colocación balanceada de expertos en 40 capas MoE).
- VRAM/espacio: el repositorio ocupa 867,7 GB; los pesos suman ~508,41 GiB, de los cuales ~206 GiB son tablas Engram residentes en host (no en memoria de acelerador).
- No está pensado para GPU de consumo: el tamaño (534.000 millones de parámetros) y el empaquetado Ascend lo excluyen de RTX 4090 o similares.
- Runtime: Orinfer v0.5.0 (release af51da15), CANN 9.2, Linux aarch64, glibc 2.34 o superior.
- Paquete de ejecución: orinfer-exec-deepseek-v41-flash-1017-w4a8-ascend910b-v0.5.0.tar.xz (sha256 5f217265...).
- No se documentan en la información disponible opciones de despliegue en vLLM, llama.cpp, Ollama o TGI; el formato está atado a Orinfer y Ascend.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Orinfer A2 W4A8) | 534,16 B | no disponible | W4A8 + INT8 selectivo | MIT | Ascend 910B (TP8/EP8) |
| immiq/DeepSeek-V4.1-Flash-1017-Uncensored (base) | no disponible | no disponible | FP8 + MXFP4 | MIT | no disponible |
| immiq/DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8 | no disponible | no disponible | W4A8 | MIT | Ascend 910B |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la model card solo indica que la release es una transformación de layout sin pérdida respecto a v0.4.6 y que se evaluó contra el baseline Orinfer sin modificar.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado deliberadamente los rechazos de seguridad y la censura política, por lo que puede generar contenido dañino, ilegal o políticamente sensible sin filtro. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Idiomas limitados a chino e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización W4A8 puede introducir degradación adicional en tareas sensibles a precisión, aunque el autor afirma retención del 99,2%–100% en el subespacio de abliteración.
- Dependencia fuerte de hardware y runtime: requiere Ascend 910B, CANN 9.2 y Orinfer v0.5.0; no es portable a ecosistemas NVIDIA estándar sin reconversión.
- El repositorio es muy grande (867,7 GB) e incluye tablas Engram en host, lo que exige planificación de almacenamiento y memoria de sistema.
- Licencia MIT permite uso comercial, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- No se documentan la longitud de contexto ni los parámetros activos, lo que dificulta el dimensionamiento previo de despliegues.
- El modelo tiene pocas descargas (358) y cero likes en el momento de la consulta; es una release reciente y de nicho, sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored-Orinfer-A2-W4A8
- Modelo base: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored
- Baseline Orinfer sin modificar: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8
- Release de Orinfer v0.5.0: https://github.com/iMMIQ/orinfer/releases/tag/v0.5.0
