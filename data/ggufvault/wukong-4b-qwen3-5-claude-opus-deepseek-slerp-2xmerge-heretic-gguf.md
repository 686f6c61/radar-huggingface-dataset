# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic (GGUF) es la version cuantizada en formato GGUF del modelo multimodal de 4,3B de parametros publicado por xtools-at, un merge SLERP 2x construido sobre la familia Qwen3.5-4B. Lo distribuye ggufvault como conversion estatica en K-Quants (Q6_K, Q5_K_M, Q4_K_M) generada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo hereda de su linaje una orientacion clara hacia razonamiento (modo think), generacion de codigo y flujos de agente con tool calling, ademas de capacidades de vision e imagen-texto mediante proyector multimodal (mmproj). Su interes practico reside en que concentra esas capacidades en un unico checkpoint de ~4,3B de parametros, con licencia Apache 2.0 y pesos listos para ejecutar en GPU de consumo, lo que lo hace util para prototipado de agentes y pipelines de codigo en maquinas sin aceleradores de datacenter.

La ficha cubre unicamente la variante GGUF; los datos de arquitectura y entrenamiento provienen de la model card del repositorio cuantizado y de su modelo base, sin informacion adicional verificada fuera de esa fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto) |
| Parametros totales | 4.326.350.848 (~4,33B; la model card indica 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo es un merge SLERP 2x ("Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek") sobre la familia Qwen3.5 de 4B, con plantilla de chat ChatML compatible con modo thinking (etiquetas think) y con soporte de herramienta `--jinja` en llama.cpp. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, es decir, un transformer condicional multimodal que procesa texto e imagen y genera texto. El linaje registrado incluye `xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic` como ancestro, lo que explica el sesgo hacia codigo y hacia menor alineacion de rechazo ("heretic").

Los datasets asociados al modelo base son `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`, orientados a trazas de razonamiento y de agentes. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO. Para la cuantizacion, ggufvault empleo un corpus de calibracion `bartowski_v6` hibrido (chat, tool calling, codigo y cadena de pensamiento) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito en modo thinking (etiquetas think en la plantilla).
- Generacion y asistencia de codigo, reforzada por el linaje Qwopus3.5-Coder.
- Razonamiento matematico y resolucion de problemas de tipo GSM8K.
- Capacidades multimodales de imagen-texto y vision mediante el proyector mmproj.
- Soporte de tool calling y function calling con plantilla Jinja.
- Uso en flujos de agente y razonamiento multi-paso.
- Multilingue en ingles, chino, espanol, ruso y japones.
- Compatible con endpoints e inferencia en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de codigo local: el modelo puede integrarse en IDE o en un CLI de desarrollo en una estacion de trabajo con GPU de consumo, aprovechando el linaje coder y las cuantizaciones Q4_K_M para baja huella de VRAM.
- Agente de automatizacion con tool calling: su plantilla Jinja y su entrenamiento sobre trazas de agente lo hacen adecuado para orquestar llamadas a funciones en pipelines locales, por ejemplo consultas a APIs internas o ejecucion de comandos controlados.
- Analisis de imagenes con explicacion textual: al disponer de mmproj puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un mismo flujo conversacional.
- Soporte tecnico multilingue en cinco idiomas: atiende consultas en en, zh, es, ru y ja, util para equipos con usuarios internacionales y con requisito de despliegue on-premise.
- Prototipado de razonamiento en cadena para tareas matematicas: el modo thinking y su referencia en GSM8K permiten experimentar con pipelines de resolucion de problemas paso a paso sin depender de APIs externas.
- Evaluacion de merges y cuantizaciones en investigacion: investigadores que comparan merges SLERP o estrategias de cuantizacion pueden usar estos GGUF como punto de referencia reproducible en LM Studio o llama.cpp.
- Chat con memoria de documento: aunque la longitud de contexto no esta publicada, el formato GGUF permite ajustar `n_ctx` segun la memoria disponible para tareas de resumen o recuperacion sobre documentos locales.

## Benchmarks y rendimiento

Datos copiados de la model card del repositorio, correspondientes a los modelos base antes de la cuantizacion. No hay resultados publicados para la variante GGUF.

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (base de esta version) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0.7567 | 0.7508 | 0.7778 | 0.7525 |
| ARC-Challenge (acc_norm) | 0.5350 | 0.5367 | 0.5478 | 0.5512 |
| GSM8K (exact_match) | 0.7756 | 0.7384 | no disponible en la informacion | no disponible en la informacion |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un checkpoint de ~4,3B, la cuantizacion Q4_K_M suele requerir del orden de 2,5-3 GB de pesos, Q5_K_M en torno a 3-3,5 GB y Q6_K en torno a 3,5-4 GB, a lo que se anade el margen de contexto KV.
- GPU recomendadas: no se especifican en la informacion; por tamano, el modelo cabe en GPU de consumo de gama media-alta (por ejemplo, 8 GB o 12 GB de VRAM), y en soluciones de datacenter no resulta necesario.
- Consumer GPU: si, cabe en tarjetas de 8 GB o superiores, especialmente con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien compatible con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wukong-4B-...-GGUF (este) | ~4,33B | no disponible | ARC-C 0.5512 (base) | apache-2.0 | GGUF en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | no disponible | no disponible | GSM8K 0.7756; ARC-C 0.5350 | no disponible | HF |
| Jackrong/Qwopus3.5-4B-Coder | no disponible | no disponible | GSM8K 0.7384; ARC-C 0.5367 | no disponible | HF |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | no disponible | no disponible | ARC-E 0.7778; ARC-C 0.5478 | no disponible | HF |

## Limitaciones y advertencias

- La model card no publica longitud de contexto, corpus de entrenamiento ni detalle de RLHF/DPO, lo que limita la evaluacion rigurosa en produccion.
- El linaje "heretic" indica una reduccion deliberada de filtros de rechazo; puede aumentar la generacion de contenido sensible y requiere controles adicionales antes de exponerlo a usuarios finales.
- Un modelo de ~4,3B tiene mayor propension a alucinaciones en tareas de conocimiento factual que modelos de mayor tamano; los resultados de ARC-Challenge (~0,55) indican margen de error relevante en razonamiento.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de calidad frente al modelo base en tareas sensibles a precision, como codigo o matematicas; no hay benchmarks de la version GGUF para cuantificar la degradacion.
- El soporte multimodal depende de usar el archivo mmproj; los runtimes sin soporte de proyector no podran procesar imagenes.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero los datos de entrenamiento del base no estan documentados con detalle.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Linaje upstream: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Variantes iQuant: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- llama.cpp: https://github.com/ggml-org/llama.cpp
