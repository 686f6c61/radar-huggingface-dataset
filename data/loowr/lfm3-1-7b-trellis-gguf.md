# loowr/LFM3-1.7B-TRELLIS-GGUF

## Resumen

LFM3-1.7B-TRELLIS-GGUF es un conjunto de cuantizaciones GGUF del modelo base LiquidAI/LFM3-1.7B, publicadas por el usuario loowr. No se trata de un modelo nuevo, sino de una recodificacion de los pesos originales en F16 mediante una tecnica propietaria denominada Zero-LUT 2D Trellis Quantization, que utiliza codificacion Viterbi continua por filas y GPTQ de rango completo con Hessian calculado sobre 65.536 tokens.

El interes de esta publicacion es de ingenieria: propone dos tipos de tensor personalizados (`GGML_TYPE_TRELLIS35 = 47` y `GGML_TYPE_TRELLIS2 = 46`) que, segun los datos del autor, ofrecen mejor relacion tamano/calidad/velocidad que las cuantizaciones estandar de llama.cpp en CPU. La variante TRELLIS35 (3,625 bits por peso, 841 MiB) se presenta como dominante en el frente de Pareto respecto a Q4_0, mientras que TRELLIS2 (2,125 bits por peso, 579 MiB) prioriza la velocidad de decodificacion.

Es relevante para desarrolladores que ejecutan modelos en CPU con memoria limitada, pero exige aplicar un parche a llama.cpp (`llama-trellis`) porque el codigo upstream no reconoce estos tipos de tensor. El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TRELLIS35 (2D, 7b a 2w, 3,625 bits/peso), TRELLIS2 (2D, 4b a 2w, 2,125 bits/peso); embeddings en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a la licencia upstream de Liquid AI) |
| Formato de pesos | GGUF con tipos de tensor personalizados |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. Los pesos se derivan de los F16 originales de LiquidAI/LFM3-1B mediante GPTQ de rango completo con matriz Hessian calculada sobre 65.536 tokens, seguido de una codificacion Viterbi continua por filas. El esquema se inspira en QTIP (Tseng et al., NeurIPS 2024) y se implementa en el repositorio loowr/trellis-llm.

La innovacion tecnica es el uso de trellis 2D con tablas de busqueda eliminadas (Zero-LUT), lo que reduce el coste de decodificacion en CPU. Los kernels, codificadores y el analisis de roofline son aportados por el autor del repositorio. No se dispone de informacion sobre la arquitectura interna del modelo base (transformer, SSM o hibrida), los datos de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en CPU mediante llama.cpp parcheado.
- Ejecucion con ventana de prompt y generacion evaluadas en 128 y 256 tokens (pp128, tg128, tg256).
- Compatibilidad con las capacidades heredadas del modelo base LiquidAI/LFM3-1.7B, que no se detallan en la informacion disponible.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio) en esta publicacion.

## Casos de uso

- Inferencia local en CPU con memoria restringida: TRELLIS35 ocupa 841 MiB y TRELLIS2 579 MiB, lo que permite ejecutar un modelo de 1,7B en equipos sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye benchmarks reproducibles con llama-bench y llama-perplexity para comparar TRELLIS frente a Q4_0, Q4_K_M, Q3_K_S y Q2_K.
- Prototipado de pipelines de generacion de texto en entornos de desarrollo sin acelerador: la decodificacion a 33-40 tok/s en un i7-9700KF es suficiente para pruebas interactivas.
- Demostraciones de velocidad de decodificacion: TRELLIS2 alcanza 40,1 tok/s en tg128, pensado como demo de maximo rendimiento en CPU.
- Analisis de roofline y cuellos de botella de memoria: los datos de perf (mem stalls, IPC) permiten estudiar el impacto del ancho de banda DDR4 en la inferencia.
- Integracion en herramientas basadas en llama.cpp: cualquier aplicacion que use la API de llama.cpp puede consumir estos GGUF tras aplicar el parche llama-trellis.
- Investigacion sobre cuantizacion basada en trellis: la publicacion sirve como referencia practica de la implementacion de QTIP en GGUF.

## Benchmarks y rendimiento

Datos del autor en Intel Core i7-9700KF, 64 GiB DDR4 a 37,53 GB/s, con `-t 8 -fa 1`:

| Cuantizacion | Tamano | pp128 (tok/s) | tg128 (tok/s) | tg256 (tok/s) | WikiText-2 PPL | CONTRIBUTING.md PPL | Mem stalls / IPC |
|---|---:|---:|---:|---:|---:|---:|---|
| F16 | 3,22 GiB | 211,55 | 10,40 | no disponible | 23,67 ± 1,34 | 15,32 ± 1,20 | no disponible |
| Q4_K_M | 1,02 GiB | 266,64 | 30,52 | no disponible | 23,73 ± 1,35 | 15,64 ± 1,21 | no disponible |
| TRELLIS35 (2D) | 840,71 MiB | 267,15 | 33,74 | 34,19 | 25,36 ± 1,45 | 17,08 ± 1,34 | 36,5% / 1,38 |
| Q4_0 (REPACK=1) | 993,13 MiB | 234,49 | 31,31 | 31,12 | 27,33 ± 1,58 | 17,64 ± 1,40 | 67,8% / 0,65 |
| Q3_K_S | 807,41 MiB | 267,49 | 33,59 | no disponible | 33,13 ± 1,96 | 18,69 ± 1,45 | no disponible |
| Q2_K | 707,54 MiB | 248,95 | 37,77 | 40,68 | 53,85 ± 3,23 | no disponible | 59,4% / 0,87 |
| TRELLIS2 (2D) | 578,59 MiB | 280,47 | 39,07 | 40,08 | 53,21 ± 3,41 | no disponible | 30,7% / 1,45 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas presentadas son de perplexity y rendimiento de inferencia en CPU.

## Requisitos de hardware

- VRAM: no aplica; el autor documenta ejecucion en CPU. El tamano en disco es de 841 MiB (TRELLIS35) y 579 MiB (TRELLIS2).
- GPU recomendadas: no disponible. La publicacion esta orientada a CPU.
- Cabe en cualquier equipo con al menos ~1 GiB de RAM libre para TRELLIS35 y ~600 MiB para TRELLIS2, mas el overhead de llama.cpp.
- Despliegue: llama.cpp parcheado con `llama-trellis` (commit 372dc5c de llama.cpp + patch). No es compatible con llama.cpp upstream, Ollama ni vLLM sin adaptacion.
- Latencia y throughput: 267 tok/s en prefill (pp128) y 33,74 tok/s en decodificacion (tg128) con TRELLIS35 en i7-9700KF; 280,47 tok/s y 39,07 tok/s con TRELLIS2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-TRELLIS35 | 1,7B | no disponible | 33,74 tok/s tg128, PPL 25,36 | no disponible | GGUF con parche |
| LFM3-1.7B Q4_0 | 1,7B | no disponible | 31,31 tok/s tg128, PPL 27,33 | no disponible | GGUF estandar |
| LFM3-1.7B Q3_K_S | 1,7B | no disponible | 33,59 tok/s tg128, PPL 33,13 | no disponible | GGUF estandar |
| LFM3-1.7B Q2_K | 1,7B | no disponible | 37,77 tok/s tg128, PPL 53,85 | no disponible | GGUF estandar |

La comparativa se limita a las cuantizaciones del mismo modelo base, ya que no se proporcionan datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Requiere aplicar el parche llama-trellis; llama.cpp upstream no reconoce los tipos de tensor TRELLIS35 y TRELLIS2.
- TRELLIS2 es una cuantizacion de 2 bits con perdida notable de calidad (PPL 53,21 frente a 23,67 en F16); no es adecuada para tareas sensibles a la precision.
- TRELLIS35 degrada la perplexity respecto a Q4_K_M (25,36 frente a 23,73) aunque mejore la velocidad y el tamano.
- La licencia no esta declarada en la ficha; el uso comercial depende de la licencia upstream de LiquidAI/LFM3-1.7B, que debe verificarse.
- No se documentan sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto en la informacion disponible.
- Los benchmarks proceden de un unico hardware (i7-9700KF con DDR4); el rendimiento en otras plataformas puede variar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/loowr/LFM3-1.7B-TRELLIS-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de cuantizacion: https://github.com/loowr/trellis-llm
- llama.cpp: https://github.com/ggml-org/llama.cpp
