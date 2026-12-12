# HyperFX/qwen3.5-9b-heretic

## Resumen

HyperFX/qwen3.5-9b-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen3.5-9B desarrollado por Alibaba Qwen. El autor, HyperFX, ha aplicado la herramienta Heretic v2.1.0 para eliminar la mayor parte del comportamiento de rechazo del modelo original mediante una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 0 a 30. El resultado es un modelo que conserva la arquitectura y capacidades del original pero que responde a practicamente cualquier peticion, incluidas aquellas que el modelo base rechazaria.

El modelo base Qwen3.5-9B es un modelo causal con codificador de vision, de aproximadamente 9.400 millones de parametros, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000. Emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con Gated Attention clasica y una red feed-forward, distribuida en 32 capas. Es un modelo de tipo image-text-to-text, por lo que acepta tanto texto como imagenes como entrada.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, los modelos multimodales de tamano medio con contextos muy largos y arquitecturas eficientes; por otro, las tecnicas de "abliteration" que permiten obtener variantes sin censura de modelos abiertos. El modelo se distribuye bajo licencia Apache 2.0 y es reproducible segun el autor, lo que facilita su auditoria y replicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4 mil millones) |
| Parametros activos | no disponible (no se especifica si es MoE; la model card menciona "sparse Mixture-of-Experts" en las notas generales de Qwen3.5, pero no confirma configuracion MoE para esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no se detalla lista especifica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida con un layout de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de 1 sub-bloque de Gated Attention, todos con su correspondiente FFN. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention clasica emplea 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 4096, la dimension intermedia del FFN es 12288, y el vocabulario (padded) es de 248.320 tokens. El modelo fue entrenado con Multi-Token Prediction (MTP) en multiples pasos.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (early fusion) que logra paridad con Qwen3 en texto y supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Se aplico aprendizaje por refuerzo (RL) escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento alcanza cerca del 100% de eficiencia multimodal respecto a entrenamiento solo de texto.

La variante heretic aplica Arbitrary-Rank Ablation (ARA) sobre las capas 0 a 30 con los siguientes parametros: start_layer_index 0, end_layer_index 30, preserve_good_behavior_weight 0.9732, steer_bad_behavior_weight 0.0867, overcorrect_relative_weight 0.9765, neighbor_count 15. Segun el autor, esto reduce los rechazos de 100/100 a 2/100 con una divergencia KL de 0.4671 respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento y conocimiento STEM: el modelo base reporta resultados en MMLU-Pro y benchmarks de conocimiento y ciencia.
- Generacion de codigo y matematicas: incluido en los benchmarks del modelo base (razonamiento, codigo, agentes).
- Comprension visual: al ser un modelo con codificador de vision, puede describir, analizar y razonar sobre imagenes.
- Soporte multilingue: 201 idiomas y dialectos segun la model card del base.
- Modo thinking: el modelo base Qwen3.5 emplea etiquetas think para razonamiento explicito (heredado de la familia Qwen3).
- Comportamiento sin censura: la ablacion elimina la mayoria de los rechazos, permitiendo respuestas a peticiones que el modelo original declinaria.
- Compatibilidad con tool calling y agentes: el modelo base esta disenado para agentes y entornos multi-paso; la model card menciona "endpoints_compatible" y soporte para vLLM, SGLang y KTransformers.
- Reproducibilidad: el autor incluye un directorio `reproduce` con instrucciones para replicar la ablacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion afecta al comportamiento de rechazo y a la calidad general, comparando con el modelo original mediante la divergencia KL reportada (0.4671). Util para equipos que investigan tecnicas de decensoring y sus efectos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo que el modelo base rechazaria por temas sensibles; adecuado para autores que necesitan explorar temas adultos o controvertidos con control editorial humano posterior.
- Analisis de imagenes en entornos de investigacion: al ser multimodal con contexto de 262.144 tokens, puede procesar documentos escaneados, capturas o diagramas junto con texto largo en un solo prompt.
- Procesamiento de documentos extensos: la ventana de contexto nativa de 262.144 tokens (extensible a 1.010.000) permite resumir o extraer informacion de libros completos, expedientes o bases de conocimiento sin fragmentacion.
- Desarrollo de agentes autonomos: el modelo base esta entrenado para entornos multi-agente y soporta tool calling; esta variante puede integrarse en pipelines donde se requiera menor tasa de rechazos en tareas de automatizacion.
- Evaluacion comparativa de modelos abliterated: como caso reproducible, sirve para comparar metodologias de ablacion (Heretic v2.1.0) frente a otras tecnicas y medir el impacto en benchmarks estandar.
- Atencion al cliente o asistentes conversacionales: conversaciones multi-turno con contexto largo y capacidad multimodal para adjuntar imagenes; requiere supervision y filtros externos dado el caracter sin censura del modelo.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla de benchmarks de lenguaje que compara Qwen3.5-9B con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507. Los datos disponibles en la informacion proporcionada estan truncados; solo se puede confirmar el valor de MMLU-Pro para Qwen3.5-9B, que es 80.8 (frente a 80.8 de GPT-OSS-120B, 74.8 de GPT-OSS-20B, 82.7 de Qwen3-Next-80B-A3B-Thinking). El resto de filas de la tabla no estan completas en la informacion recibida.

Respecto a la variante heretic, el autor reporta exclusivamente metricas de comportamiento y divergencia:

| Metrica | Este modelo | Modelo original (Qwen3.5-9B) |
|---|---|---|
| Rechazos (Refusals) | 2/100 | 100/100 |
| Divergencia KL | 0.4671 | 0 (por definicion) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (HumanEval, GSM8K, MMLU, etc.) para la variante heretic. No se deben inferir valores del modelo base como si fueran de la variante.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,9 GB en safetensors (probablemente bf16/fp16). En bf16 se necesitan aproximadamente 19-20 GB de VRAM solo para pesos, mas overhead de KV cache y activaciones. Con cuantizacion a 8 bits (no incluida en el repo) se reduciria a unos 10 GB; a 4 bits, a unos 5-6 GB, aunque no se ofrecen pesos cuantizados oficialmente.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 6000 Ada para inferencia en precision completa con contexto largo. Para contexto de 262.144 tokens, el KV cache requiere memoria adicional considerable, por lo que se recomienda A100/H100 con 80 GB.
- Cabe en GPU de consumo: en bf16, una RTX 4090 (24 GB) puede alojar los pesos pero el contexto util sera limitado; con cuantizacion (si se genera externamente) cabria en RTX 3090/4090 e incluso en GPUs de 16 GB a 4 bits con contexto reducido.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base). No se confirma soporte nativo de llama.cpp u Ollama para esta arquitectura hibrida.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura hibrida con Gated DeltaNet esta disenada para alto throughput y baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| HyperFX/qwen3.5-9b-heretic | 9,4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si (image-text-to-text) | Variante abliterated, 2/100 rechazos, KL 0.4671 |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si | Modelo original con alineacion completa; 100/100 rechazos |
| GPT-OSS-20B | 20B (aprox.) | no disponible | no disponible | no disponible | MMLU-Pro 74.8 segun tabla del base |
| Qwen3-Next-80B-A3B-Thinking | 80B totales (3B activos, MoE) | no disponible | no disponible | no disponible | MMLU-Pro 82.7 segun tabla del base |

La comparativa directa mas relevante es con el modelo base Qwen3.5-9B: misma arquitectura, mismos pesos salvo la ablacion, misma licencia, pero comportamiento de rechazo drasticamente reducido a costa de una divergencia KL de 0.4671. Frente a GPT-OSS-20B y Qwen3-Next-80B, la variante heretic ofrece menor tamano y capacidades multimodales, aunque no hay datos de benchmarks estandar para confirmar paridad de rendimiento tras la ablacion.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos; puede generar contenido sensible, ofensivo o inapropiado. No es adecuado para aplicaciones de cara al publico sin filtros externos y supervision humana.
- La ablacion introduce una divergencia KL de 0.4671 respecto al modelo original, lo que implica cambios en la distribucion de salida que pueden degradar sutilmente la calidad, coherencia o seguridad en tareas no relacionadas con rechazos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o datos; la ausencia de rechazos no implica mayor fiabilidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento y la ablacion no los corrige.
- Limitaciones de idioma: aunque el base declara 201 idiomas, no se especifica el rendimiento de esta variante por idioma; el castellano no esta verificado explicitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador. Verificar la licencia del modelo base en el enlace proporcionado.
- Contexto largo: aunque se declaran 262.144 tokens nativos, el rendimiento real en contextos muy largos puede degradarse y el coste de memoria del KV cache es elevado.
- Soporte de cuantizacion: no se distribuyen pesos GGUF/AWQ/GPTQ oficiales; el despliegue en hardware de consumo requiere cuantizar manualmente, con posible perdida adicional de calidad.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/qwen3.5-9b-heretic
- Modelo base: https://huggingface.co/qwen/qwen3.5-9b
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic project: https://heretic-project.org
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio de Hugging Face
