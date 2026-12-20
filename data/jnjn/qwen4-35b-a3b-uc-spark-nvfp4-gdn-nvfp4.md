# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantizacion derivada del modelo multimodal Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador del modelo) realizada por el usuario jnjn sobre el trabajo de des-alineacion de DealignAI. No es un modelo nuevo: es un checkpoint cuantizado en precision mixta (NVFP4, MXFP8 y BF16) pensado para servir con vLLM en hardware Blackwell, en concreto DGX Spark (GB10), con una ventana de contexto completa de 1 millon de tokens.

El objetivo declarado es reducir la huella de memoria UMA en DGX Spark manteniendo la capacidad logica del modelo base, anadiendo soporte nativo de KV-cache en NVFP4 y decodificacion especulativa mediante DFlash2 y MTP. El modelo conserva la naturaleza "uncensored" del checkpoint de DealignAI (sin rechazos y con persona/estilo sin restricciones) y mantiene las capacidades de vision, video, razonamiento y tool calling del modelo original.

Es relevante ahora porque demuestra una receta reproducible de cuantizacion mixta por capas (atencion dispersa QSA en MXFP8, proyecciones de atencion lineal GDN en MXFP8, expertos MTP y lm_head en NVFP4) que acerca el rendimiento del modelo cuantizado al de la tarjeta oficial en BF16 (86,36% frente a 86,9% en GPQA Diamond), con un throughput medido de 102,4 tok/s en decodificacion de flujo unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion dispersa QSA y atencion lineal GDN (segun la model card: 10 capas QSA y 30 capas GDN), mas torre de vision |
| Parametros totales | 35.000 millones (segun el identificador del modelo; el recuento de parametros de la plataforma no esta verificado) |
| Parametros activos | 3.000 millones (segun el identificador del modelo) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos MTP, W4A16 en lm_head, out_proj y MLP de vision), MXFP8 (E4M3, group_size 32, en atencion QSA, proyecciones de entrada GDN y torre de vision), BF16 (tensores no expertos de MTP, in_proj_a/b, conv1d y normas) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia por capas; enlace en la model card) |
| Formato de pesos | safetensors (libreria sglang; el autor recomienda vLLM nightly) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion hibrida: 10 capas con atencion dispersa QSA (con un indexador de atencion dispersa propio) y 30 capas con atencion lineal GDN (Gated Delta Net), lo que permite sostener un contexto de 1 millon de tokens sin el coste cuadratico de una atencion densa. Ademas incluye una torre de vision para entrada image-text-to-text y video, y modulos MTP (multi-token prediction) para decodificacion especulativa.

Esta derivacion no entrena el modelo: parte de `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4` y re-aplica una receta de cuantizacion mixta capa por capa. Los cambios documentados incluyen la restauracion a BF16 de los tensores no expertos de MTP (fc_embedding, fc_hidden, proyecciones q/k/v/o, proyeccion del indexador y gate/up/down del experto compartido), la cuantizacion de los 3072 tensores de expertos enrutados de MTP a NVFP4 W4A4, la re-cuantizacion de lm_head de FP8 a NVFP4 W4A16 (de 500,2 MiB a 272,8 MiB), y el paso de QSA, proyecciones de entrada GDN y torre de vision a MXFP8. La model card no proporciona datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni uso de RLHF/DPO).

La innovacion tecnica destacable es la correccion del modulo MTP: una version previa marco erroneamente 10 modulos lineales no expertos como W4A16, lo que hacia caer la aceptacion de la decodificacion especulativa al 0%; tras la correccion (v0.41) la aceptacion del borrador es del 94,9% con una longitud media de aceptacion de 2,90.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun las etiquetas del modelo.
- Procesamiento de imagen y video (pipeline image-text-to-text, torre de vision cuantizada en MXFP8/NVFP4).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; sin benchmarks especificos en la informacion disponible).
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Multilingue en 7 idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Contexto largo de 1 millon de tokens, con atencion lineal GDN en 30 capas.
- Decodificacion especulativa mediante MTP (integrado) y DFlash2 (modelo borrador companero).
- KV-cache nativo en NVFP4 para reducir el consumo de memoria en contexto largo.
- Comportamiento "uncensored": sin rechazos y con persona/estilo sin restricciones, por herencia del checkpoint de DealignAI.

## Casos de uso

- Servicio de inferencia en DGX Spark (GB10): el checkpoint esta disenado para vLLM nightly con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.35`, lo que permite servir el modelo con contexto de 1M tokens dentro de la memoria unificada del dispositivo.
- Analisis de documentos largos: con 1M tokens de contexto y atencion lineal GDN, el modelo puede procesar libros completos, expedientes o bases de codigo enteras en una sola pasada sin troceado.
- Comprension de imagen y video: la torre de vision permite tareas de image-text-to-text, como descripcion de fotogramas, extraccion de informacion de capturas o resumen de video.
- Agentes con tool calling: el soporte de function calling y razonamiento multi-paso lo hace apto para orquestar llamadas a APIs y flujos de varios pasos en pipelines automatizados.
- Atencion al cliente multilingue: cubre 7 idiomas (en, zh, ja, ko, de, fr, es) con conversaciones multi-turno de contexto largo.
- Generacion de codigo asistida: puede integrarse en asistentes de programacion o revision de codigo; el throughput medido de 102,4 tok/s en flujo unico con DFlash2 (c1) y 205,0 tok/s con concurrencia 4 (c4) es adecuado para uso interactivo.
- Investigacion sobre des-alineacion y seguridad: al ser un modelo "uncensored", sirve para estudiar comportamiento sin rechazos y evaluar riesgos de modelos sin salvaguardas.
- Prototipado de cuantizacion en precision mixta: la receta documentada (MXFP8 por capas, NVFP4 en expertos y lm_head) es replicable para otros MoE en Blackwell.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 86,36% | Pico del escaneo de penalizacion con `repetition_penalty=1.17` o `frequency_penalty=0.02` (protocolo oficial) |
| GPQA Diamond | 82,8% | Ronda anterior con `repetition_penalty=1.1` |
| GPQA Diamond | 74,75% | Sin penalizacion (nopen) |
| GPQA Diamond (referencia) | 86,9% | Tarjeta oficial en BF16; diferencia de 0,54 pp |

Rendimiento medido en DGX Spark con vLLM 0.35.0rc1, `--perf-only` pp=2048/tg=128, runs=3 (2026-12-13):

| Configuracion | c1 (tok/s) | c2 (tok/s) | c4 (tok/s) |
|---|---|---|---|
| DFlash2 spec=3 | 102,4 | 141,0 | 205,0 |
| MTP=2 | 90,6 | 127,4 | 149,3 |
| Sin decodificacion especulativa | 62,6 | 95,0 | 122,0 |

A profundidad 8192 (c1): DFlash2 91,6 tok/s, MTP=2 87,8 tok/s, sin especulacion 61,9 tok/s. DFlash2 supone un +64% sobre la configuracion sin especulacion en c1. Aceptacion del borrador MTP tras la correccion v0.41: 94,9% (longitud media de aceptacion 2,90).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 61,1 GB en safetensors (pesos cuantizados en precision mixta). La VRAM de inferencia exacta no esta disponible; el autor recomienda `--gpu-memory-utilization 0.35` en DGX Spark (GB10), lo que sugiere un presupuesto de memoria unificada de aproximadamente 35% del total del dispositivo.
- GPU objetivo: DGX Spark (GB10, arquitectura Blackwell) con memoria unificada; el soporte NVFP4 y MXFP8 requiere hardware Blackwell.
- GPU recomendadas: Blackwell (GB10, B200, etc.) para aprovechar NVFP4/MXFP8 de forma nativa. En GPUs sin soporte NVFP4 la inferencia no es viable con este checkpoint.
- Cabe en GPU consumer: no disponible; el checkpoint esta orientado a DGX Spark y hardware Blackwell, no a RTX 4090 (Ada Lovelace no soporta NVFP4).
- Opciones de despliegue: vLLM nightly (recomendado por el autor, con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35`), sglang (libreria declarada en el repo). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 102,4 tok/s en decodificacion de flujo unico con DFlash2 (c1) y 205,0 tok/s con concurrencia 4 (c4); 62,6 tok/s sin especulacion en c1 (medido en DGX Spark el 2026-12-13).
- Modelo borrador companero para DFlash2: `jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | 35B totales / 3B activos | 1M tokens | GPQA Diamond 86,36%; 102,4 tok/s c1 con DFlash2 | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face (672 descargas, 2 likes) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1M tokens (segun la model card derivada) | GPQA Diamond 86,9% (tarjeta oficial) | no disponible | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos (derivado) | no disponible | no disponible | no disponible | Hugging Face |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim | Modelo borrador (head recortado de 98.304 filas) | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored": no aplica rechazos ni salvaguardas de contenido; el autor lo declara explicitamente. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible; el rendimiento en GPQA no garantiza fiabilidad en otros dominios.
- Rendimiento dependiente de parametros de muestreo: el pico de GPQA (86,36%) solo se alcanza con `repetition_penalty=1.17` o `frequency_penalty=0.02`; sin penalizacion cae a 74,75%. El autor recomienda `frequency_penalty=0.02` por producir menos artefactos de truncamiento.
- Licencia por capas: la licencia combina terminos de DealignAI v0.3, Apache 2.0 y anadidos de jnjn; las restricciones comerciales concretas no estan detalladas en la informacion disponible y deben consultarse en `LICENSE.derivative.md`.
- Dependencia de hardware Blackwell: NVFP4 y MXFP8 requieren GPUs Blackwell; no es portable a GPUs anteriores sin conversion.
- Dependencia de versiones concretas: el autor recomienda vLLM nightly y versiones especificas (0.35.0rc1); el comportamiento puede variar en otras versiones.
- Cuantizacion agresiva: los expertos MTP y lm_head estan en NVFP4 W4A4/W4A16 y la atencion en MXFP8; no se han publicado evaluaciones exhaustivas de degradacion fuera de GPQA Diamond.
- Recuento de parametros no verificado por la plataforma: el tamano de pesos no debe inferirse del recuento de parametros.
- Contexto de 1M tokens: no se han publicado resultados de evaluacion especificos de recuperacion en contexto largo (needle-in-a-haystack) en la informacion disponible.
- Soporte de idiomas limitado a 7 idiomas; el rendimiento en espanol no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint sin censura de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio GitHub (scripts, documentacion, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
