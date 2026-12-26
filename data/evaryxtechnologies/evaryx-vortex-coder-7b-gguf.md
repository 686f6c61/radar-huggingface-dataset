# EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF

## Resumen
Evaryx Vortex Coder 7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por Evaryx Technologies, una organización fundada por Evans Njoabuzina. El modelo está especializado en generación de código, ingeniería de software, function calling y uso de herramientas, y está construido sobre una base de la familia Qwen2.5-Coder, según las etiquetas de la model card. Resuelve el problema de disponer de un agente de programación autónomo que funcione de forma local y sin conexión, sin depender de APIs de pago.

El repositorio distribuye únicamente pesos cuantizados en formato GGUF (la variante Q4_K_M ocupa 4,68 GB), orientados a su ejecución con Ollama, LM Studio, Cline, Roo Code, Continue.dev y aplicaciones móviles como PocketPal AI o Layla. Su relevancia actual radica en que permite desplegar un asistente de programación con capacidad de tool calling estricto en equipos de consumo (portátiles con 8 GB de RAM o más, Macs con Apple Silicon y smartphones modernos con 8 GB de RAM o más).

La longitud de contexto, los parámetros activos (no es un modelo MoE), los tipos de cuantización disponibles distintas de Q4_K_M y los idiomas soportados oficialmente no aparecen detallados en la información proporcionada. La licencia declarada presenta una contradicción relevante: los metadatos del Hub indican "evaryx-community-license-1.0" mientras que la model card afirma "Apache 2.0".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (etiqueta qwen2 / qwen2.5-coder) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en); no disponibles otros idiomas |
| Licencia | evaryx-community-license-1.0 en metadatos del Hub; Apache 2.0 segun la model card (contradiccion) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Qwen2 (específicamente con base Qwen2.5-Coder, según las etiquetas del repositorio), con 7.615.616.512 parámetros totales en un único conjunto denso de pesos, sin mezcla de expertos. La model card no detalla el número de capas, dimensiones ocultas, cabezas de atención ni la ventana de contexto nativa, por lo que estos datos quedan como no disponibles.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni técnicas de decodificación especulativa o atención lineal. El repositorio únicamente describe el proceso de cuantización del modelo base EvaryxTechnologies/Evaryx-Vortex-Coder-7B a formato GGUF en la variante Q4_K_M.

## Capacidades
- Generación de texto y código en inglés, enfocada a tareas de ingeniería de software.
- Soporte de function calling y tool calling con salida en JSON estricto, según la model card.
- Operación dentro de agentes de programación autónomos (Cline, Roo Code, Continue.dev), ejecutando tareas multi-paso como crear aplicaciones o refactorizar archivos.
- Ejecución de flujos de depuración e interpretación de errores en local.
- Conversación multi-turno (etiqueta conversational).
- Compatible con endpoints y despliegue vía Ollama, LM Studio y aplicaciones móviles (PocketPal AI, Layla).
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso
- Asistente de programación en VS Code: integración con Cline, Roo Code o Continue.dev apuntando a Ollama para tareas de scaffolding de proyectos, refactorización de archivos y depuración; adecuado por su soporte de tool calling en JSON y su tamaño de 7,6 B parámetros.
- Agente de codificación totalmente offline: ejecución en un portátil sin conectividad mediante Ollama (`ollama run hf.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF:Q4_K_M`), eliminando claves de API y cuotas mensuales.
- Programación asistida desde el móvil: uso con PocketPal AI o Layla para escribir y depurar código en Android o iOS con el archivo Q4_K_M de 4,68 GB.
- Automatización de depuración en pipelines locales: el modelo puede invocar funciones definidas por el usuario (herramientas de sistema, ejecutores de tests) para diagnosticar errores; adecuado por su entrenamiento orientado a tool use.
- Prototipado rápido de aplicaciones en entornos sin red: combinado con LM Studio, para desarrolladores que necesitan un asistente de generación de código en entornos aislados.
- Copiloto de documentación técnica y explicación de código: uso conversacional para describir ficheros y proponer cambios, aprovechando el etiquetado de generación de texto y la conversación multi-turno.
- Soporte a tareas de CI/CD locales: el modelo puede generar parches o invocar herramientas de verificación antes de aplicar cambios (uso razonable dado su especialización en software-engineering, aunque el despliegue exacto depende del orquestador elegido por el usuario).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada con Q4_K_M: entre 5,5 GB y 6,5 GB según la model card.
- Equipos recomendados: portátiles con 8 GB o más de RAM, Macs con Apple Silicon, GPUs NVIDIA/AMD y smartphones modernos con 8 GB o más de RAM.
- GPUs de datacenter (A100, H100) y tarjetas RTX 4090 u otras consumer GPU de rango alto: la model card no ofrece requisitos específicos por modelo; el Q4_K_M cabe con holgura en cualquier GPU con 8 GB o más de VRAM.
- Despliegues soportados: Ollama, LM Studio, PocketPal AI, Layla y otros runtime compatibles con GGUF. vLLM, llama.cpp o TGI no se mencionan explícitamente, aunque llama.cpp es el backend subyacente típico de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx Vortex Coder 7B GGUF | 7,6 B | No disponible | Código / tool use | evaryx-community-license-1.0 (metadatos) o Apache 2.0 (model card) | Hugging Face, Ollama |
| Qwen2.5-Coder 7B | 7,6 B | No disponible en esta ficha | Código | No disponible en esta ficha | No disponible en esta ficha |
| Modelos de la misma familia Qwen2 (etiqueta qwen2) | No disponible | No disponible | Uso general y código | No disponible | Hugging Face |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada; la comparación con Qwen2.5-Coder se infiere de las etiquetas del propio repositorio.

## Limitaciones y advertencias
- Contradicción de licencia: los metadatos del Hub indican "evaryx-community-license-1.0" mientras que la model card declara "Apache 2.0 (Free for commercial & personal use)". Antes de uso comercial debe verificarse el archivo LICENSE.md del repositorio.
- Idioma: entrenado declaradamente solo en inglés ("en"); el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no especificada: no se puede planificar el uso de repositorios grandes o conversaciones largas.
- Riesgo de alucinación en código y APIs inexistentes: inherente a modelos de 7B, especialmente en librerías poco comunes o versiones recientes.
- Al ser una cuantización Q4_K_M, puede perderse precisión frente a los pesos completos en bf16/fp16 (disponibles en EvaryxTechnologies/Evaryx-Vortex-Coder-7B).
- El modelo no está destinado declaradamente a tareas de razonamiento general, matemáticas, visión ni audio.
- Su uso en agentes autónomos con acceso a sistema de archivos o terminal (Cline, Roo Code) implica riesgos de seguridad: conviene ejecutar en sandboxes o repos controlados.
- No se han publicado benchmarks, por lo que el rendimiento real frente a Qwen2.5-Coder u otros modelos no está verificado de forma independiente.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF
- Modelo base (pesos completos): https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Organización Evaryx Technologies: https://huggingface.co/EvaryxTechnologies
- Ollama: https://ollama.com
- PocketPal AI: https://github.com/a-ghorbani/pocketpal-ai
- Cline: https://github.com/cline/cline
- Roo Code: https://github.com/RooVetGit/Roo-Code
- Continue.dev: https://github.com/continuedev/continue
- LM Studio: https://lmstudio.ai
