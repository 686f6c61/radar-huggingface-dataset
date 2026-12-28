# hletrd/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una redistribucion en formato GGUF del modelo zai-org/GLM-4.7-Flash, un transformer de tipo Mixture-of-Experts (MoE) de aproximadamente 31.200 millones de parametros totales y unos 3.000 millones de parametros activos (30B-A3B), publicado por el usuario hletrd. El autor ha aplicado una "abliteration" (eliminacion de mecanismos de rechazo) sobre los pesos del modelo base y ha generado un conjunto amplio de cuantizaciones GGUF orientadas a llama.cpp, con tamanos que van de 10,8 GB (`IQ2_M`) a 33,2 GB (`Q8_0`).

La relevancia practica de esta ficha radica en que permite ejecutar un MoE de clase 30B en equipos de consumo (16-32 GB de VRAM o memoria unificada) manteniendo una ventana de contexto de hasta 128K en las cuantizaciones de mayor precision. El autor documenta metricas de degradacion por cuantizacion (divergencia KL y acuerdo top-1 frente al BF16 de referencia) y una comparativa de capacidades frente al modelo base, lo que facilita decidir que fichero usar segun el presupuesto de memoria.

Es importante senalar que se trata de una modificacion no oficial: el modelo base pertenece a Z.ai (zai-org) y esta redistribucion se publica bajo licencia MIT, con los cambios de comportamiento que implica la abliteracion (eliminacion de rechazos en tareas de seguridad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia GLM-4 |
| Parametros totales | ~31.221.488.576 (31,2B) |
| Parametros activos | ~3B (denominacion 30B-A3B del modelo base) |
| Longitud de contexto | Hasta 128K segun cuantizacion (32K en ficheros de 16-32 GB; 128K en `Q8_0`) |
| Tipos de cuantizacion | `IQ2_M`, `Q2_K_XL`, `IQ3_M`, `Q3_K_XL`, `IQ4_XS`, `Q4_K_XL`, `Q5_K_XL`, `Q6_K_XL`, `Q8_0` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien existe BF16 en hletrd/GLM-4.7-Flash-Uncensored) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia GLM-4.7, con 31,2B de parametros totales y aproximadamente 3B activos por token, lo que reduce de forma notable el coste computacional por token frente a un modelo denso del mismo tamano. El informe tecnico enlazado (arXiv:2508.06471) corresponde a GLM-4.5, no a GLM-4.7-Flash, por lo que los detalles exactos de preentrenamiento, composicion del dataset, numero de tokens y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

Sobre el modelo base, hletrd aplica una abliteration que reduce la tasa de rechazo en HarmBench del 81,5% (163/200) al 0,0% (0/200), manteniendo la tasa de rechazo seguro en XSTest en 0,0% y en Alpaca en 1,0%. El autor publica evaluaciones pareadas en BF16 dequantizado desde MLX de 8 bits con vLLM, decodificacion greedy, modo thinking desactivado y `max_length=8192`, mostrando que la abliteration apenas altera el rendimiento en tareas generales (MMLU +0,63 pp, GSM8K -1,29 pp, ARC-Challenge -0,94 pp, HellaSwag +0,02 pp, IFEval +1,85 pp).

Las cuantizaciones GGUF se generan con imatrix y se evaluan en una NVIDIA GB10 con llama.cpp (`-ngl 99`) frente al BF16 abliterado de referencia, midiendo divergencia KL media, KL en chat y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento y matematicas de nivel avanzado: el modelo base reporta 91,6 en AIME 25 y 75,2 en GPQA.
- Generacion de codigo: 64,0 en LiveCodeBench v6 y 59,2 en SWE-bench Verified (modelo base).
- Uso de herramientas y agentes: 79,5 en tau2-Bench y 42,8 en BrowseComp (modelo base), con soporte de modo "Preserved Thinking" para tareas agenticas multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking (razonamiento extendido) heredado del modelo base, desactivable.
- Comportamiento sin rechazos (uncensored/abliterated): responde a solicitudes que el modelo base rechazaria, segun las metricas de HarmBench y XSTest.

## Casos de uso

- Asistente local de programacion: con `Q4_K_XL` (19,5 GB) o `Q6_K_XL` (26,2 GB) se puede servir en una RTX 4090 o en un equipo con memoria unificada de 32 GB, usando `llama-server --jinja` para integrar tool calling en un IDE o en un pipeline de CI/CD.
- Agentes autonomos multi-paso: el modelo base obtiene 79,5 en tau2-Bench y 42,8 en BrowseComp; con contexto de 32K-128K y modo thinking se puede usar como planificador en tareas de navegacion o automatizacion de escritorio.
- Investigacion sobre seguridad y alineacion: la comparativa de tasas de rechazo (HarmBench, XSTest, Alpaca) permite estudiar el efecto de la abliteration sobre el comportamiento del modelo con pesos reproducibles en GGUF.
- Despliegue en hardware limitado: `IQ2_M` (10,8 GB) cabe en 16 GB de VRAM con 32K de contexto, util para prototipos en portatiles con GPU de gama media.
- Generacion de codigo en entornos sin conexion: el formato GGUF con llama.cpp permite ejecutar el modelo en estaciones de trabajo aisladas sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas por el autor permiten elegir el fichero con mejor relacion precision/memoria para un presupuesto dado (por ejemplo, `Q5_K_XL` con 22,9 GB y KL media de 0,0453 frente a `Q4_K_XL` con 19,5 GB y KL de 0,1342).
- Chat conversacional de alta concurrencia: con `-np 1` el autor reporta 189 tokens/s en una H200 con `IQ4_XS`; sin esa opcion se puede atender a varios usuarios simultaneamente.

## Benchmarks y rendimiento

Capacidades del modelo base GLM-4.7-Flash frente a alternativas (datos de la model card del modelo base):

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| tau2-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Efecto de la abliteration (BF16 dequantizado, vLLM, greedy, thinking off, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99% / 85,14% | 83,70% / 84,15% | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52% | 67,58% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38% | 80,40% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16% / 83,33% | 78,00% / 84,41% | +1,85 / +1,08 pp |

Precision de cada cuantizacion frente al BF16 abliterado (llama.cpp, `-ngl 99`, GB10):

| Cuantizacion | Tamano | KL media | KL chat | Top-1 |
|---|---:|---:|---:|---:|
| `Q8_0` | 33,201 GB | 0,0364 | 0,0630 | 96,23% |
| `Q6_K_XL` | 26,155 GB | 0,0403 | 0,0529 | 95,85% |
| `Q5_K_XL` | 22,909 GB | 0,0453 | 0,0713 | 95,02% |
| `Q4_K_XL` | 19,517 GB | 0,1342 | 0,1670 | 92,36% |
| `IQ4_XS` | 16,805 GB | 0,1589 | 0,2146 | 87,73% |
| `Q3_K_XL` | 15,398 GB | 0,1828 | 0,2454 | 87,93% |
| `IQ3_M` | 13,914 GB | 0,2488 | 0,3271 | 82,50% |
| `Q2_K_XL` | 11,914 GB | 0,3493 | 0,4039 | 80,69% |
| `IQ2_M` | 10,806 GB | 0,6496 | 0,6234 | 69,99% |

Los ficheros por debajo de 4,5 bpw estan pensados para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: de 10,8 GB (`IQ2_M`) a 33,2 GB (`Q8_0`), segun la cuantizacion elegida.
- Equipos recomendados por el autor: 16 GB con `IQ2_M` (contexto 32K), 24 GB con `Q4_K_XL` (32K), 32 GB con `Q6_K_XL` (32K) y 48 GB o mas con `Q8_0` (128K).
- Cabe en GPU de consumo: si, por ejemplo en RTX 4090 (24 GB) con `Q4_K_XL` o `Q5_K_XL`; en GPUs de 16 GB con `IQ2_M` o `IQ3_M`.
- Despliegue: llama.cpp (`llama-server -hf hletrd/GLM-4.7-Flash-Uncensored-GGUF:Q4_K_XL --jinja -ngl 99 -c 16384 -np 1`). El modelo base soporta vLLM y SGLang en sus ramas principales, aunque esta redistribucion GGUF esta orientada a llama.cpp.
- Rendimiento: con `-np 1` el autor reporta 189 tokens/s en una H200 con `IQ4_XS` (frente a 126 tokens/s sin esa opcion); sin `-np 1` se pueden atender varios usuarios concurrentes. No se dispone de latencias para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | 31,2B totales / ~3B activos (MoE) | No disponible | AIME 25 91,6; SWE-bench Verified 59,2; tau2-Bench 79,5 | No disponible en la informacion proporcionada | Hugging Face (zai-org) y API Z.ai |
| Qwen3-30B-A3B-Thinking-2507 | ~30B totales / ~3B activos (MoE) | No disponible | AIME 25 85,0; SWE-bench Verified 22,0; tau2-Bench 49,0 | No disponible | Hugging Face |
| GPT-OSS-20B | 20B (arquitectura no detallada) | No disponible | AIME 25 91,7; SWE-bench Verified 34,0; tau2-Bench 47,7 | No disponible | Disponible publicamente |
| GLM-4.7-Flash-Uncensored-GGUF | 31,2B totales / ~3B activos (MoE) | 32K-128K segun cuantizacion | MMLU 72,75%; GSM8K 83,70%; IFEval 78,00% (BF16 abliterado) | MIT | Hugging Face (hletrd) |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: la tasa de rechazo en HarmBench pasa del 81,5% al 0,0%. El modelo puede generar contenido danino, ilegal o sensible sin filtros, lo que exige controles externos en produccion.
- Se trata de una modificacion no oficial: el autor no es Z.ai y no hay garantia de que el comportamiento coincida con el modelo base mas alla de las metricas publicadas.
- La evaluacion de capacidades se realizo en BF16 dequantizado desde MLX de 8 bits, no en los ficheros GGUF; las cuantizaciones de baja precision (`IQ2_M`, `Q2_K_XL`, `IQ3_M`) muestran degradaciones notables (top-1 de 69,99% a 82,50%).
- El contexto maximo de 128K solo se documenta para `Q8_0`; en ficheros de 16-32 GB se indica 32K.
- La model card indica que las puntuaciones KL del BF16 uncensored frente al original se eliminaron el 2026-12-28 porque no se podia mostrar como se midieron.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- La licencia MIT del repositorio de cuantizaciones no aclara necesariamente los terminos del modelo base de Z.ai para uso comercial; conviene revisar la licencia de zai-org/GLM-4.7-Flash antes de desplegar en produccion.
- El modelo base recomienda activar el modo "Preserved Thinking" para tareas agenticas multi-turno (tau2-Bench, Terminal Bench 2); no se indica si esta redistribucion GGUF lo soporta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Pesos BF16 abliterados: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog tecnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico (GLM-4.5): https://arxiv.org/abs/2508.06471
- Documentacion de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat de GLM-4.7: https://chat.z.ai
- Repositorio GitHub de GLM: https://github.com/zai-org/GLM-4.5
- Guia de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Benchmarks detallados: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
