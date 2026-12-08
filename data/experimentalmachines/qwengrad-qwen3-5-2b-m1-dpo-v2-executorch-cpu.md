# experimentalmachines/QwenGrad-Qwen3.5-2B-M1-DPO-v2-ExecuTorch-CPU

## Resumen

QwenGrad Qwen3.5-2B-M1-DPO-v2-ExecuTorch-CPU es un artefacto de despliegue derivado del modelo base `arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2`, publicado por el usuario experimentalmachines. No se trata de un modelo entrenado desde cero ni de una nueva etapa de capacidades, sino de una adaptacion de despliegue: el checkpoint padre, afinado con DPO sobre una base Qwen3.5 de 2B parametros, se ha exportado al formato ExecuTorch para ejecucion en CPU mediante el backend XNNPACK. El objetivo declarado es habilitar inferencia en CPU con soporte de tool calling, incluyendo despliegue en dispositivos moviles y entornos sin GPU.

El repositorio incluye dos artefactos: una version cuantizada en 8da4w de 2,89 GiB y una version fp32 de 8,91 GiB. La ventana de contexto se ha ampliado de 2048 a 5760 tokens respecto al export estandar para ajustarse a un conjunto de evaluacion congelado. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado para tool calling y cuantizacion.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de export a ExecuTorch con parches propios y decisiones no triviales de tokenizacion. Por otro, el autor advierte explicitamente de que el modelo padre retiro su promocion el 2026-10-22: rechaza las 1.319 preguntas zero-shot de GSM8K del conjunto de evaluacion, una regresion que este export hereda. El estado del artefacto es `EXPORTED_PENDING_EVALUATION`, es decir, sin veredicto de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | 2B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5760 tokens (ampliada desde 2048 en el export) |
| Tipos de cuantizacion | 8da4w (pesos 8 bits, activaciones 4 bits) y fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5 con 2B parametros. El checkpoint padre paso por una etapa de DPO (Direct Preference Optimization) identificada como `dpo-checkpoint-30` sobre la revision `f33d20308982f37deb459076f489e794d5521ee3`. No se dispone de informacion sobre el volumen de tokens de preentrenamiento, la composicion del dataset ni los detalles del proceso de alineacion mas alla de la mencion al DPO.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el pipeline de exportacion. Se ha utilizado una ruta propia de OpenGrad en lugar del export estandar de una sola orden de ExecuTorch, con dos modificaciones relevantes: la ampliacion de la ventana de contexto de 2048 a 5760 tokens y la aplicacion de dos parches al codigo fuente de ExecuTorch para el target Snapdragon. La cuantizacion 8da4w, que la documentacion upstream de ExecuTorch daba por diferida, se ejecuto igualmente y produjo un artefacto 3,09 veces menor que fp32. El export usa forma estatica (`enable_dynamic_shape=False`) y el runner nativo recurre a prefill secuencial para prompts de varios tokens.

Un detalle critico documentado por el autor es la trampa del token BOS: el tokenizador fijado tiene `add_bos_token=False` y `bos_token=None`, pero la configuracion estandar de ExecuTorch declara `get_bos_id: 248045`, que corresponde a `<|im_start|>`, el token con el que ya empiezan todos los prompts renderizados. Un runner que respete ese metadato duplicaria el token y mediria un modelo distinto de forma silenciosa. Por eso el repositorio incluye los `token_ids` junto al texto en `frozen_prompts_confirmatory_v1.jsonl`.

## Capacidades

- Generacion de texto autoregresiva en CPU mediante ExecuTorch y XNNPACK.
- Tool calling con emision en XML, compatible con el parser de OpenGrad (`opengrad_min/parser.py`), que es byte-compatible con `ToolCallParser.parseTaggedXml` de OpenWeights.
- Clasificacion de intencion en llamada a herramienta, clarificacion y no soportado, segun las metricas del contrato de evaluacion (`call_f1`, `clarification_accuracy`, `unsupported_accuracy`).
- Razonamiento matematico: no fiable en la practica; el modelo padre rechaza el 100% de las preguntas zero-shot de GSM8K evaluadas.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Ejecucion en dispositivos moviles y CPU sin GPU, incluyendo target Snapdragon con parches.

## Casos de uso

- Asistente de tool calling en aplicaciones de escritorio: el artefacto 8da4w de 2,89 GiB permite empaquetar un modelo capaz de emitir llamadas a funciones en XML dentro de una aplicacion nativa sin dependencia de GPU, usando el parser de OpenGrad para extraer las llamadas.
- Despliegue en dispositivos moviles Android con Snapdragon: el export incluye parches especificos para este target y el backend XNNPACK esta optimizado para CPU ARM, lo que lo hace adecuado para asistentes embebidos con contexto de hasta 5760 tokens.
- Enrutamiento de intenciones en pipelines de agentes: las metricas de `call_precision`, `call_recall` y `over_call_rate` del contrato de evaluacion apuntan a un uso como clasificador de si procede invocar una herramienta, aunque con una tasa de sobre-invocacion de referencia cercana al 15%.
- Prototipado de agentes multi-paso en entornos con recursos limitados: la ventana de 5760 tokens admite conversaciones multi-turno con historial de herramientas, y el formato ExecuTorch facilita la integracion en runtimes de C++.
- Evaluacion de preservacion de cuantizacion: el repositorio esta disenado como banco de pruebas para medir si la cuantizacion 8da4w conserva el comportamiento del modelo BF16 de referencia, con un scorer que rechaza runs incompletos.
- Servicio de bajo coste en CPU para tareas de extraccion estructurada: la inferencia en CPU con forma estatica permite escalar horizontalmente con instancias sin acelerador, aceptando el coste de throughput del prefill secuencial.

## Benchmarks y rendimiento

El repositorio no publica resultados del artefacto exportado. Lo que si publica son las metricas de referencia del modelo padre en BF16 y los umbrales que el export debe cumplir para considerarse aceptable. El estado es `EXPORTED_PENDING_EVALUATION`.

| Metrica | Referencia BF16 | Requerido |
|---|---:|---:|
| `call_f1` | 0,754839 | ≥ 0,747290 |
| `call_precision` | 0,735849 | ≥ 0,728491 |
| `call_recall` | 0,774834 | ≥ 0,767086 |
| `clarification_accuracy` | 0,765499 | ≥ 0,757844 |
| `unsupported_accuracy` | 0,538631 | ≥ 0,533245 |
| `over_call_rate` | 0,152913 | ≤ 0,162913 |
| `parse_valid_rate` | 1,000000 | ≥ 0,99 |

El conjunto de evaluacion es la particion confirmatoria interna de 1.277 ejemplos, con decodificacion greedy, presupuesto de 512 tokens de completion y ventana de contexto de 5760. No se han publicado resultados de MMLU, HumanEval ni GSM8K para el artefacto exportado. Si se conoce que el modelo padre falla las 1.319 preguntas de GSM8K del conjunto zero-shot.

## Requisitos de hardware

- VRAM: no aplica; el artefacto esta orientado a CPU. El fichero 8da4w ocupa 2,89 GiB en disco y el fp32 8,91 GiB.
- Memoria RAM: se requiere al menos el tamano del artefacto mas el espacio de trabajo del runtime; para 8da4w, un entorno con 4-6 GB de RAM libre es un punto de partida razonable, aunque el autor no publica cifras oficiales.
- GPU: no necesaria. El target es XNNPACK CPU; el export Snapdragon requiere los dos parches incluidos en `integrations/executorch/`.
- Cabe en CPU de consumo y en dispositivos moviles con la version 8da4w. La version fp32 es mas adecuada para servidores.
- Opciones de despliegue: ExecuTorch con backend XNNPACK. No se mencionan vLLM, llama.cpp, Ollama ni TGI; de hecho, el autor advierte que el parser integrado de llama.cpp no reconoce la emision XML de Qwen3.5.
- Latencia y throughput: no disponible. El autor senala que el prefill secuencial con forma estatica hace lento un run completo de 1.277 ejemplos en un solo stream y recomienda particionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| QwenGrad Qwen3.5-2B M1-DPO-v2 ExecuTorch | 2B | 5760 | ExecuTorch `.pte` | Apache 2.0 | Export CPU, sin veredicto de evaluacion, hereda regresion en GSM8K |
| Modelo padre OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2 | 2B | no disponible | safetensors (presumible) | no disponible | Referencia BF16; promocion retirada el 2026-10-22 |
| Export estandar Qwen3.5 en ExecuTorch | 2B | 2048 | ExecuTorch `.pte` | Apache 2.0 | Ruta upstream sin parches, sin cuantizacion 8da4w soportada |

No se dispone de datos de benchmarks comparativos con otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no tiene veredicto de comportamiento: un export exitoso no demuestra que la politica de tool calling del padre se conserve.
- El modelo padre tiene la promocion retirada desde el 2026-10-22 y rechaza las 1.319 preguntas zero-shot de GSM8K del conjunto de evaluacion. Cualquier comportamiento preservado incluye esa regresion.
- La particion confirmatoria es interna, no un benchmark externo intacto.
- El evaluador no mide precision de seleccion de herramienta, validez de argumentos ni validez de esquema; su ausencia en la tabla no equivale a cero.
- La poblacion congelada no contiene ejemplos de tipo ANSWER, por lo que `no_call_accuracy` es estructuralmente 0,0 y la fila ANSWER de cualquier matriz de confusion esta vacia.
- Trampa del token BOS: usar la configuracion estandar de ExecuTorch duplica `<|im_start|>` y mide un modelo distinto. Es obligatorio alimentar `token_ids` o corregir el metadato.
- No se debe puntuar con el parser de herramientas propio del runtime; el de llama.cpp no reconoce la emision XML de Qwen3.5.
- El scorer rechaza runs que no reconcilien exactamente con los prompts enviados; filas faltantes, duplicadas, desconocidas o con error son fallos, no omisiones.
- Rendimiento: forma estatica y prefill secuencial implican throughput bajo en CPU para prompts largos.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo en produccion no esta validada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/QwenGrad-Qwen3.5-2B-M1-DPO-v2-ExecuTorch-CPU
- Modelo padre: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2
- Parches de integracion con ExecuTorch: https://github.com/arrogance231/OpenGrad/tree/master/integrations/executorch
- Documentacion upstream de Qwen3.5 en ExecuTorch: `examples/models/qwen3_5/README.md` (referenciada en la model card)
