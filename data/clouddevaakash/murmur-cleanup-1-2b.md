# clouddevaakash/murmur-cleanup-1.2b

## Resumen

Murmur Cleanup 1.2B es un ajuste fino (fine-tune) especializado del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario clouddevaakash para la aplicación de dictado offline Murmur en macOS. Su única tarea es la limpieza de texto dictado: recibe una transcripción en bruto y devuelve el texto corregido, aplicando presets de tono, modo (email, notas, prompt), vocabulario personalizado y contexto de pantalla. No es un modelo de propósito general, sino un componente de producción embebido en una app de escritorio.

El modelo parte de la arquitectura LFM2 de LiquidAI, con 1.170.340.608 parámetros reales almacenados en safetensors, y se distribuye cuantizado a 4 bits uniforme en formato MLX (group size 32), lo que reduce el repositorio a 0,7 GB. Se entrenó mediante QLoRA (rango 64, 3 épocas) sobre datos de limpieza de dictado etiquetados con Opus, e incorpora ejemplos específicos de email, negaciones, énfasis, nombres y números.

Su relevancia práctica radica en que sustituye a una ruta en la nube (gpt-oss-120b) en el 67% de las comparaciones de selección, con una latencia mediana de 0,42 s en un Apple M3 y una tasa de fallos graves del 3,4% antes del guard en dispositivo de la propia app. Es, por tanto, un caso de estudio de destilación de tareas muy estrechas hacia modelos pequeños ejecutables en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (model_type: lfm2), transformer de LiquidAI |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada limitada a 512 tokens nuevos de salida) |
| Tipos de cuantización | 4-bit uniforme MLX, group size 32 |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | safetensors (MLX), repositorio de 0,7 GB |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct |
| Librería | mlx |
| Pipeline | text-generation |
| Descargas | 287 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de LiquidAI, identificada en la model card como `model_type: lfm2`, con 1,17 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino QLoRA con rango 64 durante 3 épocas, tras lo cual los adaptadores se fusionaron con los pesos base y el conjunto resultante se cuantizó a 4 bits uniforme en MLX con group size 32. No se detallan en la información disponible ni el número de tokens de entrenamiento ni la composición completa del dataset.

Los datos de entrenamiento son etiquetas generadas por Opus, las mismas que alimentaron Murmur Cleanup 2B revisión 6, más 800 ejemplos del preset Email y 300 ejemplos centrados en detalles críticos de significado (negaciones, énfasis, nombres, números y trampas de contexto de pantalla). La inferencia se realiza con temperatura 0, plantilla de chat del tokenizer y un máximo de 512 tokens nuevos; el prompt de sistema es `Clean up this dictation.` y la entrada admite cabeceras opcionales de tono, modo, vocabulario (hasta 12 términos) y contexto de pantalla (hasta 400 caracteres, nunca junto con `[mode:]`). La salida es únicamente el texto limpio.

## Capacidades

- Limpieza de texto dictado: corrección de transcripciones en bruto preservando el significado original.
- Aplicación de tono: cabecera `[tone: formal]` para estilo profesional; sin cabecera se aplica el estilo Polish.
- Presets de reescritura: `[mode: email|notes|prompt]` para transformar el dictado en correo, notas o prompt.
- Vocabulario personalizado: hasta 12 términos vía `[vocab: a; b]` para respetar nombres y jerga.
- Uso de contexto de pantalla: hasta 400 caracteres de contexto visible para desambiguar el dictado.
- Manejo de detalles críticos: entrenado explícitamente para negaciones, énfasis, nombres y números.
- Generación de texto conversacional y text-generation genérica, heredada del modelo base instruct.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Limpieza de dictado en la app Murmur: el modelo se descarga y ejecuta dentro de la aplicación macOS para convertir transcripciones en bruto en texto legible sin salir del dispositivo, con una latencia mediana de 0,42 s en un Apple M3.
- Redacción de correos por voz: con `[mode: email]` el modelo reescribe el dictado con estructura de correo, apoyándose en los 800 ejemplos específicos de este preset incluidos en el entrenamiento.
- Toma de notas rápida: `[mode: notes]` transforma un dictado desordenado en notas estructuradas; en la evaluación fue el preset con mayor preferencia frente a la revisión 6 (57%).
- Generación de prompts por voz: `[mode: prompt]` convierte una descripción hablada en un prompt utilizable, adecuado para flujos de trabajo con asistentes.
- Dictado con jerga o nombres propios: la cabecera `[vocab: ...]` permite fijar hasta 12 términos para que el modelo respete nombres de personas, productos o acrónimos técnicos.
- Desambiguación con contexto de pantalla: `[screen: ...]` aporta hasta 400 caracteres del contenido visible para resolver referencias ambiguas del dictado.
- Alternativa local a la nube en dictado: al ser preferido sobre gpt-oss-120b en el 67% de las comparaciones de selección, sirve como ruta por defecto en entornos sin conectividad o con requisitos de privacidad.
- Integración en pipelines de escritorio MLX: al cargarse con mlx-swift-lm mediante el runner de Murmur, encaja en aplicaciones Swift/macOS que necesiten inferencia local de bajo consumo.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test retenido de 290 filas (Polish, Professional y presets Email/Notes/Prompt), en Apple M3 a 4 bits, con preferencia por pares ciega juzgada por tres modelos:

| Métrica | Murmur Cleanup 1.2B | Murmur Cleanup 2B rev. 6 |
|---|---|---|
| Preferencia global frente a rev. 6 | 49% | referencia |
| Polish | 52% | referencia |
| Professional | 47% | referencia |
| Email | 48% | referencia |
| Notes | 57% | referencia |
| Prompt | 42% | referencia |
| Fallos graves (cambio de significado, contenido omitido, instrucciones ejecutadas) | 3,4% | 2,1% |
| Latencia mediana (290 filas, Apple M3) | 0,42 s | 0,67 s |
| Latencia p95 | 1,11 s | 1,72 s |
| Clips por encima de 1,5 s | 0,7% | 9% |

Además, en el conjunto de selección de 290 filas fue preferido sobre la ruta en nube (gpt-oss-120b con prompts de producción) en el 67% de las comparaciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,7 GB en 4-bit MLX; en memoria unificada de Apple el consumo es del orden de 1 GB o inferior, aunque no se especifica una cifra exacta.
- GPU recomendadas: Apple Silicon (la evaluación se hizo en un Apple M3); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, por tamaño (1,17B en 4 bits), aunque el formato MLX está orientado a Apple Silicon y no a CUDA.
- Opciones de despliegue: MLX y mlx-swift-lm mediante el `LocalCleanupRunner` de Murmur (requiere el shim de configuración LFM2.5 del PR #128). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,42 s y p95 de 1,11 s por clip de 290 filas en Apple M3; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murmur Cleanup 1.2B | 1,17B | no disponible | Limpieza de dictado (fine-tune QLoRA) | LFM Open License v1.0 | Hugging Face, MLX 4-bit |
| Murmur Cleanup 2B rev. 6 | no disponible (≈2B) | no disponible | Limpieza de dictado | no disponible | Uso interno en Murmur |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | Instructivo general | LFM Open License v1.0 | Hugging Face |
| gpt-oss-120b | 120B | no disponible | LLM general en nube | no disponible | Ruta en nube de Murmur |

Frente a la revisión 6 de 2B, este modelo es aproximadamente 1,6 veces más rápido y gana en el preset Notes (57%), pero pierde en Prompt (42%) y tiene más fallos graves (3,4% frente a 2,1%). Frente al LFM2.5-1.2B-Instruct original, está especializado en limpieza de dictado y cuantizado a 4 bits. Frente a gpt-oss-120b, es preferido en el 67% de las comparaciones de selección y elimina la dependencia de la nube.

## Limitaciones y advertencias

- Modelo de tarea única: no está pensado para generación general, razonamiento abierto ni código; su uso fuera de la limpieza de dictado no está validado.
- Solo inglés: la model card declara `en` como único idioma; no se garantiza comportamiento en castellano u otros idiomas.
- Fallos graves del 3,4%: cambios de significado, contenido omitido o ejecución de instrucciones presentes en el dictado; la app mitiga con un guard en dispositivo que revierte a la transcripción original.
- Riesgo de alucinación y de obediencia a instrucciones: el 3,4% de fallos incluye casos de instrucciones ejecutadas, un riesgo relevante si el texto dictado contiene órdenes.
- Dependencia de la app: el modelo está diseñado para cargarse con el runner de Murmur y el shim de configuración del PR #128; su uso fuera de ese entorno requiere trabajo de integración.
- Licencia LFM Open License v1.0: permite uso comercial solo a organizaciones por debajo del umbral de ingresos indicado en la licencia; conviene revisarla antes de producción.
- Formato MLX 4-bit: no hay pesos en otros formatos (GGUF, safetensors completos) en el repositorio, lo que limita el despliegue fuera de Apple Silicon.
- Sin datos de contexto máximo ni de composición completa del dataset de entrenamiento, lo que dificulta auditar sesgos.
- El modelo está modificado respecto al original (fine-tune y cuantización), por lo que las garantías del modelo base no se trasladan automáticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-1.2b
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- App Murmur: https://murmurdictation.com
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
