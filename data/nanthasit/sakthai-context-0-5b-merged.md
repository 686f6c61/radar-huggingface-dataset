# Nanthasit/sakthai-context-0.5b-merged

## Resumen

SakThai Context 0.5B Merged es un checkpoint fusionado de pesos completos derivado de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit (House of Sak) y afinado especificamente para tool calling y function calling con salida XML estructurada. Con 494.032.768 parametros (494,03 M), se posiciona como el modelo mas ligero de la familia SakThai, pensado para despliegue en hardware de borde: Raspberry Pi, portatiles antiguos o moviles con aproximadamente 1 GB de RAM.

El modelo resuelve un problema concreto: disponer de un agente capaz de seleccionar y emitir llamadas a herramientas con un formato estructurado (`<tool>`) en entornos donde no hay GPU ni presupuesto de memoria. Se distribuye tanto en safetensors (988 MB) como en GGUF Q4_K_M (379 MB), lo que permite inferencia en CPU con llama.cpp u Ollama.

Es relevante ahora porque los agentes ligeros en dispositivo son una linea activa de trabajo para automatizacion local, y este checkpoint ofrece una alternativa de 0,5B con evaluacion publicada en su propio banco (sakthai-bench-v2). Conviene senalar que la model card lo marca explicitamente como **DEPRECATED**, sustituido por las versiones v8 de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (494,03 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (379 MB); safetensors en precision completa (988 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y se obtiene mediante fusion de pesos completos (merged checkpoint) tras un ajuste fino orientado a tool calling. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente referencia los conjuntos de datos Nanthasit/sakthai-combined-v7 (entrenamiento) y Nanthasit/sakthai-bench-v2 (evaluacion).

La innovacion tecnica destacable no esta en la arquitectura, sino en la interfaz de salida: el modelo emite llamadas a herramientas en XML estructurado con etiquetas `<tool>`, lo que facilita el parseo determinista en pipelines de agentes. El autor declara una precision de seleccion de herramienta de 5/5 verificada en llama.cpp sobre CPU, y el repositorio incluye exportacion GGUF lista para llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (apply_chat_template).
- Tool calling y function calling con salida XML estructurada mediante etiquetas `<tool>`.
- Seleccion de herramienta en escenarios con y sin herramientas disponibles (categoria irrelevance_no_tools con 100,00 de precision declarada).
- Razonamiento de un solo paso orientado a agentes; no se documenta razonamiento multi-paso encadenado.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Inferencia en CPU y en dispositivos de borde (Raspberry Pi, moviles, portatiles antiguos).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Asistente local de automatizacion del hogar**: el modelo cabe en ~1 GB de RAM y puede ejecutarse en una Raspberry Pi para interpretar peticiones del usuario y emitir llamadas XML a herramientas locales (luces, termostatos, calendarios) sin depender de la nube.
- **Agente de function calling en aplicaciones de escritorio**: integrado via llama-cpp-python en una aplicacion de escritorio, el modelo decide que funcion invocar y con que argumentos, con un formato XML facil de parsear y validar antes de ejecutar.
- **Prototipado rapido de pipelines de agentes**: al ser un checkpoint de 0,5B con licencia Apache 2.0, sirve para validar disenos de esquemas de herramientas y prompts de sistema en iteraciones rapidas sobre CPU antes de escalar a modelos mayores.
- **Clasificacion de intencion con rechazo de herramientas**: la categoria irrelevance_no_tools con 100,00 de precision declarada lo hace util para decidir cuando NO debe llamarse a ninguna herramienta, evitando invocaciones espurias en produccion.
- **Inferencia en dispositivos sin GPU**: escenarios de kiosco, terminal de punto de venta o movil donde el modelo gestiona conversaciones breves y llamadas a API locales con huella de memoria minima.
- **Evaluacion comparativa de familias de modelos**: como baseline de la familia SakThai, permite medir la mejora de las versiones v8 sobre el mismo banco (sakthai-bench-v2) en tareas de seleccion de herramienta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (dataset Nanthasit/sakthai-bench-v2, 500 muestras, ejecucion 2026-08-01). El model-index marca la metrica como `verified: false`, mientras que la model card indica `verified: true`; se reproduce el dato tal cual.

| Metrica | Valor |
|---|---|
| Tool Selection Accuracy (model-index) | 0,912 |
| Overall (strict) | 40,74 |
| Selection | 40,74 |
| Arguments | 59,91 |

Desglose por categoria del banco:

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 41,33 | 100,00 | 41,33 |
| parallel | 137 | 35,77 | 35,77 | 35,77 |
| simple | 122 | 21,31 | 21,31 | 21,31 |
| held_out | - | 10,71 | 10,71 | 10,71 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares externos.

## Requisitos de hardware

- **VRAM/RAM estimada**: aproximadamente 1 GB de RAM en cuantizacion GGUF Q4_K_M (379 MB de pesos); 988 MB en safetensors a precision completa; la model card indica ejecucion en float32 sobre CPU.
- **GPU recomendadas**: no se especifican; el modelo esta disenado para CPU y hardware de borde. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) lo ejecuta con holgura, aunque no es el objetivo declarado.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer, dado su tamano de 494 M de parametros.
- **Opciones de despliegue**: transformers (>=4.45), llama.cpp / llama-cpp-python (>=0.2.80), Ollama, text-generation-inference y endpoints compatibles segun los tags del Hub.
- **Dependencias probadas**: torch>=2.2, sentencepiece>=0.2, protobuf>=3.20, accelerate>=0.27.
- **Latencia y throughput**: no disponibles en la informacion proporcionada; solo se declara ejecucion verificada en llama.cpp sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged | 494,03 M | No disponible | Tool calling, edge | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 M | No disponible | Chat generalista | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v8 | No disponible | No disponible | Tool calling, produccion | No disponible en la informacion | Hugging Face (sucesor declarado) |
| sakthai-context-0.5b-tools-sft-v8 | No disponible | No disponible | Tool calling, zero-leak EN | No disponible en la informacion | Hugging Face (adaptador) |

El modelo base Qwen2.5-0.5B-Instruct es la referencia natural: mismo tamano y licencia, pero sin el ajuste especifico para emision XML de llamadas a herramientas. Las versiones v8 de la propia familia son los sucesores recomendados por el autor para produccion.

## Limitaciones y advertencias

- **Estado deprecado**: la model card lo marca como DEPRECATED y recomienda migrar a sakthai-context-0.5b-merged-v8 (produccion) o sakthai-context-0.5b-tools-sft-v8 (zero-leak EN).
- **Rendimiento bajo en categorias clave**: los resultados strict son 21,31 en simple, 35,77 en parallel y 10,71 en held_out, lo que indica poca generalizacion fuera de los casos vistos en entrenamiento.
- **Discrepancia en la verificacion**: el model-index declara `verified: false` para la metrica de 0,912, mientras que la model card indica `verified: true`; conviene tratar el dato con cautela.
- **Solo ingles**: los metadatos declaran exclusivamente el idioma en; no hay soporte multilingue documentado.
- **Riesgo de alucinacion**: como modelo de 0,5B, la fidelidad factual es limitada; no se han publicado evaluaciones de alucinacion.
- **Contexto no documentado**: la longitud de contexto no aparece en la informacion proporcionada, lo que dificulta planificar conversaciones multi-turno largas.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propios terminos, que deben revisarse.
- **Sin datos de sesgo**: no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Sucesor para produccion: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Sucesor adaptador zero-leak: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Paper de referencia (arXiv 2412.15115): https://arxiv.org/abs/2412.15115
