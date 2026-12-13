# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo causal (decoder-only) desarrollado por Nanbeige, presentado como la version 4.3 de su familia de modelos de 3B. Esta ficha cubre la distribucion GGUF cuantizada publicada por ggufvault, que empaqueta los pesos originales en formatos K-quant estaticos para su uso con llama.cpp, Ollama y LM Studio. El modelo base declara 4.169.800.704 parametros y una ventana de contexto maxima de 524.288 tokens, lo que lo situa en una categoria poco habitual para su tamano.

La relevancia de esta publicacion reside en la combinacion de tres factores: un contexto declarado muy amplio (512K tokens), soporte nativo de tool calling mediante un formato ChatML extendido y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. Todo ello en un paquete de menos de 3 GB en su cuantizacion Q4_K_M, lo que permite ejecutarlo en GPU de consumo.

El repositorio es una conversion de pesos, no un modelo nuevo: la arquitectura, el entrenamiento y las capacidades reales provienen del modelo base Nanbeige/Nanbeige4.3-3B (y su linaje Nanbeige4.2-3B). La model card de esta distribucion se centra en los aspectos de cuantizacion y despliegue, y no aporta informacion sobre el dataset de entrenamiento ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer decoder-only causal) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es NanbeigeForCausalLM, un transformer causal decoder-only con atencion por token autoregresiva estandar. La model card no detalla innovaciones estructurales especificas (no se mencionan atencion lineal, SSM ni arquitecturas hibridas), ni tampoco el numero de capas, dimensiones ocultas o cabezas de atencion. El dato mas destacable es la ventana de contexto de 524.288 tokens, que en un modelo de 4,17B parametros sugiere tecnicas de extension de contexto (posiblemente RoPE scaling) aunque no se especifica el metodo.

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o SFT. La model card de esta distribucion GGUF es puramente operativa: describe la conversion con llama.cpp, los formatos de prompt y las instrucciones de despliegue. Cualquier detalle de entrenamiento habria que consultarlo en la model card del modelo base original.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con formato de prompt ChatML (`<|im_start|>` / `<|im_end|>`).
- Soporte nativo de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, declarados en el system prompt dentro de etiquetas `<tools>`.
- Orientado a casos de uso de agente y conversacion multi-turno, segun los tags del repositorio (agent, conversational).
- Razonamiento y generacion de codigo: los formatos Q6_K y superiores se describen como de "near-perfect reasoning & coding retention", aunque sin datos cuantitativos que lo respalden.
- Capacidad de contexto largo declarada (hasta 512K tokens), sujeta a la memoria disponible en el runtime.
- No se declaran capacidades multimodales (vision, audio) ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional local: con la cuantizacion Q4_K_M (2,95 GB) cabe en GPU de consumo y puede gestionar dialogos multi-turno con el formato ChatML, adecuado para prototipos y uso personal sin coste de API.
- Agente con tool calling en local: el formato `<tool_call>` permite integrarlo en flujos donde el modelo decide invocar funciones (consultas a bases de datos, APIs internas) y encadenar pasos, con `--jinja` en llama-server para el parseo nativo.
- Procesamiento de documentos largos: la ventana de 512K tokens permite ingerir contratos, informes o transcripciones extensas en una sola pasada, siempre que la VRAM o RAM lo permitan (el coste de KV cache crece linealmente con el contexto).
- Backend OpenAI-compatible para desarrollo: llama-server expone `/v1` y se integra con Open WebUI, LM Studio o Jan, lo que permite montar un entorno de pruebas sin depender de servicios externos.
- Clasificacion y extraccion de informacion en ingles y chino: util para pipelines bilingues de enriquecimiento de datos, resumen o etiquetado donde no se requiere un modelo grande.
- Despliegue en entornos con recursos limitados: al ocupar menos de 4 GB en Q4_K_M, es viable en portatiles, mini-PC o contenedores con GPU modesta para tareas de baja latencia y bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta distribucion GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas; solo afirmaciones cualitativas sobre la retencion de calidad segun la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (datos de la model card): Q8_0 4,43 GB de fichero y ~5,4 GB minimos; Q6_K 3,67 GB y ~4,5 GB; Q5_K_M 3,30 GB y ~4,0 GB; Q4_K_M 2,95 GB y ~3,6 GB.
- Cabe en GPU de consumo: cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 2070) ejecuta Q4_K_M con offload completo; con 8 GB se puede usar Q6_K o Q8_0.
- GPU de datacenter (A100, H100) no son necesarias para el modelo en si, pero si para explotar contextos muy largos: la KV cache a 512K tokens exige memoria adicional no incluida en las cifras anteriores.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (`ollama run hf.co/ggufvault/Nanbeige4.3-3B-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- Parametros de ejecucion sugeridos en la model card: `-ngl 99` para offload completo, `-c 16384` o `-c 32768` como contexto practico, temperatura 0,7 y stop tokens `<|im_end|>` y `<|im_start|>`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (esta ficha, GGUF) | 4,17B | 512K | Apache 2.0 | GGUF | Tool calling ChatML; en/zh |
| Qwen2.5-3B | 3,09B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Multilingue amplio, ecosistema maduro |
| Llama 3.2 3B | 3,21B | 128K | Llama 3.2 Community License | safetensors, GGUF | Restricciones de licencia para uso comercial a gran escala |
| Phi-3.5-mini | 3,82B | 128K | MIT | safetensors, GGUF | Buen rendimiento en razonamiento para su tamano |

La comparativa se basa en caracteristicas publicas de cada familia; no se dispone de resultados de benchmarks del Nanbeige4.3-3B que permitan una comparacion numerica directa. El principal diferenciador del modelo es el contexto declarado de 512K, muy superior al de sus competidores de tamano similar.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No hay datos publicados de benchmarks, por lo que las afirmaciones sobre retencion de calidad y razonamiento no son verificables de forma independiente.
- Riesgo de alucinacion inherente a modelos de 3-4B: menor fiabilidad en tareas de conocimiento factual que modelos mayores.
- El contexto de 512K es una capacidad teorica; en la practica la KV cache consume memoria adicional significativa y la calidad puede degradarse en contextos muy largos.
- La cuantizacion introduce perdida de precision; Q4_K_M es el equilibrio recomendado, pero para tareas sensibles conviene Q6_K o Q8_0.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la model card del modelo base por si hubiera condiciones adicionales no reflejadas en esta distribucion.
- Repositorio con 0 descargas en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linaje anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Cuantizaciones iMatrix (IQ): https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
