# ggufvault/Qwen3-4B-Instruct-2507-GGUF

## Resumen

`ggufvault/Qwen3-4B-Instruct-2507-GGUF` es una coleccion de archivos GGUF cuantizados estaticamente (K-Quants) del modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicada por el usuario ggufvault. El modelo original es un transformer causal de 4.022.468.096 parametros (4,02 B) con arquitectura `Qwen3ForCausalLM` y una ventana de contexto maxima de 262.144 tokens.

La relevancia de este repositorio es practica: ofrecer versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M generadas con llama.cpp para ejecutar el modelo en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. Al incluir la plantilla de chat ChatML con soporte de tool calling, el modelo mantiene la interfaz conversacional y de funciones del original.

El repositorio ocupa 13,3 GB, incluye el conjunto completo de cuantizaciones y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Los pesos completos se publican en formato GGUF, y el repository incluye etiquetas y evaluaciones de calibracion del propio cuantizador (corpus `bartowski_v6`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base usa la arquitectura `Qwen3ForCausalLM`, un transformer decoder-only con 4,02 B de parametros. El repositorio no es un entrenamiento nuevo: es una conversion a GGUF mediante llama.cpp con cuantizacion estatica K-Quants en cuatro precisiones (Q8_0, Q6_K, Q5_K_M, Q4_K_M). La plantilla de chat ChatML (2.630 caracteres, compatible con `--jinja`) se copia del modelo base e incluye la logica de inyeccion de herramientas en etiquetas XML `<tools>` y `<tool_call>`.

La calibracion del cuantizador emplea el corpus `bartowski_v6` de GGUFVault, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se detallan datos de RLHF, DPO ni composicion del dataset de preentrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Tool calling y function calling mediante etiquetas `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso y modo chain-of-thought (el corpus de calibracion incluye CoT).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Resolucion de problemas matematicos (GSM8K presente en la calibracion).
- Contexto largo de hasta 262.144 tokens para conversaciones y documentos extensos.
- Etiquetas think en el formato del modelo base (heredadas de Qwen3).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial largo y documentacion de producto en la misma ventana.
- Agentes locales con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite integrar el modelo en frameworks de agentes que necesiten invocar funciones externas (busqueda, calculo, APIs) sin servidor en la nube.
- Asistente de codigo en local: con 4,02 B parametros y cuantizacion Q4_K_M, se puede ejecutar en una GPU de consumo para autocompletado y explicacion de codigo dentro de entornos de desarrollo.
- Generacion de documentacion tecnica: el contexto de 256 K tokens permite resumir y reescribir bases de codigo o manuales extensos en una sola pasada.
- Despliegue en dispositivos sin conexion: compatible con llama.cpp, Ollama, LM Studio y Jan, adecuado para entornos aislados o con requisitos de privacidad.
- Analisis de documentos largos en investigacion: clasificacion, extraccion y resumen de articulos o informes con ventana de 262.144 tokens.
- Prototipado de pipelines de CI/CD: integracion via API local de Ollama o llama.cpp para revision de diffs y generacion de mensajes de commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,02 B parametros): Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3-3,5 GB; Q4_K_M ~2,5-3 GB (estimaciones por tamano de pesos, no datos publicados).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3060/4060 (8-12 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF | Cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 | Apache 2.0 | safetensors | Modelo base oficial |
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF | Variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| Modelos similares de 4 B | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 4 B parametros; no se han publicado evaluaciones de fiabilidad en este repositorio.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; no se especifican idiomas soportados.
- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision frente al modelo base en safetensors; no se publican metricas de degradacion por cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial e modificacion, con atribucion y aviso de licencia.
- Los archivos GGUF requieren un runtime compatible (llama.cpp, Ollama, LM Studio); no son directamente cargables en transformers sin conversion.
- El contexto de 262.144 tokens no es practico en GPU de consumo; el uso real dependera de la VRAM disponible.
- La calibracion se realizo con unos 20.480 tokens, lo que puede limitar la calidad en dominios no representados en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante iMatrix: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
