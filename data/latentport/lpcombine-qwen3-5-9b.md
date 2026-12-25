# latentport/LPCombine-Qwen3.5-9B

## Resumen

LPCombine-Qwen3.5-9B es un artefacto de la librería LatentPort desarrollado por Simon P. Villani que implementa la operación `combine()` sobre el modelo base Qwen/Qwen3.5-9B: fusiona dos estados de caché KV capturados de forma independiente en un único estado reanudable, concatenando el contexto derecho al izquierdo en ese orden. No es un modelo entrenado desde cero, sino un checkpoint derivado que incluye una readout en FP32 que permite combinar cachés y recuperar el contexto derecho mediante la tabla de embeddings del modelo activo (modo cache-only, sin metadatos de tokens).

La relevancia técnica está en la gestión de contexto en inferencia: permite reutilizar y recomponer contextos precalculados (por ejemplo, flujos compartidos entre usuarios o prefijos de sistema) sin volver a prefillar, lo que reduce cómputo en escenarios de contexto largo y multi-sesión. Funciona sobre tres backends (BF16, NF4 y GGUF) con la misma semántica de combinación.

El paquete requiere LatentPort 0.4.11 o superior y que ambos estados de entrada procedan del mismo modelo, pesos, tokenizador, backend y política de posiciones.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (no disponible el detalle arquitectónico exacto) |
| Parámetros totales | 8.392.704 (metadatos del Hub); el modelo base se etiqueta como 9B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, NF4 y GGUF (Q4_K_M validado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (los pesos base sujetos a los términos de Qwen) |
| Formato de pesos | safetensors (readout en `model.safetensors`); compatible con GGUF vía runtime LatentPort |

## Arquitectura y entrenamiento

El artefacto no modifica la arquitectura del modelo base Qwen3.5-9B, sino que añade una readout en FP32 entrenada (ajustada) sobre 18.432 tokens sintéticos con el modelo fijado en NF4. Esa readout se almacena en `model.safetensors` y permite mapear las activaciones de embedding almacenadas en un snapshot contra la tabla de embeddings del modelo activo, de forma que al combinar un estado izquierdo con uno derecho se recuperan los tokens del contexto derecho y se replican en la secuencia, produciendo una caché KV equivalente a un append nativo.

Con LatentPort 0.4.11 los snapshots nuevos almacenan activaciones de input-embedding en lugar de solo tokens; la combinación cache-only recupera el contexto derecho a partir de esas activaciones, y se puede usar `model.live()` para omitir tokens de repetición retenidos. La propiedad clave es la fidelidad: en validación, el siguiente token greedy y los logits nativos del estado combinado coincidieron con un append nativo en 4 de 4 pruebas para los tres backends (BF16, NF4 y GGUF). No hay información sobre datos de preentrenamiento, RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Fusión determinista de dos cachés KV independientes en un estado reanudable, en el orden izquierdo-derecho.
- Recuperación del contexto derecho en modo cache-only sin conservar metadatos de token ni texto.
- Funcionamiento homogéneo sobre BF16, NF4 y GGUF con el mismo contrato de operación.
- Soporte de snapshots persistentes (guardado y carga de estados) y de combinación offline mediante CLI `latentport combine LEFT RIGHT OUTPUT --method cache`.
- Integración con `model.prefill()`, `model.live()` y `model.session()` para encadenar prefill, captura y consulta.
- Compatibilidad condicionada a identidad de modelo, pesos, tokenizador, backend y política de posiciones entre ambos estados.
- No se documentan capacidades de generación, razonamiento, código o tool calling propias: esas dependen íntegramente del modelo base Qwen3.5-9B (no disponible en la información proporcionada).

## Casos de uso

- Prefijos de sistema compartidos entre usuarios: precalcular y cachear el prefijo de instrucciones y fusionarlo con la caché de cada usuario para evitar repetir el prefill en cada petición.
- Contexto compartido en flujos multi-agente: cada agente captura su contexto y LPCombine los encadena en un estado único antes de lanzar la consulta final.
- Reutilización de contexto en memoria: mantener el contexto histórico de una sesión como snapshot y combinarlo con un fragmento puntual (documento, cláusula, resumen) sin reenviar todo el historial.
- Recuperación exacta de contexto para auditoría: recomponer el estado desde snapshots guardados y obtener el mismo siguiente token que un prefill nativo, útil en trazas reproducibles.
- Evaluación estática de prompts separados: dividir un prompt en dos estados (por ejemplo, pregunta y contexto) y medir la divergencia respecto al prefill completo, como ilustra la validación con 4 de 4 coincidencias en HumanEval y GSM8K.
- Servicios con arranque en caliente: cargar snapshots precomputados y combinar el contexto de la petición con un estado base ya residente en GPU, reduciendo el tiempo hasta el primer token.
- Ejecución en hardware limitado con GGUF: desplegar el modelo cuantizado en Q4_K_M y aprovechar la combinación para no rehacer prefills largos en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La documentación sí incluye validaciones de la operación de combinación:

| Prueba | BF16 | NF4 | GGUF |
|---|---|---|---|
| Coincidencia del siguiente token greedy con append nativo | 4/4 | 4/4 | 4/4 |
| Guardado y carga de snapshot | Sí | Sí | Sí |
| Combinación cache-only (metadatos de token eliminados) | Sí | Sí | Sí |

En el experimento separado con prompts HumanEval y GSM8K repartidos entre dos estados, tanto NF4 como GGUF coincidieron en 4 de 4 completions greedy nativas y obtuvieron una puntuación de tarea de 1/4 tanto para `combine()` como para el prefill nativo. No hay cifras de latencia ni tasa de acierto en tareas de más envergadura.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base se etiqueta como 9B y se valida en BF16, NF4 y GGUF Q4_K_M, por lo que el consumo depende del backend elegido (BF16 ~18 GB de pesos para 9B; NF4 y Q4_K_M reducen a la mitad o menos).
- GPU recomendadas: no disponibles en la documentación; la prueba GGUF se ejecutó con el archivo Q4_K_M de LM Studio.
- Cabe en GPU de consumo: sí, en cuantización NF4 o GGUF Q4_K_M, aunque la documentación no especifica tarjetas concretas.
- Opciones de despliegue: runtime nativo de LatentPort con extras `bf16`, `nf4` y `gguf`, instalando `pip install "latentport[nf4]>=0.4.11"` según el backend; GGUF usa `model_path` local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.5-9B | 8.392.704 (metadatos) / base 9B | no disponible | Snapshot y combinación de caché KV sobre Qwen3.5-9B | Apache-2.0 | HF (latentport) |
| Qwen/Qwen3.5-9B | 9B (etiqueta) | no disponible | Modelo base de referencia | no disponible (términos upstream) | HF |
| Qwen3.5-9B Q4_K_M (LM Studio) | 9B | no disponible | Distribución GGUF del base | no disponible | HF (lmstudio-community) |

No se dispone de comparativas con otras soluciones de gestión de contexto (p. ej. motores de prefix caching) en la información proporcionada.

## Limitaciones y advertencias

- La operación reproduce el contexto derecho: cada activación almacenada debe mapearse a un token único en el checkpoint activo; los snapshots antiguos hay que recapturarlos para obtener la caché de embeddings.
- Cualquier separador deseado debe insertarse antes de la captura; no se añade automáticamente.
- Requiere que ambos estados de entrada procedan exactamente del mismo modelo, pesos, tokenizador, backend y política de posiciones; mezclar versiones puede invalidar la combinación.
- Requiere LatentPort 0.4.11 o superior; versiones anteriores no generan los snapshots con activaciones de embedding.
- La licencia Apache-2.0 cubre LPCombine, pero los pesos base están sujetos a los términos de Qwen; el uso comercial depende de esos términos.
- La readout FP32 se ajustó sobre 18.432 tokens sintéticos con el modelo fijado en NF4; no se documenta su comportamiento fuera de ese régimen.
- Los benchmarks se limitan a pruebas de coincidencia greedy (4 de 4) y a una puntuación de tarea de 1/4 en HumanEval y GSM8K; no hay evidencia de rendimiento en tareas más amplias.
- El número de descargas (67) y de likes (0) sugiere un uso muy temprano y escasa validación comunitaria.
- No se indican idiomas soportados ni longitud de contexto del modelo base.

## Enlaces

- https://huggingface.co/latentport/LPCombine-Qwen3.5-9B
- https://huggingface.co/Qwen/Qwen3.5-9B
- https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF/blob/1379f25c6b505a3fc737bd7818cb09389cf807c1/Qwen3.5-9B-Q4_K_M.gguf
- https://latentport.com
- https://github.com/LatentPort/latentport
- https://pypi.org/project/latentport/
- https://au.linkedin.com/in/simon-villani
