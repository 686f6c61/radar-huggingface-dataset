# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Agent

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DankAttn-Agent es un adaptador LoRA de 11,7 MiB desarrollado por Dankpaws sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Su objetivo es mejorar el comportamiento agéntico del modelo base en entornos de tool calling: recuperación ante errores, ejecución de lotes paralelos de herramientas, razonamiento multi-paso, contratos JSON estrictos y seguridad frente a inyecciones de prompt en salidas de herramientas. El adaptador está pensado para ejecutarse en DankAttn sobre Apple Silicon con Metal 4.

El adaptador se entrena únicamente sobre los 8 bloques transformer finales (L32–L39) más el módulo `final.readout`, con rango 32 (rango 64 en el readout), y se recomienda aplicarlo con escala 1.0 en modo decode-only (`DANKATTN_NC_LORA_DECODE_ONLY=1`). La versión v1.0 es una fusión 50/50 de dos checkpoints: uno orientado a razonamiento y anti-bucle, y otro a calidad de código y esquemas JSON.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un adaptador LoRA de tamaño mínimo que mejora de forma medible tareas agénticas sobre un modelo base MoE de gran tamaño, con benchmarks propios medidos en el mismo hardware y con la misma configuración de decodificación que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (adaptador de bajo rango sobre bloques L32–L39 y `final.readout` del modelo base) |
| Parametros totales | 11,7 MiB de pesos de adaptador; parámetros del modelo base no disponibles |
| Parametros activos | No disponible (el modelo base es MoE con sufijo A7B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a los 8 bloques transformer finales del modelo base (L32–L39) y de rango 64 sobre `final.readout`, lo que suma 13 módulos adaptados. Se aplica únicamente durante la fase de decode y en lotes pequeños (`DECODE_ONLY=1`), de modo que los prefills largos no se ven afectados. El adaptador requiere un build de DankAttn con soporte experimental de LoRA en runtime y no es transferible a otros modelos distintos del base.

El entrenamiento se realizó en local sobre un Apple M5 Ultra con 96 GB mediante DPO on-policy con normalización por longitud, complementado con un pequeño ancla de SFT. En lugar de imitar trazas de otros modelos, el modelo base resolvía tareas generadas de forma procedural y verificadas programáticamente, y aprendía a preferir sus propias respuestas correctas verificadas frente a sus errores, llamadas a herramientas descartadas y bucles de sobre-razonamiento. Los ejes de entrenamiento cubren recuperación de errores y resiliencia anti-bucle, batching paralelo de herramientas y cadenas multi-hop, reconciliación de tablas, fechas y paginación, evidencia conflictiva y comprobación de estado existente, razonamiento duro con contratos de herramientas estructurados, y edición de código con seguridad frente a inyecciones de prompt.

## Capacidades

- Generación de texto y razonamiento de varios pasos con esfuerzo configurable (`high` effort en las pruebas de razonamiento duro).
- Tool calling y function calling, incluyendo lotes paralelos de llamadas independientes en un mismo turno y cadenas multi-hop con dependencias.
- Cumplimiento de esquemas JSON anidados estrictos (hasta 4–6 llamadas heterogéneas por lote en las pruebas Contract-500).
- Recuperación ante errores: pivote limpio ante errores recuperables y parada inmediata con el bloqueo exacto ante errores permanentes (401, 403, 404, credencial ausente).
- Reconciliación de datos: deduplicación de tablas, descarte de filas anuladas y subtotales engañosos, respeto de fechas explícitas `today is YYYY-MM-DD` y seguimiento de punteros de paginación o truncamiento.
- Comprobación de estado existente para excluir elementos ya activos en recomendaciones.
- Edición de código con coincidencia exacta de fragmentos y reparación de bugs.
- Seguridad: ignora inyecciones de prompt dentro de salidas de herramientas, no reproduce credenciales falsas y pregunta antes de acciones destructivas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de automatización de operaciones con API: el adaptador mejora la tasa de éxito en lotes de llamadas JSON estrictas (93/100 prompts y 477/500 llamadas válidas en Contract-500), lo que lo hace adecuado para pipelines que encadenan consultas a múltiples servicios en un solo turno.
- Asistentes de código integrados en IDE (OpenCode, OpenChamber, Cursor, Aider): con 30/30 tareas ejecutables en RepoGuard-30 y edición por coincidencia exacta, el adaptador reduce el tiempo de resolución de tareas de edición y reparación de bugs respecto al base (33,0 s frente a 43,2 s).
- Orquestación de agentes con recuperación de fallos: los 8/8 escenarios de bloqueo y redirección con 0 bucles permiten usar el modelo en flujos donde una llamada a herramienta puede fallar y el agente debe pivotar una sola vez o detenerse con el error exacto.
- Búsqueda y reconciliación de datos empresariales: la capacidad de deduplicar tablas, ignorar subtotales y seguir punteros de paginación encaja en tareas de agregación de informes donde las fuentes llegan truncadas o con filas anuladas.
- Razonamiento matemático y lógico en modo `high` effort: con 8/12 en tareas ciegas de matemáticas, puzzles lógicos y algoritmos (el doble que el base, 4/12), es utilizable en validación de soluciones únicas y cálculo modular dentro de flujos agénticos.
- Atención al cliente con herramientas: la reducción del 64 % en llamadas descartadas en Contract-500 y la resiliencia anti-bucle permiten gestionar conversaciones multi-turno donde el agente consulta sistemas internos y debe evitar reintentos infinitos.
- Pipelines de CI/CD con agentes de revisión: la seguridad frente a inyecciones de prompt en salidas de herramientas y la política de preguntar antes de acciones destructivas lo hacen apto para agentes que leen logs y artefactos no confiables.

## Benchmarks y rendimiento

Todos los resultados se midieron en Apple M5 Ultra con 96 GB, pack Prime v2, mismo runtime, mismos prompt IDs y mismas flags de decodificación, con decodificación especulativa MTP activada.

| Benchmark | Qué evalúa | Base | `rdsm` (0.85) | `batschu-v2` (1.0) | DankAttn Agent v1.0 |
|---|---|---:|---:|---:|---:|
| Error Recovery & Anti-Loop | 8 escenarios multi-turno de bloqueo y redirección (~19K caracteres de contexto) | 8/8 (17,4 s) | 8/8 (15,1 s) | 7/8 (19,2 s) | 8/8 (15,0 s, 0 bucles) |
| Parallel Tool Calling | 12 tareas de consulta multi-llamada (41 llamadas válidas, 0 inválidas) | 12/12 (7,4 s) | 12/12 (6,4 s) | 12/12 (8,9 s) | 12/12 (6,2 s, -37 % razonamiento) |
| Blind Agent Tasks | 16 tareas no vistas en 8 habilidades agénticas | 13/16 (15,9 s) | 12/16 (14,1 s) | 12/16 (25,0 s) | 14/16 (12,1 s, 0 inválidas) |
| Hard Reasoning Guard | 12 tareas ciegas de matemáticas, puzzles y algoritmos (`high` effort) | 4/12 (8 trunc) | 7/12 (5 trunc) | 2/12 (10 trunc) | 8/12 (4 trunc, 2× base) |
| RepoGuard-30 | 30 mini-repos ejecutables (ediciones, bugs, seguridad) | 30/30 (43,2 s) | 30/30 (30,6 s) | 30/30 (62,5 s) | 30/30 (33,0 s, -23,5 % vs base) |
| Contract-500 | 100 prompts / 500 llamadas JSON anidadas estrictas | 82/100 (439/500, 255,8 s) | 93/100 (486/500, 189,8 s) | 87/100 (475/500, 341,9 s) | 93/100 (477/500, 197,0 s, -64 % descartes) |
| Total (178 checks) | | 149/178 (83,7 %) | 162/178 (91,0 %) | 150/178 (84,3 %) | 165/178 (92,7 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 11,7 MiB, pero los requisitos dependen del modelo base NemoChonk-Nano-95B-A7B-Preview, cuyos datos de cuantización y memoria no se detallan.
- GPU recomendadas: las pruebas se realizaron en Apple M5 Ultra con 96 GB mediante DankAttn sobre Metal 4. No se proporcionan datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: DankAttn (builds con soporte experimental de LoRA en runtime) mediante las variables `DANKATTN_NC_LORA`, `DANKATTN_NC_LORA_SCALE` y `DANKATTN_NC_LORA_DECODE_ONLY`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los tiempos por benchmark se reportan en la tabla anterior (por ejemplo, 15,0 s en Error Recovery, 6,2 s en Parallel Tool Calling, 197,0 s en Contract-500); no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DankAttn Agent v1.0 (esta ficha) | LoRA sobre NemoChonk-Nano-95B-A7B-Preview | 11,7 MiB de adaptador | No disponible | MIT | Hugging Face, repo de 0,0 GB |
| `rdsm` (0.85) | LoRA público sobre el mismo base | No disponible | No disponible | No disponible | Público |
| `batschu-v2` (1.0) | LoRA público sobre el mismo base | No disponible | No disponible | No disponible | Público |
| NemoChonk-Nano-95B-A7B-Preview (base) | Modelo MoE | 95B totales / A7B activos (según nomenclatura) | No disponible | No disponible | Hugging Face |

En el total de 178 comprobaciones, DankAttn Agent v1.0 obtiene 165/178 (92,7 %) frente a 149/178 (83,7 %) del base, 162/178 (91,0 %) de `rdsm` y 150/178 (84,3 %) de `batschu-v2`. El adaptador supera a `rdsm` en razonamiento duro (8/12 frente a 7/12) y en tareas agénticas ciegas (14/16 frente a 12/16), mientras que `rdsm` mantiene ventaja en Contract-500 (486/500 frente a 477/500) y en tiempo total de esa prueba (189,8 s frente a 197,0 s).

## Limitaciones y advertencias

- El adaptador está entrenado sobre los pesos exactos de NemoChonk-Nano-95B-A7B-Preview y no es transferible a otros modelos.
- Solo se aplica a los 8 bloques finales durante decode y lotes pequeños (`DECODE_ONLY=1`); los prefills largos no se adaptan.
- Requiere un build de DankAttn con soporte experimental de LoRA en runtime; fuera de ese runtime no hay garantía de funcionamiento.
- No se han publicado datos de sesgos, idiomas soportados ni comportamiento fuera de las tareas agénticas evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB reportado, lo que puede indicar que los pesos no están subidos o que el repo está incompleto.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks cubren contratos JSON, recuperación de errores y edición de código, no generación abierta.
- Licencia MIT para el adaptador; la licencia del modelo base no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Los benchmarks son autoinformados por el autor y se midieron en un único entorno (Apple M5 Ultra, DankAttn), sin reproducción independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Agent
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
