# HappyGentleMan/qwen4-cantonhk852-lora

## Resumen

`qwen4-cantonhk852-lora` es un adaptador LoRA (PEFT) desarrollado por HappyGentleMan que especializa el modelo base `Qwen/Qwen4-35B-A3B` en cantonés de Hong Kong y chino tradicional de Hong Kong (`zh-HK`). Su objetivo es doble: mejorar la fluidez en cantonés auténtico y suprimir tanto glifos exclusivos del chino simplificado como vocabulario continental (por ejemplo, `小程序` o `信息`) que resultan incorrectos en el uso hongkonés.

La versión v3.0 se entrenó con DPO (Direct Preference Optimization) sobre un conjunto de 2.704 pares de preferencia repartidos en 16 dominios temáticos de Hong Kong, e incorpora un filtro `lm_head` basado en la regla de doble uso de OpenCC `STCharacters.txt` para no penalizar caracteres tradicionales legítimos. El adaptador ocupa 14,91 MB (82 tensores, 7.446.528 parámetros, r=16, `lora_alpha=16`) y se entrenó con QLoRA de 4 bits sobre una única GPU NVIDIA L4 de 24 GB.

Es relevante porque demuestra que un adaptador de bajo rango muy pequeño puede corregir de forma medible la deriva hacia el chino simplificado y el vocabulario continental que afecta a los modelos multilingües entrenados mayoritariamente en datos de China continental, manteniendo la retención de capacidades generales (código, inglés, razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen/Qwen4-35B-A3B; módulos objetivo `q_proj, k_proj, v_proj, o_proj, lm_head` |
| Parametros totales | 7.446.528 parámetros en el adaptador (82 tensores, 14,91 MB); el modelo base no se distribuye en este repo |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en la model card (limitada por el modelo base) |
| Tipos de cuantizacion | Adaptador en BF16; entrenado con QLoRA de 4 bits. No se documentan cuantizaciones GGUF del adaptador |
| Idiomas soportados | yue (cantonés), zh (chino tradicional de Hong Kong, `zh-HK`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (`r=16`, `lora_alpha=16`) aplicado sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y sobre `lm_head` del modelo base `Qwen/Qwen4-35B-A3B`. Se entrenó con DPO en QLoRA de 4 bits sobre una NVIDIA L4 de 24 GB, resumiendo desde un adaptador intermedio de DPO v2. Hiperparámetros: 1 época, `lr 3.5e-6`, `beta 0.15`, `max_length=1536`, `max_prompt_length=512`, `batch size 1`, `grad_accum=8`, `adamw_8bit`. Resultados de entrenamiento: `eval_loss 0.5473`, `rewards/margins +0.4121`, `rewards/accuracies 81,29 %`.

El conjunto de datos v3 contiene 2.704 filas (2.565 de entrenamiento y 139 de validación) sin solapamiento de prompts entre particiones, repartidas en 16 dominios hongkoneses (cantonés puro, código, vocabulario técnico, ortografía de doble uso, code-switching laboral, escrito formal, finanzas, inmuebles, transporte, cultura, traducción inglés-cantonés, etc.). Se añadieron 20 pares on-policy cosechados del modelo base en producción (Splash) y 300 pares de replay general en inglés, código y razonamiento. La innovación técnica destacable es el filtro `lm_head` basado en la regla de doble uso de OpenCC `STCharacters.txt`: libera caracteres simplificados que también son tradicionales válidos (`几`, `干`, `涌`, `唇`, `栗`, etc.) y suprime compuestos exclusivamente simplificados, con `gamma_simp=4.5` y penalizaciones de `-4.0` para tokens continentales verificados (`信息`, `視頻`, `小程序`, `屏幕`, `芯片`) y `-6.5` específicamente para `小程序`. El autor declara que todos los tensores son originales, sin pesos de terceros.

## Capacidades

- Generación de texto en cantonés de Hong Kong y chino tradicional de Hong Kong, con supresión de glifos simplificados y vocabulario continental.
- Traducción inglés-cantonés (dominio `en_to_hk_translation` presente en el dataset).
- Razonamiento multiturno en cantonés (dominio `hk_multiturn_reasoning`).
- Code-switching laboral (cantonés e inglés en entornos de trabajo de Hong Kong).
- Escritura formal en chino tradicional de Hong Kong (dominio `hk_formal_written`).
- Vocabulario técnico y de programación en hongkonés (dominios `hk_coding_tech` y `hk_tech_vocab`).
- Dominios sectoriales: finanzas, inmuebles, salud, transporte y distritos, alimentación, cultura y entretenimiento.
- Preservación de cadenas en chino simplificado cuando el contexto lo exige (verificado con Playwright, `leaks=[]`).
- Retención de capacidades generales de código, inglés y recuperación en contexto largo (2/2 en la evaluación del autor).
- Soporte de tool calling y agentes: no disponible (no se documenta en la model card).

## Casos de uso

- Atención al cliente en Hong Kong: el adaptador responde en cantonés natural con ortografía tradicional correcta, evitando el vocabulario continental que delata a los modelos entrenados en datos de China continental; adecuado para chats de soporte multi-turno en comercio, banca o telecomunicaciones locales.
- Localización de productos y documentación a `zh-HK`: traducción de textos de marketing, manuales o interfaces al chino tradicional de Hong Kong con supresión de términos como `信息` o `小程序` que resultan ajenos al lector hongkonés.
- Generación de contenido editorial y redes sociales en cantonés: creación de publicaciones, guiones o respuestas con fluidez cantonesa (el autor mide un aumento del 39 % en el uso de `嘅` respecto a la versión anterior).
- Asistentes internos en entornos laborales con code-switching: atención de consultas en oficinas de Hong Kong donde se mezcla cantonés, inglés y terminología técnica.
- Soporte en dominios regulados locales: consultas sobre finanzas, inmuebles o salud con terminología hongkonesa y registro formal tradicional.
- Preservación de cadenas técnicas en pipelines de software: el adaptador mantiene intactas las cadenas en chino simplificado cuando aparecen en código o configuraciones (verificado con Playwright), lo que permite usarlo en herramientas de desarrollo sin corromper literales.
- Evaluación comparativa de adaptadores LoRA: por su tamaño (14,91 MB) y su metodología documentada (DPO, filtro `lm_head`, benchmark ciego de 4 vías), sirve como caso de estudio reproducible para especialización lingüística de bajo coste.

## Benchmarks y rendimiento

El autor publica un benchmark ciego de 4 vías entre versiones del adaptador (`v2.2`, `v3-mid`, `v3-final`, `v3-final-soft`):

| Metrica | v2.2 | v3-mid | v3-final | v3-final-soft (ganador) |
|---|---:|---:|---:|---:|
| Fallos reales (no artefacto) | 0 | 1 | 0 | 0 |
| Fugas de simplificado (`content`) | 0 | 0 | 0 | 0 |
| Fugas de tecnicismos continentales | 0 | 0 | 0 | 0 |
| Errores de posesivo `既` | 0 | 1 | 0 | 0 |
| Ocurrencias de `嘅` (fluidez cantonesa) | 31 | 34 | 34 | 43 (+39 %) |
| Preservación de cadenas simplificadas (Playwright) | — | — | — | 100 % (`leaks=[]`) |
| Retención general (código/inglés/needle) | 2/2 | 2/2 | 2/2 | 2/2 |

Métricas de entrenamiento DPO de v3.0: `eval_loss 0.5473`, `rewards/margins +0.4121`, `rewards/accuracies 81,29 %`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 14,91 MB en BF16; el requisito real lo marca el modelo base `Qwen/Qwen4-35B-A3B`, cuyos requisitos de VRAM no se detallan en la model card.
- Entrenamiento verificado en una única NVIDIA L4 de 24 GB con QLoRA de 4 bits, sin OOM y sin necesidad de A100.
- GPU recomendadas para inferencia: no disponible en la información proporcionada (depende del modelo base).
- Cabida en GPU de consumo: no disponible (depende del modelo base y de su cuantización).
- Opciones de despliegue: el autor menciona despliegue en producción sobre Splash (`:8093`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen4-cantonhk852-lora` v3.0 | 7,45 M (adaptador LoRA) sobre Qwen4-35B-A3B | no disponible | Cantonés HK y tradicional HK, DPO + filtro `lm_head` | apache-2.0 | Hugging Face (6 descargas, 0 likes) |
| Modelo base `Qwen/Qwen4-35B-A3B` | no disponible en esta ficha | no disponible | Modelo generalista multilingüe | no disponible | Hugging Face |
| Otros adaptadores LoRA de cantonés | no disponible | no disponible | Especialización lingüística | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar el modelo base `Qwen/Qwen4-35B-A3B`; no es un modelo autónomo.
- El adaptador está entrenado específicamente para cantonés de Hong Kong y chino tradicional de Hong Kong; su comportamiento fuera de esos idiomas depende del modelo base y puede degradarse.
- La evaluación de rendimiento la publica el propio autor con un benchmark interno de 4 versiones, sin comparación con modelos externos ni conjuntos de evaluación estándar; los resultados deben interpretarse con cautela.
- El conjunto de datos se sintetizó con un pipeline de Gemini 4 Neon + Auto, con 20 pares on-policy adicionales; puede heredar sesgos de esos datos.
- El filtro `lm_head` suprime vocabulario continental; en contextos donde el chino simplificado o los términos continentales sean legítimos (por ejemplo, citas o contenido dirigido a China continental), el modelo puede verse penalizado, aunque el autor reporta preservación del 100 % en cadenas de Playwright.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- El repositorio tiene un tamaño de 0,0 GB reportado y muy baja adopción (6 descargas, 0 likes); no hay evidencia de uso en producción más allá de la mención del autor a Splash.
- No se documentan cuantizaciones GGUF ni soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/HappyGentleMan/qwen4-cantonhk852-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCC `STCharacters.txt` (referencia citada para el filtro de ortografía): no disponible como enlace en la información proporcionada
