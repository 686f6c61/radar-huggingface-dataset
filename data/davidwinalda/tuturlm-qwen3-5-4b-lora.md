# davidwinalda/TuturLM-Qwen3.5-4B-LoRA

## Resumen

TuturLM (Qwen3.5-4B LoRA) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por davidwinalda para la competición WhiteCircle Halo (track ft-hf). Su propósito es reescribir texto en indonesio que suena generado por IA para que se lea como escrito por una persona nativa, preservando todos los hechos duros del original: nombres, cifras, precios, fechas, lugares, enlaces y condiciones.

El modelo aborda un problema concreto de producción: la corrección estilística de borradores generados por asistentes (ChatGPT, Gemini, Claude u otros) sin introducir ni alterar datos verificables. Se distribuye como adaptador PEFT (r64/alpha 128) sobre una base de 4B parámetros, con licencia Apache 2.0 y un tamaño de repositorio de 0.3 GB.

Es relevante por su enfoque especializado y su evaluación específica: en TuturBench v0 (276 ítems, media de las semillas 7, 8 y 9) eleva la puntuación de "fair score" del 4.4% de la base al 32.0% ± 2.8, y reduce los hechos duros inventados o modificados del 26.5% al 4.7%. No obstante, el propio autor advierte de que su principal fallo es la omisión de hechos duros (26.0% de las respuestas del examen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; proyecciones q, k, v, o, in_proj_qkv, in_proj_z, out_proj, gate, up, down |
| Parametros totales | 4B (modelo base); adaptador LoRA r64 / alpha 128 (tamaño del repo: 0.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer multimodal cargado en el ejemplo del autor como `AutoModelForImageTextToText`. El LoRA (r64, alpha 128) cubre las proyecciones de atención q, k, v y o, las proyecciones del bloque lineal in_proj_qkv, in_proj_z y out_proj, y las proyecciones del MLP gate, up y down. El entrenamiento fue un SFT con Halo, learning rate 1e-4 con schedule coseno, batch 2 × 4, longitud máxima 8192, semilla 42 y checkpoint al final de la pasada 2 de un schedule de 4 pasadas, ejecutado en una A100-80GB en Modal. La receta pública es `competition/tutur/training/tuturlm-v5.yaml`.

Los datos de entrenamiento provienen de TuturData (2.364 pares), un conjunto orientado a la edición de texto en indonesio. El modelo no fue entrenado para escribir desde cero, sino para editar borradores existentes. La inferencia recomendada desactiva el modo de razonamiento mediante `enable_thinking=False` y emplea decodificación por muestreo con temperatura 0.7 y top_p 0.95 (los valores usados en el examen); para uso cotidiano el autor sugiere 0.3, que reduce las respuestas con algún fallo del 62% al 40% a costa de una naturalidad algo menor.

## Capacidades

- Edición de texto en indonesio: reescribe borradores con estilo de IA para que suenen naturales a un hablante nativo.
- Preservación de hechos duros: mantiene nombres, números, precios, fechas, lugares, enlaces y condiciones del texto original.
- Detección implícita de texto correcto: deja intacto el texto que ya suena humano (97% de los casos en TuturBench v0).
- Edición de una sola pasada: devuelve una única versión limpia del texto.
- Acepta contexto opcional sobre el propósito del texto ("Kebutuhan") en el prompt.
- Soporte de plantilla de chat de Qwen con etiquetas think desactivables.
- Capacidades multilingües: limitadas al indonesio; no se documentan otras lenguas.
- No se documentan tool calling, function calling, agentes, visión ni audio en la información disponible, pese a cargarse sobre una base image-text-to-text.

## Casos de uso

- Corrección de borradores generados por asistentes: se introduce el texto producido por ChatGPT, Gemini o Claude y el modelo devuelve una versión con estilo nativo indonesio, útil para equipos de contenido que publican en Indonesia.
- Publicación de marketing y e-commerce: reescritura de descripciones de producto y copys conservando precios, condiciones y enlaces; la temperatura 0.3 recomendada para uso diario reduce los fallos en este escenario sensible a datos.
- Localización de comunicaciones corporativas: adaptación de notas de prensa o avisos internos manteniendo fechas, nombres y cifras verificables, con revisión humana de los hechos duros por la tasa de omisión del 26%.
- Moderación de estilo en plataformas de contenido: integración como paso de post-procesado que normaliza el tono de textos generados por IA antes de su publicación.
- Atención al cliente asistida: limpieza de respuestas redactadas por un asistente antes de enviarlas al usuario final en indonesio, con un guard de seguridad delante por la tendencia a seguir instrucciones ocultas en el borrador.
- Preparación de material educativo o divulgativo: reescritura de guiones y apuntes generados automáticamente para que resulten naturales, revisando después nombres y fechas.
- Evaluación y experimentación en investigación: como referencia de fine-tuning LoRA especializado en edición de estilo, con benchmark y dataset públicos para reproducir resultados.

## Benchmarks y rendimiento

Resultados en TuturBench v0 (276 ítems, media de las semillas 7, 8 y 9):

| Metrica | Qwen3.5-4B base | TuturLM |
|---|---|---|
| Fair score (suena humano y conserva todos los hechos duros) | 4.4% | 32.0% ± 2.8 |
| Hechos duros inventados o modificados | 26.5% | 4.7% |
| Hechos duros omitidos | 7.8% | 26.0% |
| Texto correcto dejado intacto | 0% | 97% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros y el ejemplo del autor carga en bfloat16 con `device_map="cuda"`, lo que requiere del orden de 8-10 GB de VRAM solo para los pesos, más el adaptador (0.3 GB) y el contexto.
- GPU recomendadas: A100-80GB para entrenamiento (según el autor); para inferencia, GPU con al menos 16 GB de VRAM en bfloat16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB en bfloat16; en cuantizaciones menores no se documentan datos.
- Opciones de despliegue: transformers + PEFT (procedimiento documentado); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuturLM (Qwen3.5-4B LoRA) | 4B + LoRA r64 | no disponible (entrenamiento 8192) | Edición de estilo en indonesio con preservación de hechos | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B base | 4B | no disponible | Modelo generalista multimodal | no disponible en la información | Hugging Face |
| Alternativas especializadas en edición de texto en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Principal fallo: omite hechos duros en aproximadamente una cuarta parte de las respuestas del examen (26.0%); es obligatorio verificar nombres, números y fechas antes de publicar.
- Al ser un modelo de 4B, ocasionalmente elige palabras extrañas, con más frecuencia en diálogo y narración.
- Solo edita: no fue entrenado para escribir desde cero.
- Edita texto dañino de forma neutra en lugar de rechazarlo, y puede seguir instrucciones ocultas en el borrador; el autor recomienda anteponer un guard como White Circle.
- Idiomas: únicamente indonesio; no se documenta soporte de castellano ni de otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero la calidad y la fidelidad factual deben validarse en el dominio concreto de despliegue.
- El adaptador debe cargarse como image-text-to-text; de lo contrario, según el autor, el adaptador se ignora.
- No se documentan sesgos específicos más allá de los propios del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidwinalda/TuturLM-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/davidwinalda/TuturData
- Benchmark: https://huggingface.co/datasets/davidwinalda/TuturBench
- Write-up: https://huggingface.co/spaces/davidwinalda/TuturLM-writeup
- Demo: https://tutur-studio.lovable.app
- Framework de entrenamiento Halo: https://github.com/whitecircle/halo
