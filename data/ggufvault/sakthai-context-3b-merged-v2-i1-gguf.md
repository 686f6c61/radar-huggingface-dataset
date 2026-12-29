# ggufvault/sakthai-context-3b-merged-v2-i1-GGUF

## Resumen
`sakthai-context-3b-merged-v2-i1-GGUF` es la version cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, un modelo de 3.085.938.688 parametros (3,09B) derivado de la linea de Qwen2.5-3B-Instruct y especializado en seleccion e invocacion de herramientas (tool calling y function calling). Ha sido cuantizado por el usuario `ggufvault` con la metodologia i1-GGUF basada en iMatrix, utilizando el corpus de calibracion `bartowski_v6` con mezcla de chat multi-turno, tool calling, codigo y razonamiento aritmetico (CoT).

El modelo mantiene la arquitectura `Qwen2ForCausalLM` con una ventana de contexto de 32.768 tokens y plantilla de chat ChatML. Su relevancia actual reside en que ofrece capacidades de agente y llamada a funciones en un tamano de 3B que se puede ejecutar localmente en GPU de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

La licencia Apache 2.0 y la disponibilidad de tres perfiles de cuantizacion no lineal (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con proteccion de tensores de embeddings y salida a `Q8_0` lo hacen adecuado para prototipado de agentes con restricciones de hardware. El repositorio acumula 4.203 descargas y esta etiquetado exclusivamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo i1-GGUF con iMatrix y proteccion de tensores a Q8_0) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibracion con corpus `bartowski_v6`) |

Datos adicionales de configuracion: plantilla de chat ChatML (copiada del modelo base `Nanthasit/sakthai-context-3b-merged-v2`, 2.506 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de muestreo `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`. Tamano del repositorio: 5,3 GB.

## Arquitectura y entrenamiento
El modelo base subyacente sigue la arquitectura `Qwen2ForCausalLM` con atencion causal estandar y 3,09B de parametros densos (sin Mixture of Experts). El modelo `sakthai-context-3b-merged-v2` es un merge que parte de `Qwen/Qwen2.5-3B-Instruct` y esta orientado a tareas de seleccion de herramientas, argumentos de llamada a funciones y robustez ante consultas irrelevantes (modo "zero-leak" en las etiquetas). No se detallan en la informacion disponible los datos exactos de entrenamiento del modelo base (volumen de tokens, composicion del dataset ni existencia de fases de RLHF o DPO).

La cuantizacion se realizo con llama.cpp mediante cuantizacion no lineal `IQ*` e iMatrix, con calibracion sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). La estrategia denominada `sota_protect` protege tensores de embeddings y capa de salida manteniendolos en `Q8_0` para reducir la perdida de calidad en generacion y en extraccion de argumentos JSON.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML y razonamiento multi-turno.
- Tool calling y function calling mediante etiquetas XML `<tool_call></tool_call>` con objetos JSON de nombre y argumentos.
- Seleccion de herramientas entre conjuntos (evaluada en sakthai-bench-v2 con 41 herramientas held-out) y deteccion de irrelevancia cuando no se debe invocar ninguna function.
- Ejecucion como agente con razonamiento multi-paso orientado a pipelines de function calling.
- Generacion y comprension de codigo (el corpus de calibracion incluye instrucciones Python).
- Razonamiento aritmetico basico (CoT sobre `openai/gsm8k` en calibracion).
- Capacidad multilingue: solo ingles declarado; no disponible para otros idiomas.
- Modo pensamiento, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Agentes locales de function calling: el modelo puede recibir una lista de funciones en el bloque `<tools>` y emitir llamadas estructuradas en JSON; es adecuado para asistentes de escritorio que orquestan APIs sin depender de la nube.
- Enrutador de intención en aplicaciones de automatizacion: con 32.768 tokens de contexto puede analizar historiales largos y decidir si invocar una herramienta o responder en texto, apoyandose en la metrica `irrelevance_no_tools` (100% en 50 casos).
- Prototipado de agentes en portatil con GPU integrada: las cuantizaciones IQ4_XS o IQ3_M permiten ejecutar el modelo en hardware limitado via llama.cpp u Ollama, utiles para desarrolladores que iteran sobre esquemas de herramientas sin coste de API.
- Asistente de consultas a bases de datos via API: la generacion de argumentos JSON a partir de esquema de herramientas encaja en pipelines que convierten lenguaje natural en llamadas parametrizadas.
- Integracion en entornos de desarrollo con LM Studio o Open WebUI: sirve como modelo por defecto en clientes que consumen GGUF y requieren chat multi-turno con soporte de plantillas Jinja.
- Automatizacion de codigo en scripts Python: puede generar fragmentos de codigo y llamar a ejecutores externos mediante function calling en flujos de CI/CD locales.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: al ofrecer IQ3_M, IQ4_XS e IQ4_NL del mismo base model, permite medir el impacto de la cuantizacion en tareas de seleccion de herramientas.

## Benchmarks y rendimiento
Resultados publicados para el modelo **base** `Nanthasit/sakthai-context-3b-merged-v2` (en float16 sobre Kaggle Tesla T4, antes de la cuantizacion):

| Benchmark | Metrica | Tamano | Fecha |
|---|---|---|---|
| sakthai-bench-v2 | 88,4% agregado (seleccion + argumentos + irrelevancia) | 500 | 2026-12-18 |
| BFCL v3 | 93,4 / 70,4 (non-live AST + irrelevancia) | 1.240 | 2026-12-18 |

Desglose de sakthai-bench-v2:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

No se han publicado resultados de benchmarks sobre las cuantizaciones GGUF `IQ4_NL`, `IQ4_XS` o `IQ3_M` en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: entre 1,8 y 2,5 GB en IQ3_M / IQ4_XS / IQ4_NL, mas el overhead de cache KV correspondiente al contexto; con 32.768 tokens la cache KV puede anadir entre 1 y 2 GB segun implementacion y cuantizacion de cache.
- GPU recomendadas: Tesla T4 (16 GB) fue la plataforma usada para evaluar el modelo base; tambien adecuadas RTX 3060 12GB, RTX 4070, RTX 4090, A100 y H100, aunque el modelo queda muy sobredimensionado en GPUs de gama alta.
- GPU de consumo: cabe en GPUs con 6-8 GB o mas (GTX 1660 6GB, RTX 2060, RTX 3050 8GB, Mac M1/M2). En GPU integrada con 4 GB puede funcionar en IQ3_M con contexto reducido.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `--jinja` para la plantilla de chat. No se menciona soporte de vLLM ni TGI con estos GGUF, si bien vLLM puede servir el base model en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| `sakthai-context-3b-merged-v2-i1-GGUF` (este) | 3,09B | 32.768 | si (evaluado) | Apache 2.0 | GGUF |
| `Qwen/Qwen2.5-3B-Instruct` (upstream) | ~3,09B | 32.768 | soporte nativo | Apache 2.0 | safetensors |
| `Nanthasit/sakthai-context-3b-merged-v2` (base) | 3,09B | 32.768 | si (benchmarks) | Apache 2.0 | safetensors |
| `ggufvault/sakthai-context-3b-merged-v2-GGUF` (K-Quants) | 3,09B | 32.768 | si | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

El modelo se posiciona como alternativa local a Qwen2.5-3B-Instruct con mayor enfasis en tool calling, y esta version GGUF ofrece cuantizaciones compactas IQ frente a los K-Quants clasicos del repositorio hermano.

## Limitaciones y advertencias
- Solo inglés declarado; cualquier uso en castellano u otros idiomas carece de soporte garantizado.
- Los benchmarks se han medido en float16 sobre el base model; la cuantizacion IQ3_M puede degradar la tasa de acierto de argumentos (que ya es baja, 32-34% en el base) y de seleccion de herramientas.
- Riesgo de alucinacion en llamadas a funciones cuando el prompt no proporciona el esquema de herramientas o cuando la consulta es ambigua; apoyarse en la plantilla ChatML oficial para incluir el bloque `<tools>`.
- La generacion de argumentos JSON complejos (parallel calling, valores anidados) es debil segun los datos de argumentos publicados (34% en paralelo), por lo que conviene validar el JSON emitido antes de ejecutar llamadas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero la trazabilidad de los datos de entrenamiento del base model no se detalla en la informacion.
- Soporte de plantillas Jinja: la model card indica `--jinja` ready; en versiones antiguas de llama.cpp o de Ollama puede fallar la aplicacion del bloque `<tools>`.
- La cuantizacion ha sido realizada por un tercero (`ggufvault`), no por el autor del modelo; no existe comparativa publicada de calidad frente al safetensors original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Autor de la cuantizacion: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio hermano (K-Quants): https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Dataset de evaluacion sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
