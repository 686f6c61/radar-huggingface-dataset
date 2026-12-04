# Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6-3.5GB es un modelo especializado en la generación de actas de reunión (meeting minutes) a partir de transcripciones con marcas de tiempo, diseñado para ejecutarse en la CPU de un teléfono móvil mediante LiteRT. Lo desarrolla el autor Luigi como reemplazo de la versión anterior (mobile-v2) dentro de la aplicación Prime Minutes. El modelo deriva del checkpoint Nemotron-3.5-Bolt-E4B, que a su vez procede de google/gemma-4-E4B-it, y se distribuye como un grafo TFLite fragmentado en varios ficheros (grafo principal, embedders, auxiliary y tokenizer) con un vocabulario reducido de 31.735 identificadores.

La propuesta de valor es la inferencia on-device con un presupuesto de memoria contenido: 3,39 GB de RAM (VmHWM) en un núcleo Cortex-A53 tanto con contexto de 4k como de 32k tokens. Genera entre 3 y 6 temas titulados y un máximo de 2.000 caracteres por cada parte de 32k tokens, en una sola pasada, a partir de transcripciones segmentadas por turnos con formato `[m:ss] S1: texto`.

Es relevante porque demuestra un pipeline de cuantización mixta (int8 para 12 matrices `down_proj`, int4 GPTQ para 30 capas, caché KV int8 por token) orientado a hardware móvil de gama baja, con métricas de calidad medidas frente a la versión anterior en un conjunto de 54 partes evaluado por un juez automático (Gemini Hydrogen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma-4-E4B (base Nemotron-3.5-Bolt-E4B), grafo LiteRT con atención de ventana deslizante (SWA de 512 posiciones) |
| Parametros totales | no disponible (tamaño del repo 4,5 GB; checkpoint etiquetado "3.5GB") |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (C = 32768, con marcador mágico 32003 reemplazado en runtime); ventana SWA de 512 |
| Tipos de cuantizacion | Mixta: 12 `down_proj` en int8, 30 capas GPTQ int4, caché KV int8 por token y cabeza, escalas f32 |
| Idiomas soportados | zh (zh-TW), en |
| Licencia | OpenMDW-1.1 (heredada de la base); sujeta además a los términos de Gemma |
| Formato de pesos | TFLite fragmentado: `prime6_3p5gb_main.tflite`, `embedder_quantized.tflite`, `per_layer_embedder_quantized.tflite`, `auxiliary.tflite`, más `tokenizer.spiece`, `tokenizer.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Gemma-4-E4B-it, convertido a un grafo LiteRT personalizado con layout fusionado para móvil. El checkpoint `ltD2S12K8ML07Gm6NL` describe una configuración split-cache D2_S12: 12 matrices `down_proj` cuantizadas a int8, 30 capas con GPTQ int4 y caché KV cuantizada a int8 por token y cabeza. La atención usa una ventana deslizante en anillo de 512 posiciones, y la decodificación aplica una regla de longitud mínima (ML07G) y una fusión de seis (merge6) sin generación de listas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El tokenizador es SentencePiece byte-idéntico al de Gemma-4, pero el vocabulario en inferencia se reduce a 31.735 identificadores mediante el fichero `.ids`, con scatter de logits y el resto a −inf. La decodificación aplica `30·tanh(x/30)` a los logits antes del scatter. El modelo no es un bundle `.litertlm` y no funciona en LiteRT-LM estándar: requiere el motor personalizado `mfa_host` / `libmfa.so`, que debe enlazar 104 entradas por nombre y cuantizar cada nueva fila KV por token y cabeza.

## Capacidades

- Generación de actas de reunión estructuradas: entre 3 y 6 temas con título y un máximo de 2.000 caracteres por parte de 32k tokens.
- Procesamiento de transcripciones con marcas de tiempo en formato `[m:ss] S1: texto`.
- Generación de títulos a partir de un outline de líneas `- 標題：首句`.
- Inferencia en una sola pasada (one-pass) sobre transcripciones largas segmentadas.
- Soporte bilingüe chino tradicional (zh-TW) e inglés.
- Ejecución on-device en CPU móvil (Cortex-A53) sin GPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Actas automáticas en aplicaciones móviles de reuniones: el modelo procesa transcripciones de hasta 32k tokens por parte y genera un resumen titulado en el propio teléfono, sin enviar datos a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Reuniones en chino tradicional: el soporte nativo de zh-TW lo hace idóneo para equipos de Taiwán o Hong Kong que necesitan actas en su variante lingüística.
- Reuniones bilingües zh/en: puede resumir transcripciones mixtas en ambos idiomas según la model card.
- Sustitución de la versión anterior en producción: la model card lo presenta explícitamente como reemplazo de mobile-v2 en Prime Minutes, con una reducción del 26 % en contradicciones por 1.000 caracteres.
- Procesamiento por lotes de transcripciones largas: la división en partes de 32k tokens con límite de 2.000 caracteres por parte permite resumir reuniones de varias horas de forma secuencial.
- Despliegue en dispositivos de gama baja: con 3,39 GB de RAM en un A53 y velocidades de 29,4 tok/s de prefill y 3,61 tok/s de decode a 4k, es viable en teléfonos de gama media sin acelerador dedicado.
- Extracción de temas y títulos para índices de búsqueda: el prompt de título genera líneas `- 標題：首句` que pueden alimentar un índice de reuniones.

## Benchmarks y rendimiento

Resultados frente a mobile-v2 en un conjunto de prueba de 54 partes, evaluados por el juez Gemini Hydrogen:

| Criterio | Prime6-3.5GB | mobile-v2 |
|---|---|---|
| Contradicciones por 1000 caracteres (ali20 / msdev / q12) | 4,63 / 2,89 / 3,16 | 6,35 / 4,69 / 3,59 (−26 %, P = 1,000) |
| Longitud ≤ 2000 caracteres por parte | 96,3 % (52/54) | no disponible |
| RAM, A53 VmHWM (4k / 32k) | 3,39 / 3,41 GB | no disponible |
| Afirmaciones no soportadas | 0 / 0,34 / 0,25 % | no disponible |
| Cobertura (d3 MCQ) | 0,692 (objetivo 0,70) | no disponible |
| Velocidad A53, prefill / decode tok/s (4k; 32k) | 29,4 / 3,61; 14,8 / 1,69 | no disponible |
| Partes completadas | 54/54 | no disponible |

No se ejecutó la puerta `ReaderRegressionGate` de la aplicación (comprobaciones A/B, puerta emparejada `move`/`weiya` de la sección §4 del checklist de aceptación de Prime Minutes), que requiere la app en un teléfono. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,39 GB (VmHWM) en Cortex-A53 con contexto de 4k y 3,41 GB con 32k; el repo ocupa 4,5 GB en disco.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU móvil. No se documentan requisitos de GPU de escritorio.
- Cabe en consumer GPU: no es el objetivo; el despliegue previsto es on-device en teléfonos con CPU ARM.
- Opciones de despliegue: exclusivamente el motor personalizado `mfa_host` / `libmfa.so` (fuente y build Android arm64 en el repositorio del motor); no es compatible con LiteRT-LM estándar, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en A53, prefill de 29,4 tok/s y decode de 3,61 tok/s con contexto de 4k; prefill de 14,8 tok/s y decode de 1,69 tok/s con 32k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prime6-3.5GB | no disponible (checkpoint 3,5 GB) | 32.768 | 4,63 contradicciones/1000 car. (ali20); cobertura 0,692 | OpenMDW-1.1 + términos Gemma | Hugging Face (LiteRT) |
| mobile-v2 (versión anterior de Prime Minutes) | no disponible | no disponible | 6,35 contradicciones/1000 car. (ali20) | no disponible | no disponible |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | términos Gemma | Hugging Face |

No se dispone de datos de benchmarks de la base Gemma-4-E4B-it ni de mobile-v2 en la información proporcionada, por lo que la comparación se limita a las métricas internas del autor.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en resumen de actas de reunión; no es un modelo de propósito general y su uso fuera de esa tarea no está validado.
- No funciona en LiteRT-LM estándar: requiere un motor personalizado (`mfa_host` / `libmfa.so`) con un contrato de 104 entradas y manipulación manual de la caché KV; la integración es compleja y específica.
- La licencia OpenMDW-1.1 se hereda de la base y el uso está además sujeto a los términos de Gemma, lo que puede imponer restricciones adicionales para uso comercial.
- La cobertura medida (0,692 en d3 MCQ) queda por debajo del objetivo declarado (0,70).
- No se ha ejecutado la puerta de regresión `ReaderRegressionGate` de la aplicación, por lo que la validación en el entorno real de producción está pendiente.
- El modelo solo soporta zh-TW y en; no se documenta soporte de otros idiomas.
- Riesgo de alucinación: aunque las afirmaciones no soportadas medidas son bajas (0–0,34 %), el modelo puede generar contenido no presente en la transcripción.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- El vocabulario reducido a 31.735 identificadores puede limitar la cobertura léxica frente al vocabulario completo de Gemma-4.

## Enlaces

- Hugging Face: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Documento de integración (secciones §11–§12): https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Repositorio del motor y README con enlace al motor `mfa_host`: https://github.com/vieenrose/meeting-summarizer
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
