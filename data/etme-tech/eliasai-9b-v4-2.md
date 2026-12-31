# ETME-TECH/EliasAI-9B-v4.2

## Resumen

EliasAI-9B-v4.2 es un modelo de lenguaje de ~9.000 millones de parametros especializado en aleman desarrollado por Elias Rickert (ETME TECH) mediante ajuste fino del modelo base Qwen/Qwen3.5-9B. Se publica como checkpoint GGUF listo para inferencia local en GPUs de escritorio con 8 a 12 GB de VRAM (RTX 4070, RTX 3060 12 GB y similares). Su objetivo es ofrecer conversacion natural en aleman sin "muletillas de asistente IA", razonamiento adaptativo en aleman, y uso nativo de function calling y MCP.

El modelo cubre cuatro focos declarados: aleman natural y directo sin listas no solicitadas ni exceso de emojis; razonamiento adaptativo mediante etiquetas think, que se activa en matematicas, logica, codigo y tareas tecnicas multipaso y se desactiva con `enable_thinking=false`; soporte de function calling y MCP en formato Qwen/Hermes (`<tools>`, `<tool_call>`, `<tool_response>`) con criterio de restriccion (no invoca herramientas en calculo simple o charla); y estabilidad tanto con system prompt como sin el.

Su relevancia inmediata es de nicho pero muy concreta: es un modelo de 9B cuantizado en GGUF orientado a aleman con contexto nativo de hasta 262.144 tokens, lo que lo situa como opcion para despliegue local en escritorio donde se prioriza calidad linguistica en aleman frente a modelos generalistas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM, hibrida: 24 capas Gated DeltaNet (attention lineal) + 8 capas de full attention |
| Parametros totales | 8.953.803.264 (~9,0B), `tie_word_embeddings: false` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens nativos; post-entrenamiento hasta 5.120 tokens sin truncado |
| Tipos de cuantizacion | GGUF: Q8_0 (8,87 GB), Q6_K (6,85 GB), Q4_K_M (5,29 GB) |
| Idiomas soportados | Aleman (primario), ingles (secundario) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + `chat_template.jinja`; tamano total del repo 22,6 GB |

Detalles adicionales de arquitectura: 32 capas, `hidden_size = 4096`, `intermediate_size = 12288`, 16 cabezas de query y 4 cestas KV (`head_dim = 256`) en full attention; en attention lineal, 16 cabezas de key y 32 de value (`head_dim = 128`). Vocabulario de 248.320 tokens.

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B emplea una arquitectura hibrida que alterna 24 capas Gated DeltaNet (mecanismo de attention lineal) con 8 capas de full attention, lo que reduce el coste computacional en contextos largos respecto a un transformer denso convencional. EliasAI-9B-v4.2 se obtiene mediante ajuste fino del backbone textual, con el vision tower congelado y entrenamiento sobre las proyecciones de lenguaje.

El post-entrenamiento se realizo en cuatro fases segun la model card: primeramente SFT con rSLoRA (`r=64`, `alpha=64`, BF16 nativo) sobre unas 8.080 conversaciones curadas en seis ambitos (razonamiento matematico y logico verificado, codigo Python con tests unitarios, depuracion tecnica, restricciones estrictas de formato, codigo web/UI, function calling MCP y conversacion alemana de contexto largo), con 30 % de dropout de system prompt y 35 % de dropout de historial think en conversaciones multi-turno. Despues, dos rondas de RLVR/GRPO con verificadores Python deterministas (SymPy, tests unitarios aislados, reglas de formato y esquema de tool call). En tercer lugar, CPO-SimPO sobre 550 pares de preferencia on-policy con anclaje NLL. Finalmente, un merge DARE (`alpha=0.85`, `drop=0.10`) y exportacion multiquantizacion.

## Capacidades

- Generacion de texto conversacional en aleman con estilo natural, sin emojis ni listas no solicitadas.
- Razonamiento adaptativo mediante etiquetas think: breve en preguntas cotidianas, paso a paso en matematicas, logica, codigo y tareas tecnicas.
- Modo de razonamiento desactivable con `enable_thinking=false` en el chat template.
- Function calling y tool calling nativos en formato Qwen/Hermes (`<tools>`, `<tool_call>`, `<tool_response>`).
- Soporte de MCP (Model Context Protocol), incluyendo herramientas personalizadas desconocidas, llamadas paralelas y encadenadas en varios pasos.
- Comportamiento con restriccion: evita invocar herramientas en calculo simple, charla o conocimiento general aunque haya herramientas activas.
- Operacion estable con system prompt, sin system prompt y con historial multi-turno largo.
- Generacion de codigo Python con tests unitarios y codigo web/UI.
- Capacidad multilingue limitada a aleman e ingles, con soporte de identificadores y codigo independiente del idioma.
- Capacidad de vision: no disponible en este checkpoint (vision tower congelado/omitido, modelo de texto).

## Casos de uso

- Atencion al cliente en aleman: conversaciones multi-turno con hasta 16.000 tokens de contexto en una configuracion como Q6_K en RTX 4070, manteniendo estilo directo y sin formulas de asistente, util para bandejas de soporte reales.
- Asistentes tecnicos locales para desarrolladores alemanes: depuracion de errores, explicacion de fragmentos de codigo Python y generacion de tests unitarios, con el bloque de razonamiento activo para tareas multipaso.
- Agentes con herramientas MCP en escritorio: integracion en clientes locales (por ejemplo editores o clientes MCP) donde se necesitan llamadas encadenadas a herramientas personalizadas y respeto de esquemas.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling y de restricciones de formato permite obtener salidas estructuradas verificables, aunque en produccion conviene validar con tests.
- Analisis de documentos largos en aleman: con contexto nativo de hasta 262.144 tokens, se puede resumir o extraer informacion de contratos, informes tecnicos o expedientes extensos, limitado en practica por la VRAM disponible (el post-entrenamiento cubre hasta 5.120 tokens).
- Automatizacion de tareas de escritorio y agentes personales: invocacion de herramientas externas (calendario, archivos, APIs internas) con control de cuando no llamar a herramientas, reduciendo coste y latencia en tareas triviales.
- Evaluacion de razonamiento en aleman: como referencia para comparar modelos alemanes en pruebas de logica y matematicas mediante el bloque think.
- Generacion de UI y prototipos web con instrucciones estrictas de formato, gracias al entrenamiento especifico en restricciones de salida.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del benchmark interno del autor (125 tareas, evaluado en Q6_K). No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares.

| Modelo | Total | Razonamiento | Comprension | Codigo y conocimiento | Herramientas y grounding | Naturalidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (original) | 64,0 % | 64,0 % | 56,0 % | 72,0 % | 70,0 % | 60,0 % |
| EliasAI-7B-v3.2 (predecesor) | 66,4 % | 56,0 % | 48,0 % | 48,0 % | 90,0 % | 90,0 % |
| EliasAI-9B-v4.2 | 95,2 % | 100,0 % | 84,0 % | 96,0 % | 95,0 % | 100,0 % |

Estos resultados proceden de un benchmark propio no verificable de forma independiente; deben tomarse como referencia de la evolucion interna, no como comparacion estandarizada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~5,3 GB de pesos (cabe en 8 GB con contexto moderado); Q6_K ~6,85 GB (recomendado para 12 GB con contexto largo); Q8_0 ~8,87 GB (requiere 12 GB o mas, o Apple Silicon).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4070 Ti o superior para Q6_K/Q8_0; en 8 GB, Q4_K_M.
- Cabe en GPU de consumo: si, disenado explicitamente para GPUs de escritorio de 8 a 12 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repo incluye `chat_template.jinja` con el ChatML de Qwen, el interruptor `enable_thinking` y el formato de tool calls. vLLM y TGI no estan documentados para este repo.
- Rendimiento estimado segun el autor: ~57 tokens/s con Q6_K en RTX 4070 con 16.000 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EliasAI-9B-v4.2 | ~9,0B | 262.144 nativos | de, en, codigo | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-9B (base) | ~9,0B | no disponible | no disponible | no disponible | Hugging Face |
| EliasAI-Micro-v4.2 | ~2B | no disponible | de, en (segun model card de su repo) | Apache 2.0 | Hugging Face |
| EliasAI-7B-v3.2 (predecesor) | ~7B | no disponible | no disponible | no disponible | no disponible |

El dato diferencial frente al base Qwen3.5-9B es la especializacion en aleman y el tuning de conducta (estilo, razonamiento adaptativo, restriccion en tool calling). Frente al gestion de Micro-v4.2, el 9B apunta a escritorio con 8-12 GB de VRAM, mientras el micro esta orientado a dispositivos de borde tipo Raspberry Pi 5.

## Limitaciones y advertencias

- Idiomas: cobertura principal de aleman e ingles; el rendimiento en castellano u otros idiomas no esta documentado ni recomendado.
- Benchmark interno: las cifras del 95,2 % provienen de un conjunto propio de 125 tareas, no de evaluaciones publicas replicables; no se ha verificado de forma independiente.
- Riesgo de alucinacion: al ser un modelo de 9B cuantizado, puede generar datos inexactos en conocimiento tecnico y factual, especialmente al desactivar el razonamiento.
- Formato de tool calls: depende de seguir el esquema Qwen/Hermes; clientes que esperen esquemas OpenAI con formato diferente requeriran mapeo.
- Escasez de datos de entrenamiento posteriores a la ventana de contexto: el post-entrenamiento son 8.080 dialogos y 550 pares de preferencia; el rendimiento fuera de los seis ambitos entrenados puede degradarse.
- Cifras de rendimiento (~57 t/s) dependen de hardware concreto y no se han reproducido publicamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B antes de produccion.
- Checkpoint solo GGUF: no se proporcionan pesos safetensors, lo que limita ajuste fino adicional desde este repo.
- Fecha de creacion del repo: 2026-12-31; descargas y "likes" registrados: 0. Es un lanzamiento nuevo sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-9B-v4.2
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano Micro-v4.2: https://huggingface.co/ETME-TECH/EliasAI-Micro-v4.2
- Sitio del autor: https://etme.tech
