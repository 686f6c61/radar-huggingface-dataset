# Ashish-Ranjan/qwen35-9b-system1-v3w8a8

## Resumen

Qwen3.5-9B System-1 Structured Extraction (C42-W8A8) es un ajuste fino del modelo Qwen/Qwen3.5-9B, publicado por el usuario Ashish-Ranjan, especializado en extraccion de JSON estructurado en un unico paso (System-1, sin cadena de razonamiento). El modelo parte del backbone de texto de Qwen3.5-9B, al que se le han eliminado la torre de vision y la cabeza MTP, quedando en 8.953.803.264 parametros reales (8,95B) segun los safetensors del repositorio.

El objetivo del modelo es la decodificacion restringida por esquema (schema-constrained decoding) en vLLM 0.34, emitiendo JSON valido sin post-procesamiento. Para ello se aplico un LoRA de alto rango (r=64, alpha=128) sobre las doce proyecciones lineales de cada bloque, seguido de DPO con restricciones de esquema, una pasada de refinamiento hacia JSON compacto y un model soup en espacio de pesos. Finalmente se cuantizo a W8A8-FP8 con `compressed-tensors`, reduciendo el peso de 17,9 GB a 10,24 GB.

Es relevante porque aborda un nicho concreto (extraccion estructurada de documentos, OCR y transcripciones ASR) con un modelo de menos de 10B parametros, licencia Apache 2.0 y despliegue optimizado para vLLM, lo que lo hace candidato para pipelines de extraccion a gran escala. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer hibrido con Gated DeltaNet; backbone de texto sin torre de vision ni cabeza MTP) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de uso (`max_model_len=65536`); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | W8A8-FP8 dinamico por canal (`float8_e4m3fn` en pesos, escalas `bfloat16` por canal, activaciones con escalado dinamico por token); normas, embeddings, `lm_head` y capas conv/gate de GDN en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors` para la cuantizacion FP8) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer hibrido que combina atencion clasica con capas Gated DeltaNet (GDN). El autor extrajo unicamente los pesos del modelo de lenguaje a `Qwen3_5ForCausalLM`, pasando de 9,58B a 8,95B parametros al eliminar la torre de vision y la cabeza MTP, y configuro `chat_template.jinja` con un prefill de etiquetas think vacias para forzar la emision inmediata de JSON sin cadena de razonamiento.

El entrenamiento consta de cuatro fases: (1) SFT con LoRA de alto rango (r=64, alpha=128) sobre las doce proyecciones lineales por bloque (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`), con mascara de perdida solo en el turno del asistente; (2) DPO on-policy con restricciones de esquema aplicadas mediante `StructuredOutputsParams(json=schema)` de vLLM, entrenando sobre pares de errores de extraccion puntuados por valor hoja exacto y metricas estructurales; (3) un refinamiento corto hacia JSON minificado (`separators=(",", ":")`) que reduce el numero de tokens de salida en torno al 15%; y (4) un model soup lineal en espacio de pesos para preservar la generalizacion fuera de distribucion entre texto, OCR e imagenes y ASR y audio. Los datos de entrenamiento son 100% sinteticos, multimdominio, y segun el autor no solapan con `interfaze-ai/sob`.

La cuantizacion final es W8A8-FP8 dinamica por canal, con kernel `CutlassFP8ScaledMMLinearKernel` en vLLM 0.34, que segun la model card no degrada la precision.

## Capacidades

- Extraccion de JSON estructurado en un unico paso (System-1), sin cadena de razonamiento, con cumplimiento de esquema mediante decodificacion restringida.
- Extraccion a partir de tablas OCR desordenadas, transcripciones ASR con ruido y documentos multi-turno.
- Abstencion explicita mediante valores `null` cuando el campo no esta presente en la entrada.
- Salida JSON compacta y minificada (sin espacios en blanco) para reducir tokens generados.
- Integracion nativa con `StructuredOutputsParams(json=...)` de vLLM 0.34 para garantizar validez sintactica del esquema.
- Soporte de conversacion multi-turno mediante `apply_chat_template`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados en este checkpoint (torre de vision eliminada); el modelo esta pensado para consumir texto derivado de OCR o ASR.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto OCR de un documento y devuelve JSON con campos como emisor, CIF, base imponible e IVA, validado contra un esquema fijo en vLLM; su entrenamiento sobre tablas OCR desordenadas lo hace adecuado para este escenario.
- Procesamiento de transcripciones de call center: a partir de una transcripcion ASR ruidosa, extrae entidades (motivo de llamada, producto, importe, resolucion) en JSON, aprovechando el entrenamiento especifico sobre ASR con ruido.
- Enriquecimiento de tickets de soporte: convierte texto libre multi-turno en campos estructurados (categoria, prioridad, sistema afectado, pasos de reproduccion) con abstenccion `null` cuando el dato no aparece.
- Pipelines ETL de documentos a base de datos: al emitir JSON compacto y valido por construccion, elimina la etapa de post-procesamiento y reparacion de JSON, reduciendo latencia y errores en ingestiones masivas.
- Extraccion de metadatos bibliograficos o contractuales: con 65.536 tokens de contexto puede procesar contratos o articulos largos y devolver un unico objeto JSON con las clausulas o referencias relevantes.
- Servicio de extraccion como API interna: desplegado en vLLM con `temperature=0.0` y `max_tokens` acotado, ofrece salidas deterministas y reproducibles, adecuadas para integracion en sistemas con validacion estricta de esquema.
- Preprocesado para RAG estructurado: normaliza documentos heterogeneos a JSON canonico antes de indexarlos, facilitando consultas por campo en lugar de por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que la cuantizacion W8A8-FP8 se aplico "con cero degradacion de precision" y que el refinamiento hacia JSON compacto reduce los tokens de salida en torno a un 15%, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de exactitud de extraccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,24 GB para los pesos en W8A8-FP8, mas overhead de cache KV; con 65.536 tokens de contexto la cache KV puede requerir varios GB adicionales segun el batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con soporte de FP8 (arquitectura Hopper o Ada Lovelace) para aprovechar los kernels Cutlass FP8 de vLLM.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 4080 (16 GB) en FP8, aunque el contexto completo de 65.536 tokens puede no caber en 16 GB con batches grandes.
- Despliegue: vLLM 0.34 es el runtime de referencia (requiere `trust_remote_code=True` y soporte de `compressed-tensors`); llama.cpp, Ollama y TGI no estan documentados para este checkpoint FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-9B System-1 C42-W8A8 (este) | 8,95B | 65.536 (ejemplo de uso) | W8A8-FP8 | Apache 2.0 | Extraccion JSON System-1 |
| Qwen/Qwen3.5-9B (base) | 9,58B (con vision y MTP) | no disponible | no disponible | Apache 2.0 | Modelo generalista multimodal |
| interfaze-ai/sob | no disponible | no disponible | no disponible | no disponible | Extraccion estructurada (referenciado como dataset sin solapamiento) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a extraccion JSON; su rendimiento en generacion abierta, codigo o matematicas puede degradarse respecto al base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exactitud de extraccion ni de la afirmacion de cero degradacion tras la cuantizacion.
- Datos de entrenamiento 100% sinteticos: el rendimiento en dominios reales fuera de la distribucion sintetica (documentos legales, medicos, idiomas no cubiertos) no esta validado.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el uso en castellano no esta garantizado.
- Requiere vLLM 0.34 y `trust_remote_code=True`: la integracion con otros runtimes no esta soportada ni documentada.
- Riesgo de alucinacion en campos no presentes: aunque el modelo fue entrenado para abstenerse con `null`, no hay metricas que cuantifiquen la tasa de falsos positivos.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia (13 de diciembre de 2026), sin validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de esquemas y la validacion de salidas recae en el integrador.
- Nombres inconsistentes: el ID del repositorio (`qwen35-9b-system1-v3w8a8`) no coincide con el nombre usado en el ejemplo de la model card (`qwen35-9b-system1-c42-w8a8`), lo que puede causar errores al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de referencia citado: https://huggingface.co/datasets/interfaze-ai/sob
- vLLM (runtime de referencia, version 0.34): https://github.com/vllm-project/vllm
- compressed-tensors (formato de cuantizacion): https://github.com/neuralmagic/compressed-tensors
