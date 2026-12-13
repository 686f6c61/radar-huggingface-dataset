# mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF` es un conjunto de cuantizaciones en formato GGUF generado por el usuario mradermacher a partir del modelo base `InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`. Por el nombre se infiere una arquitectura Mixture of Experts (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, si bien no se dispone de confirmacion oficial en la informacion proporcionada.

El repositorio es puramente de cuantizacion: no introduce cambios en los pesos mas alla de la compresion numerica (quantizaciones ponderadas con importance matrix, segun las etiquetas internas del README). El objetivo es permitir la ejecucion del modelo en hardware modesto mediante llama.cpp y derivados (Ollama, LM Studio, etc.).

La relevancia de esta ficha es limitada por la escasez de datos verificables: no hay model card tecnica, no se declara licencia, idiomas ni pipeline, y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Ademas, existe una discrepancia notable entre el nombre del modelo (35B) y el recuento de parametros reportado por Hugging Face para los safetensors (99.759.009, es decir, ~0,1B), lo que sugiere que el campo hace referencia a un subconjunto de tensores o a un error de metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "35B-A3B"); no confirmada en la informacion disponible |
| Parametros totales | ~35B segun el nombre; 99.759.009 segun metadatos de safetensors (dato inconsistente) |
| Parametros activos | ~3B segun el nombre ("A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 0,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base `InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`. El nombre sugiere una arquitectura transformer con capas MoE (posiblemente similar a la familia Qwen3-MoE, con ~35B totales y ~3B activos), pero esto es una inferencia a partir de la nomenclatura y no un dato verificado.

Lo unico documentado es el proceso de cuantizacion: el autor indica el uso de cuantizaciones ponderadas con importance matrix (`weighted/imatrix quants`), lo que mejora la calidad respecto a cuantizaciones estandar en rangos bajos (Q2, Q3, IQ2, IQ3). El sufijo `i1` en el nombre del repositorio hace referencia a este tipo de cuantizacion con imatrix. El tag `nicoboss` aparece en los metadatos internos, probablemente indicando la herramienta o el pipeline de cuantizacion empleado.

## Capacidades

- Generacion de texto autoregresiva (capacidad base de cualquier modelo de la familia).
- Razonamiento y codigo: no confirmado explicitamente, pero esperable en un modelo de ~35B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.
- El calificativo "Uncensored" en el nombre indica que el modelo base ha sido ajustado para reducir rechazos y filtros de seguridad, pero no se documenta el metodo.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~35B (3B activos) en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos en FP16.
- Prototipado de aplicaciones de texto sin restricciones de contenido: el caracter "Uncensored" lo hace adecuado para entornos de investigacion donde se necesita estudiar respuestas sin filtros, siempre que se cumplan las obligaciones legales y eticas.
- Despliegue en CPU con cuantizaciones agresivas (Q2_K, IQ2_XXS): util para servidores sin GPU donde el throughput no es critico y prima la disponibilidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes, lo que permite medir la degradacion de calidad entre Q2 y Q6_K para un mismo modelo base.
- Generacion de texto por lotes en pipelines offline: al ser un MoE con ~3B activos, el coste por token es bajo comparado con un denso de 35B, lo que abarata el procesamiento masivo.
- Fine-tuning o experimentacion sobre el modelo base: las cuantizaciones no sirven para entrenar, pero el repositorio permite identificar rapidamente el modelo base (`InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`) para obtener los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~35B totales, ~3B activos):
  - Q2_K / IQ2_XXS: ~10-13 GB.
  - Q3_K_M / IQ3_M: ~14-16 GB.
  - Q4_K_M / IQ4_XS: ~18-21 GB.
  - Q5_K_M: ~22-25 GB.
  - Q6_K: ~26-29 GB.
  - Estas cifras son estimaciones basadas en el tamano nominal del modelo; no se confirman en la informacion proporcionada.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5; RTX 3090 o 4080 (16-24 GB) para Q3/Q4; A100 40/80 GB o H100 para FP16 y Q6_K sin offload.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y 4070 Ti Super con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con Q2/IQ2 y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui. No es compatible directamente con vLLM ni TGI en formato GGUF (requieren safetensors o AWQ/GPTQ).
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables con datos verificables de parametros, contexto o rendimiento. La unica referencia cierta es el modelo base `InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`, del que este repositorio es una derivacion cuantizada.

## Limitaciones y advertencias

- Inconsistencia de metadatos: el nombre indica 35B pero los safetensors reportan 99.759.009 parametros (~0,1B). Verificar antes de usar en produccion.
- Licencia no declarada: no se puede asumir uso comercial permitido. Es imprescindible consultar la licencia del modelo base `InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4`.
- Modelo "Uncensored": la reduccion de filtros de seguridad implica mayor riesgo de generar contenido danino, sesgado o ilegal. No apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado; cualquier modelo de ~35B sin benchmarks publicados debe validarse en el dominio de uso.
- Idiomas y contexto: no documentados. No asumir soporte multilingue ni ventanas largas.
- Repositorio sin traccion: cero descargas y cero likes; sin validacion por parte de la comunidad.
- Calidad de cuantizaciones bajas: Q2_K e IQ1/IQ2 degradan notablemente la coherencia; usar Q4_K_M o superior para tareas de razonamiento.
- Sin garantias de mantenimiento: el autor no documenta versionado ni soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-i1-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Perfil del autor: https://huggingface.co/mradermacher
