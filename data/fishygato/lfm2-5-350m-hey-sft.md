# fishygato/LFM2.5-350M-hey-sft

## Resumen

`fishygato/LFM2.5-350M-hey-sft` es un ajuste fino (SFT) del modelo base `LiquidAI/LFM2.5-350M` de Liquid AI, publicado por el usuario fishygato. El modelo está especializado en la generación de comandos de shell locales y en su explicación token a token, una tarea que el autor denomina `shcue` (shell command generator & token-by-token explainer). Se distribuye exclusivamente como pesos GGUF cuantizados con iMatrix, todos por debajo de los 300 MB, lo que lo hace apto para ejecución en CPU y en hardware de muy bajos recursos.

El modelo hereda la arquitectura y el tamaño del LFM2.5-350M original: 354.483.968 parámetros totales según los safetensors del repo. El ajuste fino se realizó mediante SFT supervisado sobre conjuntos de datos curados de comandos de shell, con varias iteraciones (v1 a v4) que incrementan progresivamente el tamaño del dataset y mejoran la tasa de acierto en un benchmark interno de 106 casos, alcanzando 99/106 (93,4 %) en la versión v4.

Su relevancia práctica radica en el nicho: un modelo minúsculo, cuantizado y ejecutable localmente que convierte lenguaje natural en comandos bash y explica cada token del comando generado. Es un caso de uso muy concreto de modelos pequeños especializados, alejado de los asistentes generalistas, y resulta útil para integrar ayuda de CLI sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF con iMatrix) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (compatible con llama.cpp b12721+) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M`, un modelo de 354 millones de parámetros de Liquid AI. La model card del ajuste no detalla la arquitectura interna del base (transformer, híbrida u otra), por lo que ese dato no está disponible en la información proporcionada. El ajuste fino se realizó mediante SFT supervisado sobre conjuntos de datos curados de comandos de shell, con un esquema de datos que el autor denomina "Stage 1 JSON" y, en la versión v4, un "plan scratchpad" de dos etapas que parece mejorar la composición de comandos.

El historial de versiones documenta la evolución del entrenamiento: v1 con 3 épocas sobre un conjunto base de 2k ejemplos; v2 con 1 época sobre un conjunto ampliado de 2k (26/30 en el núcleo del benchmark); v3 con 1 época sobre 13k ejemplos (58/106 en el benchmark); y v4 con 2 épocas sobre un conjunto limpio y composicional de 8k ejemplos con scratchpad de planificación, alcanzando 99/106 (93,4 %). No se documentan datos sobre número total de tokens, composición del dataset, RLHF o DPO.

## Capacidades

- Generación de comandos de shell (bash) a partir de descripciones en lenguaje natural.
- Explicación token a token del comando generado, orientada a usuarios que necesitan entender qué hace cada parte de la línea de comandos.
- Razonamiento composicional de comandos, reforzado en la versión v4 mediante un scratchpad de planificación en dos etapas.
- Ejecución local en CPU mediante llama.cpp, sin necesidad de GPU.
- Formato de salida estructurado (JSON de "Stage 1") para integración en herramientas de CLI.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo más allá de lo que herede del modelo base.

## Casos de uso

- Asistente de terminal local: el modelo traduce peticiones en lenguaje natural ("lista los archivos modificados en las últimas 24 horas") a comandos bash, ejecutables directamente en la shell del usuario.
- Explicación educativa de comandos: dado un comando complejo con tuberías y redirecciones, el modelo descompone y explica cada token, útil en formación de administradores de sistemas.
- Integración en herramientas CLI: el proyecto `shcue` descarga y actualiza el modelo con `shcue --update-model`, de modo que el modelo actúa como motor de sugerencias dentro de una utilidad de línea de comandos.
- Entornos air-gapped o sin conectividad: al ser un GGUF de menos de 300 MB ejecutable en CPU, puede desplegarse en servidores aislados donde no se permite enviar comandos a servicios en la nube.
- Automatización de scripts en CI/CD: generación y validación de fragmentos de shell para pipelines, con la ventaja de que la inferencia es local y de bajo coste.
- Prototipado de asistentes de shell especializados: sirve como base para experimentar con SFT en dominios concretos, dado el reducido tamaño y los requisitos mínimos de hardware.

## Benchmarks y rendimiento

El autor reporta un benchmark interno de 106 casos de comandos de shell, con los siguientes resultados por versión:

| Version | Epocas / dataset | Resultado benchmark |
|---|---|---|
| v1 | 3 épocas, 2k base | no disponible |
| v2 | 1 época, 2k ampliado | 26/30 en núcleo (no equivale al total de 106) |
| v3 | 1 época, 13k | 58/106 |
| v4 | 2 épocas, 8k composicional con scratchpad | 99/106 (93,4 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para todas las cuantizaciones (218,7 MiB en Q4_K_M, 248,3 MiB en Q5_K_M, 279,8 MiB en Q6_K).
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de memoria libre es suficiente, aunque el caso de uso principal es la ejecución en CPU.
- Opciones de despliegue: llama.cpp (versión b12721 o superior), con integración directa en la herramienta `shcue`; también es compatible con el ecosistema GGUF en general (Ollama, etc., aunque no se documenta explícitamente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fishygato/LFM2.5-350M-hey-sft | 354,5 M | no disponible | LFM Open v1.0 | GGUF | Especializado en shell, <300 MB |
| LiquidAI/LFM2.5-350M | 350 M (aprox.) | no disponible | LFM Open v1.0 | safetensors / GGUF | Modelo base generalista |
| Modelos de código pequeños (p. ej. Qwen2.5-Coder-0.5B) | ~500 M | no disponible | Apache 2.0 (según versión) | safetensors / GGUF | Generales de código, no específicos de shell |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 354 M de parámetros: capacidad de razonamiento y generalización limitada fuera del dominio de comandos de shell.
- Riesgo de alucinación en comandos: puede generar sintaxis incorrecta o flags inexistentes; conviene validar antes de ejecutar en producción.
- Especialización estrecha: el ajuste está orientado a `shcue` y comandos bash; su rendimiento en otras tareas no está documentado.
- Idiomas soportados no especificados; probablemente centrado en inglés, aunque no se confirma.
- Licencia LFM Open v1.0: es necesario revisar sus términos para uso comercial y conservar el archivo `LICENSE` de Liquid AI en las redistribuciones.
- El benchmark reportado (99/106) es interno del autor y no ha sido validado por terceros.
- No se documenta longitud de contexto, lo que limita la planificación de conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishygato/LFM2.5-350M-hey-sft
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Checksums: `SHA256SUMS.txt` en el repositorio del modelo
