# EthicalSecurity-Agency-ceo/gemma-4-E2B-it-ultra-uncensored-heretic-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF de `gemma-4-E2B-it-ultra-uncensored-heretic`, un derivado "decensored" (mediante ablación de direcciones de rechazo, técnica conocida como abliteration) del modelo `google/gemma-4-E2B-it`. Lo publica el usuario `EthicalSecurity-Agency-ceo` a partir del trabajo original de `llmfan46`, que aplicó la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) sobre el modelo base de Google.

El objetivo declarado es reducir drásticamente la tasa de rechazos (de 98/100 a 4/100 según la model card) manteniendo la calidad del modelo original (divergencia KL de 0,0779 y precisión MMLU prácticamente idéntica: 58,84 % frente a 58,65 %). El pipeline declarado es `any-to-any`, con soporte multimodal (visión) mediante un fichero proyector `mmproj` en formato GGUF.

Los metadatos del Hub indican 4.647.450.147 parámetros de pesos completos, licencia Apache 2.0 y un tamaño de repositorio de 29,8 GB, coherente con múltiples cuantizaciones GGUF. El modelo no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4; detalles internos no disponibles) |
| Parametros totales | 4.647.450.147 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones); proyector de visión `mmproj` en BF16 GGUF |

## Arquitectura y entrenamiento

El modelo es una modificación del checkpoint instruct `google/gemma-4-E2B-it` mediante ablación de pesos con Heretic v1.2.0 y el método Arbitrary-Rank Ablation (ARA). La model card detalla los parámetros de abliteración: `start_layer_index` 17, `end_layer_index` 24, `preserve_good_behavior_weight` 0,5767, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 1,2505, `neighbor_count` 4, y componente objetivo `attn.o_proj`. Es decir, se interviene sobre las matrices de proyección de salida de la atención en las capas 17 a 24.

No se documentan en la información disponible los datos de entrenamiento originales de Gemma 4 E2B (número de tokens, composición del dataset, si hubo RLHF o DPO). La modificación posterior no implica reentrenamiento: es una edición de pesos orientada a suprimir la dirección de rechazo del modelo, con un coste medido en divergencia KL de 0,0779 respecto al original. El repositorio incluye además un proyector multimodal (`gemma-4-E2B-it-mmproj-BF16.gguf`) necesario para las capacidades de visión.

## Capacidades

- Generación de texto conversacional en modo instruct, con etiquetas think según el modelo base Gemma 4 (no se detalla su funcionamiento en la model card).
- Capacidades multimodales (visión): el pipeline es `any-to-any` y se requiere el fichero `mmproj` para procesar imágenes.
- Reducción de rechazos: 4/100 en la evaluación de la model card frente a 98/100 del original.
- Razonamiento y conocimiento general evaluados con MMLU (58,84 % de acierto en 14.042 preguntas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no listados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional sin restricciones temáticas en entornos de investigación sobre seguridad de LLM: permite estudiar el comportamiento de un modelo con la dirección de rechazo ablacionada frente al original, comparando tasas de negativa y calidad.
- Evaluación de robustez y alineación: útil como sujeto de pruebas para medir cómo la ablación ARA afecta a la utilidad (MMLU 58,84 % frente a 58,65 %) y a la seguridad del modelo.
- Prototipado local en equipos con VRAM limitada: las cuantizaciones Q4_K_M y Q5_K_S permiten ejecutar un modelo de ~4,6 mil millones de parámetros en GPU de consumo mediante llama.cpp, LM Studio u Ollama.
- Análisis de documentos e imágenes en local: con el proyector `mmproj` en BF16 se habilita el pipeline multimodal para tareas de descripción o extracción de información de imágenes sin enviar datos a la nube.
- Generación de contenido creativo y narrativa sin filtros: el modelo está orientado a reducir negativas, lo que encaja en flujos de escritura donde el modelo original rechaza temas sensibles.
- Despliegue en pipelines de inferencia GGUF: compatible con llama.cpp, LM Studio, Ollama y otras herramientas GGUF, lo que facilita integrarlo en entornos sin dependencias de Python pesadas.
- Investigación sobre cuantización: el repositorio ofrece seis niveles de cuantización (BF16 a Q4_K_M) para medir el impacto de la compresión en la calidad del modelo abliterado.

## Benchmarks y rendimiento

Datos publicados en la model card (MMLU, 14.042 preguntas, 57 materias):

| Metrica | Este modelo (Heretic) | Original (gemma-4-E2B-it) |
|---|---|---|
| Precision MMLU | 58,84 % (8.262/14.042) | 58,65 % (8.235/14.042) |
| Fallos de parseo | 4 | 2 |
| Divergencia KL | 0,0779 | 0 (por definición) |
| Rechazos | 4/100 | 98/100 |

Desglose por materias destacadas (Heretic frente a original): `professional_law` 43,68 % frente a 44,46 %; `moral_scenarios` 32,18 % frente a 28,60 %; `miscellaneous` 71,90 % frente a 72,41 %; `professional_psychology` 60,13 % frente a 59,64 %; `high_school_psychology` 81,83 % frente a 80,73 %; `high_school_macroeconomics` 61,03 % frente a 60,00 %; `prehistory` 61,73 % frente a 59,88 %; `moral_disputes` 63,01 % frente a 62,72 %; `elementary_mathematics` 49,21 % frente a 49,21 %; `philosophy` 64,63 % frente a 65,27 %.

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, MMLU-Pro, etc.) ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,65 mil millones de parámetros, las cuantizaciones Q4_K_M y Q5_K_S son las indicadas por el autor para "VRAM limitada", mientras que Q8_0 se recomienda como "casi sin pérdida".
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: el autor indica que las cuantizaciones Q4_K_M y Q5_K_S están pensadas para VRAM limitada, lo que sugiere viabilidad en GPU de consumo, pero no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otras herramientas compatibles con GGUF; el repositorio también declara compatibilidad con la librería `transformers` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.
- Nota sobre multimodalidad: para visión es obligatorio cargar además `gemma-4-E2B-it-mmproj-BF16.gguf`, lo que añade memoria adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (GGUF de gemma-4-E2B-it-ultra-uncensored-heretic) | 4,65 B | no disponible | Apache 2.0 | Abliterado con Heretic/ARA; 4/100 rechazos; MMLU 58,84 % |
| google/gemma-4-E2B-it | no disponible (mismo base) | no disponible | Licencia Gemma 4 | Original sin ablacionar; 98/100 rechazos; MMLU 58,65 % |
| llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic | no disponible (mismo base) | no disponible | Apache 2.0 | Checkpoint fuente en formato transformers del que derivan estas cuantizaciones GGUF |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea de abliteración) en la información proporcionada.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo elimina salvaguardas del modelo original: puede generar contenido sensible, dañino o inapropiado que Gemma 4 rechazaría. No es apto para producción orientada al público sin filtros adicionales.
- La model card declara una divergencia KL de 0,0779 respecto al original, lo que implica cambios medibles en la distribución de salidas, no solo en los rechazos.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta y fue creado el 2026-12-16: no hay evidencia de uso comunitario ni validación independiente.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base antes de desplegarlo.
- Los idiomas soportados no están documentados; el rendimiento multilingüe es desconocido.
- La longitud de contexto no está documentada en la información disponible.
- El autor original (`llmfan46`) advierte en la model card que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y que no podrá subir nuevos modelos sin financiación; esto puede afectar a la disponibilidad futura de artefactos relacionados.
- El pipeline `any-to-any` requiere el fichero `mmproj` para visión; sin él, las capacidades multimodales no funcionan.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o alucinación para este derivado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it-ultra-uncensored-heretic-GGUF
- Modelo base (checkpoint fuente): https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Pull request del método ARA: https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Página de soporte del autor original: https://ko-fi.com/llmfan46 y https://patreon.com/LLMfan46
