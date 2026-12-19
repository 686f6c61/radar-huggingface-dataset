# Aryangarg27/adaption_empathetic_guidance_pairs

## Resumen

`adaption_empathetic_guidance_pairs` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, un modelo de mezcla de expertos (MoE) de 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos. Lo desarrolla el usuario Aryangarg27 utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, y se publica en Hugging Face como un repositorio de adaptadores de 0,1 GB, no como un modelo completo.

El adaptador está especializado en respuestas de orientación empática: se entrenó con 28 881 filas de datos adaptados con una distribución de dominios muy sesgada hacia el ámbito médico (44 %), seguido de belleza (5 %), ciencia, código, legal y matemáticas (4 % cada uno). El objetivo es ajustar el comportamiento conversacional del modelo base para tareas de asesoramiento y guía en contextos sensibles, manteniendo las capacidades generales del modelo Qwen subyacente.

Es relevante porque ejemplifica el patrón actual de personalización eficiente: en lugar de reentrenar un modelo MoE de 35B, se publica un adaptador LoRA de rango 64 y 0,1 GB que se fusiona con el base en inferencia. No obstante, el modelo tiene 0 descargas y 0 likes, no incluye benchmarks publicados y su licencia es "other" sin especificar, por lo que debe tratarse como un experimento de investigación más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE `Qwen/Qwen3.6-35B-A3B` |
| Parametros totales | 35B en el modelo base; adaptador LoRA de rango 64 (tamano de repo 0,1 GB) |
| Parametros activos | ~3B en el modelo base (MoE, segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base soporta cuantizacion 4-bit con bitsandbytes (segun tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin especificar terminos) |
| Formato de pesos | safetensors (adaptador PEFT); el base en formato nativo de Qwen |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos por token. El LoRA se entrenó con rango 64, alpha 128, dropout 0 y módulos entrenables `q_proj, k_proj, v_proj, o_proj` (solo las proyecciones de atención, no las MLP). El entrenamiento usó SFT en formato chat con 5 épocas, batch size máximo, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max grad norm 1. Se entrenó en precisión mixta BF16 con pesos maestros FP32, y el adaptador se guarda directamente desde esos pesos maestros en FP32 sin cuantizar. No se menciona RLHF ni DPO; únicamente SFT.

Los datos de entrenamiento son 28 881 filas de un dataset denominado `empathetic_guidance_pairs`, con una distribución de dominios muy desequilibrada: medical 44 %, beauty 5 %, science 4 %, code 4 %, legal 4 %, math 4 %, personal-growth 3 %, agriculture 2 %, corporate-business 2 %, data-analysis-visualization 2 %, governance 2 %, personal-finance 2 %, technology 2 %, market-analysis 2 %, y una larga cola de dominios con 1 % o menos (writing-editing-communication, marketing, history, hr, parenting-family, dating, architecture-design, entertainment, real-estate, career-workplace, art, academic-education, finance, logic, literature, sports, religion, customer-service, economics, music, cooking, language, geography, news, roleplay, education, philosophy, business, coffee, how-to, politics, etc.). La model card incluye además numerosas categorías con 0 % y algunos nombres corruptos con caracteres no ASCII, lo que sugiere un proceso de generación de datos automatizado sin depuración exhaustiva.

## Capacidades

- Generación de texto conversacional en inglés con orientación empática y de asesoramiento.
- Especialización en respuestas de guía en dominios sensibles, con énfasis en el ámbito médico (44 % de los datos).
- Hereda las capacidades del modelo base Qwen3.6-35B-A3B: razonamiento, código, matemáticas y conocimiento general, aunque el adaptador solo modifica las proyecciones de atención y puede degradar ligeramente esas capacidades.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistente de orientación médica empática: el adaptador está entrenado mayoritariamente (44 %) con datos del dominio médico, por lo que puede usarse para generar respuestas de acompañamiento y guía a pacientes en consultas preliminares, siempre con supervisión profesional y sin sustituir diagnóstico clínico.
- Chatbot de apoyo emocional en atención al cliente: el modelo puede gestionar conversaciones multi-turno con tono empático en contextos de reclamaciones o incidencias, aprovechando la ventana de contexto del modelo base Qwen3.6-35B-A3B (longitud no documentada en esta ficha).
- Generación de guiones y respuestas para equipos de soporte: se puede usar para producir borradores de respuestas empáticas que los agentes humanos revisan antes de enviar, reduciendo el tiempo de redacción en casos sensibles.
- Aplicaciones de coaching personal y crecimiento personal: el adaptador cubre dominios de personal-growth, career-workplace y relationship-advice, por lo que encaja en asistentes de orientación laboral o vital.
- Filtrado y reescritura de comunicaciones corporativas: para reescribir mensajes internos o externos con un tono más empático en recursos humanos, gestión de crisis o comunicación con clientes.
- Investigación en alineación y evaluación de empatía: como artefacto de estudio para comparar cómo un LoRA de rango 64 sobre proyecciones de atención modifica el estilo conversacional de un MoE de 35B, con la ventaja de que el adaptador pesa solo 0,1 GB y se puede fusionar y descargar fácilmente.
- Prototipado de asistentes verticales: al ser un adaptador PEFT, permite experimentar con personalización por dominio sin reentrenar el modelo base, útil en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: win rate frente al modelo base en un conjunto de test held-out dentro de la distribución.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 28 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El 28 % de win rate general indica que, en la evaluación realizada por el autor, el adaptador pierde frente al modelo base en la mayoría de comparaciones, lo que sugiere que el ajuste no mejora el rendimiento general y posiblemente lo degrada fuera del dominio objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parámetros totales y ~3B activos. En BF16 requeriría aproximadamente 70 GB de VRAM; en cuantización 4-bit (bitsandbytes, según los tags) alrededor de 18-20 GB; en 8-bit unos 35 GB.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o 2x A100 40GB; para 4-bit, una RTX 4090 (24 GB) o A6000 (48 GB) es suficiente.
- Cabe en GPU de consumo: sí, en cuantización 4-bit cabe en RTX 4090, RTX 3090 (24 GB) y GPUs con 24 GB o más; en BF16 no cabe en GPUs de consumo.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers` (merge_and_unload para fusionar); el modelo base Qwen3.6-35B-A3B puede servirse con vLLM, TGI o llama.cpp si existe soporte GGUF para el base (no confirmado en la información disponible). Ollama no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, se compara con el modelo base y con adaptadores LoRA genéricos:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_empathetic_guidance_pairs | LoRA r=64 sobre 35B MoE | No disponible | Win rate 28 % vs base (general) | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Referencia | Según Qwen | Hugging Face |
| Adaptadores LoRA típicos sobre Qwen | Variable (r=8-64) | Heredado del base | No disponible | Variable | Hugging Face |

No se han identificado alternativas directamente comparables (adaptadores de orientación empática sobre Qwen3.6-35B-A3B) en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 44 % de los datos de entrenamiento es del ámbito médico, lo que puede hacer que el modelo responda con tono clínico o de asesoramiento sanitario en contextos donde no corresponde.
- Riesgo de alucinación: al ser un ajuste SFT sobre un modelo de 35B, mantiene el riesgo de alucinación del base, especialmente en dominios con pocos datos (la mayoría de categorías tienen 1 % o 0 %).
- Win rate bajo (28 % general): la única evaluación publicada sugiere que el adaptador no supera al modelo base en la mayoría de casos, por lo que su utilidad práctica es cuestionable sin una evaluación más exhaustiva.
- Limitación de idioma: solo inglés; no hay evidencia de soporte multilingüe.
- Licencia "other" sin términos especificados: no se puede confirmar el uso comercial; es necesario contactar con el autor o revisar el repositorio para conocer las restricciones.
- Calidad de los datos: la model card contiene nombres de dominio corruptos con caracteres no ASCII y categorías duplicadas, lo que indica falta de depuración en el pipeline de datos y aumenta el riesgo de comportamientos inconsistentes.
- Solo se entrenan las proyecciones de atención (q_proj, k_proj, v_proj, o_proj): las capas MLP del MoE no se ajustan, lo que limita la profundidad de la especialización.
- Repositorio sin descargas ni likes (0/0): no hay evidencia de uso comunitario ni de validación independiente.
- No se documenta la longitud de contexto efectiva ni el soporte de tool calling del adaptador fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/Aryangarg27/adaption_empathetic_guidance_pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
