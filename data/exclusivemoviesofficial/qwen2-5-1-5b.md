# ExclusiveMoviesOfficial/Qwen2.5-1.5B

## Resumen
Qwen2.5-1.5B es la variante base (sin ajuste por instrucciones) de 1.540 millones de parametros de la familia Qwen2.5, desarrollada por el equipo Qwen. Este repositorio, publicado por la cuenta de terceros ExclusiveMoviesOfficial, replica un decodificador causal denso de tipo transformer con atencion por consultas agrupadas (GQA), RoPE, SwiGLU y RMSNorm. Su proposito es servir como punto de partida para preentrenamiento continuado o ajuste fino supervisado, no para uso conversacional directo.

La relevancia de la ficha reside en la combinacion de tamano reducido (1.31B parametros sin embeddings) y una ventana de contexto de 32.768 tokens, lo que permite ejecutar inferencia en GPU de consumo con cuantizacion y aun asi procesar documentos largos. No obstante, el artefacto presenta riesgos de procedencia: la model card declara un backbone y una exportacion del tokenizer sin registrar, y no se ha verificado la carga efectiva del modelo.

Conviene advertir que este es un repositorio no oficial con 60 descargas y 0 likes, creado el 15 de diciembre de 2026. Para produccion se recomienda contrastar pesos y configuracion con el repositorio original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados; GQA (12 cabezas Q, 2 KV); 28 capas |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K); la familia Qwen2.5 soporta hasta 128K en otras variantes |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors; no se publican GGUF ni AWQ en esta ficha) |
| Idiomas soportados | Ingles declarado en metadatos; la familia Qwen2.5 declara mas de 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento
El modelo es un decodificador causal denso de 28 capas con 1,54B parametros totales y 1,31B sin contar los embeddings. Emplea atencion por consultas agrupadas con 12 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria KV frente a atencion multi-cabeza completa. Incorpora RoPE para codificacion posicional, SwiGLU en las capas feed-forward, normalizacion RMSNorm y embeddings de palabra atados.

Segun la model card, este checkpoint corresponde a la etapa de preentrenamiento, sin post-entrenamiento posterior. La ficha no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO; la informacion de la familia Qwen2.5 menciona mejoras en conocimiento, codigo, matematicas y seguimiento de instrucciones, pero no se detallan datos concretos para este artefacto. Tampoco se registra la procedencia del backbone ni la exportacion del tokenizer, y no se ha verificado una carga completa del modelo.

## Capacidades
- Generacion de texto autorregresiva en ingles; el modelo es base, no ajustado por instrucciones.
- Capacidad declarada para generar textos largos de mas de 8K tokens y manejar contexto de hasta 32K tokens.
- Comprension y generacion de datos estructurados, incluido JSON, segun la familia Qwen2.5.
- Mejora declarada en conocimiento, codigo y matematicas respecto a Qwen2, aunque sin metricas publicadas especificas para esta variante.
- Soporte multilingue segun la familia (mas de 29 idiomas), si bien los metadatos del repositorio solo declaran ingles.
- No se documenta tool calling, function calling ni razonamiento multi-paso en este checkpoint.
- No se documenta modo de pensamiento ni capacidades de vision o audio.

## Casos de uso
- Ajuste fino supervisado para clasificacion de texto: al ser un modelo base de 1,5B, se puede adaptar con LoRA a tareas de etiquetado o moderacion en GPU de consumo.
- Preentrenamiento continuado en dominio especifico: su ventana de 32K tokens permite incorporar corpus largos (documentacion tecnica, normativa) por ajuste continuado.
- Generacion de texto en ingles con contexto largo: resumen de documentos de hasta 32.000 tokens en pipelines offline.
- Base para experimentos de investigacion: permite reproducir experimentos de ajuste fino y comparar tecnicas de cuantizacion en un tamano asequible.
- Generacion de datos sinteticos: puede producir grandes volumenes de texto para entrenar modelos mas pequenos, siempre que se valide la calidad de salida.
- Prototipado de asistentes de dominio: tras un ajuste SFT, puede servir de nucleo para chatbots internos en ingles con requisitos modestos de hardware.
- Evaluacion de despliegue local: con cuantizacion en instalacion de escritorio, sirve para medir latencia y throughput antes de escalar a variantes mayores de Qwen2.5.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 para evaluaciones detalladas, pero no incluye cifras concretas para este checkpoint ni comparaciones con modelos equivalentes.

## Requisitos de hardware
- VRAM estimada: alrededor de 3,1 GB en bf16/fp16 solo para pesos; permitira ejecucion en GPU con 8 GB o mas segun el margen para la cache KV.
- Con cuantizacion int4 (no publicada en este repositorio), el peso descargado quedaria por debajo de 1 GB y el modelo cabria en GPU de consumo de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 3090, RTX 4090 y RTX 4080 para desarrollo; RTX 3060 de 12 GB como minmo viable en precision mixta con cuantizacion.
- Opciones de despliegue: `transformers` (version >= 4.37, segun la model card), TGI, vLLM y llama.cpp si se convierte a GGUF. Ollama es posible tras esa conversion, no directamente desde el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la tabla de benchmarks de velocidad de Qwen.
- El repositorio pesa 3,1 GB, coherente con pesos en safetensors de 1,54B parametros en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B (base, repo original Qwen) | 1,54B | 32K | Apache 2.0 | Oficial en Hugging Face |
| Qwen2.5-1.5B (este repo, ExclusiveMoviesOfficial) | 1,54B | 32K | Apache 2.0 | Repo de terceros, 60 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Oficial, ajustado por instrucciones |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Oficial en Meta |
| Gemma 2 2B | 2,6B | 8K | Gemma License | Oficial en Google |

La comparativa de rendimiento (MLU, HumanEval, GSM8K) no esta disponible en la informacion proporcionada. La diferencia principal de este repo frente a las alternativas es la ausencia de post-entrenamiento y la falta de verificacion de procedencia, por lo que el valor practico es comparable solo si se trata como un checkpoint base a reentrenar.

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones de forma fiable y la model card desaconseja explicitamente su uso conversacional sin post-entrenamiento.
- Riesgo de alucinacion: al no estar ajustado por instrucciones ni por RLHF, puede producir continuaciones plausibles pero incorrectas.
- Sesgos: no se documentan evaluaciones de sesgo; los sesgos del corpus de preentrenamiento se transfieren al modelo.
- Limitaciones de idioma: los metadatos solo declaran ingles; el soporte multilingue se hereda de la familia Qwen2.5 pero no se ha verificado para este checkpoint.
- Advertencia de procedencia: la ficha indica que el backbone y la exportacion del tokenizer no estan registrados, y que no existe verificacion de descarga y carga. El artefacto procede de una cuenta no oficial con 60 descargas y 0 likes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene confirmar que los pesos distribuidos son identicos a los oficiales antes de integrarlos en produccion.
- Contexto: aunque se declara 32K tokens, no hay pruebas de que este checkpoint mantenga calidad en ventanas de ese tamano; se recomienda validacion empirica.
- Dependencia de `transformers` >= 4.37: versiones anteriores producen `KeyError: 'qwen2'`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-1.5B
- Repositorio original de Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- arXiv de Qwen2: https://arxiv.org/abs/2407.10671
