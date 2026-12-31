# kyonjova/Apsis

## Resumen

Apsis es un repositorio de "sidecars" de runtime para el framework Flare, desarrollado por el usuario kyonjova. No contiene pesos de un modelo de lenguaje propiamente dicho: empaqueta dos ficheros `.safetensors` que actúan como capas externas de control sobre un núcleo de inferencia cuantizado (en este caso `deepseek-ai/DeepSeek-V4.1-Flash-1214` en formato MXFP4+CSF), calibrados on-policy sobre NVIDIA DGX Spark (GB10). El autor lo etiqueta como "Experimental Learning Release".

El primero, Metis v8, es un sidecar de "smart steering" de solo atención que modifica la dirección de las activaciones en las capas L09..L36 para orientar el comportamiento del modelo sin tocar sus pesos (`scale=0.0` equivale al modelo original). El segundo, Atlas v2.2, es un sidecar de guardrails pre-LM-head con cinco "tools" (verificación de símbolos, escape de bucles, antisofonería, acción concisa y verificación de tests) que promete invariancia de caché KV (99,94 % de reutilización).

Su relevancia es metodológica: propone un mecanismo de control de comportamiento en producción (steering y guardrails) desacoplado de los pesos, aplicable a modelos cuantizados de gran tamaño en hardware con memoria limitada como GB10, y con métricas de calibración publicadas en la model card. El tamaño del repositorio es de 0,0 GB, coherente con sidecars ligeros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecars de runtime sobre un transformer (núcleo DeepSeek-V4.1-Flash-1214); no es un modelo independiente |
| Parametros totales | No disponible (los sidecars son ficheros `.safetensors` ligeros; el repo ocupa 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del núcleo DeepSeek-V4.1-Flash-1214) |
| Tipos de cuantizacion | El núcleo objetivo usa MXFP4+CSF; los sidecars se calibran sobre activaciones cuantizadas MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (sidecars); el núcleo se exporta vía `ignition export` / `ignition rebuild` |

## Arquitectura y entrenamiento

Apsis no entrena un modelo base. Metis v8 es un sidecar de steering de atención pura que opera sobre la proyección de salida de la atención (`post_o_proj`, con `shared = None`) en las capas L09..L36, mediante direcciones oblicuas calibradas con OOF-LDA (análisis discriminante lineal fuera de fold) para ejecución con `ffn_fused_mhc` tras la reducción. Usa escalas de dirección `dir_scales=(1.00, 0.70, 0.00)` y, en L24–36, `dir[1]×0.55`.

Atlas v2.2 es un guardrail pre-LM-head basado en LDA con contracción Woodbury conjunta (`Metis × Atlas`), que decide si aplicar una de cinco herramientas antes de la cabeza de lenguaje. La calibración se realizó on-policy contra el núcleo cuantizado DeepSeek-V4.1-Flash-1214 (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`) en NVIDIA DGX Spark GB10, con dos configuraciones de tensor parallel (TP4 y TP3). No se especifican volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Steering de comportamiento en tiempo de inferencia sin modificar pesos (`--steering-sidecar`, `--core-parameter steering_scale=1.0`).
- Guardrails opt-in por petición (`--guardrail-sidecar`, `atlas_stir_tool`, `atlas_stir_scale`) con invariancia de caché KV declarada.
- Cinco guardrails concretos: `1 = symbol_verify`, `2 = loop_escape`, `3 = anti_sycophancy`, `4 = concise_action`, `5 = verify_tests`.
- Compatibilidad con dos topologías de tensor parallel (TP4 y TP3) en GB10.
- Métricas declaradas en la model card: 0,0 % de rechazos duros `think_on` en TP4 y TP3, 96,4 % de `think_off`, 48/48 Top-1 en EidoCal con KL de 0,0037–0,0087, 7/7 en PIL Vision y 24/24 en needles de 2 saltos.
- Precisión por guardrail en modo conjunto: `symbol_verify` 56,9 % / 58,6 %, `loop_escape` 79,2 %, `anti_sycophancy` 65,7 %, `concise_action` 100 %, `verify_tests` 85,0 %.
- 99,94 % de reutilización de caché KV; 0 % de DSML malformado en modo standalone; 100 % Top-1 EidoCal en modo standalone.
- Soporte de tool calling y agentes: heredado del núcleo DeepSeek-V4.1-Flash-1214, no definido por los sidecars.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento: la model card distingue entre ejecución `think_on` y `think_off` (etiquetas think), pero no documenta la semántica.

## Casos de uso

- Agentes de código con verificación de símbolos: activando el guardrail `symbol_verify` (precisión declarada 56,9–58,6 %) se evita que el modelo invoque funciones o identificadores inexistentes antes de ejecutar la acción.
- Entornos de CI/CD autónomos: `verify_tests` (85,0 % de precisión) fuerza la comprobación de la batería de tests antes de cerrar una tarea, reduciendo parches que rompen la suite.
- Control de bucles infinitos en agentes multi-paso: `loop_escape` (79,2 %) actúa como corte cuando el modelo repite la misma herramienta o acción, un fallo habitual en pipelines autónomos con tool calling.
- Asistentes conversacionales: `anti_sycophancy` (65,7 %) penaliza respuestas que validan al usuario en lugar de corregirle, útil en soporte técnico y asistencia a desarrolladores.
- Respuestas operativas concisas: `concise_action` (100 %) limita la verbosidad en interfaces de chat o en la salida de agentes que deben emitir comandos o JSON.
- Serving con caché de prompt larga: la promesa de 99,94 % de reutilización de caché KV permite activar guardrails por petición sin reconstruir el prefijo, algo relevante en despliegues con prompts de sistema extensos.
- Investigación en interpretabilidad y alineación: Metis v8 sirve como caso de estudio de steering basado en LDA calibrado sobre activaciones cuantizadas MXFP4, replicable sobre otros núcleos DeepSeek.
- Despliegue en hardware con memoria restringida tipo GB10: los sidecars añaden un coste mínimo (repo de 0,0 GB) frente a los pesos del núcleo cuantizado, permitiendo control de comportamiento sin duplicar el modelo.

## Benchmarks y rendimiento

Datos declarados en la model card (no son benchmarks estándar de MMLU/HumanEval/GSM8K, sino métricas internas de calibración del sidecar sobre el núcleo DeepSeek-V4.1-Flash-1214):

| Metrica | Valor |
|---|---|
| Rechazos duros `think_on` | 0,0 % (TP4 y TP3) |
| Tasa `think_off` | 96,4 % (TP4 y TP3) |
| EidoCal Top-1 | 48/48 (KL 0,0037–0,0087) |
| PIL Vision | 7/7 |
| Needles de 2 saltos | 24/24 |
| Reutilizacion de cache KV | 99,94 % |
| DSML malformado (standalone) | 0 % |
| EidoCal Top-1 (standalone) | 100 % |
| Guardrail `symbol_verify` | 56,9 % / 58,6 % (Joint) |
| Guardrail `loop_escape` | 79,2 % |
| Guardrail `anti_sycophancy` | 65,7 % |
| Guardrail `concise_action` | 100 % |
| Guardrail `verify_tests` | 85,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no determinable a partir de la información disponible; depende del núcleo DeepSeek-V4.1-Flash-1214 y de su cuantización MXFP4+CSF. Los sidecars añaden un coste marginal (repo de 0,0 GB).
- Hardware de calibración y referencia: NVIDIA DGX Spark con GB10, en configuraciones TP4 y TP3.
- GPU recomendadas: GB10 (validado); otras GPU (A100, H100, RTX 4090) no están documentadas.
- Colocación en GPU de consumo: no disponible.
- Despliegue: flujo propio del framework Flare mediante `ignition export` e `ignition rebuild`, con las opciones `--steering-sidecar` y `--guardrail-sidecar`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única métrica de eficiencia publicada es la reutilización de caché KV del 99,94 %.

## Comparativa con modelos similares

No hay modelos comparables directos: Apsis no es un modelo de lenguaje sino un par de sidecars de steering y guardrails específicos para un núcleo DeepSeek-V4.1-Flash-1214 en Flare. Como referencia de categoría (control de comportamiento sin reentrenar):

| Propuesta | Mecanismo | Requiere pesos modificados | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apsis (Metis + Atlas) | Sidecars `.safetensors` de steering y guardrails pre-LM-head | No | MIT | Hugging Face (kyonjova/Apsis) |
| Steering vector convencional (por ejemplo, repo de activations) | Vectores de dirección aplicados en inferencia | No | Variable | Comunidad |
| Guardrails de salida (clasificadores externos) | Filtrado post-generación | No | Variable | Múltiples proveedores |
| Fine-tuning con DPO/RLHF | Modificación de pesos | Sí | Variable | Requiere entrenamiento |

No disponible información sobre alternativas comparables en el mismo framework Flare.

## Limitaciones y advertencias

- Es una release experimental de aprendizaje, no un producto en producción; el autor lo declara explícitamente.
- Los sidecars están calibrados para una revisión concreta del núcleo (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`); cualquier cambio de versión, cuantización o topología invalida las métricas.
- Calibración limitada a dos topologías (TP4 y TP3) en GB10; no hay garantías en otras GPU, precisiones o batch sizes.
- Precisión moderada en varios guardrails: `symbol_verify` (56,9–58,6 %), `anti_sycophancy` (65,7 %) y `loop_escape` (79,2 %) generan falsos positivos y negativos relevantes si se usan como bloqueo estricto.
- Las métricas publicadas son propias (EidoCal, PIL Vision, needles) y no comparables con benchmarks públicos; no hay MMLU, HumanEval ni GSM8K.
- Riesgo de alucinación: no se evalúa; el steering no corrige errores factuales del núcleo.
- Idiomas y sesgos: no documentados en la información disponible.
- Licencia MIT: permisiva para uso comercial, pero el núcleo DeepSeek y el framework Flare tienen sus propias condiciones que el usuario debe verificar por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado; el soporte comunitario es inexistente.
- Dependencia de un flujo de exportación propio (`ignition export` / `ignition rebuild`) no estándar frente a los servidores de inferencia habituales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyonjova/Apsis
- Nucleo asociado: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Framework Flare (rama `apsis-core-parameter-cache-invariant`): https://github.com/kyonjova/flare-local-inference/tree/apsis-core-parameter-cache-invariant
