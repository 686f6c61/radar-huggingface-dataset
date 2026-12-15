# NamdaeLAB/DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw es una cuantizacion hibrida de tipo FITQ 1.0 (variante SyAv, preset `hyb6mx-14t3`) del modelo DeepSeek-V4.1-Flash-1214, publicada por NamdaeLAB. El checkpoint combina los expertos enrutados del modelo base oficial (cuantizados a una media de 3,02 bpw) con los pesos no-expertos (atencion y `shared_experts`) de la variante sin censura de OpenUncensored, que se injertan sin perdida en su precision original FP8/BF16.

El modelo esta pensado para servirse directamente con vLLM sobre GPUs `sm_80` o superiores, en concreto con el stack `ds41-flash-3x80gb` v4 (vLLM 0.35.0 V2 + `vllm-sm80`) sobre 3x80 GB en tensor parallelism 3. El objetivo de la cuantizacion es reducir la huella de pesos a unos 72,0 GiB por GPU manteniendo una ventana de contexto de 512K tokens y el drafter MTP DSpark activo, algo que el modelo base en FP8/MXFP4 no permite en ese hardware.

La relevancia de esta ficha radica en que es un ejemplo de cuantizacion hibrida selectiva por capas: seis capas sensibles conservan MXFP4 nativo (4,25 bpw), catorce capas tardias usan FITQ t3 (3,00 bpw) y veinte capas tempranas/medias usan FITQ 2.5d3.0 (2,67 bpw), con una media global de aproximadamente 3,17 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1), con capas de atencion, `shared_experts` y expertos enrutados; incluye MTP (DSpark drafter) y vision |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens (verificado en runtime con 631.026 tokens de KV cache en GPU) |
| Tipos de cuantizacion | FITQ 1.0 `SyAv` (`t3` y `2.5d3.0`), MXFP4 nativo, FP8, BF16; etiquetado como 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards `fitq-L*.safetensors` + shards oficiales), libreria vllm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es la de DeepSeek-V4.1-Flash-1214: un transformer MoE con 40 capas, atencion, expertos compartidos y expertos enrutados, ademas de un modulo de vision, un drafter MTP (DSpark) y tablas Engram de n-gramas en el lado host (aproximadamente 189 GiB, no incluidas en este repo). El layout hibrido `hyb6mx-14t3` asigna formatos distintos por capa: las capas 9, 24, 25, 26, 28 y 29 conservan expertos enrutados en MXFP4 nativo (4,25 bpw); las capas 21, 22, 23, 27 y 30-39 usan FITQ 1.0 `SyAv` `t3` (gate/up/down a 3,0 bpw); y las capas 0-8 y 10-20 usan FITQ `2.5d3.0` (gate/up a 2,5 bpw y down a 3,0 bpw, 2,67 bpw de media). Las 40 capas de atencion y expertos compartidos se injertan desde OpenUncensored en FP8 (124 tensores modificados, 8,00 bpw).

El proceso de cuantizacion emplea la herramienta FITQ v1.0.5 (`Morrowmake/fitq`) con calibracion sobre `default_calib.jsonl.gz` tokenizado con el tokenizer 1214 (21 dominios balanceados: codigo, matematicas, ciencia, herramientas, multilingue, contexto largo, JSON/SQL). Se usan dos matrices de Fisher: `H_out` de dos lados (128 x 2048 = 262.144 tokens, con `--experts grouped_seq --sums split --kl-mask auto`, CE muestreada de 0,6936) y `H_in` con mezcla de enrutados (256 x 2048 = 524.288 tokens en las 34 capas objetivo). La busqueda Trellis se ejecuto con `effort=1x` (`t2p5 keep=512`, `t3 keep=128`), `damp=0.01`, `damp_out=1.0` y `rt_max` aproximado de 1,17e-07; cada shard se verifico con `check_fitq_layer.py` sin NaN ni Inf. El computo se realizo con 4x NVIDIA CMP 170HX 80GB (`sm_80`) y 1x NVIDIA RTX 5090 32GB (`sm_120`, `hybrid_chol=True`).

## Capacidades

- Generacion de texto conversacional y de proposito general en modo `text-generation`.
- Razonamiento con niveles de esfuerzo configurables: `none` (0 tokens de razonamiento), `low`, `high`, `xhigh` y `max`, todos verificados en runtime.
- Capacidades de vision integradas (el modulo de vision se mantiene en su formato original FP8/BF16/MXFP4).
- Decodificacion especulativa mediante el drafter MTP DSpark, activado junto con el contexto de 512K.
- Ventana de contexto larga de 512K tokens con 631.026 tokens de KV cache en GPU verificados.
- Variante sin censura: los 124 tensores no-expertos de OpenUncensored sustituyen a los del modelo base, lo que reduce los rechazos en dominios sensibles.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base DeepSeek V4.1 suele soportarlo, pero no se confirma aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (el calibrado incluye dominios multilingues, pero no se detallan idiomas soportados).

## Casos de uso

- Servicio de chat conversacional de contexto largo: el modelo mantiene 512K tokens de ventana con 631.026 tokens de KV cache en GPU, adecuado para asistentes que deben recordar documentos extensos o historiales de conversacion muy largos sin truncar.
- Analisis de documentos tecnicos y codigo a gran escala: con 512K de contexto y un calibrado que incluye dominios de codigo, matematicas y JSON/SQL, es apto para revision de repositorios completos, extraccion estructurada y generacion de consultas SQL.
- Razonamiento con control de coste: los niveles de esfuerzo `none` a `max` permiten desactivar el razonamiento (0 tokens) en tareas simples y activarlo en tareas complejas, ajustando latencia y consumo de tokens por peticion.
- Despliegue en infraestructura `sm_80` existente: al estar disenado para vLLM con `ds41-flash-3x80gb` v4 sobre 3x80 GB (A100 o CMP 170HX), permite servir un modelo de la familia V4.1 en hardware Ampere sin necesidad de H100.
- Escenarios que requieren menor tasa de rechazo: la sustitucion de los 124 tensores no-expertos por la version sin censura es util en investigacion sobre seguridad, red teaming o generacion de contenido que el modelo base rechazaria.
- Evaluacion comparativa de tecnicas de cuantizacion: el layout hibrido por capas (MXFP4 en 6 capas sensibles, FITQ t3 en 14, FITQ 2.5d3.0 en 20) sirve como referencia reproducible para estudiar el impacto de la cuantizacion selectiva en calidad y huella de memoria.
- Vision y contexto largo combinados: el modulo de vision se conserva en su formato original, por lo que puede usarse en tareas de comprension de imagen junto con ventanas de contexto extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion y runtime: media de 3,02 bpw en expertos enrutados (3,06 bpw efectivos con escalas y metadatos), media global de aproximadamente 3,17 bpw excluyendo Engram, 72,0 GiB de pesos por GPU en TP3 y 631.026 tokens de KV cache en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 72,0 GiB de pesos por GPU en configuracion TP3 sobre 3x80 GB (verificado en runtime con 3x CMP 170HX 80GB). El repo completo ocupa 224,6 GB, de los cuales aproximadamente 210 GiB corresponden al checkpoint listo para servir y unos 189 GiB adicionales son las tablas Engram oficiales que deben descargarse aparte.
- GPUs recomendadas: 3x NVIDIA A100 80GB o 3x NVIDIA CMP 170HX 80GB en TP3 con `sm_80` o superior. El autor indica que el stack `ds41-flash-3x80gb` v4 requiere vLLM 0.35.0 V2 y `vllm-sm80`.
- Cabe en consumer GPU: no. La huella de 72 GiB por GPU en TP3 y la necesidad de `sm_80` con 80 GB por dispositivo lo descartan en tarjetas de consumo como la RTX 4090 (24 GB); la RTX 5090 de 32 GB solo se uso para el proceso de cuantizacion, no para servir el modelo completo.
- Opciones de despliegue: vLLM (libreria declarada) con el preset `Mbelli1/ds41-flash-3x80gb` v4; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw (este) | no disponible | 512K | FITQ hibrido ~3,02 bpw en expertos | MIT | Hugging Face (NamdaeLAB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | FP8/BF16/MXFP4 nativo | MIT | Hugging Face (oficial) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | FP8/BF16 | no disponible | Hugging Face |
| NamdaeLAB/DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw | no disponible | no disponible | Solo 34 shards FITQ (152 GiB) | MIT | Hugging Face (NamdaeLAB) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no publica resultados de benchmarks; no hay evidencia de la degradacion de calidad introducida por la cuantizacion a 3,02 bpw en expertos enrutados frente al modelo base.
- El recuento de parametros del repo no esta verificado y el autor advierte explicitamente de no inferir el tamano de los pesos ni la VRAM a partir de el.
- Requiere descargar aparte las tablas Engram oficiales (aproximadamente 189 GiB) desde `deepseek-ai/DeepSeek-V4.1-Flash-1214` y apuntar `DSV41_ENGRAM_DIR` a ese directorio; sin ellas el despliegue no es funcional.
- El despliegue esta atado a un stack concreto (`ds41-flash-3x80gb` v4, vLLM 0.35.0 V2 y `vllm-sm80`) y a hardware `sm_80` con 80 GB por GPU en TP3, lo que reduce la portabilidad.
- La variante sin censura elimina los pesos de rechazo de los 124 tensores no-expertos; esto puede aumentar la generacion de contenido danino o inexacto y exige controles de seguridad propios en produccion.
- No se detallan los idiomas soportados ni el comportamiento multilingue, aunque el calibrado incluye dominios multilingues.
- El riesgo de alucinacion no se cuantifica en la informacion disponible.
- La licencia MIT se hereda del modelo base, pero no se detallan restricciones adicionales del modelo sin censura (OpenUncensored) ni de las tablas Engram.
- El modelo se publico el 15 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/NamdaeLAB/DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw
- Repo de solo shards FITQ: https://huggingface.co/NamdaeLAB/DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Herramienta FITQ: https://github.com/Morrowmake/fitq
- Stack de servicio vLLM `sm_80`: https://github.com/Mbelli1/ds41-flash-3x80gb
