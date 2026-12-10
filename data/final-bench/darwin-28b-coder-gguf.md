# FINAL-Bench/Darwin-28B-Coder-GGUF

## Resumen

Darwin-28B-Coder-GGUF es la distribucion cuantizada en formato GGUF del modelo Darwin-28B-Coder, desarrollado por FINAL-Bench. Se trata de un modelo de generacion de texto especializado en codigo, con 27.320.697.856 parametros totales (aproximadamente 27,3 mil millones) y una longitud de contexto de 262.144 tokens. Su particularidad principal es que preserva la cabeza nativa de Multi-Token Prediction (MTP), lo que permite decodificacion especulativa autoinducida en llama.cpp y, segun el autor, un aumento de velocidad de generacion de entre 1,5 y 2 veces sin alterar la calidad de la salida.

El modelo esta construido sobre una arquitectura denominada `qwen35` con atencion hibrida, 64 capas mas una capa MTP, tamano oculto de 5120 y 24 cabezas de atencion (4 para clave-valor). Esta pensado para tareas de generacion de codigo y texto conversacional, y se distribuye bajo licencia Apache 2.0. Los idiomas declarados son ingles y coreano.

La relevancia de esta publicacion radica en que ofrece una via practica para ejecutar un modelo de casi 28B parametros en hardware de consumo mediante cuantizacion (Q4_K_M en 16,8 GB), manteniendo ademas la ventaja de velocidad que aporta la cabeza MTP. El repositorio incluye tres cuantizaciones (Q4_K_M, Q8_0 y F16) y esta integrado en el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (atencion hibrida), transformer con capa MTP |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (16,8 GB), Q8_0 (29,0 GB), F16 (54,7 GB) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Capas | 64 + 1 MTP |
| Tamano oculto | 5120 |
| Cabezas de atencion | 24 (KV 4) |
| Vocabulario | 248.320 |
| Precision de origen | bfloat16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `qwen35` de atencion hibrida con 64 capas principales y una capa adicional de Multi-Token Prediction. La cabeza MTP esta entrenada y se conserva en los ficheros GGUF, lo que habilita la decodificacion especulativa autoinducida: la capa `nextn` propone varios tokens candidatos y el modelo principal los verifica, de modo que la calidad de salida permanece identica mientras se acelera la generacion. La configuracion de atencion usa 24 cabezas con solo 4 cabezas clave-valor, lo que reduce el coste de memoria del KV cache y facilita contextos largos.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. El modelo base se distribuye en bfloat16 y esta especializado en codigo y texto. La innovacion tecnica destacable es la integracion de la cabeza MTP en el formato GGUF, que permite aprovechar la decodificacion especulativa en llama.cpp desde la version que incorpora el soporte correspondiente (PR #22673).

## Capacidades

- Generacion de texto y codigo en ingles y coreano.
- Razonamiento y generacion de codigo en tareas de programacion.
- Decodificacion especulativa autoinducida mediante la cabeza MTP (aceleracion de 1,5 a 2 veces segun el autor).
- Generacion conversacional multi-turno.
- Compatibilidad con `llama-cli` y `llama-server` de llama.cpp.
- Soporte de contextos largos de hasta 262.144 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (no se declaran capacidades multimodales).

## Casos de uso

- Asistencia de programacion en local: con la cuantizacion Q4_K_M (16,8 GB) el modelo cabe en GPUs de consumo de gama alta, permitiendo autocompletado y generacion de codigo sin depender de servicios en la nube.
- Generacion de codigo en produccion con llama-server: el binario `llama-server` expone una API compatible con endpoints, lo que permite integrar el modelo en pipelines internos de generacion o revision de codigo.
- Procesamiento de repositorios completos: la ventana de 262.144 tokens permite analizar ficheros y contextos de codigo extensos en una sola pasada, util para tareas de refactorizacion o explicacion de codigo.
- Despliegue en entornos sin GPU: las cuantizaciones GGUF permiten ejecutar el modelo en CPU mediante llama.cpp, adecuado para entornos de desarrollo o pruebas donde no hay acelerador disponible.
- Aceleracion de inferencia en servidores: gracias a la cabeza MTP, la generacion es entre 1,5 y 2 veces mas rapida con la misma calidad, lo que reduce costes en servicios de generacion de codigo de alto volumen.
- Atencion conversacional tecnica en ingles y coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo para asistencia tecnica o documentacion, en los dos idiomas declarados.
- Prototipado rapido en estaciones de trabajo: la version Q8_0 (29,0 GB) ofrece una calidad casi sin perdida para entornos con suficiente VRAM, util para evaluar el modelo antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona la mejora de velocidad de la decodificacion especulativa (aproximadamente 1,5 a 2 veces mas rapida con salida identica), sin cifras de MMLU, HumanEval, GSM8K ni otras metricas de calidad.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 16,8 GB de pesos, mas el KV cache; con contexto de 8192 tokens es viable en GPUs de 24 GB.
- VRAM estimada para Q8_0: aproximadamente 29,0 GB de pesos; requiere GPUs de 32 GB o superiores (A100 40 GB, H100, RTX A6000).
- F16: aproximadamente 54,7 GB de pesos; requiere multiples GPUs o aceleradores de 80 GB (H100 80 GB, A100 80 GB).
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100/H100 para Q8_0 y F16.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB o superiores; en tarjetas de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte MTP desde la PR #22673. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras absolutas; el autor indica una aceleracion de 1,5 a 2 veces con la cabeza MTP frente a una generacion sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Darwin-28B-Coder-GGUF | ~27,3B | 262.144 | Apache 2.0 | GGUF | MTP para decodificacion especulativa |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- Idiomas limitados: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o texto incorrecto; se recomienda verificacion humana en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion y cumplir las condiciones de la licencia.
- La aceleracion MTP requiere una version reciente de llama.cpp con soporte para la capa `nextn`; versiones anteriores ignoraran la cabeza MTP y no obtendran la mejora de velocidad.
- Las cuantizaciones Q4_K_M introducen perdida de precision respecto a F16; para tareas sensibles conviene usar Q8_0 o F16.
- El contexto de 262.144 tokens exige un KV cache considerable; en GPUs de consumo habra que reducirlo segun la VRAM disponible.
- No se declaran capacidades de tool calling, agentes o vision; no deben asumirse sin verificacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-28B-Coder-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-28B-Coder
- Discusion del modelo base (solicitud de GGUF): https://huggingface.co/FINAL-Bench/Darwin-28B-Coder/discussions/1
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte MTP en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/22673
- Articulo sobre ejecutar LLM sin GPU: https://vidraft.net/insights/on-device-llm-without-gpu.html
- Articulo sobre cuantizacion de modelos: https://vidraft.net/insights/what-is-quantization-llm.html
- Demo CPU del modelo POCKET: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
