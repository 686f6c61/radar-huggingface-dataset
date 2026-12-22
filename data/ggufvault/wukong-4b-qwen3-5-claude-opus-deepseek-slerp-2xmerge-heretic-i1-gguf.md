# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF

## Resumen
Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF es la cuantizacion en formato GGUF del modelo base `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, un modelo de lenguaje de 4.660 millones de parametros (~4,33B segun metadatos del Hub) construido sobre la arquitectura `Qwen3_5ForConditionalGeneration`. El autor de la cuantizacion es ggufvault, que distribuye los pesos en formato IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, usando la metodologia de calibracion iMatrix con el corpus `bartowski_v6`.

El modelo base procede de una cadena de merges SLERP de varios modelos Qwen3.5 de 4B, incluyendo linajes como Qwopus3.5-4B-Coder, Wukong-4B y variantes DeepSeek-V4-Pro, con datasets de trazas de razonamiento de Claude Opus y Hermes agent reasoning. Esta orientado a tareas de razonamiento, generacion de codigo, uso de herramientas (function calling) y agentes multi-paso, y soporta cinco idiomas: ingles, chino, espanol, ruso y japones.

Es relevante porque ofrece un modelo de 4B con capacidades de razonamiento y agentic en un formato GGUF compacto (2,8 GB el repo completo), desplegable en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso de la familia Qwen3.5) |
| Parametros totales | 4.660 millones (metadatos del Hub: 4.326.350.848) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); quants K estandar disponibles en repo separado |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria transformers declarada |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia Qwen3.5 con 4.660 millones de parametros y arquitectura `Qwen3_5ForConditionalGeneration`. El modelo base se obtuvo mediante una fusion SLERP 2xMerge de varios modelos Qwen3.5 de 4B, incluyendo linajes como Qwopus3.5-4B-Coder-UNCENSORED-heretic, Wukong-4B y variantes DeepSeek-V4-Pro-Qwen3.5-4B. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de preentrenamiento del modelo base.

Los datasets referenciados en los metadatos son `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`, lo que sugiere entrenamiento o ajuste con trazas de razonamiento y datos agenticos. El modelo base incluye la etiqueta "heretic", que en la nomenclatura de la comunidad indica un ajuste orientado a reducir rechazos (uncensored). La cuantizacion IQ4_XS emplea calibracion iMatrix con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matematico y codigo) y protege los tensores de embedding y salida en Q8_0.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML (Qwen / thinking-ready).
- Razonamiento con modo de pensamiento (etiquetas think) y cadenas de razonamiento (CoT).
- Generacion de codigo y resolucion de problemas de programacion.
- Matematicas y tareas STEM (el linaje incluye modelos DeepThought-STEM y Coder).
- Tool calling / function calling y uso de herramientas.
- Soporte de agentes y razonamiento multi-paso (datos de Hermes agent reasoning traces).
- Capacidades multilingues en ingles, chino, espanol, ruso y japones.
- Compatible con endpoints y con plantilla Jinja (`--jinja`) para llama.cpp.

## Casos de uso
- Asistente de codigo local: el modelo puede generar y explicar codigo en un entorno sin conexion usando llama.cpp u Ollama, gracias a su linaje de modelos Coder y su tamano de 4B que cabe en GPU de consumo.
- Agentes autonomos con tool calling: al soportar function calling y trazas de razonamiento agentico, puede integrarse en pipelines que invocan APIs o herramientas en varios pasos.
- Atencion al cliente multilingue: cubre cinco idiomas (en, zh, es, ru, ja) y puede gestionar conversaciones multi-turno con plantilla ChatML; la longitud de contexto no esta documentada, por lo que habria que verificarla antes de desplegar.
- Razonamiento matematico y STEM asistido: el modelo base incluye datos de GSM8K y linajes STEM, adecuado para tutoria o resolucion de problemas paso a paso en modo thinking.
- Despliegue en estaciones de trabajo sin GPU dedicada: el formato GGUF IQ4_XS (~2,8 GB) permite ejecucion en CPU o en GPU de gama media mediante LM Studio, Jan u Open WebUI.
- Prototipado rapido de chatbots: la licencia Apache 2.0 y el formato GGUF facilitan pruebas locales y prototipos comerciales sin restricciones de licencia.
- Generacion aumentada por recuperacion (RAG) en local: puede actuar como generador en pipelines RAG sobre documentos, aunque la ventana de contexto debe confirmarse.

## Benchmarks y rendimiento
Los datos de benchmarks corresponden al modelo base antes de la cuantizacion, copiados de la model card del autor original. No se han publicado resultados especificos para la version cuantizada IQ4_XS.

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (base) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0.7567 | 0.7508 | 0.7778 | 0.7525 |
| ARC-Challenge (acc_norm) | 0.5350 | 0.5367 | 0.5478 | 0.5512 |
| GSM8K (exact_match) | 0.7756 | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizacion IQ4_XS (el repo completo ocupa 2,8 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o superior (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas; en 4 GB puede requerir contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wukong-4B (este, IQ4_XS) | 4,66B | no disponible | 0.5512 (base) | Apache 2.0 | GGUF en HF |
| DeepSeek-V4-Pro-Qwen3.5-4B | ~4B | no disponible | 0.5350 | no disponible | HF |
| Qwopus3.5-4B-Coder | ~4B | no disponible | 0.5367 | no disponible | HF |
| Qwen3.5-4B-DeepThought-STEM | ~4B | no disponible | 0.5478 | no disponible | HF |

## Limitaciones y advertencias
- El modelo base incluye la etiqueta "heretic", lo que implica un ajuste orientado a reducir rechazos; puede producir contenido que otros modelos filtrarian y requiere evaluacion de seguridad antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas sin verificar.
- Los benchmarks disponibles son del modelo base sin cuantizar; la cuantizacion IQ4_XS puede degradar ligeramente el rendimiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y los datasets de trazas pueden tener condiciones adicionales no detalladas.
- El modelo es un merge de multiples linajes; el comportamiento puede ser menos predecible que un modelo entrenado de forma unitaria.
- No se especifican datos de sesgo ni de evaluacion multilingue por idioma.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Lineaje upstream: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Quants K estandar: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
