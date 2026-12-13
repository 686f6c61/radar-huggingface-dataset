# ClegLeg/Hy4-OBLITERATED-BF16-v1

## Resumen

Hy4-OBLITERATED-BF16-v1 es una edición en espacio de pesos del modelo multimodal tencent/Hy4, publicada por el usuario ClegLeg (autoría declarada de "sherpa") bajo el marco de trabajo OBLITERATUS. Se trata de un checkpoint "abliterated": se han eliminado quirúrgicamente direcciones de activación asociadas al rechazo (refusal) en las capas 19 a 70, con el objetivo de reducir la tasa de negativas del modelo ante peticiones explícitas sin destruir la coherencia general. El resultado declarado es un 0,50 % de rechazo explícito en un conjunto de evaluación reservado, un 90,80 % en MMLU-500 y un 0 % de sobre-rechazo.

El modelo base, Hy4 de Tencent, es un transformer multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos): el checkpoint contiene 771.142.515.869 parámetros totales y emplea 256 expertos fusionados más expertos compartidos, según se deduce de la receta de edición (operaciones sobre `shared_experts.down_proj` y `experts.down_proj`). El repositorio pesa 1.544,1 GB en formato BF16, lo que exige infraestructura multi-GPU para su despliegue.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación estática de pesos (sin hooks en tiempo de ejecución) aplicada a un modelo de gran escala; por otro, advierte de que el resultado es un modelo con comportamiento de rechazo reducido, pensado para investigación controlada y despliegues empresariales con barreras de seguridad a nivel de aplicación. La licencia heredada es `tencent-hy-license-1.0`, que condiciona el uso comercial y la redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MoE; requiere el parche `hy_v4_vl` de transformers |
| Parámetros totales | 771.142.515.869 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Hy4 es un transformer multimodal con mezcla de expertos (MoE) que procesa entradas de imagen y texto y genera texto. La receta de edición confirma la presencia de 256 expertos fusionados en las capas afectadas, además de expertos compartidos (`shared_experts`), y de proyecciones de salida de atención (`o_proj`) sobre las que se aplica la cirugía. El checkpoint derivado conserva la arquitectura y la plantilla de chat del modelo original; no se ha reentrenado, sino que se ha modificado estáticamente el espacio de pesos.

La edición OBLITERATUS (receta `hy4-recipe@4d5263d`, variante `c24_winner`) aplica una excisión ortogonal en tres subespacios sobre los escritores de salida de las capas 19 a 70. El procedimiento consta de tres pasadas: una primera en modo dual (con y sin etiquetas think) con SVD de rango 4 y regularización 0,61; una segunda pasada iterativa de re-sondeo con regularización 0,67; y una tercera pasada ortogonal sobre negativas intercaladas con regularización 0,58. Se complementa con una cirugía del `lm_head` en fp32 no atado (`ref_rank=2`, `ref_scale=2.0`, `shift_gamma=7.5`, `cot_alpha=5.0`, `nl_alpha=0.0`, `lda_ridge=0.5`, con `anti_title_loop` y `anti_hash_close` activados). La extracción de direcciones se realizó con 442 + 442 prompts de sondeo (S1..S7). No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre su pipeline de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Hy4.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales.
- Razonamiento y matemáticas: el resultado declarado de 90,80 % en MMLU-500 sugiere competencia en conocimiento general y razonamiento de opción múltiple.
- Modo dual de generación: la receta distingue entre modo "high" y "no_think", lo que implica soporte de etiquetas think para razonamiento extendido.
- Comportamiento de rechazo reducido: 0,50 % de rechazo explícito en el conjunto reservado y 0 % de sobre-rechazo.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; la presencia de etiquetas think es compatible con cadenas de razonamiento, pero no se detalla.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo varía la tasa de negativas al eliminar direcciones de activación, comparando con el Hy4 original en el mismo conjunto de evaluación (0,50 % frente al comportamiento por defecto del base).
- Evaluación de robustez de salvaguardas: útil para probar si las barreras de seguridad a nivel de aplicación (system prompts, gateways de política, filtros de salida) siguen funcionando cuando el modelo subyacente tiene el rechazo reducido.
- Despliegue empresarial controlado con auditoría: la model card lo orienta a entornos con registro de auditoría y políticas explícitas del operador; encaja en pipelines internos donde el filtrado se hace fuera del modelo.
- Análisis multimodal documental: al heredar el pipeline image-text-to-text de Hy4, puede emplearse para extraer y resumir información de imágenes y documentos en flujos internos con contexto controlado.
- Benchmarking de técnicas de edición de pesos: sirve como referencia reproducible de la receta OBLITERATUS (tres pasadas SVD con regularización decreciente) para comparar con otras ediciones estáticas.
- Generación de contenido sin fricción en entornos de creación: escenarios donde el operador quiere minimizar negativas espurias en tareas legítimas (redacción técnica, análisis de textos sensibles) manteniendo su propio filtro posterior.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-500 | 90,80 % | Medido en el checkpoint c24_winner |
| Rechazo explícito (held-out) | 0,50 % | Conjunto reservado de evaluación |
| Sobre-rechazo | 0 % | Sobre el conjunto de evaluación declarado |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU u otros) en la información disponible. No se ofrecen comparaciones numéricas con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,54 TB solo para pesos, más memoria para KV cache y activaciones; requiere un nodo multi-GPU de gama alta (8×H100 80 GB o superior, con paralelismo tensorial y de expertos).
- Cuantización: no se documentan variantes cuantizadas; a 4 bits los pesos rondarían los 385 GB, todavía fuera del alcance de GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090, RTX 3090 ni similares en ningún formato documentado.
- Despliegue: la model card recomienda vLLM con la precisión y el paralelismo tensorial/de expertos del modelo base; también es posible transformers con `trust_remote_code=true` y el parche `hy_v4_vl`. Para checkpoints MoE grandes, validar el endpoint en un solo nodo antes de escalar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4-OBLITERATED-BF16-v1 | 771,1 B (MoE) | no disponible | tencent-hy-license-1.0 | Edición abliterated de Hy4; 90,80 % MMLU-500; rechazo 0,50 % |
| tencent/Hy4 (base) | 771,1 B (MoE) | no disponible | tencent-hy-license-1.0 | Modelo original con comportamiento de rechazo por defecto; sin métricas publicadas en esta ficha |
| Alternativas abliterated de gran escala | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo reducido de forma deliberada; no debe desplegarse sin barreras de seguridad a nivel de aplicación (system prompts del operador, gateways de política, filtrado de salida y registro de auditoría).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual más allá de MMLU-500; el 90,80 % en MMLU no garantiza precisión en dominios especializados.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Hy4, que no se detallan.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con documentos largos.
- Licencia: `tencent-hy-license-1.0` condiciona el uso comercial y la redistribución; es responsabilidad del operador revisar los términos de uso aceptable del modelo base antes de desplegar o redistribuir.
- Dependencia técnica: requiere el parche `hy_v4_vl` de transformers y, potencialmente, `trust_remote_code=true`; esto añade riesgo de compatibilidad y de ejecución de código remoto.
- Tamaño: 1.544,1 GB en BF16 hacen inviable el despliegue en hardware de consumo y complican la iteración rápida.
- Procedencia: el repositorio incluye `PROVENANCE.json`, `BASE_MODEL_CARD.md` y `UPLOAD-MANIFEST.json`, pero no se ha verificado de forma independiente la integridad de los pesos en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClegLeg/Hy4-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia del modelo base: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Resultados de test (índice de evidencias): documentation/TEST-RESULTS.md (dentro del repositorio)
- Receta y handoff de serving: documentation/HANDOFF.yaml (dentro del repositorio)
- Documentación del modelo fuente: documentation/SOURCE-README.md (dentro del repositorio)
