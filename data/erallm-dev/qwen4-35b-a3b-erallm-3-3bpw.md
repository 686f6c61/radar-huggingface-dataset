# erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw

## Resumen

Qwen4-35B-A3B-EraLLM-3.3bpw es una cuantizacion de 3,3030 bits por peso (bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario erallm-dev bajo licencia Apache-2.0. El checkpoint ocupa 21,70 GiB en disco (14,38 GiB en shards Safetensors residentes en GPU mas 7,30 GiB en una tabla de embeddings por capa en `ple_table.bin`) y esta pensado para ejecutarse de forma nativa en una unica RTX 4090 (15,34 GiB de VRAM pico) o en Apple Silicon de 32 GB via Metal.

La relevancia de esta ficha radica en que propone un formato de cuantizacion propio (`erallm`, con codificacion trellis-w15) que, segun el autor, reduce la divergencia KL frente al profesor BF16 en un 12,0% en el conjunto Public 530k y un 18,7% en el Chat 152i macro KL respecto a GGUF Q4_K_M, siendo 11,84 GiB mas pequeno (13,04 GiB incluyendo MTP). El modelo base es un transformer MoE de 35B parametros totales con 3B activos, orientado a generacion de texto conversacional y multilingue.

Es importante senalar que este checkpoint no es cargable con `transformers`: requiere el runtime `erallm >= v0.1.5` por el cambio de convencion de normalizacion (`norm_convention = "zero_centred"`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,3030 bpw medidos; trellis-w15; PLE en Q4PLES1 (3 bits) |
| Idiomas soportados | multilingue (sin listado detallado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (shards no-PLE) + `ple_table.bin` (PLE), formato nativo `erallm` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. La cuantizacion emplea codificacion trellis-w15 y un esquema de empaquetado que separa los pesos no-PLE (14,38 GiB en shards Safetensors, residentes en GPU en CUDA) de la tabla de embeddings por capa (PLE, 7,30 GiB en `ple_table.bin`, decodificada en host via mmap). El export v2 reutiliza el binario PLE Q4PLES1 de 3 bits ya verificado.

La evaluacion de fidelidad se realizo contra un profesor BF16 evaluado en FP32 (`base_fp32`, con TF32 desactivado), con reduccion FP64 de vocabulario completo y enrutamiento Hard Top-8. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni sobre innovaciones tecnicas del modelo original en la informacion proporcionada. La innovacion destacable de este checkpoint es la propia cuantizacion trellis-w15 y el formato `erallm`, que permite ejecucion nativa en CUDA y Metal sin conversiones intermedias.

## Capacidades

- Generacion de texto conversacional y multilingue (heredadas del modelo base Qwen4-35B-A3B).
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: etiquetado como `multilingual` en la model card, sin listado de idiomas.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`) mediante `erallm serve`.

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 4090: el checkpoint cabe en 15,34 GiB de VRAM pico, dejando margen para cache KV en contextos largos. Es adecuado para desarrolladores que quieren ejecutar un MoE de 35B en una unica GPU consumer sin offload.
- Despliegue en Apple Silicon de 32 GB: el autor indica que este es el variant recomendado para Macs de 32 GB (mediciones previas de clase similar observaron ~23,1 GiB de RSS pico en Metal). Util para prototipado y uso personal en portatiles o Mac mini.
- Servicio de chat multilingue autoalojado: `erallm serve` expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes que ya consumen la API de chat completions sin reescribir el cliente.
- Evaluacion comparativa de cuantizaciones: el checkpoint publica metricas KL frente al profesor BF16 (Public 530k KL 0,082364; Chat 152i macro KL 0,069777), lo que lo hace util como punto de referencia para estudiar el compromiso tamano-fidelidad en cuantizacion MoE.
- Pipeline de generacion de codigo en local: al heredar las capacidades del modelo base y ofrecer 218,8 tok/s en RTX 4090 (Hard, sin decodificacion especulativa), es viable para asistencia de codigo interactiva en entornos con requisitos de privacidad.
- Investigacion sobre cuantizacion trellis: el formato trellis-w15 y el empaquetado PLE separado son un caso de estudio reproducible para quienes investigan metodos de compresion de modelos MoE.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad (KL frente a profesor BF16) y un piloto de sanity de 100 items en GSM8K e IFEval, pero no se incluyen los valores numericos de esas dos ultimas pruebas en la informacion proporcionada. Los datos disponibles son:

| Metrica | 3.3bpw (este repo) | 4.2bpw | 6.1bpw | GGUF Q4_K_M |
|---|---:|---:|---:|---:|
| Tasa medida (bpw) | 3,3030 | 4,2401 | 6,1430 | no disponible |
| Tamano en disco | 21,70 GiB | 27,85 GiB | 40,33 GiB | 33,54 GiB (34,74 con MTP) |
| Public 530k KL | 0,082364 | 0,047462 | 0,026333 | no disponible (referencia: +12,0% para 3.3bpw) |
| Chat 152i macro KL | 0,069777 | 0,035512 | 0,017965 | no disponible (referencia: +18,7% para 3.3bpw) |
| RTX 4090 CUDA (Hard) | 218,8 tok/s · 15,34 GiB VRAM | 215,9 tok/s · 18,83 GiB VRAM | >24 GiB VRAM | no disponible |

Notas: las metricas KL se midieron contra profesor BF16 evaluado en FP32, con reduccion FP64 y enrutamiento Hard Top-8. Los numeros de RTX 4090 son ejecuciones nativas de 40 capas sin offload y con decodificacion especulativa desactivada. El piloto de GSM8K (n=100) e IFEval (n=100) es de sanity, no un benchmark completo con potencia estadistica.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,34 GiB pico en RTX 4090 con este checkpoint (3.3bpw). El variant 4.2bpw requiere 18,83 GiB pico; el 6.1bpw supera 24 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para 3.3bpw y 4.2bpw; GPU de 32 GB o mas para 6.1bpw.
- Cabe en GPU consumer: si, en RTX 4090 (y previsiblemente en cualquier GPU con >=16 GB para el variant 3.3bpw).
- Apple Silicon: 32 GB es el minimo recomendado para 3.3bpw (RSS pico observado en clase similar ~23,1 GiB); 24 GB es demasiado ajustado para cualquier variant. Para 6.1bpw se recomienda >=64 GB.
- Opciones de despliegue: runtime `erallm >= v0.1.5` con backend CUDA (Linux NVIDIA, sm_89 por defecto, configurable con `CUDA_ARCH`) o Metal (Apple Silicon). Incluye `erallm run` y `erallm serve` (API HTTP compatible con OpenAI). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 218,8 tok/s en RTX 4090 con enrutamiento Hard y decodificacion especulativa desactivada. No se han publicado mediciones de latencia ni throughput en Metal para los exports v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL / tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EraLLM-3.3bpw (este) | 35B totales / 3B activos | no disponible | Public 530k KL 0,082364; 218,8 tok/s en RTX 4090 | Apache-2.0 | HF, runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-4.2bpw | 35B / 3B | no disponible | Public 530k KL 0,047462; 215,9 tok/s en RTX 4090 | Apache-2.0 | HF, runtime `erallm` |
| Qwen4-35B-A3B-EraLLM-6.1bpw | 35B / 3B | no disponible | Public 530k KL 0,026333; >24 GiB VRAM | Apache-2.0 | HF, runtime `erallm` |
| GGUF Q4_K_M (del mismo base) | 35B / 3B | no disponible | Referencia de comparacion del autor (3.3bpw mejora KL un 12,0%) | Apache-2.0 (base) | HF, runtime llama.cpp |
| UD-Q4_K_XL (del mismo base) | 35B / 3B | no disponible | 33,75 GiB (+12,06 GiB vs 3.3bpw); el autor indica que 3.3bpw queda por detras en fidelidad | Apache-2.0 (base) | HF, runtime llama.cpp |
| EXL3 4.17 (del mismo base) | 35B / 3B | no disponible | 38,28 GiB (+16,58 GiB vs 3.3bpw); el autor indica que 3.3bpw queda por detras en fidelidad | Apache-2.0 (base) | HF, runtime ExLlamaV3 |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `erallm >= v0.1.5` de forma obligatoria: los checkpoints v2 almacenan pesos RMSNorm centrados en cero (`norm_convention = "zero_centred"`) y versiones anteriores no pueden cargarlos.
- No es compatible con `transformers` ni con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI); el ecosistema de herramientas es exclusivo de `erallm`.
- Compromiso tamano-fidelidad: el variant 3.3bpw supera a GGUF Q4_K_M pero queda por detras de checkpoints mas grandes como UD-Q4_K_XL (+12,06 GiB) y EXL3 4.17 (+16,58 GiB) en fidelidad.
- El piloto de GSM8K (n=100) e IFEval (n=100) es de sanity, no un benchmark completo; no debe usarse como evidencia de rendimiento en produccion.
- La cuantizacion hereda los sesgos, capacidades y propiedades de seguridad del modelo base, y puede alterar las salidas de formas que la divergencia KL no captura.
- La cobertura de hardware es limitada: el throughput CUDA se midio en una unica RTX 4090 y las mediciones de tiempo y RSS en Metal para los exports v2 aun no se han repetido.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados en detalle, tool calling ni capacidades de agentes; deben verificarse contra la model card del modelo base antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen4-35B-A3B mantiene la misma licencia y no impone restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variant 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variant 6.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Coleccion EraLLM para Qwen4-35B-A3B: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del proyecto: https://erallm.dev
- Repositorio GitHub: https://github.com/erallm/erallm
- Release v0.1.5: https://github.com/erallm/erallm/releases/tag/v0.1.5
- Crate en crates.io: https://crates.io/crates/erallm
- Paquete en PyPI: https://pypi.org/project/erallm/
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
