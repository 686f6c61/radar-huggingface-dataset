# litert-community/Qwen3.5-4B

## Resumen

Qwen3.5-4B en formato LiteRT-LM es la conversión del checkpoint base Qwen/Qwen3.5-4B de Alibaba a `.litertlm`, el formato de inferencia on-device del runtime LiteRT (antiguo TensorFlow Lite) de Google. Lo publica la comunidad `litert-community` y está pensado para ejecutar el modelo en dispositivos de borde (móviles Android, principalmente) sin depender de la nube. El paquete contiene únicamente el decodificador de texto: la torre de visión y las cabezas MTP del checkpoint multimodal original se han eliminado, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`.

El modelo emplea la arquitectura híbrida de Qwen3.5, que combina bloques de atención lineal GatedDeltaNet con bloques de atención completa con compuerta. En esta variante de 4B hay 24 capas de atención lineal y 8 capas de atención completa, de modo que solo estas últimas mantienen caché KV (con un presupuesto de 4096 tokens) mientras las capas lineales llevan un estado recurrente de tamaño constante. El resultado es un consumo de memoria casi plano respecto a la longitud de contexto, lo que resulta especialmente relevante para despliegues en dispositivos con RAM limitada.

La relevancia actual del paquete radica en que ofrece varias recetas de cuantización listas para producción (int8, int4 mixto con blockwise-32 y variantes con composites GPU) verificadas sobre versiones concretas de LiteRT-LM, con licencia Apache 2.0 y más de 13.000 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GatedDeltaNet (atención lineal con regla delta con compuerta) + atención completa con compuerta (24 capas lineales + 8 capas de atención) |
| Parametros totales | 4B (según denominación del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 8 capas de atención; las capas lineales mantienen estado recurrente constante |
| Tipos de cuantizacion | int8 dinámico (linears + embedding), int4 mixto blockwise-32 (linears int4, embedding y lm_head int8), variantes con composites GPU (int4 mixto e int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); runtime `litert-lm` ≥ 0.15 |

## Arquitectura y entrenamiento

Qwen3.5 es la arquitectura híbrida de Alibaba. Los bloques GatedDeltaNet aplican una regla delta con compuerta como mecanismo de atención lineal y llevan por capa una convolución y un estado recurrente de tamaño constante, en lugar de una caché KV que crece con el contexto. Los bloques de atención completa con compuerta son los únicos que almacenan KV, con un presupuesto de 4096 tokens en esta conversión de 4B. La conversión a LiteRT-LM emplea el mismo camino que el paquete hermano Qwen3.5-0.8B (kernel gated-delta de rango ≤4 delegable a GPU) más dos correcciones específicas para el 4B documentadas en las notas de conversión. Los ficheros de noviembre de 2026 son exportaciones del grafo propio de Qwen3.5 de `litert-torch`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. Sí se documenta que el checkpoint upstream es multimodal y que esta conversión descarta la torre de visión y las cabezas MTP, conservando solo el decodificador de texto. La cuantización deja en coma flotante las 48 proyecciones de decaimiento/compuerta de GatedDeltaNet (`in_proj_a` / `in_proj_b`) en las recetas int8 y mixtas con composites, y las convoluciones y la regla delta permanecen en float en todas las recetas.

## Capacidades

- Generación de texto autoregresiva en formato chat, con plantilla de chat actualizada para aceptar la forma de content-parts de LiteRT-LM 0.18.
- Modo de razonamiento con interruptor en la plantilla de chat, canal de razonamiento y metadato `supports_thinking` (etiquetas think gestionadas por el runtime).
- Inferencia on-device en CPU y GPU mediante LiteRT-LM, con delegación a GPU de los kernels gated-delta.
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).
- Visión y audio: no disponibles; la torre de visión del checkpoint original se ha eliminado en esta conversión.
- Tool calling y uso como agente: no documentado en la información proporcionada.

## Casos de uso

- Asistente de chat offline en móvil Android: el modelo se ejecuta con LiteRT-LM en el dispositivo usando la receta int4 mixto con composites GPU (2,70 GB), lo que permite conversaciones multi-turno sin conexión y sin enviar datos a la nube.
- Resumen y extracción de información en el dispositivo: el presupuesto de 4096 tokens de KV en las 8 capas de atención, combinado con el estado recurrente constante de las 24 capas lineales, permite procesar documentos de longitud moderada con un consumo de memoria casi plano.
- Clasificación y enrutado de texto en pipelines de borde: la receta int8 (4,42 GB) recomendada para CPU ofrece una opción de despliegue sin GPU para tareas de etiquetado o moderación local.
- Razonamiento asistido con modo thinking: el interruptor de razonamiento en la plantilla de chat permite activar el canal de razonamiento para tareas de matemáticas o lógica en aplicaciones de productividad móvil.
- Prototipado de aplicaciones LiteRT: los ficheros están verificados sobre versiones concretas del runtime (0.15.0 a 0.20.0) y sirven como referencia reproducible para integrar modelos Qwen3.5 en apps Android mediante `com.google.ai.edge.litert:litert`.
- Evaluación de arquitecturas híbridas en hardware de borde: el paquete permite medir el comportamiento real de GatedDeltaNet frente a atención completa en dispositivos como Galaxy S26 o Pixel 11 Pro, con kernel delegable a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta verificaciones de corrección y compatibilidad del runtime: la conversión con `litert_torch.convert` coincidió con el original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05), y se registra un problema conocido de repetición de dos líneas tras superar los 400 tokens en la receta int8 cuando se ejecuta en GPU.

## Requisitos de hardware

- VRAM/RAM según receta: int4 mixto con composites GPU 2,70 GB (v0200) o 2,71 GB (v0190); int4 mixto sin composites 2,75 GB; int8 con composites GPU 4,35 GB (v0200) o 4,37 GB (v0190); int8 CPU 4,42 GB.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el destino principal son SoC móviles con backend GPU de LiteRT-LM (verificado en Galaxy S26 y Pixel 11 Pro).
- Cabe en GPU de consumo: no disponible como dato explícito; el tamaño de las recetas int4 (≈2,7 GB) es compatible con GPUs de consumo de 8 GB o más, aunque no hay verificación publicada en la información proporcionada.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.15.0 a 0.20.0 según fichero), con backend CPU o GPU; integración Android mediante `com.google.ai.edge.litert:litert`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (LiteRT-LM) | 4B | 4096 tokens KV (8 capas de atención) | `.litertlm` / LiteRT-LM ≥ 0.15 | Apache 2.0 | Hugging Face (litert-community) |
| Qwen3.5-0.8B (LiteRT-LM) | 0.8B | no disponible | `.litertlm` / LiteRT-LM | Apache 2.0 | Hugging Face (litert-community) |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | safetensors / transformers | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a estos tres modelos porque son los únicos mencionados en la información proporcionada. El paquete LiteRT-LM de 4B conserva la licencia Apache 2.0 del original, pero restringe su uso al runtime LiteRT-LM y elimina las capacidades multimodales del checkpoint upstream.

## Limitaciones y advertencias

- Solo decodificador de texto: la torre de visión y las cabezas MTP del checkpoint original se han eliminado; no hay capacidades multimodales.
- Presupuesto de contexto de 4096 tokens en las capas de atención completa; las capas lineales no amplían el contexto efectivo más allá de ese límite.
- Problema conocido de corrección: en GPU, la receta int8 repite dos líneas tras la respuesta cuando la generación supera los 400 tokens (por ejemplo, en la prueba de 36 × 25); la receta int8 GPU v0190 no se probó en Galaxy S26.
- En un Pixel 11 Pro, la creación del motor GPU con `Qwen3.5-4B_mixed_int4.litertlm` abortó con la CLI Android de LiteRT-LM v0.19.0.
- Dependencia estricta de versión del runtime: cada fichero está verificado para un rango concreto de LiteRT-LM (0.15.0 a 0.20.0); usar una versión distinta puede romper la carga.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card sobre evaluación de sesgos ni tasas de alucinación.
- Licencia Apache 2.0 permite uso comercial, pero el formato `.litertlm` limita el despliegue al ecosistema LiteRT-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete hermano Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Organización litert-community: https://huggingface.co/litert-community
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medición de LiteRT 2.2.0 en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
