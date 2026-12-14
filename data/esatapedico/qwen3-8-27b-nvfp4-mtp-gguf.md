# esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF

## Resumen

Qwen3.8-27B-NVFP4-MTP-GGUF es una familia de nueve ficheros GGUF derivados del modelo denso multimodal Qwen3.8-27B (27.000 millones de parámetros), publicado por el usuario esatapedico a partir del checkpoint NVFP4 de unsloth. El modelo base es un VLM nativo (imagen y vídeo) con arquitectura híbrida Gated DeltaNet + Gated Attention, contexto nativo de 262.144 tokens y una cabeza MTP (multi-token prediction) para decodificación especulativa. La conversión preserva el backbone NVFP4 del origen y ofrece una escalera de precisión para las cabezas (LM head, embeddings, cabeza MTP), pensada para GPUs Blackwell (sm_120) con 16 GB o más de VRAM.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 27B con contexto de 256K y capacidades de visión en hardware de consumo, empaquetando la cabeza especulativa MTP dentro de cada fichero (sin necesidad de un drafter separado) y manteniendo la densidad NVFP4 en todo el backbone. La familia cubre desde 14,86 GB (VERY-LOW) hasta 33,13 GB (ORIG), de modo que el usuario puede elegir el compromiso entre calidad de salida y velocidad de decodificación.

La licencia es Apache 2.0 y los idiomas declarados son inglés y multilingüe. El repositorio ocupa 406,9 GB e incluye el proyector de visión `mmproj-BF16.gguf` (931 MB), requisito para usar las capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet + Gated Attention, con cabeza MTP de decodificación especulativa |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (backbone), BF16, Q8_0, Q6_K, Q5_0, Q4_K, Q3_K, Q2_K, IQ4_XS (según tier) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (9 ficheros + proyector mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo base combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica, un diseño híbrido que reduce el coste computacional en contextos largos manteniendo la calidad de atención completa. La cabeza MTP (multi-token prediction) actúa como drafter integrado para decodificación especulativa: predice varios tokens por paso y el modelo principal los verifica, acelerando la generación sin necesidad de un modelo auxiliar separado. El contexto nativo es de 262.144 tokens.

La conversión de esatapedico parte del checkpoint `unsloth/Qwen3.8-27B-NVFP4`. En el fichero ORIG, las capas MLP 0-55 conservan su NVFP4 nativo (168 tensores, 8,42 GB) y la atención se dequantiza de F8 a BF16 porque GGML no tiene tipo tensorial F8. Los siete tiers compactos comparten un backbone NVFP4 byte-idéntico de 448 tensores (13,69 GB) que cubre las 64 capas, y difieren únicamente en 10 tensores: LM head, token embedding y bloque MTP. El tier HIGHEST conserva el MLP NVFP4 del origen y restaura Q8_0 en atención y capas MLP tardías. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en inglés y multilingüe.
- Visión nativa: procesamiento de imágenes y vídeo mediante el proyector `mmproj-BF16.gguf`.
- Decodificación especulativa integrada mediante cabeza MTP, sin drafter externo.
- Contexto largo de hasta 262.144 tokens para documentos extensos y conversaciones multi-turno.
- Compatible con llama.cpp y el ecosistema GGUF (Ollama, servidores compatibles con la librería).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Modo thinking explícito: no confirmado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación. Adecuado para auditoría documental y revisión de contratos.
- Procesamiento de vídeo e imagen en local: el par GGUF + `mmproj-BF16.gguf` permite describir escenas, extraer texto de imágenes y resumir vídeo en una estación de trabajo con GPU Blackwell de 16 GB, sin enviar datos a la nube.
- Asistente de código en el escritorio: los tiers MEDIUM y MID-HIGH (16,38-16,90 GB) caben en GPUs de consumo de 24 GB y permiten autocompletado y explicación de código con contexto de repositorio amplio.
- Atención al cliente multilingüe: conversaciones multi-turno con historial largo gracias al contexto de 256K, desplegado con llama.cpp en servidor con una sola GPU.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: el contexto largo reduce la necesidad de trocear documentos y permite pasar decenas de pasajes en un solo prompt.
- Prototipado e investigación en hardware de consumo: la escalera de nueve tiers permite medir el impacto de la precisión de las cabezas en la calidad de salida y en la velocidad de decodificación sobre el mismo backbone, útil para estudios de cuantización.
- Transcripción y descripción de vídeo para accesibilidad: generación de subtítulos descriptivos y resúmenes de contenido audiovisual en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 14,86 GB (VERY-LOW) y 33,13 GB (ORIG) solo para los pesos; añadir 931 MB del proyector de visión y el espacio de caché KV para contexto largo.
- El autor indica que todos los tiers caben y se ejecutan en una configuración de doble GPU Blackwell de 16 GB (32 GB totales); los tiers compactos de 14,86-17,57 GB caben en una sola GPU de 16 GB con margen ajustado.
- GPU recomendadas: Blackwell sm_120 para aprovechar NVFP4 de forma nativa; el autor no detalla el comportamiento en arquitecturas anteriores (Ada, Ampere), donde NVFP4 requeriría dequantización y perdería ventaja.
- Cabe en GPU de consumo: sí, los tiers VERY-LOW a HIGH (14,86-17,57 GB) en tarjetas de 16-24 GB; HIGHEST (23,19 GB) y ORIG (33,13 GB) requieren 24 GB o más.
- Despliegue: llama.cpp es el runtime de referencia (formato GGUF, soporte `--mmproj` para visión); compatible con Ollama y otros frontends basados en llama.cpp. vLLM y TGI no soportan GGUF NVFP4 de forma directa según la información disponible.
- Latencia y throughput: no disponibles. El autor advierte explícitamente de que no se deben tratar los números de rendimiento como significativos sin verificar en el hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-MTP-GGUF (esta ficha) | 27B | 262.144 | GGUF NVFP4 | Apache 2.0 | 9 tiers, visión, MTP integrado, orientado a Blackwell |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | 262.144 | NVFP4 (safetensors) | Apache 2.0 | Checkpoint origen, sin conversión GGUF; requiere runtime con soporte NVFP4 |
| unsloth/Qwen3.8-27B-GGUF | 27B | 262.144 | GGUF | Apache 2.0 | Conversión GGUF estándar del mismo base; el proyector de visión es byte-idéntico |
| esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF | 27B | 262.144 | GGUF NVFP4 | Apache 2.0 | Variante recortada para 16 GB: sin cabeza MTP y cabezas al mínimo |

## Limitaciones y advertencias

- El recuento de parámetros (27B) procede del nombre del modelo y no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- NVFP4 es un formato de precisión muy baja: puede degradar la calidad en tareas sensibles (matemáticas, código de precisión, razonamiento encadenado) frente al modelo en BF16. Los tiers altos mitigan el efecto solo en las cabezas.
- La ventaja de NVFP4 depende de GPU Blackwell sm_120; en arquitecturas anteriores el rendimiento y la calidad pueden diferir y no están documentados.
- El contexto de 262.144 tokens exige caché KV proporcional; en GPUs de 16 GB el contexto efectivo será muy inferior al nativo salvo cuantización de la caché.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero el autor no ofrece garantías sobre la calidad de la conversión; verificar en producción.
- El autor advierte de que las cifras de rendimiento de su hardware no deben tomarse como referencia sin replicarlas.
- La fecha de creación del repositorio (2026-08-14) y la actualización (2026-12-11) indican una revisión reciente de compatibilidad de escalas; usar la versión actualizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF
- Modelo base (checkpoint NVFP4): https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- GGUF de referencia con proyector de visión: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante recortada para 16 GB: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF
- Sitio del autor: https://www.esatapedico.com
