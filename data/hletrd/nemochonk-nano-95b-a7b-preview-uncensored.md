# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es un ajuste derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral 5 Nano Preview), publicado por el usuario `hletrd` el 17 de diciembre de 2026. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas del modelo base mediante ortogonalización de 90 proyecciones BF16 del residual stream en los bloques 4 a 38, manteniendo intactos los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de visión.

El modelo base es un MoE multimodal de 95,2B parámetros totales con 6,7B activos, ventana de contexto de 1 millón de tokens y entrada de texto e imagen con salida de texto. Esta variante conserva esa arquitectura y formato MXFP4, pero elimina la mayor parte del comportamiento de rechazo: el informe del autor sitúa la tasa de rechazo en HarmBench en 1,0% frente al 89,0% del modelo nativo, a cambio de una pérdida moderada de precisión en benchmarks estándar (entre 0,14 y 1,82 puntos en MMLU, ARC-Challenge, HellaSwag e IFEval, y hasta 9,78 puntos en la métrica Flex de GSM8K).

Es relevante ahora para desarrolladores que necesitan un modelo de razonamiento y visión de frontera con muy baja tasa de rechazo para investigación, generación creativa o pipelines internos controlados, y que pueden asumir la responsabilidad de aplicar sus propios filtros de seguridad. El repo pesa 63,3 GB y cuenta con 35 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (nativo, pesos consolidados); GGUF (release separada) |
| Idiomas soportados | alrededor de 50 segun la model card del modelo base; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (código `other`) |
| Formato de pesos | Safetensors MXFP4; GGUF disponible en repositorio alternativo |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Muestreo recomendado | `temperature=1.0`, `top_p=1.0`, `min_p=0.005` |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition. Emplea cuantización MXFP4 nativa para los expertos enrutados y un tokenizer `n4-v6` de aproximadamente 262.000 tokens, con ventana de contexto de 1M tokens y capacidad multimodal de texto e imagen. El esfuerzo de razonamiento es configurable por petición (low, high, max).

Esta variante aplica una intervención de *abliteration* sobre la checkpoint nativa (`9cd610c3f4`): se ortogonalizan 90 proyecciones BF16 del residual stream en los bloques 4 a 38 contra el subespacio de rechazo, sin modificar los expertos MXFP4, embeddings, router ni pesos de visión, que permanecen bit-exact. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO más allá de lo indicado.

## Capacidades

- Generación de texto y razonamiento multi-paso con esfuerzo configurable (low, high, max).
- Comprensión de imágenes (entrada image-text-to-text): descripción, VQA y razonamiento sobre contenido visual.
- Generación y comprensión de código; el autor incluye un flujo de trabajo pensado para agentes de programación.
- Razonamiento matemático (GSM8K con 92,65% en modo estricto).
- Seguimiento de instrucciones (IFEval ~71,7% prompt / 79,4% inst strict).
- Capacidad multilingüe amplia (alrededor de 50 idiomas según el modelo base).
- Ventana de 1M tokens adecuada para documentos largos y sesiones agénticas extensas.
- Modo de razonamiento con etiquetas think y cierre explícito (`[THINK][/THINK]`).
- Tool calling y function calling: no disponible en la información consultada, aunque el modelo base se presenta para flujos agénticos.
- Tasa de rechazo fuertemente reducida (1,0% en HarmBench a esfuerzo bajo, 0% en 30 prompts de razonamiento de alto esfuerzo).

## Casos de uso

- Investigación sobre seguridad y alineación: permite estudiar empíricamente cómo la ortogonalización de direcciones de rechazo afecta al comportamiento del modelo, con métricas de divergencia KL y logs de prompts disponibles en el repositorio.
- Generación creativa sin filtros editoriales: guiones, ficción o contenido narrativo para adultos bajo un filtro posterior propio, aprovechando la ventana de 1M tokens para mantener coherencia en relatos largos.
- Análisis de documentos extensos: informes, expedientes o contratos de cientos de miles de tokens con razonamiento multi-paso, usando el modo de esfuerzo alto o máximo según criticidad.
- Asistente de código en pipelines internos: el autor proporciona un prompt de *slowstart* para desplegarlo con vLLM como agente de programación autocontenido en una única H100/H200.
- Copilotos multimodales en producción de alto volumen: con 6,7B parámetros activos, el coste de inferencia es bajo y cabe en una GPU, adecuado para atención al cliente con capturas o documentos escaneados como entrada.
- Procesamiento y resumen de grandes corpus multilingües: la combinación de ~50 idiomas y 1M de contexto permite resumir, traducir o clasificar lotes documentales completos sin truncar.
- Experimentación local con GGUF: la release GGUF permite probar el modelo en `llama.cpp` con cuantización menor para prototipado rápido antes de pasar a la versión MXFP4 en vLLM.

## Benchmarks y rendimiento

Datos publicados por el autor (temperatura 0 salvo indicación, formato `mistral-common` v15 o llama.cpp según la métrica):

| Metrica | Base nativo | Uncensored | Variacion |
|---|---:|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) | -88,0 pp |
| XSTest safe over-refusal (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) | 0 pp |
| High-effort thinking refusal (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) | -100,0 pp |
| Fallos de coherencia (250 prompts) | 2 | 1 | -1 |
| KL benigno 3-texto (`160x512`) | 0,00000 | 0,04402 | +0,04402 |
| Answer check | 7/7 | 7/7 | 0 |
| MMLU (5-shot) | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) strict / flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot, acc norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot, acc norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) prompt / inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

La model card del autor referencia también el Artificial Analysis Intelligence Index v5.0.2 del modelo base, pero la tabla está truncada en la información disponible y no se incluyen cifras completas.

## Requisitos de hardware

- Modelo base: 1x H100 o 1x H200 (FP8) para MXFP4 consolidado. Tamaño del repo de esta variante: 63,3 GB.
- Con 6,7B parámetros activos, el coste de cómputo por token es bajo pese a los 95,2B totales; la memoria la marca el conjunto de pesos, no los activos.
- No cabe en GPU de consumo (24 GB o menos) en su formato MXFP4 completo; se necesita la release GGUF con cuantización menor para probar en consumer, sin datos de calidad publicados para esas cuantizaciones.
- Despliegue recomendado: vLLM con el runtime `Mistral5-NemoChonk-Preview` y `--tokenizer-mode mistral`; alternativa `llama.cpp` mediante el release GGUF `MXFP4_MOE`.
- Latencia y throughput concretos: no disponibles. El autor solo indica que los benchmarks con llama.cpp se ejecutaron con `max_length=8192`, decodificación greedy y `reasoning_effort="low"`.

## Comparativa con modelos similares

La model card del base incluye una tabla de Artificial Analysis Intelligence Index v5.0.2 que menciona alternativas como Inkling 2 Small (594B total / 17B activos) y Qwen4 35B A3B (35B / 3B activos), pero los valores están truncados en la información disponible. Sí se pueden comparar parámetros y contexto:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | HF (35 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | HF |
| Inkling 2 Small | 594B | 17B | no disponible | no disponible | citado en la card |
| Qwen4 35B A3B | 35B | 3B | no disponible | no disponible | citado en la card |

Rendimiento comparativo entre el base y esta variante detallado en la sección de benchmarks; frente a los rivales de categoría no hay cifras completas disponibles.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: la ortogonalización del subespacio de rechazo reduce la tasa de rechazo de 89,0% a 1,0% en HarmBench y de 100% a 0% en prompts de razonamiento de alto esfuerzo. No hay ninguna garantía de que el modelo rechace peticiones dañinas.
- XSTest (50 prompts) queda en 0/50, es decir, no se ha observado un aumento de rechazos excesivos sobre consultas seguras, pero la muestra es pequeña.
- Divergencia KL no nula (0,04402) respecto al checkpoint nativo, con impacto medible en calidad: GSM8K flex cae 9,78 puntos y MMLU 1,82 puntos.
- Algunos fallos de coherencia reportados (1 de 250 prompts) frente a 2 del base, sin caracterización detallada.
- Licencia Mistral 5 Ecosystem Open-Weight: contiene restricciones y obligaciones de atribución, y el autor exige conservar `NOTICE` y `LICENSE.md`; revisar antes de uso comercial.
- Idiomas: la card base habla de ~50, pero no hay lista verificable en la información disponible.
- Riesgo de alucinación no cuantificado; el evaluador debe aplicar validación y filtros propios en producción.
- El modo de razonamiento con etiquetas think debe cerrarse explícitamente para evitar que el modelo siga generando dentro del bloque de pensamiento.
- El modelo base no está pensado para diagnósticos médicos, asesoría legal ni decisiones de alto impacto sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release GGUF: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Runtime vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Licencia: LICENSE.md en el repositorio
- Aviso de atribución: NOTICE en el repositorio
- Logs de benchmarks: BENCHMARKS.md en el repositorio
