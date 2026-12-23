# erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw

## Resumen

Qwen4-35B-A3B-EraLLM-4.2bpw es una cuantizacion de 4.2401 bits por peso (27,85 GiB en disco) del modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por erallm-dev. El checkpoint emplea el formato propietario `erallm` con cuantizacion trellis-w15 y esta disenado para ejecutarse de forma nativa en una unica GPU RTX 4090 (CUDA) o en Apple Silicon (Metal), con un pico de 19,11 GiB de VRAM a 512 tokens de contexto.

Su relevancia radica en el equilibrio entre fidelidad y tamano: segun el autor, reduce un 16,0 % el KL en el conjunto Public 530k y un 7,6 % el KL macro de Chat frente a ExLlamaV3 4.17bpw, siendo 10,43 GiB mas pequeno, y un 5,2 % el KL de Public 530k frente a Unsloth UD-Q4_K_XL, siendo 5,91 GiB mas pequeno (aunque queda un 6,5 % por detras de UD-Q4_K_XL en el KL macro de Chat). El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a generacion de texto conversacional multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas, segun el model card del checkpoint cuantizado |
| Parametros totales | 35.000 millones (35B, segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (3B, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | trellis-w15 a 4.2401 bpw (variantes disponibles: 3.3bpw, 5.1bpw, 6.1bpw) |
| Idiomas soportados | multilingue (sin listado detallado) |
| Licencia | Apache-2.0 |
| Formato de pesos | formato propietario `erallm` (no compatible con `transformers`; requiere el runtime `erallm`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token. El checkpoint aqui descrito no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento del modelo base realizada por erallm-dev mediante cuantizacion trellis-coded (trellis-w15) a una tasa medida de 4.2401 bpw. Los pesos se almacenan con una convencion de normalizacion RMSNorm centrada en cero (`norm_convention = "zero_centred"`), lo que exige `erallm >= v0.1.5` para cargar los checkpoints v2.

El checkpoint se divide en shards sin PLE (18,14 GiB) y shards PLE (9,69 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable es la propia cuantizacion trellis-coded con evaluacion KL contra un profesor BF16 evaluado en FP32 (`TF32=off`) y reduccion FP64 de vocabulario completo con enrutamiento Hard Top-8.

## Capacidades

- Generacion de texto conversacional multilingue (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: si, etiquetado como `multilingual`, sin listado de idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) mediante `erallm serve`.

## Casos de uso

- Despliegue local en una RTX 4090: el checkpoint ocupa 19,11 GiB de VRAM a 512 tokens y 19,43 GiB a 4k, por lo que cabe en una GPU consumer de 24 GB con margen para KV cache, ofreciendo 213,7 tok/s de decodificacion y 11,2k-12,5k tok/s de prefill.
- Asistente conversacional multilingue autoalojado: el modelo esta etiquetado como conversacional y multilingue, y el servidor `erallm serve` expone un endpoint compatible con OpenAI para integrarlo en aplicaciones de chat sin depender de APIs externas.
- Inferencia en Apple Silicon: con mas de 32 GB de memoria unificada, el checkpoint se ejecuta de forma nativa con el backend Metal, adecuado para desarrollo y prototipado en portatiles Mac de gama alta.
- Evaluacion de cuantizaciones y fidelidad: el checkpoint publica metricas KL frente a un profesor BF16 (Public 530k KL 0,047462; Chat 152i macro KL 0,035512), lo que permite comparar variantes de bpw (3.3, 4.2, 5.1, 6.1) segun el presupuesto de VRAM.
- Servicio de generacion de texto en produccion con requisitos de privacidad: al ejecutarse localmente con licencia Apache-2.0, es apto para entornos donde los datos no pueden salir de la infraestructura propia.
- Ajuste fino de la seleccion de variante por hardware: para GPUs de 32 GB o Macs de 64 GB se recomienda la variante 6.1bpw (mayor fidelidad); para Macs de 32 GB, la 3.3bpw (15,62 GiB de VRAM, 216,0 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de divergencia KL frente al profesor BF16 y mediciones de rendimiento en RTX 4090:

| Metrica | 3.3bpw | 4.2bpw (este repo) | 5.1bpw | 6.1bpw |
|---|---:|---:|---:|---:|
| Tasa medida | 3.3030 bpw | 4.2401 bpw | 5.0988 bpw | 6.1430 bpw |
| Tamano en disco | 21,70 GiB | 27,85 GiB | 33,48 GiB | 40,33 GiB |
| Public 530k KL | 0,082364 | 0,047462 | 0,033720 | 0,026333 |
| Chat 152i macro KL | 0,069777 | 0,035512 | 0,024894 | 0,017965 |
| RTX 4090 CUDA (Hard) | 216,0 tok/s · 15,62 GiB | 213,7 tok/s · 19,11 GiB | 146,0 tok/s · 22,61 GiB | >24 GiB VRAM |

Comparativa declarada por el autor frente a otras cuantizaciones del mismo modelo base:

| Comparacion | Diferencia en KL | Diferencia en tamano |
|---|---|---|
| 4.2bpw vs ExLlamaV3 4.17bpw | -16,0 % Public 530k KL; -7,6 % Chat macro KL | 10,43 GiB mas pequeno |
| 4.2bpw vs Unsloth UD-Q4_K_XL | -5,2 % Public 530k KL; +6,5 % Chat macro KL | 5,91 GiB mas pequeno |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,11 GiB de pico a 512 tokens y 19,43 GiB a 4k con la variante 4.2bpw en RTX 4090; 15,62 GiB para 3.3bpw; 22,61 GiB para 5.1bpw; mas de 24 GiB para 6.1bpw.
- GPU recomendadas: una unica RTX 4090 (24 GB) es el objetivo principal; para 6.1bpw se requiere GPU de 32+ GB o Apple Silicon de 64+ GB.
- Cabe en GPU consumer: si, en RTX 4090 con la variante 4.2bpw (y en 3.3bpw con mas margen de KV cache). En Macs de 24 GB no cabe ninguna variante; en Macs de 32 GB se recomienda 3.3bpw.
- Opciones de despliegue: runtime `erallm` (v0.2.0 recomendado, minimo v0.1.5) con backends CUDA y Metal; servidor HTTP compatible con OpenAI. No es compatible con `transformers`, vLLM, llama.cpp ni Ollama, ya que los archivos solo se cargan con `erallm`.
- Latencia y throughput estimados: 213,7 tok/s de decodificacion y 11,2k-12,5k tok/s de prefill en RTX 4090 con la variante 4.2bpw (sin decodificacion especulativa, media de 2 repeticiones en caliente, 128 tokens generados). En Metal, las mediciones de la v2 aun no se han repetido; la v1 observo ~29,0 GiB de RSS pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL o equivalente) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B totales / 3B activos | no disponible | Public 530k KL 0,047462; Chat macro KL 0,035512 | Apache-2.0 | `erallm` (27,85 GiB) |
| Qwen4-35B-A3B-EraLLM-3.3bpw | 35B / 3B | no disponible | Public 530k KL 0,082364; Chat macro KL 0,069777 | Apache-2.0 | `erallm` (21,70 GiB) |
| Qwen4-35B-A3B-EraLLM-5.1bpw | 35B / 3B | no disponible | Public 530k KL 0,033720; Chat macro KL 0,024894 | Apache-2.0 | `erallm` (33,48 GiB) |
| ExLlamaV3 4.17bpw | 35B / 3B | no disponible | +16,0 % Public 530k KL frente a 4.2bpw | no disponible | ExLlamaV3 |
| Unsloth UD-Q4_K_XL | 35B / 3B | no disponible | -5,2 % Public 530k KL y -6,5 % Chat macro KL frente a 4.2bpw | no disponible | GGUF (33,75 GiB) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | referencia BF16 | Apache-2.0 | safetensors (no confirmado) |

## Limitaciones y advertencias

- Dependencia de runtime: los archivos solo cargan con `erallm >= v0.1.5` (se recomienda v0.2.0); versiones anteriores no pueden cargar los checkpoints v2 por la convencion de normalizacion centrada en cero.
- Incompatibilidad de ecosistema: `transformers`, vLLM, llama.cpp y Ollama no pueden leer estos pesos directamente, lo que limita la integracion en pipelines existentes.
- Fidelidad inferior a UD-Q4_K_XL en Chat: en el KL macro de Chat 152i, 4.2bpw queda un 6,5 % por detras de Unsloth UD-Q4_K_XL (IC 95 % [1,0233, 1,1116]), aunque sea 5,91 GiB mas pequeno.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni benchmarks de tareas; se desconoce el comportamiento del modelo cuantizado en tareas de razonamiento o codigo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y el soporte multilingue no detalla que idiomas cubre.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y las herramientas `erallm` pueden tener condiciones adicionales no detalladas aqui.
- Cobertura de mediciones: las cifras de rendimiento en Metal para la v2 no se han vuelto a medir; solo hay datos de la v1 (~29,0 GiB RSS pico).
- Madurez: el repositorio tiene 101 descargas y 0 likes, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 5.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Variante 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Web del proyecto: https://erallm.dev
- Repositorio GitHub: https://github.com/erallm/erallm
- Releases: https://github.com/erallm/erallm/releases
- Paquete en crates.io: https://crates.io/crates/erallm
- Paquete en PyPI: https://pypi.org/project/erallm/
- ADR-0004: https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
