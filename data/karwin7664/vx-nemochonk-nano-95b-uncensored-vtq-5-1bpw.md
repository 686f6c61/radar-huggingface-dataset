# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw es una cuantización GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 5,1 bits por peso (5,3173 bpw efectivos, 63,271 GB / 58,926 GiB de núcleo repartidos en 4 shards) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. La publica el usuario karwin7664 y está pensada de forma nativa para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) y Turing (sm_75), mediante el runtime VoltaXceed y la especificación de cuantización VTQ.

El modelo subyacente sigue la arquitectura mistral5: 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo de mezclador), 512 expertos enrutados con 10 activos, dimensión latente de 768, expansión FFN de 4096 y contexto de 1M de tokens. Es multimodal (pipeline image-text-to-text, con sidecar de visión Pixtral en BF16) y soporta decodificación especulativa mediante un sidecar MTP nativo de 3 tokens.

Su relevancia radica en dos puntos: permite ejecutar un modelo híbrido MoE de gran escala en hardware Volta, donde las cuantizaciones FP4 nativas no existen, y ofrece una versión "abliterated" sin alineamiento de rechazo, con lo que cubre casos de uso de investigación que requieren respuestas sin filtros. Es una conversión, no un entrenamiento nuevo: la calidad depende íntegramente del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (mistral5), transformer híbrido con MoE y mezcladores SSM; 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo de mezclador) |
| Parametros totales | 95B nominales segun el nombre del modelo base (recuento no verificado en la informacion proporcionada) |
| Parametros activos | A7B en la nomenclatura del modelo base (7B activos, no verificado) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (bloques de 128 elementos), VTQ_T5 up / VTQ_T5 down a 5,1 bpw; Q8_0 para 323 proyecciones densas; BF16 sin pérdida para ssm_alpha, ssm_beta e indexer DSA; F32 exacto para RMS norms, routers, ssm_conv1d, ssm_a, ssm_dt.bias y wide_res_* |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other, con LICENSE.md incluido) |
| Formato de pesos | GGUF v3 en 4 shards (63,271 GB / 58,926 GiB) + sidecar MTP GGUF (2,01 GiB, 27 tensores) + sidecar de visión Pixtral BF16 GGUF (3,11 GiB, 276 tensores) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura mistral5, un diseño híbrido que combina capas de atención, mezcladores de tipo SSM y capas MoE: de las 40 capas de tronco, 28 son MoE con 512 expertos enrutados y 10 activos, 4 son FFN densas y 8 son únicamente de mezclador. La dimensión latente es 768 y la expansión FFN de expertos es 4096. Incluye MTP (multi-token prediction) para decodificación especulativa de 3 tokens y un índice DSA para selección de contexto de largo alcance. El pipeline es image-text-to-text, con torre de visión Pixtral.

Esta ficha describe una cuantización, no un modelo entrenado desde cero. La conversión parte del modelo en formato OCP MXFP4 y reencodea las 28 capas MoE principales (14.336 expertos enrutados) más una capa MoE MTP (512 expertos) a bloques VTQ 1.0 canónicos de 128 elementos en disposición uniforme, con un SQNR medido de 28,36 dB arriba y 28,36 dB abajo respecto al MXFP4 original. Las 323 proyecciones densas BF16 se cuantizan a Q8_0 con SQNR medio de 45,27 dB y mínimo de 41,07 dB. Los tensores sensibles (alphas y betas de SSM, indexador DSA) se conservan en BF16 y los de norma, enrutadores y parámetros de estado en F32. No hay datos en la información disponible sobre número de tokens, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano, chino y japonés.
- Razonamiento multimodal image-text-to-text mediante el sidecar de visión Pixtral (276 tensores, BF16).
- Razonamiento multi-paso y modo de razonamiento, con plantilla de chat Mistral v15 Reasoning.
- Decodificación especulativa nativa de 3 tokens vía sidecar MTP, con mejora de throughput en hardware compatible.
- Contexto documental de hasta 1M de tokens con selección DSA.
- Capacidades MoE: sólo 10 de 512 expertos activos por token, con menor coste de cómputo que un modelo denso del mismo tamaño.
- Modelo abliterated (sin rechazo), pensado para escenarios que requieren respuestas sin negativas del post-entrenamiento.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre comportamiento de modelos sin alineamiento: la variante abliterated permite estudiar tasas de rechazo, sesgos y robustez sin la capa de seguridad estándar, útil para trabajos de seguridad de IA en entornos controlados.
- Análisis de documentos extensos con contexto de 1M tokens: resúmenes, extracción de entidades y preguntas sobre corpus de investigación archivados en V100 existentes.
- Procesamiento de imágenes con texto en entornos con GPU antiguas: el sidecar Pixtral BF16 añade visión sobre hardware Volta, donde otras cuantizaciones FP4 no son ejecutables.
- Reutilización de infraestructura V100 en centros de investigación: la cuantización VTQ 1.0 aprovecha los Tensor Cores de sm_70 y reduce el material de memoria respecto a BF16.
- Generación de texto multilingüe en inglés, coreano, chino y japonés para prototipos de traducción y análisis de documentos asiáticos.
- Experimentación con decodificación especulativa: el sidecar MTP de 3 tokens permite medir ganancias de latencia y throughput en inferencia MoE.
- Desarrollo y validación de stacks de cuantización: los archivos incluyen manifiesto con SQNR por capa, checksums SHA-256 y registro de tensores, idóneos para reproducibilidad de estudios de cuantización.
- Prototipado de asistentes conversacionales sin filtros de contenido en entornos internos, con supervisión humana por tratarse de un modelo abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos son de verificación de la conversión: SQNR frente a MXFP4 de 28,36 dB (up y down) en las capas MoE, SQNR medio de 45,27 dB y mínimo de 41,07 dB en las proyecciones Q8_0, y la comprobación de 1048 tensores con 0 desconocidos y 0 ausentes mediante `vx inspect`.

## Requisitos de hardware

- VRAM estimada de inferencia: el núcleo ocupa 58,926 GiB, más 2,01 GiB del sidecar MTP y 3,11 GiB del sidecar de visión; con KV cache y overhead de runtime se superan los 60 GiB incluso sin usar vision ni MTP. El tamaño del repo es de 68,8 GB.
- GPU objetivo: NVIDIA Volta (sm_70: Tesla V100 de 16 GB o 32 GB, Titan V) y Turing (sm_75). Los tensores VTQ_T2 a VTQ_T5 sólo los consume VoltaXceed; no son portables a Ampere, Ada, Hopper ni Blackwell.
- En V100 de 16 GB: no cabe en una única GPU; requiere reparto de pesos en varias V100 de 32 GB, o al menos dos V100 de 32 GB si se incluyen los sidecars.
- No cabe en consumer GPU (RTX 4090 de 24 GB, RTX 3090, etc.).
- Opciones de despliegue: VoltaXceed (`vx serve` con el primer shard como punto de entrada); no se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas para otras arquitecturas según la propia model card: MXFP4 nativo en CUDAXceed para Blackwell (sm_120) en el repositorio `karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4`, y formato .fitq portable para Ampere, Ada, Hopper, Blackwell y Metal en los repositorios `karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-*`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Rendimiento |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw | 95B nominales, 7B activos (sin verificar) | 1M | GGUF VTQ 1.0, Volta sm_70 / Turing sm_75 | mistral-5-ecosystem-open-weight-license | Sin benchmarks publicados |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B nominales, 7B activos (modelo base) | 1M | Safetensors MXFP4 (según model card) | no disponible | no disponible |
|BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B nominales, 7B activos | 1M | MXFP4 nativo, Blackwell sm_120 | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-* | 95B nominales, 7B activos | 1M | .fitq portable, Ampere/Ada/Hopper/Blackwell/Metal | no disponible | no disponible |

La comparativa es con variantes del mismo modelo base cuantizadas para otras arquitecturas, ya que no hay referencias a modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el post-entrenamiento de rechazo se ha eliminado; puede generar contenido sensible sin negativas. No se recomienda su uso en producción con usuarios finales sin filtros adicionales.
- Riesgo de alucinación: no disponible en la información proporcionada, pero es una característica esperable en modelos de esta escala; el contexto de 1M tokens agrava la necesidad de verificación factual.
- Sólo se soportan inglés, coreano, chino y japonés; no hay soporte declarado de castellano.
- Portabilidad muy restringida: los tensores VTQ_T2 a VTQ_T5 sólo funcionan con VoltaXceed en sm_70 y sm_75. Otros hardware requieren otras cuantizaciones del mismo modelo.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: las condiciones de uso comercial no están detalladas en la información proporcionada y deben revisarse en el LICENSE.md del repositorio.
- Los recuentos de descargas y likes son 0 y el repositorio se creó y actualizó el 2026-12-25 sin validación de terceros; conviene verificar los checksums SHA-256 antes de su uso.
- La cuantización introduce pérdida medible: 28,36 dB de SQNR en capas MoE y un mínimo de 41,07 dB en proyecciones Q8_0. Impacto en benchmarks no cuantificado.
- El tamaño del modelo (58,9 GiB de núcleo) lo inhabilita para GPU de consumo y para muchas configuraciones de centro de datos; exige V100 de 32 GB en reparto o hardware equivalente.
- El nombre "95B" y "A7B" son nominales y no verificados por el autor de la ficha; no deben derivarse estimaciones de VRAM del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo Mistral de referencia (truncado en la model card): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Pr
- Runtime VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Especificación VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Variante MXFP4 para Blackwell: karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4 (enlace directo no disponible)
- Variantes .fitq portables: karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-* (enlace directo no disponible)
