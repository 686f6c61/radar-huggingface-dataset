# ggufvault/Huihui-gemma-4-E2B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-E2B-it-abliterated-i1-GGUF es una cuantización en formato GGUF de la variante "abliterated" (sin rechazos) del modelo multimodal Gemma 4 E2B-it de Google, publicada por el usuario ggufvault. El modelo original ha sido modificado por huihui-ai para eliminar los mecanismos de rechazo (abliteration), y posteriormente cuantizado con el método iMatrix de llama.cpp en formato IQ4_NL, lo que reduce el tamaño del repositorio a 4,0 GB frente a los 4.647.450.147 parámetros de los pesos completos declarados en los metadatos del Hub.

La arquitectura es `Gemma4ForConditionalGeneration`, un modelo multimodal de tipo image-text-to-text (etiquetado también como any-to-any) que acepta entradas de texto e imagen y genera texto. Al ser una cuantización GGUF con archivo mmproj, está pensado para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de gran tamaño. La licencia declarada es Apache 2.0.

Su relevancia radica en combinar dos cosas poco habituales: un modelo Gemma 4 de gama pequeña con capacidades de visión y audio (según los benchmarks heredados del modelo base) y una versión sin filtros de rechazo, empaquetada en cuantización de 4 bits lista para consumidores. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin datos publicados de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4.647.450.147 según metadatos del Hub; la model card indica 5.12B (dato discrepante, no aclarado por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card de esta cuantización (los benchmarks del modelo base incluyen MRCR v2 a 128k) |
| Tipos de cuantizacion | IQ4_NL (iMatrix, GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + mmproj (proyector multimodal) |

Otros datos declarados: plantilla de chat embebida en `tokenizer.chat_template` (11.926 caracteres, formato Gemma 4 Turn Format), tokens de parada `<turn|>` y `<eos>`, valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`, y pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Gemma4ForConditionalGeneration` de la familia Gemma 4, con un codificador visual y un proyector multimodal (archivo mmproj en el repositorio GGUF) que permite procesar imágenes junto con texto. La model card de esta cuantización no detalla el número de capas, dimensiones ocultas, mecanismos de atención ni si emplea atención lineal o híbrida; únicamente indica la clase de arquitectura y el linaje: `google/gemma-4-E2B-it` → `huihui-ai/Huihui-gemma-4-E2B-it-abliterated` → esta cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original utilizó RLHF o DPO. La modificación "abliterated" de huihui-ai consiste en una intervención sobre los pesos para suprimir el comportamiento de rechazo, pero la model card de esta cuantización no describe el procedimiento técnico empleado. La cuantización se realizó con llama.cpp mediante iMatrix (matrices de importancia ponderadas) en formato IQ4_NL, lo que preserva mejor las capas sensibles que una cuantización uniforme de 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Gemma 4 Turn Format embebida en el GGUF.
- Procesamiento de imágenes (image-text-to-text): entrada de imagen más texto y generación de respuesta textual, mediante el proyector mmproj.
- Razonamiento y matemáticas: los benchmarks del modelo base E2B incluyen AIME 2026 (37,5 %), GPQA Diamond (43,4 %) y MATH-Vision (52,4 %).
- Generación de código: LiveCodeBench v6 (44,0 %) y Codeforces ELO 633 en el modelo base.
- Capacidades de audio heredadas del modelo base según la tabla de benchmarks (CoVoST 33,47; FLEURS 0,09), aunque la model card de esta cuantización no detalla cómo se expone el audio en GGUF.
- Comportamiento "abliterated": ausencia de mecanismos de rechazo ante peticiones que el modelo original rechazaría.
- Soporte de tool calling / function calling: la plantilla Jinja2 embebida incluye macros para formatear parámetros de herramientas (`format_parameters`), lo que indica soporte de esquemas de funciones.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo puede recibir capturas de pantalla o páginas escaneadas junto con una pregunta y devolver texto extraído o resumido, gracias al proyector mmproj y a la cuantización IQ4_NL que cabe en un equipo de consumo.
- Asistente de escritorio sin filtros para investigación: al estar abliterated, permite explorar respuestas sobre temas sensibles sin rechazos, útil en entornos de investigación controlados donde se documenta el comportamiento del modelo.
- Clasificación y descripción de imágenes en lotes pequeños: integrado en un script con llama.cpp, se puede usar para etiquetar imágenes de un catálogo o archivo personal generando descripciones en texto.
- Prototipado de agentes con function calling: la plantilla de chat incluye formateo de herramientas, por lo que se puede conectar a APIs locales mediante herramientas definidas en el prompt del sistema.
- Generación de código asistida en el editor: con 4 bits y 4 GB de repositorio, se puede cargar en LM Studio o Jan como autocompletado o chat de código para proyectos pequeños, aceptando capturas de errores como entrada visual.
- Educación y experimentación con modelos multimodales: sirve como banco de pruebas para comparar el efecto de la abliteración y de la cuantización iMatrix frente al Gemma 4 E2B original en tareas de visión y texto.

## Benchmarks y rendimiento

Los datos disponibles provienen de la tabla copiada de `google/gemma-4-E2B-it` (referencia previa a la cuantización y a la abliteración). No hay benchmarks propios de esta cuantización ni de la versión abliterated.

| Benchmark | Gemma 4 E2B | Gemma 4 E4B | Gemma 4 12B Unified | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 60,0 % | 69,4 % | 77,2 % | 67,6 % |
| AIME 2026 no tools | 37,5 % | 42,5 % | 77,5 % | 20,8 % |
| LiveCodeBench v6 | 44,0 % | 52,0 % | 72,0 % | 29,1 % |
| Codeforces ELO | 633 | 940 | 1659 | 110 |
| GPQA Diamond | 43,4 % | 58,6 % | 78,8 % | 42,4 % |
| Tau2 (media de 3) | 24,5 % | 42,2 % | 69,0 % | 16,2 % |
| BigBench Extra Hard | 21,9 % | 33,1 % | 53,0 % | 19,3 % |
| MMMLU | 67,4 % | 76,6 % | 83,4 % | 70,7 % |
| MMMU Pro (visión) | 44,2 % | 52,6 % | 69,1 % | 49,7 % |
| OmniDocBench 1.5 (menor mejor) | 0,290 | 0,181 | 0,164 | 0,365 |
| MATH-Vision | 52,4 % | 59,5 % | 79,7 % | 46,0 % |
| MedXPertQA MM | 23,5 % | 28,7 % | 48,7 % | no disponible |
| CoVoST (audio) | 33,47 | 35,54 | 38,5 | no disponible |
| FLEURS (menor mejor) | 0,09 | 0,08 | 0,069 | no disponible |
| MRCR v2 8 needle 128k | 19,1 % | 25,4 % | 43,4 % | 13,5 % |

No se han publicado resultados de benchmarks específicos de la versión abliterated ni de la cuantización IQ4_NL en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_NL y un repositorio de 4,0 GB, el modelo ocupa aproximadamente 2,5-3,5 GB de pesos en memoria, más el proyector mmproj y la caché KV; se puede estimar un consumo total de 4-6 GB según longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100; en estas últimas el modelo queda sobradamente holgado y puede ejecutarse con contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp, aunque con menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (los cuatro últimos mencionados explícitamente en la model card); también es compatible con endpoints según los tags.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B (versión abliterated, esta cuantización) | 4,65B / 5,12B según fuente | no disponible (benchmarks a 128k) | Apache 2.0 | GGUF IQ4_NL en HF | Multimodal imagen+texto, sin rechazos |
| Gemma 4 E4B (base) | mayor que E2B (no detallado) | no disponible | Apache 2.0 | HF | Mejor rendimiento en todos los benchmarks mostrados (MMLU Pro 69,4 % frente a 60,0 %) |
| Gemma 3 27B (no think) | 27B | no disponible | Apache 2.0 | HF | Referencia de la tabla; supera a E2B en MMLU Pro (67,6 %), pero E2B gana en AIME 2026 (37,5 % frente a 20,8 %) y LiveCodeBench (44,0 % frente a 29,1 %) |
| Huihui-gemma-4-E2B-it-abliterated (pesos completos) | 4,65B / 5,12B | no disponible | Apache 2.0 | HF | Versión sin cuantizar del mismo modelo; requiere más VRAM |

No se dispone de datos comparativos frente a otras cuantizaciones GGUF de Gemma 4 E2B (Q4_K_M, Q5_K_M, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos del modelo original, lo que implica que puede generar contenido dañino, inexacto o inapropiado sin advertencias; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 4,65B-5,12B parámetros, agravado por la cuantización a 4 bits.
- Los benchmarks mostrados corresponden al modelo base Gemma 4 E2B, no a la versión abliterated ni a la cuantización IQ4_NL; el rendimiento real de esta versión puede ser inferior.
- Discrepancia en el número de parámetros: los metadatos del Hub indican 4.647.450.147 y la model card indica 5.12B; no se aclara la causa.
- No se especifican los idiomas soportados; la ventana de contexto no está documentada en esta model card, aunque los benchmarks del base evalúan hasta 128k.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener términos adicionales de Google no reflejados en esta ficha; conviene verificar la licencia del modelo original antes de producción.
- La model card del repositorio está truncada en la información proporcionada (la plantilla Jinja2 aparece cortada), por lo que no se puede verificar el formato completo de la plantilla.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Huihui-gemma-4-E2B-it-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E2B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
