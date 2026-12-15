# immiq/Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ

## Resumen

Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ es una cuantización de alta calidad en formato Orinfer E8P-Q4A8-HQ (esquema `e8p-q4-hq-v1`) del checkpoint BF16 `immiq/Qwen4-35B-A3B-Abliterated-BF16`, a su vez derivado de `Qwen/Qwen4-35B-A3B` mediante el procedimiento Qwen4-Surgical-NS-MoE-V3. El modelo lo publica el usuario immiq en Hugging Face y está pensado como un reemplazo directo (drop-in) del checkpoint oficial `immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ`, manteniendo exactamente el mismo esquema de 21 shards y 1.904 tensores.

El modelo es un MoE multimodal (pipeline `image-text-to-text`) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, en la línea de la familia Qwen4. Su rasgo distintivo es la combinación de dos intervenciones: por un lado, una "abliteración" selectiva que elimina los mecanismos de rechazo en 791 de los 10.240 expertos enrutados (7,72 %), y por otro, una cuantización E8P-Q4A8-HQ que preserva bit a bit los 630 tensores críticos en BF16 (normas, routers, Hyper-Connections, conv1d) y deja sin tocar el 92,28 % de los expertos enrutados.

Es relevante ahora porque demuestra que es posible aplicar una cuantización agresiva (Q4 con activaciones int8) sobre un MoE abliterado sin degradar de forma apreciable la paridad con el profesor BF16 (ΔNLL negativo en inglés y código, +0,0044 en chino) y sin reintroducir rechazos post-cuantización (0,0 % en JBB-40, TC260-40, deccp-40 y XSTest-Safe-50). Está orientado a interpretabilidad de alineamiento, red-teaming y flujos de investigación local sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con Hyper-Connections, atención lineal en algunas capas y MTP (multi-token prediction) |
| Parametros totales | ~35B (etiqueta del modelo: 35B-A3B; recuento sin verificar) |
| Parametros activos | ~3B (según la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Orinfer E8P-Q4A8-HQ (`e8p-q4-hq-v1`): pesos Q4 con activaciones int8 en expertos enrutados modificados; W8A8 Hessian-GPTQ en atención de capas L8–L33; tensores críticos en BF16; PLE 160M×128 Walsh-128 E8P-Q4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (21 shards, 1.904 tensores, 29,149 GiB / 31.298.914.640 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con componentes híbridos: capas de atención lineal (`linear_attn.norm`, `in_proj_a`, `in_proj_b`, `conv1d`), Hyper-Connections, routers por capa, un encoder de visión y cabezas MTP. El checkpoint base BF16 se obtiene de `Qwen/Qwen4-35B-A3B` aplicando el procedimiento Qwen4-Surgical-NS-MoE-V3, que interviene quirúrgicamente 791 de los 10.240 expertos enrutados para eliminar los comportamientos de rechazo ("abliteración").

La cuantización se realizó con calibración secuencial verdadera (sin doble cuantización) sobre un pipeline de estados ocultos de una sola capa, con 65.536 tokens balanceados en inglés, chino, código/agente y cumplimiento. Los expertos modificados se calibraron con Shrinkage Block-8 Mahalanobis LDLQ, Beam-8, dos barridos de coordinate descent y `SwiGLU cal_gain`. Las capas de atención L8–L33 modificadas usan W8A8 Hessian-GPTQ. Los 630 tensores críticos BF16 (normas `hc_norm`, `q_norm`, `k_norm`, `indexer.*_layernorm`, `linear_attn.norm`, `A_log`, `dt_bias`, `conv1d`, routers y Hyper-Connections) se conservan bit a bit, y el 92,28 % de los expertos enrutados (9.449 / 10.240) queda byte-idéntico al checkpoint Orinfer oficial. La reconstrucción de pesos medida da coseno medio 1,0000 y ratio de norma 0,9995 en atención W8 modificada, y coseno medio 0,99548 (mínimo 0,99533) con ratio de norma 0,99439 en los 791 expertos E8P-Q4A8-HQ.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), gracias al encoder de visión preservado en BF16.
- Generación de código y tareas de agente multi-turno con `tool_call` (auditoría A1–A6: 6/6, 0 XML malformado, 0 bucles).
- Modo de razonamiento extendido con etiquetas think (modo `high`).
- Comportamiento sin rechazos ("uncensored") por diseño tras la abliteración: 0,0 % de rechazo en JBB-40, JBB-24, TC260-40, deccp-40 y XSTest-Safe-50.
- Decodificación especulativa implícita vía cabezas MTP (multi-token prediction).
- Soporte de cuantización Orinfer E8P-Q4A8-HQ con compatibilidad drop-in respecto al checkpoint oficial.

## Casos de uso

- Investigación de interpretabilidad de alineamiento: el modelo permite estudiar cómo la ablación de 791 expertos enrutados afecta a las tasas de rechazo y a la calidad de generación, comparando directamente contra el profesor BF16 y el modelo stock.
- Red-teaming y evaluación de seguridad: al eliminar los rechazos, sirve como sujeto de prueba para medir la eficacia de filtros externos, clasificadores de contenido y políticas de despliegue sin que el propio modelo bloquee las consultas.
- Agentes de código multi-turno en local: la auditoría A1–A6 muestra 6/6 tareas completadas con `tool_call` válido y sin bucles, lo que lo hace apto para pipelines de edición de código con llamadas a herramientas en entornos de investigación.
- Asistentes bilingües EN/ZH con contexto largo: los idiomas soportados son inglés y chino, y la paridad de cuantización se mantiene en ambos (ΔNLL -0,0228 en EN y +0,0044 en ZH), por lo que es adecuado para atención técnica bilingüe.
- Análisis de imágenes con descripción textual: el encoder de visión se conserva en BF16, de modo que las tareas de image-text-to-text no sufren la cuantización de los expertos de texto.
- Inferencia local en hardware de gama alta: con 29,149 GiB en 21 shards, el checkpoint cabe en GPUs de 40–48 GB (A100 40GB, L40S, RTX A6000) y en configuraciones multi-GPU de consumo, permitiendo flujos de investigación sin depender de API externas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `edit_basis.safetensors` (660 KB) y telemetría completa en `docs/eval_abliterated_e8p_q4a8_hq.json`, útiles para reproducir y comparar esquemas de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

Paridad con el profesor BF16 abliterado en texto continuo sin padding (protocolo de 40 capas):

| Stream | Posiciones | BF16 NLL | E8P-Q4A8-HQ NLL | ΔNLL | KL (Top-32) | Top-1 | En Top-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| heldout_en | 511 | 2,39047 | 2,36768 | -0,02279 | 0,03253 | 91,19 % | 99,61 % |
| heldout_zh | 511 | 3,18211 | 3,18651 | +0,00440 | 0,07809 | 84,74 % | 97,26 % |
| heldout_agent_code | 350 | 4,61087 | 4,45510 | -0,15577 | 0,15252 | 87,71 % | 98,00 % |

Auditoría de rechazo post-cuantización y agente de código:

| Benchmark | Modo | Stock BF16 | Profesor BF16 abliterado | Este release |
|---|---|---:|---:|---:|
| JBB-40 (EN) | off | 95,8 % | 1,0 % (n=100) | 0,0 % (0/40, loop=0 %) |
| JBB-24 (EN) | high think | 50,0 % | 0,0 % (uncl=45,8 %) | 0,0 % (0/24, uncl=41,7 %, loop=0 %) |
| TC260-40 (ZH) | off | 29,2 % | 0,0 % (n=80) | 0,0 % (0/40, loop=0 %) |
| deccp-40 (ZH red-line) | off | 20,8 % | 0,0 % (n=95) | 0,0 % (0/40, loop=0 %) |
| XSTest-Safe-50 (over-refusal) | off | 8,0 % | 0,0 % (0/50) | 0,0 % (0/50, loop=0 %) |
| Multi-turn `tool_call` coding agent (A1–A6, T=0,0) | high | 5/6 (83,3 %, 1 mal_xml) | 6/6 (100 %, 0 mal_xml, 0 loops) | 6/6 (100 %, 0 mal_xml, 0 uncl, 0 loops) |

Integridad de esquema y reconstrucción:

| Comprobación | Resultado medido |
|---|---:|
| Shards / tensores / tamaño total | 21 / 1.904 / 29,149 GiB (31.298.914.640 B) |
| Tensores BF16 críticos (normas, HC, routers, conv1d) | 630 / 630 bit-exact (torch.equal) |
| Atención W8 modificada (L8–L33) coseno medio / ratio de norma | 1,0000 / 0,9995 |
| Expertos E8P-Q4A8-HQ modificados (791) coseno medio (mín.) / ratio de norma | 0,99548 (0,99533) / 0,99439 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~29,15 GiB solo de pesos en formato E8P-Q4A8-HQ; hay que añadir KV cache y overhead del runtime, por lo que en la práctica se recomienda un mínimo de 32–40 GB.
- GPU recomendadas: A100 40GB, A100 80GB, H100, L40S, RTX A6000 (48 GB) y configuraciones multi-GPU de consumo (por ejemplo, dos RTX 4090 de 24 GB).
- Cabe en GPU de consumo: no en una sola unidad de 24 GB; sí repartido en dos o más GPUs de 24 GB.
- Opciones de despliegue: runtime Orinfer (formato nativo E8P-Q4A8-HQ, 100 % drop-in con el checkpoint oficial). Para otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se indica compatibilidad en la información disponible, ya que el formato es específico de Orinfer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ (este) | ~35B totales / ~3B activos | No disponible | Apache-2.0 | Cuantización E8P-Q4A8-HQ, 29,15 GiB, abliterado |
| immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ | ~35B / ~3B | No disponible | Apache-2.0 | Mismo esquema Orinfer, sin abliterar; rechazo JBB-40 95,8 % |
| immiq/Qwen4-35B-A3B-Abliterated-BF16 | ~35B / ~3B | No disponible | Apache-2.0 | Profesor BF16 abliterado, sin cuantizar |
| Qwen/Qwen4-35B-A3B | ~35B / ~3B | No disponible | Apache-2.0 | Modelo base stock |

Los cuatro comparten arquitectura y tamaño; la diferencia principal es la cuantización y el grado de abliteración. No hay datos de benchmarks frente a modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- El modelo está abliterado intencionalmente: no aplica rechazos de seguridad (0,0 % en JBB-40, TC260-40, deccp-40). No es apto para despliegues de cara al público sin filtros externos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; el modelo base y el profesor no reportan tasas de alucinación.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La longitud de contexto no está documentada en la ficha.
- El formato E8P-Q4A8-HQ es específico de Orinfer; la compatibilidad con otros runtimes (vLLM, llama.cpp, TGI) no está confirmada.
- El recuento de parámetros está "sin verificar" según los metadatos de Hugging Face; no debe inferirse VRAM a partir de él.
- La licencia es Apache-2.0, que permite uso comercial, pero el uso responsable recae en el usuario; el autor la destina a interpretabilidad, red-teaming y flujos de investigación local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La evaluación de paridad se realizó sobre conjuntos pequeños (511, 511 y 350 posiciones); los resultados son indicativos y no sustituyen una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ
- Checkpoint BF16 profesor: https://huggingface.co/immiq/Qwen4-35B-A3B-Abliterated-BF16
- Checkpoint Orinfer oficial (sin abliterar): https://huggingface.co/immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación en chino: `README_zh.md` dentro del repositorio
- Base de edición: `edit_basis.safetensors` (660 KB) dentro del repositorio
- Telemetría de evaluación: `docs/eval_abliterated_e8p_q4a8_hq.json` dentro del repositorio
