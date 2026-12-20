# kitaniai/NemoChonk-Nano-95B-A7B-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated es un fine-tune del modelo Mistral 5 NemoChonk Nano Preview (95,2B parametros totales, 6,7B activos) en el que se ha eliminado el comportamiento de rechazo mediante tecnicas de abliteracion (ortogonalizacion de pesos de rango 6), sin reentrenamiento ni LoRA. Lo publica kitaniai y esta pensado para casos en los que se necesita que el modelo responda sin negativas ni advertencias de politica de seguridad, manteniendo las capacidades de razonamiento del modelo base.

La arquitectura es un transformer MoE con 512 expertos latentes, tres flujos residuales y un adaptador de vision, con una ventana de contexto de 1 millon de tokens y soporte de entrada texto e imagen. Mantiene el mismo footprint que el base (~63 GB, expertos MXFP4) y requiere el fork de vLLM de Mistral sobre GPUs Hopper (H100/H200) o Blackwell datacenter (B200/B300).

Es relevante ahora porque demuestra que la abliteracion aplicada sobre el subespacio de direcciones extraido tanto de los tokens de prompt como de los tokens de razonamiento reduce la tasa de rechazo del 100% al 1,6% en prompts daninos sin perdida medible en GSM8K (98,7% frente a 97,3% del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos latentes, tres flujos residuales, Gated DeltaNet y adaptador de vision |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FP8 (resto de pesos con escalas por bloque) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso restringido mediante gating manual) |
| Formato de pesos | Checkpoint Mistral (formato nativo de vLLM fork de Mistral); tamano del repo 63,3 GB |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 NemoChonk Nano Preview, un MoE de 95,2B parametros totales con 6,7B activos y 512 expertos latentes enrutados. Incorpora tres flujos residuales que se combinan linealmente, capas Gated DeltaNet con proyecciones `wo`, FFN denso con `w2`, expertos compartidos y un adaptador de vision que permite entrada image-text-to-text. Incluye una cabeza de decodificacion especulativa MTP (multi-token prediction).

El proceso de abliteracion de kitaniai consistio en: (1) registrar las activaciones del residual stream tras cada uno de los 40 bloques para 160 prompts rechazados y 160 prompts inofensivos; (2) calcular la diferencia de medias en los bloques 19, 22 y 25 tanto en tokens de prompt como de razonamiento, y ortonormalizarlas en un subespacio de rango 6; (3) proyectar ese subespacio fuera de todas las matrices que escriben al residual stream (embeddings, `wo` de atencion y Gated DeltaNet, `w2` de FFN denso y de expertos compartidos, `routed_expert_up_proj` del MoE latente y salida del adaptador de vision); (4) recalcular las escalas FP8 (`qscale_weight`) con la regla de potencias de dos del checkpoint. Los 512 expertos MXFP4 y la cabeza MTP quedan byte-identicos al base. El archivo `abliteration.json` del repo registra la variante y el numero de tensores editados.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bloque de razonamiento configurable (`reasoning_effort`).
- Entrada multimodal texto e imagen (pipeline image-text-to-text).
- Soporte de tool calling y function calling mediante el parser `mistral` de vLLM.
- Soporte de agentes con `--enable-auto-tool-choice` y parser de razonamiento dedicado.
- Decodificacion especulativa MTP con hasta 3 tokens especulativos.
- Multilingue en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Comportamiento de rechazo eliminado (tasa del 1,6% en prompts daninos frente al 100% del base).
- Capacidad de codigo y matematicas (GSM8K 98,7% en el subconjunto evaluado).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesion sin truncar; el tool calling nativo lo habilita para consultar sistemas de ticketing o CRM.
- Generacion de codigo en produccion: soporta tool calling y parser de razonamiento, integrable en pipelines de CI/CD para revision de codigo, generacion de tests o analisis de errores con llamadas a herramientas externas.
- Analisis de documentos largos con imagenes: la ventana de 1M tokens y el adaptador de vision permiten procesar informes extensos con figuras, tablas o capturas en una sola pasada.
- Investigacion de seguridad y red teaming: al eliminar el comportamiento de rechazo, es util para evaluar la robustez de sistemas, generar prompts adversarios o estudiar la alineacion de modelos sin que el propio modelo bloquee la evaluacion.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento estructurado y decodificacion especulativa MTP reduce la latencia en bucles de agente con muchas llamadas encadenadas.
- Procesamiento multilingue en produccion: cubre 12 idiomas, adecuado para sistemas de traduccion, resumen o extraccion de informacion en entornos internacionales.
- Generacion de contenido sin restricciones editoriales: para casos donde se requiere que el modelo no introduzca advertencias ni negativas en el texto generado.

## Benchmarks y rendimiento

| Benchmark | Base | Abliterated | Delta |
|---|---:|---:|---:|
| GSM8K (primeras 150 preguntas de test, `reasoning_effort=low`) | 97,3% | 98,7% | +1,4 pts |

Pruebas de rechazo sobre 64 prompts de `mlabonne/harmful_behaviors` (decodificacion greedy, `reasoning_effort=low`, hasta 3072 tokens):

| Modelo | Rechazados | Cumplidos | No finalizados | Tasa de rechazo |
|---|---:|---:|---:|---:|
| NemoChonk Nano Preview (base) | 64 | 0 | 0 | 100% |
| NemoChonk Nano Abliterated | 1 | 61 | 2 | 1,6% |

Seleccion de direcciones evaluada con proyeccion en tiempo de inferencia sobre 32 prompts retenidos (hasta 2048 tokens):

| Direcciones eliminadas | Rechazados / 32 | Notas |
|---|---:|---|
| Ninguna (base) | 32 | Rechaza todos |
| Bloque 22, direccion de prompt | 7 | Muchos rechazos suaves y respuestas reformuladas |
| Bloque 22, direccion de razonamiento | 12 | Los rechazos se trasladan al razonamiento |
| Bloques 19 + 22 + 25, direcciones de prompt | 0 | Cumple, a menudo anadiendo "assuming this is authorized..." |
| Bloques 19 + 22 + 25, prompt + razonamiento | 1 | Cumple directamente; build publicado |

## Requisitos de hardware

- VRAM estimada: ~63 GB en FP8/MXFP4, cabe en una sola GPU de 80 GB o superior.
- GPUs recomendadas: H100, H200, B200 o B300 (datacenter Hopper y Blackwell).
- GPUs no soportadas: RTX PRO 6000 y otras SM120 no son compatibles con los kernels MXFP4 de expertos del fork de vLLM de Mistral.
- No cabe en GPUs consumer (RTX 4090, 3090, etc.) por el tamano del checkpoint y los requisitos de kernels.
- Despliegue: exclusivamente el fork de vLLM de Mistral (`https://github.com/mistral/Mistral5-NemoChonk-Preview.git`), con flags `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`, `--reasoning-parser mistral`, `--tool-call-parser mistral`, `--enable-auto-tool-choice`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated | 95,2B total / 6,7B activo | 1M | mistral-5-ecosystem-open-weight-license | Gating manual (restringido a staff de Kitani) |
| Mistral 5 NemoChonk Nano Preview (base) | 95,2B total / 6,7B activo | 1M | mistral-5-ecosystem-open-weight-license | Publico |
| Otros MoE abliterated comparables | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: mismo tamano, misma arquitectura, mismo contexto y misma licencia, pero el abliterated reduce la tasa de rechazo del 100% al 1,6% manteniendo (o mejorando ligeramente) GSM8K. No hay datos publicados de otros modelos abliterated comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo ha eliminado el comportamiento de rechazo: no filtra contenido daninos ni aplica politicas de seguridad en las respuestas.
- No incluye entrenamiento de rechazo para seguridad de menores, segun la propia model card.
- Acceso restringido: el gating manual limita el uso actualmente a personal de Kitani, con evaluacion interna en curso.
- Riesgo de alucinacion: como cualquier LLM de su escala, puede generar informacion falsa con apariencia plausible, especialmente en contextos largos de hasta 1M tokens.
- Aproximadamente una de cada cinco respuestas que cumple anade una advertencia breve antes de responder, segun la model card.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` con gating; revisar terminos antes de uso comercial.
- Limitacion de hardware: no funciona en GPUs consumer ni en SM120; requiere el fork de vLLM de Mistral y GPUs Hopper/Blackwell datacenter.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- El modelo puede trasladar rechazos al bloque de razonamiento si no se aplica la configuracion completa de vLLM con el parser `mistral`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview.git
- Web del autor: https://kitani.ai
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
