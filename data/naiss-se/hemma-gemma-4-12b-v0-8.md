# naiss-se/hemma-gemma-4-12b-v0.8

## Resumen

Hemma Gemma-4-12B v0.8, con el identificador interno `hemma-gemma-0.8-flow`, es un modelo de lenguaje denso de 12B parámetros entrenado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) mediante post-entrenamiento en sueco sobre `naiss-se/hemma-gemma-4-12b-v0.7`, que a su vez deriva de Google Gemma 4 12B. El modelo está orientado a generación de texto en sueco con énfasis en *klarspråk* (lenguaje claro administrativo), corrección gramatical y concisión.

La versión 0.8 se centra en corregir la verbosidad excesiva de la 0.7 y mejorar la calidad de la prosa en sueco, manteniendo el soporte de inglés. El post-entrenamiento se realizó con técnicas de RL verificable (RLVR) y GRPO sobre entornos de trabajo y sector público suecos, con un coste declarado de 1,75 GPU-horas en una GPU NVIDIA Hopper de Berzelius.

Su relevancia radica en ser un ejemplo de adaptación especializada de un modelo base grande a un idioma de menor representación (sueco) con recursos académicos limitados, y en su enfoque explícito en calidad lingüística medible mediante rúbricas y benchmarks deterministas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4) |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no documentadas) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | safetensors (repo de 24,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~12B parámetros derivado de `google/gemma-4-12b-it` a través de la versión intermedia `naiss-se/hemma-gemma-4-12b-v0.7`. No se trata de un modelo entrenado desde cero: la etapa documentada es post-entrenamiento en sueco sobre el checkpoint 0.7, con una sola ejecución de 1,75 GPU-horas en una GPU NVIDIA Hopper dentro del clúster NAISS Berzelius.

El entrenamiento emplea RLVR (reinforcement learning with verifiable rewards) y GRPO sobre el dataset `naiss-se/svenska-rl` (licencia CC-BY-4.0), que contiene entornos verificables de trabajo y sector público en sueco, complementado con estadísticas oficiales suecas de SCB y Kolada (CC0-1.0) para tareas deterministas de razonamiento sobre datos y tablas. La model card no detalla el número total de tokens de entrenamiento ni la composición completa del dataset.

La innovación principal de la versión 0.8 es la reducción de la verbosidad: la longitud media de respuesta pasa de 854,4 palabras en 0.7 a 232,6 palabras en 0.8 en el conjunto de evaluación *Kolla-Snabbt*, manteniendo la calidad según rúbrica.

## Capacidades

- Generación de texto en sueco e inglés con registro administrativo y *klarspråk*.
- Reescritura y simplificación de textos burocráticos o técnicos.
- Razonamiento sobre datos y tablas de estadísticas oficiales suecas (SCB, Kolada).
- Generación de textos informativos de dominio público (sanitario, administrativo).
- Redacción controlada en longitud y tono (concisión, registro formal o cercano).
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.

## Casos de uso

- Reescritura de textos administrativos a *klarspråk*: el modelo convierte párrafos legales o burocráticos en tres frases claras, como muestra el ejemplo de la model card con una notificación de complemento de expediente. Es adecuado por su entrenamiento específico en este estilo.
- Atención al ciudadano en administraciones públicas suecas: puede generar respuestas claras y concisas en sueco con tono cercano, reduciendo la verbosidad que caracterizaba a la versión anterior.
- Generación de información sanitaria para pacientes: el ejemplo de la model card sobre una resonancia magnética muestra que puede producir textos estructurados con secciones y avisos de seguridad.
- Razonamiento sobre estadísticas oficiales: entrenado con datos de SCB y Kolada, puede responder preguntas deterministas sobre tablas y cifras públicas suecas.
- Redacción de contenido editorial en sueco: el ejemplo de reflexión sobre el otoño en Suecia indica capacidad para prosa creativa controlada en longitud.
- Evaluación interna de calidad lingüística: su rúbrica de *klarspråk* en cinco dimensiones lo hace útil como generador de referencia en pipelines de evaluación de sueco.
- Traducción y adaptación inglés-sueco: soporta ambos idiomas, aunque no se documentan benchmarks de traducción.

## Benchmarks y rendimiento

Evaluación interna en NAISS Berzelius. La evaluación completa de EuroEval en sueco está en curso según la model card.

Rúbrica de *klarspråk* en sueco (5 dimensiones, 60 prompts, juez `gemma-4-31B-it`):

| Modelo | Global (/5) | Global (/100) | Errores lingüísticos | Gramática y concordancia | Sentido idiomático | Klarspråk | Fidelidad | Concisión y flujo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.7 | 4,53 | 90,5 | 56 | 4,73 | 4,60 | 4,87 | 4,68 | 3,75 |
| **v0.8** | **4,78** | **95,5** | **42** | **4,92** | **4,67** | **4,97** | **4,75** | **4,58** |

Comparación por pares con intercambio de posición (*Kolla-Snabbt*, 16 prompts, juez `gemma-4-31B-it`):

| Métrica | v0.7 | v0.8 |
|---|---:|---:|
| Tasa de victoria por pares (v0.8 vs v0.7) | — | 81,25% (10 victorias decisivas, 0 derrotas, 6 empates) |
| Longitud media de respuesta | 854,4 palabras (13/16 > 500) | 232,6 palabras (1/16 > 500) |
| Contaminación CJK / no sueco | 0 | 0 |
| Rúbrica *klarspråk* (16 prompts) | — | 4,89 / 5 (97,76 / 100) |

Benchmarks deterministas internos:

| Benchmark | v0.8 |
|---|---:|
| `sv_open_data_60` (60 tareas verificadas de municipios/SCB/Kolada) | 86,67% (52/60) |
| Proxy estructural sueco (LIX, recuento de palabras/frases, diacríticos, colación) | 0,6328 |
| EuroEval Swedish (split test) | en curso |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamaño (~12B parámetros), en FP16/BF16 requiere aproximadamente 24 GB de VRAM; en cuantización de 8 bits, ~12-13 GB; en 4 bits, ~7-8 GB.
- GPU recomendadas: el entrenamiento se realizó en una GPU NVIDIA Hopper (H100/H200) de NAISS Berzelius. Para inferencia en FP16 se recomienda A100 40/80 GB, H100 o L40S.
- Compatibilidad con GPU de consumo: con cuantización de 4 bits puede caber en RTX 4090 (24 GB) y, con margen ajustado, en GPUs de 16 GB; no hay datos oficiales confirmados.
- Opciones de despliegue: no documentadas en la model card. El formato safetensors es compatible con vLLM, TGI y transformers; la conversión a GGUF para llama.cpp u Ollama no está publicada en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemma Gemma-4-12B v0.8 | ~12B denso | no disponible | Sueco (*klarspråk*, sector público) | Gemma | Hugging Face (naiss-se) |
| Hemma Gemma-4-12B v0.7 | ~12B denso | no disponible | Sueco (versión base) | Gemma | Hugging Face (naiss-se) |
| Google Gemma 4 12B IT | ~12B denso | no disponible | Multilingüe general | Gemma | Hugging Face (google) |
| Modelos suecos tipo GPT-SW3 | no disponible | no disponible | Sueco generalista | no disponible | AI Sweden |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única comparación documentada es v0.8 frente a v0.7 en la rúbrica de *klarspråk* y en *Kolla-Snabbt*.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: no evaluado explícitamente; el modelo se apoya en RLVR sobre datos verificables, pero no hay métricas de fidelidad factual fuera del conjunto de entrenamiento.
- Limitaciones de idioma: el entrenamiento se centra en sueco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea inferior al del modelo base Gemma 4.
- Longitud de contexto: no documentada; conviene verificarla antes de usos con ventanas largas.
- Restricciones de licencia: licencia Gemma de Google, con términos de uso comercial sujetos a la política de Gemma; es necesario revisar las condiciones vigentes antes de desplegar en producción.
- Caveats de producción: la evaluación completa de EuroEval está en curso; los resultados actuales provienen de evaluaciones internas con un juez LLM (`gemma-4-31B-it`), lo que introduce dependencia del juez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación externa de la comunidad.
- No hay cuantizaciones publicadas ni guías de despliegue; el integrador debe generarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8
- Modelo base (v0.7): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Dataset de RL sueco: https://huggingface.co/datasets/naiss-se/svenska-rl
- Modelo original Gemma 4 12B IT: https://huggingface.co/google/gemma-4-12b-it
- NAISS Berzelius (infraestructura de cómputo): no se proporciona enlace en la información disponible.
