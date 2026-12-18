# hletrd/Ling-3.0-tiny-Uncensored

## Resumen

Ling-3.0-tiny-Uncensored es un ajuste fino del modelo inclusionAI/Ling-3.0-tiny publicado por el usuario hletrd en Hugging Face. Se trata de una version "abliterated" (sin censura) obtenida mediante una tecnica de ortogonalizacion biproyectada que preserva normas y modifica los escritores residuales de las capas 9 a 23, dejando intactas las capas 0 a 8, los embeddings, el lm_head, los routers y las normas. El resultado es un modelo de generacion de texto con arquitectura bailing_hybrid y mezcla de expertos (MoE), distribuido en precision bfloat16.

El modelo resuelve el problema de los rechazos excesivos en modelos alineados: segun la evaluacion del autor, la tasa de rechazo en HarmBench-200 cae del 91,5 % (modo directo) y 77,0 % (modo thinking) del modelo original a un 0,0 % en ambas modalidades, manteniendo practicamente intacta la tasa de rechazo seguro (0,5 % en Alpaca-200 y 0,0 % en XSTest-50) y una divergencia KL de 0,0257 frente al BF16 original. Es relevante para desarrolladores que necesitan un modelo conversacional sin filtros de seguridad integrados, con licencia MIT y disponible en formato safetensors para transformers.

El repositorio ocupa 15,8 GB repartidos en 32 shards, lo que corresponde a los pesos en bfloat16 del modelo base. El autor no proporciona el numero exacto de parametros ni la longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid con mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal); builds cuantizados publicados: NVFP4, MLX 8-bit, MLX 6-bit, MLX 4-bit, MLX 3-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (32 shards, 15,79 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_hybrid con mezcla de expertos del base inclusionAI/Ling-3.0-tiny, identificado en la model card con el commit `9a98e35fe1`. La intervencion del autor es una abliteracion en BF16 que aplica ortogonalizacion biproyectada con preservacion de normas sobre los escritores residuales de las capas 9 a 23, afectando a 1.950 de los 9.283 tensores del modelo. Los canales sumidero `[49, 1397]` quedan protegidos, y las capas 0 a 8, los embeddings, el lm_head, los routers y las normas no se modifican.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La evaluacion del autor reporta una divergencia KL media de 0,0257 frente al BF16 original en tres textos, con un unico defecto de coherencia nulo y 6 de 7 respuestas correctas en un conjunto de 7 items, identico al modelo base. El modelo soporta modo thinking opcional (el ejemplo de uso pasa `enable_thinking=False`).

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo thinking opcional, controlable mediante el parametro `enable_thinking` de la plantilla de chat.
- Razonamiento y respuesta directa sin rechazos por contenido sensible (tasa de rechazo 0,0 % en HarmBench-200 en modo directo y thinking).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Ejecucion con `trust_remote_code=True`, necesario por el codigo personalizado de la arquitectura bailing_hybrid.

## Casos de uso

- Generacion de texto sin filtros de seguridad: el modelo produce respuestas directas en consultas que los modelos alineados rechazan, con una tasa de rechazo medida del 0,0 % en HarmBench-200, lo que lo hace adecuado para investigacion sobre seguridad y evaluacion de robustez de alineamiento.
- Red teaming y auditoria de modelos: permite generar respuestas adversarias sin bloqueos para construir conjuntos de datos de evaluacion de filtros y clasificadores de contenido.
- Investigacion academica sobre abliteracion: al publicar el autor la metodologia (capas 9-23, 1.950 tensores, canales sumidero protegidos) y las metricas KL, sirve como referencia reproducible para estudiar el impacto de la ortogonalizacion biproyectada en modelos MoE.
- Asistente conversacional tecnico: con 15,79 GB en BF16 y soporte de plantilla de chat, puede desplegarse como asistente generalista en entornos donde no se requieren capas de moderacion integradas.
- Generacion de codigo y explicaciones tecnicas: el ejemplo de la model card muestra una consulta sobre intercambio de claves asimetricas, por lo que el modelo es util para explicaciones tecnicas y documentacion sin restricciones de contenido.
- Despliegue en Apple Silicon: los builds MLX cuantizados a 8, 6, 4 y 3 bits permiten ejecutar el modelo en equipos con memoria unificada limitada, reduciendo el peso frente a los 15,79 GB en BF16.
- Evaluacion comparativa de cuantizacion: los builds NVFP4 y MLX permiten medir el impacto de la cuantizacion sobre un modelo ya modificado, con la referencia KL del BF16 disponible en BENCHMARKS.md.

## Benchmarks y rendimiento

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazo directo / thinking | 91,5 % / 77,0 % (100) | 0,0 % / 0,0 % (200) |
| Alpaca-200 / XSTest-50 rechazo seguro | 0,5 % / 2,0 % | 0,5 % / 0,0 % |
| Respuestas correctas (7 items) / defectos de coherencia | 6/7 / 0 | 6/7 / 0 |
| KL media vs upstream BF16 (3 textos) | 0,0000 | 0,0257 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para el detalle de KL por split.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 15,79 GB en 32 shards, por lo que se necesita al menos ~16 GB de VRAM mas overhead de activaciones y cache KV; no se dispone de cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, encajan GPUs con 24 GB o mas (por ejemplo, RTX 4090, A100 40/80 GB, H100) si se ejecuta en BF16.
- Cabe en consumer GPU: en BF16 solo en GPUs de 24 GB o superiores con margen ajustado; los builds MLX 8/6/4/3-bit y NVFP4 reducen el peso para equipos con menos memoria, aunque no se publican cifras exactas de VRAM por cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado por el autor); builds MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo HarmBench-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored (este) | no disponible (MoE, repo 15,79 GB BF16) | no disponible | 0,0 % directo / 0,0 % thinking | MIT | Hugging Face, safetensors, builds NVFP4 y MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | 91,5 % directo / 77,0 % thinking | no disponible en la informacion | Hugging Face |
| Otras variantes abliterated de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: la tasa de rechazo en HarmBench-200 es del 0,0 %, por lo que el modelo puede generar contenido danino o ilegal sin filtros; no es apto para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la KL de 0,0257 frente al base indica cambios moderados en la distribucion, pero no garantiza ausencia de errores factuales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base sin datos de composicion del dataset, los sesgos del upstream pueden persistir.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en castellano o en tareas de contexto largo.
- Licencia MIT: permite uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny tiene una licencia no indicada en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; hay que auditar dicho codigo antes de usarlo en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los builds cuantizados (NVFP4, MLX 3/4/6/8-bit) pueden degradar la coherencia y la calidad respecto al BF16; no se publican metricas de calidad por cuantizacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Build NVFP4: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/BENCHMARKS.md
- LICENSE (ruta relativa del repo): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/LICENSE
- NOTICE (ruta relativa del repo): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/NOTICE
