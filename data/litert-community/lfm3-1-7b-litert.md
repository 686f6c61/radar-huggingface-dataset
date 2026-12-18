# litert-community/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B en formato LiteRT es la conversion del modelo de texto de Liquid AI (LFM3-1.7B) a LiteRT-LM, un runtime orientado a inferencia en dispositivo (on-device) sobre CPU, GPU y NPU de movil. El modelo original tiene 1,73B de parametros en 24 capas y una arquitectura hibrida que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 de atencion global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

La relevancia de esta ficha radica en que demuestra que un modelo de 1,7B con modo de razonamiento y soporte de tool calling en XML puede ejecutarse en un telefono con velocidades de decodificacion de 32,42 tokens/s en GPU (Galaxy S26) tras un prefill de 1.024 tokens. El repositorio ofrece cinco variantes cuantizadas (mixed int4 e int8, con caches KV de 2.048 y 4.096 tokens) en formato `.litertlm`, ademas de paquetes AOT precompilados para NPU de Google Tensor G6 y Qualcomm SM8850.

El modelo esta pensado por Liquid AI para agentes locales y aplicaciones especializadas, no para programacion agentica ni razonamiento multi-paso complejo, segun indica la propia model card del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 o 4.096 tokens segun variante de cache KV; el modelo fuente declara contexto mayor no especificado en esta informacion |
| Tipos de cuantizacion | Mixed int4 (MLP gate/up en int4 blockwise de 32 pesos por bloque; resto en int8 por canal; filtros de convolucion en float32) e int8 por canal completo |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo fuente tambien publica GGUF, MLX, ONNX, FP8 y NVFP4 |
| Vocabulario | 128.000 tokens |
| Libreria | litert-lm |
| Tamano de los ficheros | 1,44 GB (mixed int4) y 1,80 GB (int8) |

## Arquitectura y entrenamiento

El modelo fuente LFM3-1.7B de Liquid AI emplea una arquitectura hibrida no estandar: de sus 24 capas, 13 son convoluciones cortas con compuerta, 5 usan atencion de ventana deslizante y 6 usan atencion global. Esta combinacion reduce el coste computacional frente a un transformer de atencion completa manteniendo capacidad de modelado de secuencias largas. El vocabulario es de 128.000 tokens y cubre 16 idiomas.

La conversion a LiteRT-LM se realizo con litert-torch (commit f61d0b7 de la rama main) y litert-lm-builder 0.18.1, dirigida a LiteRT-LM 0.18.1. Cada fichero `.litertlm` incluye firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` original byte a byte, la plantilla de chat, un canal de pensamiento con etiquetas think y un sampler con top-k 50 y temperatura 0,1 (ajuste General de la model card fuente, sin su penalizacion de repeticion). Ningun fichero declara tipo de activacion, por lo que en GPU LiteRT-LM los ejecuta con activaciones fp16.

Los datos de entrenamiento del modelo fuente (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en 16 idiomas.
- Modo de razonamiento: por defecto el modelo genera un bloque de pensamiento con etiquetas think antes de responder.
- Tool calling / function calling en formato XML.
- Soporte de agentes locales y aplicaciones especializadas (objetivo declarado por Liquid AI).
- Ejecucion en dispositivo en CPU, GPU y NPU de movil mediante LiteRT-LM.
- Prefill por lotes con firmas de 1 a 1.024 tokens.
- No se mencionan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente conversacional en movil sin conexion: el modelo puede gestionar dialogos multi-turno en el propio telefono con una cache KV de 2.048 o 4.096 tokens y velocidades de 28-35 tokens/s en GPU o CPU de Galaxy S26, sin enviar datos a la nube.
- Agentes locales con tool calling: el modelo emite llamadas a herramientas en XML, lo que permite integrarlo en asistentes que consulten calendarios, contactos o APIs locales del dispositivo.
- Clasificacion y extraccion de informacion multilingue: con 16 idiomas soportados y 1,7B de parametros, es adecuado para tareas de extraccion estructurada en aplicaciones que atienden usuarios en varios idiomas.
- Razonamiento ligero con modo think: para consultas que requieren un paso intermedio de razonamiento, la variante con cache de 4.096 tokens permite cadenas de pensamiento mas largas.
- Prototipado de aplicaciones edge con NPU: los paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850 permiten desplegar el modelo en NPU sin compilacion adicional.
- Resumen y reescritura de texto en dispositivo: tareas de procesamiento de lenguaje natural sobre documentos locales con requisitos de privacidad, aprovechando el tamano reducido (1,44-1,80 GB) del fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento medidos que si aparecen son de velocidad de decodificacion y fidelidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion mixed int4 (GPU) | 32,42 tokens/s | Galaxy S26, prefill 1.024 tokens, media de dos ejecuciones |
| Decodificacion mixed int4 GPU composites (GPU) | 28,86 tokens/s | Galaxy S26, cache 2.048 |
| Decodificacion mixed int4 (CPU) | 35,53 tokens/s | Galaxy S26 |
| Decodificacion int8 (CPU) | 31,06 tokens/s | Galaxy S26 |
| Decodificacion mixed int4 ekv4096 (GPU) | 15,13 tokens/s | Pixel 8a |
| Decodificacion mixed int4 ekv2048 (GPU) | 12,77 tokens/s | Pixel 8a |
| Concordancia top-token int8 vs. fuente fp32 | 95,7 % | Mac GPU (Metal), 2.682 posiciones |
| Concordancia top-token mixed int4 vs. fuente fp32 | 79,9 % | Mac GPU (Metal), 2.682 posiciones |
| Concordancia top-token int8 vs. fuente fp32 | 88,7 % | Mac CPU |
| Concordancia top-token mixed int4 vs. fuente fp32 | 77,9 % | Mac CPU |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,44 GB para los ficheros mixed int4 y 1,80 GB para los int8, mas el espacio de la cache KV (2.048 o 4.096 tokens) y overhead del runtime.
- GPU recomendadas: GPU integradas de movil (Galaxy S26, Pixel 8a), Apple M4 Max via WebGPU sobre Metal. No se especifican requisitos para GPU de escritorio o servidor.
- Cabe en GPU de consumo: si, en GPUs integradas de movil y en Apple Silicon; no se proporcionan datos para RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, version 0.18.1 para los ficheros originales; 0.21.0 o superior para el fichero con GPU composites). El modelo fuente tambien ofrece GGUF, MLX, ONNX, FP8 y NVFP4.
- Latencia y throughput: ver tabla de benchmarks; el prefill de referencia es de 1.024 tokens.
- NPU: paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850.
- Nota de compatibilidad: el fichero `mixed_int4_gpu_ekv2048` solo se ha probado en Android con una build de LiteRT-LM de la rama main y no se ha probado en iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-LiteRT | 1,73B | 2.048-4.096 tokens (cache KV) | lfm1.0 | LiteRT-LM, 16 idiomas |
| LFM3-1.7B (fuente) | 1,73B | No disponible en esta informacion | lfm1.0 | GGUF, MLX, ONNX, FP8, NVFP4 |
| Alternativas de ~1,7B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card fuente no recomienda el modelo para programacion agentica ni razonamiento multi-paso complejo.
- Riesgo de alucinacion inherente a modelos de 1,7B; no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion mixed int4 reduce la concordancia con el modelo fuente en fp32 al 79,9 % en GPU y 77,9 % en CPU (top-token), frente al 95,7 % y 88,7 % del int8.
- Los ficheros int8 en CPU fallaron en la pregunta de rima de la bateria de comprobacion, mientras que los mixed int4 respondieron las 8 preguntas en todas las CPU probadas.
- La cache KV maxima es de 4.096 tokens, muy por debajo de contextos de modelos de servidor; para razonamiento largo es necesario usar los ficheros ekv4096.
- El fichero `mixed_int4_gpu_ekv2048` requiere LiteRT-LM 0.21.0 o superior en GPU y solo se ha validado en Android con build de main; no se ha probado en iOS.
- Licencia lfm1.0: es necesario revisar las condiciones de uso comercial en el fichero LICENSE del repositorio antes de desplegar en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- El repositorio ocupa 27,9 GB en total por incluir multiples variantes y paquetes NPU; no es necesario descargar todo el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Modelo fuente: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
- GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
