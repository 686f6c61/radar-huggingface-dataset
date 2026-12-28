# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF es una version cuantizada en formato GGUF, generada por ggufvault, del modelo mergeado del mismo nombre publicado por xtools-at. El modelo combina linajes derivados de Qwen3.5 de 4B con trazas de razonamiento atribuidas a Claude Opus y DeepSeek mediante fusiones SLERP iterativas (2xMerge) y una variante heretic que elimina los mecanismos de rechazo. Con 4,66B parametros y arquitectura `Qwen3_5ForConditionalGeneration`, esta pensado para despliegue local de tareas de razonamiento, codigo, matematicas y uso de herramientas en 5 idiomas (en, zh, es, ru, ja).

Esta variante concreta emplea cuantizacion no lineal `IQ4_XS` con proteccion de tensores de embedding y salida en `Q8_0`, calibrada con un corpus hibrido de chat, herramientas, codigo y CoT (`bartowski_v6`). El objetivo es ofrecer un archivo ligero (el repo ocupa 2,8 GB) que pueda ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta.

Su relevancia actual radica en que aplica cuantizacion con matriz de importancia (imatrix) a un modelo fusionado que hereda capacidades de agentes, function calling y etiquetas think, manteniendo la licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, sin datos de MoE) |
| Parametros totales | 4,66B (metadatos del Hub: 4.326.350.848) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con tensores de salida y embedding en Q8_0; quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo original en safetensors |

## Arquitectura y entrenamiento

El modelo es una fusion densa derivada de Qwen3.5 de 4B. Segun la model card, xtools-at aplico tecnicas de SLERP y merge 2x sobre linajes como Qwopus3.5-4B-Coder-UNCENSORED-heretic, incorporando datos de trazas de razonamiento de Claude Opus (datasets Jackrong/Claude-opus-4.6-TraceInversion-9000x y 4.7-TraceInversion-5000x) y de agentes (lambda/hermes-agent-reasoning-traces). No se especifica la composicion exacta del entrenamiento base ni si hubo RLHF o DPO.

La innovacion tecnica de esta version es la cuantizacion: llama.cpp con imatrix (perfil `kaggle_27b_q8` y corpus de calibracion `bartowski_v6`, que mezcla Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y python_code_instructions_18k). Este enfoque estratificado busca preservar rendimiento en codigo y tool calling tras el paso a 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (Qwen, compatible con etiquetas think).
- Razonamiento (reasoning) y chain-of-thought, con soporte para modo pensamiento segun la plantilla.
- Generacion de codigo y resolucion de problemas STEM y matematicos.
- Tool calling y function calling, con trazas de agentes incluidas en el dataset de entrenamiento.
- Razonamiento multi-paso para agentes.
- Multilingue en ingles, chino, espanol, ruso y japones.
- Ejecucion en entornos locales con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Variante "heretic" que reduce rechazos en instrucciones sensibles.

## Casos de uso

- Asistente de codigo local: el modelo puede generar y revisar codigo en un IDE (por ejemplo VS Code con extension) explorando contexto con la plantilla Qwen y tool calling para ejecutar tests o consultar documentacion.
- Agente autonomo en pipelines de CI/CD: con function calling y trazas de agentes, puede invocar scripts, analizar errores de build y proponer parches automaticamente.
- Atencion al cliente multilingue: soporta en, es, zh, ru y ja en un unico modelo de 4B, adecuado para desplegar en una sola GPU con llamadas a APIs internas.
- Tutor de matematicas y STEM: el modo razonamiento con etiquetas think permite mostrar pasos intermedios, util en plataformas educativas que requieren explicaciones.
- Prototipado de investigadores: cuantizacion IQ4_XS permite experimentar con merge de modelos en una RTX 4090 o incluso CPU, sin depender de API cloud.
- Generacion de documentacion tecnica y resumen de informes en entornos con datos confidenciales, gracias al despliegue offline y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Los datos de la model card son del modelo base antes de cuantizar y solo cubren dos tareas:

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (base) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0.7567 | 0.7508 | **0.7778** | 0.7525 |
| ARC-Challenge (acc_norm) | 0.5350 | 0.5367 | 0.5478 | **0.5512** |

No se han publicado resultados de benchmarks para la version cuantizada IQ4_XS ni para otras tareas como GSM8K, HumanEval o MMLU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 2,6-3 GB de pesos, mas overhead de contexto; debe caber en GPUs con 4 GB o superiores.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter sin necesidad.
- Cabe en consumer GPU y tambien en CPU (llama.cpp con la cuantizacion 4-bit).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers con `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-C) | Licencia | Formato |
|---|---|---|---|---|---|
| Wukong-4B (este, IQ4_XS) | 4,66B | no disponible | 0.5512 (base) | Apache 2.0 | GGUF |
| DeepSeek-V4-Pro-Qwen3.5-4B | ~4B | no disponible | 0.5350 | no disponible | safetensors |
| Qwopus3.5-4B-Coder | ~4B | no disponible | 0.5367 | no disponible | safetensors |
| Qwen3.5-4B-DeepThought-STEM | ~4B | no disponible | 0.5478 | no disponible | safetensors |

En la comparativa disponible, el modelo base obtiene la mejor puntuacion en ARC-Challenge, aunque queda por detras de DeepThought-STEM en ARC-Easy.

## Limitaciones y advertencias

- Al ser un merge "heretic", el modelo puede reducir su rechazo a solicitudes sensibles, lo que implica riesgos de contenido inapropiado en produccion.
- No hay datos de benchmarks tras la cuantizacion IQ4_XS; el rendimiento puede degradarse en tareas de razonamiento o codigo respecto al modelo original.
- Riesgo de alucinacion habitual en modelos de 4B; el metodo de merge SLERP puede amplificar incoherencias de los modelos fuente.
- Longitud de contexto no especificada, lo que limita la planificacion de tareas con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las licencias de los datasets y modelos fuente (no todas explicitadas).
- La plantilla ChatML incluida tiene 7.991 caracteres y requiere `--jinja`; sin ella, los modos de razonamiento pueden fallar.
- Idiomas cubiertos limitados a en, zh, es, ru y ja; no hay garantia de rendimiento en otros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Linea upstream: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Quants estaticos: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
