# Laksh99/inkling-2-mini-indic-wisdom-v2-indic-lora

## Resumen

El modelo `inkling-2-mini-indic-wisdom-v2-indic-lora` es un adaptador LoRA de PEFT de rango 32 publicado por el usuario Laksh99 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de 26B parámetros con arquitectura "looped". El adaptador especializa el modelo base en ocho idiomas índicos (hindi, bengalí, tamil, telugu, kannada, malayalam, maratí y guyaratí) más inglés, y está entrenado para responder de forma anclada y literal a contenidos de 15 clásicos canónicos de filosofía y arte de gobierno de la India.

El problema que aborda es la pérdida de fidelidad textual y pureza de escritura cuando un modelo generalista multilingüe responde sobre textos clásicos en idiomas índicos: el adaptador busca mejorar la recuperación literal (verbatim) y evitar distractores, con un pipeline declarado de tipo reinforcement-learning. Se distribuye como pesos safetensors de PEFT (1,5 GB en el repositorio) bajo licencia Apache 2.0.

Es relevante ahora por su enfoque poco común: un LoRA de dominio muy estrecho (filosofía y gestión índica) entrenado con SFT más RL en vivo mediante el sampler de Tinker, y porque publica un benchmark propio de ocho idiomas con desglose por lengua. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y el adaptador depende por completo del modelo base para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer looped de 26B (modelo base Inkling-2-Mini) |
| Parámetros totales | No disponible para el adaptador; modelo base de 26B |
| Parámetros activos | No aplica (el adaptador no es MoE; el base Inkling-2-Mini no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, rango 32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 sobre el modelo `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un modelo de 26B parámetros con arquitectura "looped". El adaptador se entrena en dos fases declaradas: una fase de SFT multilingüe sobre ocho idiomas índicos y una fase de RL "en vivo" mediante `StableReinforce` usando el sampler de Tinker (checkpoint `tinker://dde20f31-7546-54e2-b02f-8b9f8a46aa6c:train:0/sampler_weights/indic_wisdom_v2_indic_rl_final`). El dataset declarado es `Laksh99/indic-wisdom-niti-verified`, y el entrenamiento está anclado de forma literal a 15 clásicos canónicos de filosofía y arte de gobierno indios.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la mezcla de idiomas durante el SFT ni los detalles del algoritmo de RL más allá del nombre `StableReinforce`. Tampoco se documentan innovaciones de decodificación (decodificación especulativa, atención lineal, etc.) en el adaptador, que hereda las del modelo base sin que estas se detallen.

## Capacidades

- Generación de texto multilingüe en ocho idiomas índicos (hindi, bengalí, tamil, telugu, kannada, malayalam, maratí, guyaratí) e inglés.
- Recuperación literal (verbatim) de pasajes de 15 clásicos canónicos de filosofía y arte de gobierno indios.
- Respuesta anclada a fuentes: el benchmark propio mide "Gold Recall", "Verbatim OK" y "Distractor-Free", lo que sugiere capacidad de ceñirse al texto de referencia y evitar distractores.
- Pureza de escritura por idioma (métrica "Script Purity"), es decir, generar en el sistema de escritura correcto de cada lengua.
- Manejo de trampas (métrica "Trap Acc"), orientado a no caer en preguntas engañosas sobre el corpus.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Consulta de textos clásicos índicos con fidelidad literal: el adaptador está entrenado para recuperar pasajes verbatim de 15 clásicos, por lo que sirve para un asistente que cite fragmentos originales en hindi, tamil o telugu sin parafrasear en exceso.
- Aplicación educativa multilingüe: un portal que explique conceptos de filosofía y arte de gobierno indios a estudiantes en su lengua materna, aprovechando la cobertura de ocho idiomas índicos y la métrica de pureza de escritura.
- Generación de contenido editorial en lenguas índicas: redacción de artículos o resúmenes sobre filosofía índica en bengalí, maratí o guyaratí, donde el adaptador mejora la recuperación de fuentes frente al base según su benchmark.
- Evaluación comparativa de adaptadores: el benchmark `IndicWisdom-Bench-Indic` con desglose por idioma permite usar este LoRA como referencia en experimentos de ajuste fino multilingüe.
- Asistente de estudio con control de distractores: escenarios donde el usuario plantea preguntas trampa y se espera que el modelo no invente citas, apoyándose en la métrica "Trap Acc" reportada.
- Despliegue de bajo coste sobre el modelo base: al ser un LoRA de 1,5 GB, se puede cargar junto al base en un servidor con PEFT y servir distintas variantes (base, v1.0 inglesa, v2.0 índica) sin duplicar los pesos completos.

## Benchmarks y rendimiento

Resultados publicados por el autor en `IndicWisdom-Bench-Indic` (N = 297 en 8 idiomas):

| Modelo | Strict Pass | Script Purity | Gold Recall | Verbatim OK | Distractor-Free | Multi-Text OK | Trap Acc | Avg Reward |
|---|---|---|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B) | 63,3% | 95,62% | 91,94% | 95,29% | 65,32% | 92,74% | 93,88% | 0,8946 |
| v1.0 English LoRA (26B) | 52,53% | 76,77% | 82,66% | 83,5% | 62,63% | 83,87% | 79,59% | 0,5355 |
| v2.0 Indic SFT+RL LoRA (26B, 8 idiomas) | 68,69% | 87,88% | 83,87% | 85,52% | 71,38% | 84,68% | 89,8% | 0,8577 |
| Base Inkling-2-Small (594B MoE) | 62,63% | 94,95% | 92,34% | 94,95% | 62,63% | 93,95% | 97,96% | 0,9062 |

Desglose por idioma del adaptador v2.0:

| Idioma | N | Strict Pass | Script Purity | Verbatim OK | Trap Acc | Avg Reward |
|---|---|---|---|---|---|---|
| Hindi | 37 | 81,08% | 97,3% | 97,3% | 100,0% | 1,1892 |
| Bengalí | 36 | 58,33% | 88,89% | 86,11% | 80,0% | 0,7278 |
| Tamil | 38 | 65,79% | 86,84% | 86,84% | 100,0% | 0,8013 |
| Telugu | 38 | 65,79% | 76,32% | 76,32% | 100,0% | 0,7342 |
| Kannada | 37 | 75,68% | 91,89% | 86,49% | 100,0% | 0,9892 |
| Malayalam | 37 | 64,86% | 81,08% | 81,08% | 66,67% | 0,7351 |
| Maratí | 36 | 63,89% | 88,89% | 80,56% | 100,0% | 0,7278 |
| Guyaratí | 38 | 73,68% | 92,11% | 89,47% | 71,43% | 0,9526 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 26B. Como referencia orientativa, un modelo de 26B en FP16 requiere del orden de 52 GB de VRAM solo para pesos, y en cuantización de 4 bits del orden de 13-15 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, cabría esperar A100 80 GB o H100 para FP16, sin confirmación del autor.
- ¿Cabe en GPU de consumo? No disponible. Con cuantización agresiva del base podría ser posible en GPUs de 24 GB, pero no está documentado.
- Opciones de despliegue: PEFT (librería declarada), con integración en el sampler de Tinker según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-indic-wisdom-v2-indic-lora | LoRA r32 sobre base 26B | No disponible | Filosofía y arte de gobierno índico, 8 idiomas | Apache 2.0 | Hugging Face (0 descargas) |
| Base Inkling-2-Mini | 26B | No disponible | Modelo generalista | No disponible | Hugging Face |
| v1.0 English LoRA (mismo autor) | LoRA sobre base 26B | No disponible | Dominio en inglés | No disponible | Hugging Face |
| Base Inkling-2-Small | 594B MoE | No disponible | Modelo generalista de mayor escala | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo autor y modelo base porque no se dispone de información sobre adaptadores equivalentes de otros proyectos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` (26B), con el coste de hardware asociado.
- El benchmark es propio del autor (`IndicWisdom-Bench-Indic`, N = 297) y no ha sido validado de forma independiente; los resultados deben interpretarse con cautela.
- El adaptador mejora el "Strict Pass" frente al base (68,69% vs 63,3%), pero empeora en "Script Purity" (87,88% vs 95,62%), "Gold Recall" (83,87% vs 91,94%) y "Verbatim OK" (85,52% vs 95,29%), lo que indica una pérdida de fidelidad literal respecto al base en varias métricas.
- El rendimiento es muy desigual por idioma: hindi alcanza 81,08% de Strict Pass mientras el bengalí cae al 58,33%, y el telugu presenta una pureza de escritura del 76,32%.
- Riesgo de alucinación en citas: aunque el entrenamiento busca anclaje literal, no hay garantía de que las citas generadas correspondan a los textos originales; conviene verificar contra la fuente.
- Dominio muy estrecho (filosofía y arte de gobierno indios): fuera de ese corpus el adaptador puede degradar el comportamiento generalista del base.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse por separado.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- No se documentan limitaciones de contexto ni soporte de tool calling, agentes o multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Laksh99/inkling-2-mini-indic-wisdom-v2-indic-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/Laksh99/indic-wisdom-niti-verified
- Aplicación en vivo: https://dharma-niti-studio.vercel.app
- Checkpoint Tinker: `tinker://dde20f31-7546-54e2-b02f-8b9f8a46aa6c:train:0/sampler_weights/indic_wisdom_v2_indic_rl_final` (referencia interna de la model card, no es una URL web)
