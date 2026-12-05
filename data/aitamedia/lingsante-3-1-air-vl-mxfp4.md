# aitamedia/LingSante-3.1-air-VL-MXFP4

## Resumen

LingSante-3.1-air-VL-MXFP4 es una cuantización comunitaria en MXFP4 (8 bits) del modelo multimodal LingSante-3.1-air-VL, desarrollado originalmente por inclusionAI. El modelo base es un transformer MoE con capacidades de visión y lenguaje (pipeline image-text-to-text), orientado a tareas conversacionales que combinan imagen y texto. Esta ficha documenta concretamente el artefacto publicado por el usuario aitamedia en Hugging Face.

Es importante señalar que el propio autor ha marcado este repositorio como obsoleto y defectuoso. Según la model card, se trata de una recuantización local hecha a partir de la versión FP8 (no del BF16 original), lo que produce una doble cuantización con pesos verificablemente incorrectos. El autor recomienda usar el paquete oficial inclusionAI/LingSante-3.1-air-VL-MXFP4 en su lugar.

Por tanto, esta ficha tiene valor principalmente como referencia técnica del artefacto y de los fallos detectados, no como recomendación de uso en producción. El modelo base cuenta con 64.450.477.776 parámetros totales según los safetensors publicados, un peso en repositorio de 69,6 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE con torre de visión, según tag del repositorio) |
| Parametros totales | 64.450.477.776 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8 bits, formato fp8/mxfp4); mezcla inconsistente con capas densas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (35 shards `model-fp4-*.safetensors`), custom_code |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia bailing_moe_v3_vl, una arquitectura Mixture-of-Experts con módulo de visión para entrada image-text-to-text. El repositorio documentado aquí no es un entrenamiento nuevo, sino una recuantización: según el autor, se generó a partir de la release FP8 del modelo base, no del BF16, lo que provoca acumulación de error por doble cuantización.

Los detalles concretos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card del pack cuantizado documenta únicamente defectos de conversión: 35 shards frente a los 50 del layout oficial MXFP4, tensores del puente de visión renombrados (`linear_proj.linear_fc1/.linear_fc2` en lugar de `linear_proj.0/.2`), capas densas 0–1 con `mlp.gate_proj` en BF16 mientras el resto del stack denso está en FP8, escalas de expertos en F8_E8M0 en lugar de F32, y `routed_experts_source_quant_method` como `fp8_block_128x128` frente a `bf16_direct` del release oficial. El autor señala además que `model.norm.weight` difiere en sus 1280 valores respecto al pack oficial pese a ser BF16 en ambos.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (según pipeline declarado).
- Conversación multi-turno (tag conversational).
- Capacidades de visión integradas mediante torre de visión y puente de proyección.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

Advertencia: según el autor, con este pack el modelo produce salidas fluidas pero semánticamente incorrectas, por lo que ninguna de estas capacidades es fiable en este artefacto.

## Casos de uso

- Evaluación de pipelines de cuantización: este repositorio sirve como caso de estudio de cómo la recuantización desde FP8 degrada los pesos y cómo detectarlo comparando hashes y layouts frente al release oficial.
- Pruebas de compatibilidad de cargadores: útil para validar parches de código en SGLang o vLLM que manejen nombres de tensores alternativos (`linear_proj.linear_fc1` frente a `linear_proj.0`).
- Verificación de integridad de artefactos: permite construir herramientas que comparen `model.norm.weight` u otros tensores contra el pack oficial para detectar dobles cuantizaciones.
- Docencia sobre formatos de cuantización: ilustra las diferencias entre MXFP4 oficial, FP8 block 128x128 y BF16 direct, y el impacto de mezclar precisiones.
- Análisis forense de modelos publicados: ejemplo de auditoría de un repo de terceros antes de desplegarlo.
- Referencia negativa en benchmarks internos: útil para contrastar que un motor de inferencia detecta y rechaza pesos corruptos en lugar de servir resultados erróneos.

No se recomienda su uso para atención al cliente, generación de código, análisis de documentos ni ninguna tarea de producción, dado que el propio autor lo declara inservible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta observaciones cualitativas: en vLLM con este pack, operaciones aritméticas simples fallan, las respuestas no son deterministas entre peticiones greedy idénticas y las generaciones largas colapsan en fragmentos repetitivos. El pack oficial, con el mismo motor y ajustes, produce resultados correctos (por ejemplo, 15+27=42 y 17×23=391) y sirve en SGLang a 20–40 tok/s.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 69,6 GB en safetensors; en MXFP4 se necesita aproximadamente esa cifra más overhead de activaciones y caché KV, por lo que se recomienda al menos 80 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU para el modelo completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB sin offloading a CPU o sharding multi-dispositivo.
- Opciones de despliegue: el autor probó vLLM (con resultados incorrectos) y menciona SGLang para el pack oficial; este artefacto requiere un parche de código para cargarse en SGLang por el renombrado de tensores.
- Latencia y throughput: no disponible para este pack; el pack oficial reporta 20–40 tok/s en SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| aitamedia/LingSante-3.1-air-VL-MXFP4 (este) | 64,45 B | no disponible | MXFP4 defectuoso (35 shards) | MIT | Obsoleto, no usar |
| inclusionAI/LingSante-3.1-air-VL-MXFP4 | no disponible (≈65 GB, 50 shards) | no disponible | MXFP4 oficial | MIT | Recomendado por el autor |
| inclusionAI/LingSante-3.1-air-VL (BF16) | no disponible | no disponible | BF16 | MIT | Modelo base original |

No se dispone de datos de rendimiento comparativo entre estos artefactos más allá de las observaciones cualitativas del autor.

## Limitaciones y advertencias

- Repositorio marcado como DEPRECATED por el propio autor: la cuantización es defectuosa y el repositorio será eliminado.
- Doble cuantización: al partirse de FP8 en lugar de BF16, el error se acumula y los pesos son mediblemente incorrectos.
- Layout incompatible con SGLang: tensores del puente de visión renombrados y capas densas con precisión mixta que rompen la ruta fusionada `gate_up_proj`.
- Salidas semánticamente erróneas: fallos aritméticos, no determinismo en greedy y colapso repetitivo en generaciones largas.
- Riesgo alto de alucinación y de resultados no reproducibles en producción.
- Licencia MIT en el artefacto, pero conviene verificar la licencia y condiciones del modelo base inclusionAI antes de cualquier uso comercial.
- Idiomas y longitud de contexto no documentados en la información disponible.
- No depender de este artefacto en ningún pipeline: la corrección recomendada es migrar al pack oficial.

## Enlaces

- Repositorio de este artefacto: https://huggingface.co/aitamedia/LingSante-3.1-air-VL-MXFP4
- Pack oficial recomendado: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL-MXFP4
- Modelo base: inclusionAI/LingSante-3.1-air-VL (referenciado en la model card; URL directa no proporcionada en la información disponible)
- Papers, blogs, repos o demos adicionales: no disponible en la información proporcionada.
