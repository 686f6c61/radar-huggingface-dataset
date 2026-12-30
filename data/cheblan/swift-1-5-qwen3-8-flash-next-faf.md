# Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf

## Resumen

Swift 1.5 Qwen3.8-Flash-Next-faf es una distribucion cuantizada del modelo de mezcla de expertos ukisai/Swift-1.5-Qwen3.8-Flash-Next (125.000 millones de parametros totales, unos 6.000 millones activos) publicada por el usuario Cheblan en formato binario propio `.faf`. No se trata de un modelo entrenado desde cero, sino de un empaquetado de produccion pre-cuantizado con GPTQ en precision FP64 y ordenacion de activaciones (ActOrder), disenado para ejecutarse en el motor de inferencia `faf` sobre memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533).

Su relevancia radica en el nivel de compression: el unico fichero de pesos canonicos ocupa 65,55 GiB (70.388.527.104 bytes), una reduccion sustancial frente a los pesos BF16 del modelo base, manteniendo una derivacion de logits (KLD) de 0,12306 sobre la suite WT2-4K respecto a su propia referencia BF16. Incluye ademas capa MTP (`mtp.layers.0`) para decodificacion especulativa y soporte de entrada imagen-texto, lo que lo orienta a cargas de trabajo agénticas con contexto largo (claims de hasta 1.048.576 tokens en el corpus de calibracion).

La ficha se basa exclusivamente en la model card publicada; los datos no presentes en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 48 capas: 36 GDN (gated delta net) + 12 QSA; 512 expertos enrutados top-10 + 1 experto compartido; capa MTP (`mtp.layers.0`) |
| Parametros totales | 125B (segun model card del autor del paquete) |
| Parametros activos | ~6B |
| Longitud de contexto | Corpus de calibracion a 1.048.576 tokens (256 x 4.096); longitud de contexto nativa del modelo base: no disponible |
| Tipos de cuantizacion | GPTQ ActOrder FP64 con `static_groups=True`; grupos q4g128 (`exp_gu`, `exp_down`, `gdn_in`), q6g64 (`sh_gu`, `sh_down`, `gdn_out`, `attn_qkv`, `ple_kv`), q4g64 (`mtp_fc`), q8g64 (`attn_o`, `hc_down`, `hc_up`, `lm_head`), embed en bf16 |
| Idiomas soportados | No disponibles (el corpus de calibracion usa 80,5% ingles/codigo, 8,6% multilingue, 7,8% ruso, 3,1% chino) |
| Licencia | swift-open-license-1.0 (etiqueta `other`) |
| Formato de pesos | `.faf` (`weights.faf`, faf v6), safetensors referenciado en los tags del repo |

## Arquitectura y entrenamiento

El modelo subyacente `ukisai/Swift-1.5-Qwen3.8-Flash-Next` emplea una arquitectura hibrida de 48 capas que combina 36 capas GDN (gated delta net, un mecanismo de estado recurrente con puerta) y 12 capas QSA. La componente MoE cuenta con 512 expertos enrutados con top-10 y un experto compartido, lo que explica la ratio de activacion de aproximadamente 6.000 millones de parametros sobre 125.000 millones totales. Se incluye una capa MTP (`mtp.layers.0`) pensada para decodificacion especulativa.

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO. Lo que si documenta el paquete es el proceso de cuantizacion: GPTQ en FP64 sobre 1.048.576 tokens (256 secuencias de 4.096) procedentes de un corpus universal de 2.827 registros UTF-8 (9,77 MB, sha256_16 `9aa8e69cebdbfe58`) con licencias compatibles con AGPL-3.0 (Apache-2.0, CC-BY-4.0, ODC-By-1.0, MIT). El hiperparametro de amortiguacion es 0,05 y se emplea Shrink512 con tau=384. La evaluacion se realizo contra un conjunto mantenido aparte (`ood_v3.jsonl`, 113 registros) sin solapamiento de 50 caracteres con el corpus de calibracion.

La innovacion tecnica principal del paquete es el motor `faf-server`, que incorpora proyeccion de direccion de rechazo integrada (`uncensor = on`) sin ficheros auxiliares externos, y el uso de huellas de integridad (`prebuilt_fingerprint: b4836181ed96bacf`, `source_fingerprint: d1121c2771a0beb1`). El paquete tambien aparece etiquetado con `agentic` y `terminal-bench`, aunque no se detallan resultados de dichas evaluaciones.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento de multiples pasos con etiquetas think, presentes en el corpus de calibracion (`math_stem_think`).
- Ventanas de contexto largas: el calibrado se realizo sobre 1.048.576 tokens en bloques de 4.096, con evaluacion de cola a 32K (`WT2-32K tail @ first=28672`).
- Soporte de tool calling y formato estructurado: los tokens especiales `<tool_call>` y `</tool_call>` estan incluidos en la evaluacion de deriva de logits, y el corpus contiene 44 bloques de `agentic_multiturn_tools`.
- Orientacion a flujos agénticos y de terminal (tags `agentic`, `terminal-bench`).
- Decodificacion especulativa mediante la capa MTP incluida en el grafo.
- Capacidades multilingues: presentes en el corpus de calibracion, pero sin lista oficial de idiomas del modelo base.
- Inferencia sobre memoria unificada (no VRAM dedicada) en APU AMD Strix Halo.

## Casos de uso

- Ejecucion local de un MoE de 125B en un Ryzen AI Max+ 395 con 128 GB: es el escenario para el que esta construido, ya que el fichero `weights.faf` de 65,55 GiB entra en memoria unificada y evita depender de GPU de datacenter.
- Agentes de terminal y automatizacion de shell: los tags `agentic` y `terminal-bench` y los 44 bloques de `agentic_multiturn_tools` del corpus indican que el modelo esta preparado para ciclos iterativos de invocacion de herramientas.
- Asistentes de programacion con tool calling: el corpus contiene 42 bloques de `code_instruct` y los tokens `<tool_call>` estan calibrados, por lo que el formato de llamada a herramientas mantiene baja deriva respecto a BF16.
- Analisis de documentos largos: con evaluacion verificada en la cola de una ventana de 32K (KLD 0,09150 y Top-1 del 88,67% en v3.1), resulta adecuado para resumen y extraccion sobre contextos extensos.
- Razonamiento matematico con modo de traza interna: los 34 bloques de `math_stem_think` del corpus buscan preservar la calidad de las etiquetas think tras cuantizar.
- Despliegue privado de datos sensibles: la memoria unificada local permite ejecutar el modelo sin salida de datos a terceros, y la proyeccion de rechazo integrada en `faf-server` permite controlar la politica de rechazo en tiempo de ejecucion.
- Aplicaciones de conversacion multimodal: el pipeline imagen-texto admite entrada de imagenes, aunque los datos de calibracion documentados no detallan el reparto multimodal, por lo que la calidad en esta modalidad debe medirse en el propio despliegue.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni de `terminal-bench`. Lo unico publicado son metricas de deriva de cuantizacion frente a la referencia BF16 del propio checkpoint:

| Suite | Version | Mean KLD | p50 | p95 | max | Top-1 | dPPL | PPL BF16 |
|---|---|---|---|---|---|---|---|---|
| WT2-4K (4.095) | old | 0,13188 | 0,00205 | 0,79921 | 6,4242 | 92,84% | +0,0805 | 1,4333 |
| WT2-4K (4.095) | v3.1 | 0,12306 | 0,00232 | 0,74112 | 8,1971 | 93,04% | +0,0829 | 1,4333 |
| OOD-v3-4K (4.095) | old | 0,15762 | 0,01049 | 0,82706 | 10,5175 | 91,21% | -0,3312 | 4,2586 |
| OOD-v3-4K (4.095) | v3.1 | 0,14872 | 0,00908 | 0,81209 | 10,2758 | 90,70% | -0,3586 | 4,2586 |
| S4K (297) | old | 0,10228 | 0,03620 | 0,28190 | 5,9686 | 83,84% | -0,1453 | 6,8625 |
| S4K (297) | v3.1 | 0,08122 | 0,03647 | 0,28391 | 1,5151 | 86,53% | +0,0865 | 6,8625 |
| WT2-32K tail (4.095) | old | 0,10889 | 0,04326 | 0,42821 | 4,5736 | 87,99% | +0,2156 | 4,4057 |
| WT2-32K tail (4.095) | v3.1 | 0,09150 | 0,03563 | 0,34814 | 3,8681 | 88,67% | +0,0785 | 4,4057 |

Deriva de logits centrada por fila en tokens especiales (`mean(Tc - Fc)`), version v3.1:

| Suite | think apertura | think cierre | tool_call apertura | tool_call cierre | im_end | endoftext |
|---|---|---|---|---|---|---|
| WT2-4K | +0,0925 | -0,0217 | +0,0950 | +0,0970 | +0,2432 | -0,0264 |
| OOD-v3-4K | -0,1575 | -0,1535 | -0,0858 | -0,0131 | -0,2 (dato truncado en la source) | no disponible |

En WT2-4K la version v3.1 alinea la deriva de los tokens think y tool_call cerca de cero, frente a valores entre -0,13 y -0,47 en la version anterior.

## Requisitos de hardware

- Tamano en disco de los pesos: 65,55 GiB (70.388.527.104 bytes) en un unico fichero `weights.faf`. Con overhead de KV cache, tokenizer y buffers de runtime, el repositorio completo suma 123,1 GB, por lo que se recomienda un minimo de 128 GB de memoria unificada.
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 (Strix Halo, `gfx1151`, RDNA 3.5) con 128 GB de LPDDR5X-8533. No hay soporte documentado para GPU NVIDIA en esta distribucion.
- No cabe en GPU de consumo con VRAM dedicada: 65,55 GiB exceden cualquier tarjeta de 24-48 GB; solo es viable en un equipo con 128 GB de memoria unificada o en configuraciones multi-GPU no documentadas.
- Motor de despliegue: exclusivamente `faf` / `faf-server` (formato `.faf`, faf v6) con `uncensor = on`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni tiempos de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-faf (este) | 125B totales / ~6B activos | 1M en calibracion; nativo no disponible | `.faf` (faf v6) | swift-open-license-1.0 | 156 descargas, 1 like; motor `faf` |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | no disponible | safetensors (BF16 presumiblemente) | no disponible en la informacion proporcionada | no disponible |
| Alternativas MoE de ~100B-130B con ~6B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables con datos verificables, por lo que la unica comparacion defendible es la del paquete cuantizado frente a su propio modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de benchmarks estandar (MMLU, HumanEval, GSM8K); el unico control de calidad es la deriva frente a BF16, que no mide calidad absoluta.
- Dependencia de un formato propietario: `.faf` v6 solo se ejecuta con el motor `faf` de Cheblan. Sin ese motor, el paquete no es utilizable, y no hay plan de conversion a GGUF o safetensors documentado.
- Licencia restrictiva: swift-open-license-1.0 (etiquetada como `other`); no se han detallado en la informacion los terminos de uso comercial. Debe revisarse el fichero `LICENSE` antes de desplegar en produccion.
- La descarga y el uso de `faf-server` con `uncensor = on` desactiva o modula el comportamiento de rechazo del modelo por diseno; implica responsabilidad adicional sobre contenido generado y puede incumplir politicas de uso del modelo base.
- Deriva de cuantizacion en tokens de cierre: en WT2-4K la deriva de `im_end` es de +0,2432, el mayor valor positivo en tokens especiales de v3.1, lo que puede afectar a la correcta finalizacion de turnos en algunos prompts.
- Cobertura de idiomas limitada en el calibrado (3,1% chino, ausencia de otras lenguas como espanol en el detalle del corpus); el rendimiento fuera de ingles/codigo no esta verificado y la lista oficial de idiomas no esta disponible.
- Evaluacion multimodal no documentada: aunque el pipeline es imagen-texto, los bloques de calibracion publicados no detallan datos de imagen, por lo que la calidad en esta modalidad no esta cuantificada.
- Soporte exclusivo en RDNA 3.5/Strix Halo; ejecutar en GPU NVIDIA requiere soluciones no documentadas.
- Estadisticas de comunidad muy reducidas (156 descargas, 1 like, creado el 24-11-2026), lo que limita la validacion independiente del paquete.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Coleccion de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Motor faf (repositorio): https://github.com/Cheblan/faf
- Licencia (referenciada en el repo como `LICENSE`): https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf/blob/main/LICENSE
- Busqueda web: el unico resultado devuelto (NIST digital identity guidelines, https://www.nextgov.com/digital-government/2025/08/nist-releases-final-digital-identity-guidelines-after-years-drafts/407204/) no guarda relacion con el modelo y se descarta.
