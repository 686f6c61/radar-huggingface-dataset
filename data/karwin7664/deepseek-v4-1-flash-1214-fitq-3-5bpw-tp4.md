# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4 es un checkpoint cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664 el 16 de diciembre de 2026. Utiliza el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), desarrollado por el ecosistema CUDAXceed, que combina cuantización trellis con una tasa efectiva de 3,50 bits por peso (bpw) para reducir el peso del modelo a 305,45 GB. El repo ocupa 305,4 GB en total.

La relevancia de esta publicación radica en su objetivo de portabilidad hardware: el formato .fitq se presenta como neutral respecto al hardware, de modo que el mismo checkpoint puede ejecutarse en GPUs Volta (sm_70), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90/100), Blackwell (sm_100a/120a/121a) y Apple Metal, con un presupuesto objetivo de 4 GPU de 64 GiB (256 GiB totales) y una ventana de contexto de 128k. La arquitectura del modelo base no se detalla en la información disponible; el pipeline es image-text-to-text, lo que implica capacidad multimodal de entrada imagen y texto.

La ficha describe únicamente los datos verificables de la model card y de la metadata de Hugging Face; cuando algún parámetro no se indica, se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; la model card no describe la arquitectura interna) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 128k (contexto objetivo especificado en la conversión) |
| Tipos de cuantización | FITQ 1.0 (trellis quantization), 3,50 bpw efectivos; KV cache en bf16; pesos base del modelo original en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | .fitq (formato FITQ 1.0); pesos originales en safetensors (shards 47 y 48 para las tablas Engram) |
| Tamaño del repo | 305,4 GB |
| Librería | fitq |
| Pipeline | image-text-to-text |
| Descargas / likes | 28 descargas, 0 likes |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 más allá de que opera sobre el pipeline image-text-to-text (entrada multimodal imagen y texto) y de que su checkpoint original incluye capas Engram con tablas de búsqueda n-gram de gran tamaño (layers.1.engram.embed.weight y layers.14.engram.embed.weight, aproximadamente 203 GB en FP8). No se indican datos sobre número de parámetros, composición del dataset, tokens de entrenamiento ni técnicas de alineación como RLHF o DPO.

El proceso de conversión sí está documentado: se trata de una cuantización trellis automática realizada en el EPYC2 FITQ Model Factory mediante el cuantizador y verificador fitq-Volta, con verificación de integridad SHA-256 (fitq verify PASS, hash 2653b3b335ed96b5bf723187...) y un modo de calidad --quality fast. La calibración y captura de activaciones se realizó usando las tablas Engram originales sin pérdidas. El checkpoint final incluye únicamente los pesos cuantizados (model.fitq) y omite las tablas Engram (--table omit) para evitar duplicación de 203 GB, por lo que la inferencia requiere descargar aparte los shards 47 y 48 del repositorio upstream. El formato FITQ 1.0 se posiciona como portable: la misma conversión (mismas VRAM, número de tarjetas y contexto) puede ejecutarse en Ampere, Ada, Hopper, Blackwell, Volta o Metal.

## Capacidades

- Generación de texto conversacional (tag conversational).
- Procesamiento multimodal de entrada imagen y texto (pipeline image-text-to-text).
- Razonamiento multi-turno con ventana de 128k según la configuración objetivo de conversión.
- Ejecución en ecosistema CUDAXceed: hubs para todas las GPUs NVIDIA (sm_61 a sm_121a) y forks específicos para Ampere, Volta, Ada, Blackwell y Turing.
- Soporte de cuantización FITQ 1.0 verificada con SHA-256.
- No se documentan en la información disponible capacidades explícitas de tool calling, function calling, uso de agentes ni modos de razonamiento (thinking), ni soporte de audio.

## Casos de uso

- Inferencia multimodal sobre GPUs de generación anterior: el formato .fitq está verificado para Volta (V100, Titan V), por lo que permite desplegar el modelo de 305 GB en entornos con GPUs V100 que de otro modo no soportarían los formatos estándar del modelo base.
- Despliegue en nodos de 4×64 GiB: el presupuesto de VRAM objetivo (256 GiB totales, KV en bf16) permite planificar la infraestructura exacta necesaria para razonamiento multimodal con contexto de 128k, sin rehacer el proceso de cuantización por arquitectura de GPU.
- Clusters heterogéneos NVIDIA: el mismo checkpoint funciona en nodos mixtos (Ampere en worker A, Ada en worker B, Blackwell en worker C) gracias a la portabilidad hardware del formato; adecuado para organizaciones que upgradan GPUs por fases sin reexportar pesos.
- Evaluación rápida del modelo base: con solo 28 descargas y cuantización en --quality fast, el caso realista es benchmarking exploratorio de DeepSeek-V4.1-Flash-1214 en contextos image-text antes de comprometerse con el checkpoint no cuantizado completo.
- Prototipos de pipeline image-text-to-text en producción interna: el tag de pipeline y la ventana de 128k permiten probar flujos de descripción de documentos, extracción de información de imágenes o asistentes conversacionales con contexto largo.
- Investigación en cuantización trellis: el repo sirve como artefacto reproducible (con SHA256SUMS.txt, verificador fitq-Volta y ensamblador fitq-engram-assembler) para estudiar el compromiso calidad-compresión de FITQ 1.0 a 3,50 bpw frente a otras técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente la verificación de integridad (fitq verify PASS) y el modo de calidad --quality fast de la conversión, sin métricas de perplejidad, MMLU, GSM8K u otras.

## Requisitos de hardware

- VRAM objetivo declarada: 4×64 GiB (256 GiB totales) con KV cache en bf16; el peso cuantizado del repo es de 305,45 GB, a lo que se añaden ~203 GB de tablas Engram FP8 descargadas del repositorio upstream, por lo que el total en memoria es sensiblemente superior al tamaño del repo FITQ.
- GPUs soportadas por arquitectura según la tabla del autor: Volta (V100, Titan V, sm_70; soporte portable vía TuringXceed/VoltaXceed), Ampere (A100, RTX 30, CMP 170HX, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100), Blackwell (B200, RTX 50, RTX PRO 6000, DGX Spark, sm_100a/120a/121a) y Apple Metal como formato portable.
- No cabe en GPU de consumo individual salvo que se use un fork portable sobre RTX de consumo (RTX 30/40/50) únicamente como objetivo de ejecución del formato .fitq, entendiendo que el presupuesto de VRAM declarado (256 GiB) corresponde a un nodo de 4 tarjetas de 64 GiB.
- Opciones de despliegue: ecosistema CUDAXceed (repositorio principal y forks AmpereXceed, VoltaXceed, AdaXceed, BlackwellXceed, TuringXceed); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor menciona "native Tensor-Core speed" como objetivo del runtime CUDAXceed v1.0.0, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos específicos para este checkpoint en la información proporcionada. Sí se conocen los artefactos del mismo autor y el modelo fuente, que sirven como referencias directas:

| Modelo / artefacto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4 | Cuantización FITQ 1.0 (3,50 bpw) | No disponible | 128k (objetivo) | MIT | Hugging Face, 305,4 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | No disponible | No disponible | MIT | Hugging Face upstream |
| Otros quantizadores estándar del modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

La única diferencia cuantificable es que este checkpoint reduce el peso a 3,50 bpw y omite 203 GB de tablas Engram que deben descargarse aparte; no hay cifras de rendimiento comparadas con otros formatos (GGUF, AWQ, etc.) en la información disponible.

## Limitaciones y advertencias

- Dependencia externa: el repo no incluye las tablas Engram (~203 GB FP8, shards 47 y 48 del modelo base); sin descargarlas del upstream no se puede ejecutar la inferencia completa.
- El checkpoint corresponde a una cuantización --quality fast a 3,50 bpw; no se aportan métricas de degradación de calidad respecto al modelo original.
- Licencia MIT (heredada); aun así, el uso comercial de DeepSeek-V4.1-Flash-1214 debe verificarse contra los términos del repositorio upstream.
- No hay evidencia de benchmarks ni de evaluación de sesgos publicada; el riesgo de alucinación no está acotado para este checkpoint.
- El ecosistema de ejecución es propietario (CUDAXceed y forks del mismo autor); no se documenta compatibilidad con runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- publicación de un tercero (karwin7664) sobre un modelo base de DeepSeek, no oficial del autor del modelo base.
- Con solo 28 descargas y 0 likes, se trata de un artefacto apenas validado por la comunidad.
- Idiomas soportados y sesgos lingüísticos: no disponibles.
- El modelo soporta entrada de imágenes, con los riesgos habituales de interpretación visual errónea no mitigados en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Cuantizador y verificador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Ensamblador de tablas Engram: https://github.com/wjsghk7664/fitq-engram-assembler
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/
