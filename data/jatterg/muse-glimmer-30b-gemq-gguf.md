# jatterg/Muse-Glimmer-30B-GEMQ-GGUF

## Resumen

Muse-Glimmer-30B-GEMQ-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta (por debajo de 3,5 bits de media) del modelo Meta Muse-Glimmer-30B, con 27.854.794.240 parámetros y 52 capas densas. Lo publica el usuario jatterg en Hugging Face bajo licencia Apache 2.0, partiendo del repositorio base `meta-models/Muse-Glimmer-30B-GGUF`. Su objetivo es permitir la inferencia de un modelo de casi 28.000 millones de parámetros en GPU de 6 GB de VRAM (por ejemplo, GTX 1660 Ti, Turing SM75) combinadas con 16 GB de RAM del sistema, usando `llama.cpp` con FlashAttention cuantizada y caché KV en `q4_0`.

La propuesta técnica combina una matriz de importancia (imatrix) calibrada con 150 fragmentos de dominios diversos (prosa, matemáticas, código y JSON/herramientas) con una asignación de precisión ponderada por sensibilidad inspirada en GEMQ, que resuelve un problema de optimización de presupuesto de distorsión a partir de la cabecera GGUF. El resultado son tres ficheros de 8,79 a 11,35 GiB que reducen el tamaño entre un 27,2 % y un 43,6 % respecto al `Q4_K_M` oficial (15,59 GiB), a cambio de una pérdida de coincidencia top-p del 10 % al 20 %.

El interés actual radica en que demuestra que un modelo denso de ~28B puede servirse en hardware consumer antiguo con una degradación medible y acotada, y con ganancias de velocidad de decodificación de 1,34× a 1,66× frente al baseline de 4 bits. El repositorio incluye además el corpus de calibración, la imatrix, un informe técnico y scripts de cuantización y despliegue híbrido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (según model card del cuantizador) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en la configuración verificada de despliegue |
| Tipos de cuantizacion | GGUF de precisión mixta: `F16` (norm), `Q4_K` (output, token_embd, capas de borde), `IQ4_XS` (atención), `IQ3_XS` (ffn_down y capas de borde), `IQ2_S`/`IQ2_XXS` (ffn_up y ffn_gate); caché KV `q4_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Meta Muse-Glimmer-30B, un transformer denso de 52 capas y 27,85B de parámetros. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación de esta publicación reside en el proceso de cuantización, no en el entrenamiento. Se aplican dos etapas: primero, una calibración con imatrix de 150 fragmentos (416 KiB) que mezcla prosa de `Salesforce/wikitext`, matemáticas y razonamiento de `openai/gsm8k`, código Python/CUDA de `bigcode/humanevalpack` y prompts estructurados de JSON y llamadas a herramientas. Segundo, una asignación de precisión mixta ponderada por sensibilidad (enfoque GEMQ) que resuelve un problema de optimización convexa del presupuesto de distorsión directamente desde la cabecera GGUF mediante `scripts/gemq_allocator.py`. Las normas se mantienen en `F16`, las capas de borde y la atención conservan mayor precisión (`Q4_K`, `IQ4_XS`), y los bloques `ffn_up`/`ffn_gate`, los más numerosos, se comprimen a `IQ2_S` o `IQ2_XXS`. El despliegue recomendado activa FlashAttention y caché KV cuantizada en `q4_0` para reducir el consumo de VRAM.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: la imatrix de calibración incluye `gsm8k`, lo que sugiere soporte razonable para problemas aritméticos y de razonamiento paso a paso.
- Generación de código: calibración con `humanevalpack` en Python y CUDA.
- Soporte de prompts estructurados y llamadas a herramientas: la calibración incluye JSON y tool-call prompts, y el servidor expone una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 8192 tokens en la configuración verificada.
- Capacidades multilingües: no disponible.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Asistente conversacional local en equipos con GPU de 6 GB: con `muse-hybrid-10.5G.gguf`, `-ngl 22`, `-ctk q4_0`, `-ctv q4_0` y `-fa on`, el modelo consume un pico de 5.100 MiB de VRAM y puede atender conversaciones multi-turno de hasta 8192 tokens en una GTX 1660 Ti o RTX 2060.
- Servidor de API compatible con OpenAI en estaciones de trabajo modestas: `llama-server` expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs en la nube por inferencia local sin cambiar el código cliente.
- Generación de código asistida en entornos sin GPU dedicada: la calibración con `humanevalpack` favorece la calidad en Python y CUDA, y el modo híbrido (GPU + RAM) mantiene el modelo operativo con 16 GB de RAM del sistema.
- Prototipado de agentes y flujos con tool calling: el modelo se calibró con prompts JSON y de llamada a herramientas, y la API compatible con OpenAI facilita integrarlo en frameworks de agentes que esperan ese esquema.
- Evaluación de técnicas de cuantización extrema: el repositorio incluye `muse_imatrix.dat`, `calibration_balanced.txt`, `REPORT.md` y `scripts/`, lo que permite reproducir la calibración, repetir barridos de calidad y comparar asignaciones de precisión.
- Despliegue en servidores con GPU de 12–24 GB para mayor rendimiento: con `-ngl 99` en una RTX 4090 se alcanzan 76,71 tok/s de decodificación con el fichero de 10,07 GiB, útil para aplicaciones interactivas con baja latencia percibida.
- Razonamiento matemático de uso general en local: los datos de calibración incluyen `gsm8k`, por lo que el modelo es adecuado para resolver problemas aritméticos en entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

Evaluación del cuantizador en NVIDIA GeForce RTX 4090 (CUDA 13.0), `llama.cpp` 1.2.0-dev con FlashAttention activado, 30 fragmentos × 512 tokens (15.360 tokens), frente al baseline oficial `Q4_K_M` de 15,59 GiB:

| Fichero | Tamano (GiB) | Reduccion vs. base | BPW medio | Coincidencia top-p (%) | Delta p medio (%) | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline `Q4_K_M` | 15,59 | — | 4,81 | 100,00 | 0,000 | 3.758,58 | 52,51 | 1,00× |
| `muse-hybrid-11.5G.gguf` | 11,35 | -27,2 | 3,50 | 89,88 | -1,341 | 3.698,89 | 70,31 | 1,34× |
| `muse-hybrid-10.5G.gguf` (recomendado) | 10,07 | -35,4 | 3,10 | 85,52 | -2,982 | 3.392,48 | 76,71 | 1,46× |
| `muse-hybrid-9.0G.gguf` | 8,79 | -43,6 | 2,71 | 79,96 | -5,583 | 3.064,28 | 87,00 | 1,66× |

Verificación de servicio híbrido con 6 GB de VRAM (`muse-hybrid-10.5G.gguf`, contexto 8192, `-ngl 22 -ctk q4_0 -ctv q4_0 -fa on`): pico de VRAM de 5.100 MiB (4,98 GiB), prefill `pp512` de 612,25 tok/s y decodificación `tg128` de 4,64 tok/s con `-t 14`.

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible; la única métrica de calidad es la coincidencia top-p frente al baseline de 4 bits.

## Requisitos de hardware

- VRAM para inferencia: 4,98 GiB de pico en modo híbrido con `muse-hybrid-10.5G.gguf`, contexto 8192, `-ngl 22` y caché KV `q4_0`; en modo GPU completa, el fichero de 10,07 GiB requiere al menos 12 GB de VRAM.
- GPU verificadas: GTX 1660 Ti (6 GB, SM75) en modo híbrido; RTX 2060 y RTX 3060 en modo híbrido; RTX 3060 12 GB, RTX 3090 y RTX 4090 en modo GPU completa.
- Cabe en GPU consumer: sí, en tarjetas de 6 GB con 16 GB de RAM del sistema (modo híbrido) y en tarjetas de 12–24 GB en modo GPU completa.
- Opciones de despliegue: `llama.cpp` (`llama-server` con API compatible con OpenAI, y `llama-cli`); el formato GGUF es también compatible con Ollama y otros frontends basados en llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: en RTX 4090 con GPU completa, 76,71 tok/s de decodificación y 3.392,48 tok/s de prefill con el fichero de 10,07 GiB; en modo híbrido sobre GTX 1660 Ti, 4,64 tok/s de decodificación y 612,25 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-GEMQ `muse-hybrid-10.5G` | 27,85B (denso) | 8192 (verificado) | 85,52 % top-p vs. Q4_K_M; 76,71 tok/s en RTX 4090 | Apache 2.0 | Hugging Face (GGUF) |
| Muse-Glimmer-30B `Q4_K_M` (baseline oficial) | 27,85B (denso) | No disponible | 100 % top-p de referencia; 52,51 tok/s en RTX 4090 | Apache 2.0 | Hugging Face (GGUF, 15,59 GiB) |
| Muse-Glimmer-30B-GEMQ `muse-hybrid-9.0G` | 27,85B (denso) | 8192 (verificado) | 79,96 % top-p; 87,00 tok/s en RTX 4090 | Apache 2.0 | Hugging Face (GGUF, 8,79 GiB) |
| Otros modelos de ~30B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base publicadas en este repositorio; no se dispone de datos de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización por debajo de 3,5 bits introduce degradación medible: el fichero recomendado pierde un 14,48 % de coincidencia top-p y tiene un delta p medio de -2,982 % frente al `Q4_K_M`; el de 9,0 GiB baja al 79,96 % de coincidencia top-p.
- La calidad se ha evaluado únicamente con una métrica de divergencia de distribución (top-p y delta p), no con benchmarks de tareas (MMLU, HumanEval, GSM8K); el impacto real en tareas concretas no está cuantificado.
- El modo híbrido con 6 GB de VRAM ofrece solo 4,64 tok/s de decodificación, lo que limita su uso a aplicaciones no interactivas o de baja exigencia de latencia.
- El contexto verificado es de 8192 tokens; no se documenta soporte para contextos mayores ni el comportamiento de la calidad con secuencias más largas.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos específicos de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `meta-models/Muse-Glimmer-30B-GGUF` por si impusieran restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados.
- Los scripts y la imatrix incluidos deben revisarse antes de ejecutarlos en producción, ya que provienen de un tercero no verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jatterg/Muse-Glimmer-30B-GEMQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Ficheros incluidos en el repositorio: `muse-hybrid-10.5G.gguf`, `muse-hybrid-11.5G.gguf`, `muse-hybrid-9.0G.gguf`, `muse_imatrix.dat`, `calibration_balanced.txt`, `REPORT.md`, `scripts/gemq_allocator.py`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
