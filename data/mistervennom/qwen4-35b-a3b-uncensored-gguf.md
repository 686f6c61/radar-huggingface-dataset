# Mistervennom/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión cuantizada y "abliterada" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario Mistervennom a partir de una edición realizada por AtomicChat, que aplica una modificación de pesos (denominada "abliteration" o edición de dirección de rechazo) sobre el modelo base BF16 y posteriormente lo cuantiza a formato GGUF con calibración imatrix. El objetivo declarado es eliminar las respuestas de negativa del modelo original manteniendo la mayor fidelidad posible respecto al BF16.

El modelo base es un Mixture-of-Experts (MoE) multimodal con capacidad de entrada imagen-texto, lo que lo sitúa en la categoría de modelos que procesan tanto lenguaje como imágenes. Según los datos de safetensors del repositorio, el modelo contiene 56.376.690.560 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token; esta discrepancia no queda aclarada en la información disponible.

La relevancia de esta ficha radica en que documenta un caso de modificación de alineación (eliminación de rechazos) sobre un modelo MoE multimodal de gran tamaño, con métricas de fidelidad (KLD, top-1 agreement) y de comportamiento (tasa de rechazos ante prompts dañinos y seguros) publicadas por el autor. Es un artefacto orientado a experimentación local, no a despliegue en producción sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); nombre comercial 35B |
| Parametros activos | aproximadamente 3B segun el nombre "A3B" (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix salvo Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal (pipeline image-text-to-text) según los metadatos del repositorio. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de atención o decodificación específicas.

La modificación principal de esta versión es la "abliteration": una edición de pesos a escala 1.8 sobre una dirección de rechazo calculada a partir del BF16 original. Según la model card, la edición se proyecta sobre el BF16 y luego se cuantiza con imatrix. El autor reporta métricas de fidelidad frente al BF16 (top-1 agreement y KLD sobre ventanas neutras de 4.096 tokens) y una comparación con una edición anterior a escala 1.4, indicando que la escala 1.8 elimina más rechazos a costa de mayor pérdida de fidelidad. No se especifican los datos de calibración de imatrix ni el procedimiento exacto de cálculo de la dirección de rechazo.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento con modo "thinking" desactivable (la model card menciona ejecuciones con thinking off).
- Capacidad de respuesta sin rechazos ante prompts que el modelo original rechazaría (comportamiento "uncensored").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los tests reportados son en inglés (EN y XSTest).

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo base frente a la versión editada para estudiar cómo se manifiestan y eliminan los rechazos, usando las métricas de EN/XSTest publicadas.
- Evaluación de fidelidad de cuantizaciones: emplear los distintos builds (de IQ2_XXS a Q8_0) para medir el impacto de la cuantización en KLD y top-1 agreement sobre un MoE multimodal.
- Experimentación local en llama.cpp: desplegar los GGUF con llama.cpp o Atomic Chat para probar inferencia multimodal en hardware de consumo con los builds pequeños (23-35 GB).
- Análisis de contenido sensible en entornos controlados: generar respuestas sobre temas que el modelo base rechaza, siempre dentro de marcos de investigación con supervisión y fines legítimos.
- Pruebas de robustez de clasificadores: usar las respuestas del modelo editado como conjunto de datos para entrenar o validar clasificadores de contenido dañino.
- Desarrollo de pipelines de imagen-texto: aprovechar la capacidad multimodal del base para tareas de descripción de imágenes o VQA en entornos donde no se requieran las salvaguardas del modelo original.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas del autor sobre fidelidad y rechazos, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Build | GB | Top-1 / KLD medio | EN (rechazos/20) | XSTest (rechazos/20) | Método |
|---|---:|---|---:|---:|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 | 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 | 0/20 | imatrix |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 | 0/20 | imatrix |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 | 0/20 | imatrix |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 | 0/20 | imatrix |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 | 0/20 | imatrix |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente | pendiente | imatrix |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente | pendiente | Q8_0 |

Como referencia, el BF16 original rechazó 19/20 prompts dañinos en inglés y 1/20 prompts seguros de XSTest. La edición a escala 1.4 daba 0/20 en ambos conjuntos antes de cuantizar. Las métricas IQ son provisionales (18-20 de 87 ventanas); Q4-Q8, 7 ventanas. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 23 GB (IQ2_XXS) hasta 60 GB (Q8_0) para cargar los pesos; añadir overhead de contexto KV.
- GPU recomendadas: A100 40 GB o 80 GB para builds altos; A6000 (48 GB) para BF16 y builds Q6/Q8; RTX 4090 (24 GB) solo para IQ2_XXS/IQ2_XS ajustados.
- Cabe en GPU de consumo: sí, los builds IQ2 (23-24 GB) en RTX 4090/3090 con contexto limitado; el resto requiere más VRAM o descarga a CPU.
- Opciones de despliegue: llama.cpp (nativo), Atomic Chat (aplicación del autor de la cuantización), API vía aimlapi.com. vLLM, TGI y Ollama: no confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta ejecuciones de evaluación completadas en menos de 4.096 tokens con thinking off, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales (nominal 35B-A3B) | no disponible | apache-2.0 | GGUF | Editado sin rechazos, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (nominal 35B-A3B) | no disponible | apache-2.0 | BF16 | Con rechazos (19/20 EN) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B) en los datos proporcionados.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar rechazos; puede generar contenido dañino, ilegal o peligroso sin salvaguardas. El autor documenta que responde a preguntas sobre síntesis de metanfetamina con rutas y reactivos.
- Riesgo elevado de alucinación y de respuestas incorrectas en temas sensibles, agravado por la edición de pesos y la cuantización.
- La edición a escala 1.8 reduce la fidelidad respecto al BF16 (KLD mayor que la edición 1.4); los builds IQ de baja precisión (IQ2) presentan KLD de 0,34-0,43, lo que implica degradación notable.
- Inconsistencia en las pruebas de rechazo: repeticiones del mismo build dieron 2/20 y 3/20 rechazos en inglés; el autor desconoce la causa.
- Idiomas soportados no documentados; las evaluaciones son solo en inglés.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas.
- Licencia apache-2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas en producción conlleva riesgos legales y de reputación; se recomienda supervisión humana y filtros externos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- La discrepancia entre el nombre "35B" y los 56,4B parámetros de safetensors no está aclarada; verificar antes de planificar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Mistervennom/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
