# kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen3.6-35B-A3B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario kingjones777. Se trata de una version optimizada especificamente para su ejecucion en hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151) mediante el motor de inferencia Super Roc, un fork de llama.cpp orientado a ROCm. El modelo base tiene 35.505.251.456 parametros totales y una arquitectura MoE con 3B de parametros activos (segun el sufijo A3B), lo que permite un rendimiento de generacion muy alto en hardware de consumo con memoria unificada.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de 35B en un equipo con 128 GB de memoria unificada (APU AMD), alcanzando 90,4 tok/s en generacion y 1734,7 tok/s en procesamiento de prompt, con un contexto de 131.072 tokens. Incluye un bloque MTP (multi-token prediction) preservado para decodificacion especulativa y un proyector multimodal (mmproj) en BF16 para capacidades de vision. La licencia es Apache 2.0 y el repo ocupa 20,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con bloque MTP para decodificacion especulativa |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (cargado en la medicion) |
| Tipos de cuantizacion | Q4_0 ROCm-FP4 (archivo principal), BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0_ROCMFP4_STRIX_LEAN-MTPq8.gguf y mmproj-Qwen3.6-35B-A3B-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La cuantizacion SuperRoc aplica el formato ROCm-FP4 (Q4_0 con extensiones ROCmFPX) sobre los pesos, manteniendo el bloque MTP (multi-token prediction) en cuantizacion q8 para decodificacion especulativa. El proyector multimodal se mantiene en BF16 (0,90 GB) para preservar la calidad de la vision.

Los detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta version es la integracion del bloque MTP como drafter para decodificacion especulativa (parametro `--speculative mtp -d 2 --min-draft-tokens 1`), junto con prompt lookup y cache de prompt (en la medicion, 6961 de 6986 tokens del segundo turno servidos desde cache).

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento con modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Generacion de codigo (medido a 127,5 tok/s de media en dos prompts de codigo).
- Capacidades de vision mediante el proyector multimodal mmproj en BF16 (resultado "pass" en la medicion).
- Soporte de tool calling / function calling (7/8 en modo required, 6/8 en modo auto).
- Decodificacion especulativa con bloque MTP integrado.
- Contexto largo de 131.072 tokens con cache de prompt.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de codigo local en estacion de trabajo Strix Halo: el modelo genera codigo a 127,5 tok/s con contexto de 131.072 tokens, adecuado para autocompletado y refactorizacion de archivos completos sin salir del equipo.
- Atencion al cliente automatizada multi-turno: la ventana de 131.072 tokens y la cache de prompt (6961/6986 tokens reutilizados en el segundo turno) permiten mantener conversaciones largas con historial extenso y baja latencia.
- Agentes con tool calling: el soporte de function calling (7/8 en modo required) permite integrar el modelo en pipelines de agentes que invocan APIs, buscan en bases de datos o ejecutan comandos.
- Analisis de documentos e imagenes: el proyector multimodal BF16 habilita tareas de vision como extraccion de texto de capturas, interpretacion de diagramas o descripcion de imagenes en un flujo local.
- Razonamiento con modo thinking para tareas matematicas y de planificacion: activando `enable_thinking` por peticion, el modelo puede emplear cadenas de razonamiento extendidas en tareas que lo requieran sin penalizar el resto de peticiones.
- Inferencia local sin GPU dedicada: al ejecutarse sobre memoria unificada de 128 GB en Ryzen AI Max+ 395, permite desplegar un MoE de 35B en un portatil o mini-PC sin tarjeta grafica de datacenter.
- Servidor compatible con endpoints OpenAI: el tag `endpoints_compatible` y el comando `superroc serve` permiten exponer el modelo en `127.0.0.1:8080` como API compatible para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se proporcionan metricas de rendimiento medidas por el autor en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 19 |
| Prompt tok/s (p1k) | 1734,7 |
| Prompt tok/s (p8k) | 1845,2 |
| Generacion tok/s (p1k) | 90,4 |
| Generacion tok/s (p8k) | 195,08 |
| Generacion de codigo tok/s | 127,5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 6/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal Q4_0 ROCm-FP4 ocupa 19,64 GB y el proyector multimodal 0,90 GB, por lo que se necesita al menos ~21 GB de memoria disponible para pesos, mas espacio para KV cache de 131.072 tokens.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada; es el unico hardware para el que se han publicado mediciones.
- GPU dedicadas: no disponible (no se han publicado mediciones en A100, H100, RTX 4090, etc.).
- Consumer GPU: no disponible; el formato ROCm-FP4 y el motor Super Roc estan orientados a Strix Halo, no a GPUs NVIDIA consumer.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`), y potencialmente llama.cpp/ggml con soporte ROCmFPX (el autor cita los builds de ROCmFPX de kyuz0 para Strix Halo).
- Latencia y throughput: 90,4 tok/s de generacion a p1k y 195,08 tok/s a p8k; 1734,7-1845,2 tok/s de prompt processing; carga en 19 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-SuperRoc-GGUF | 35,5B totales / 3B activos | 131.072 | 90,4 tok/s gen (Strix Halo 128 GB) | Apache 2.0 | GGUF, Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.6-35B-A3B | 35,5B totales / 3B activos | variable | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El formato ROCm-FP4 y el motor Super Roc estan optimizados para Strix Halo (gfx1151); no hay garantia de funcionamiento en otras GPUs o backends sin conversion.
- La cuantizacion Q4_0 introduce perdida de precision frente al modelo base en BF16; no se han publicado evaluaciones de degradacion en benchmarks.
- El modo thinking esta desactivado por defecto en el comando de ejemplo (`--think off`); debe activarse por peticion, lo que puede aumentar la latencia y el consumo de tokens.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta verificado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Las mediciones de rendimiento corresponden a una unica peticion concurrente; el throughput con multiples usuarios no esta caracterizado.
- El repo tiene 0 likes y 643 descargas, lo que indica una validacion comunitaria limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros (ROCmFPX, llama.cpp/ggml MIT) deben cumplir sus respectivas licencias.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
