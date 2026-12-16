# esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario esatapedico. El modelo base lo desarrolla Qwen y esta cuantizado a NVFP4 mediante la ruta nativa de llama.cpp para GPUs Blackwell (sm_120). La familia incluye seis niveles de precision (LOW, MEDIUM, MID-HIGH, HIGH, VERY-HIGH y HIGHEST) que comparten un backbone de expertos enrutados NVFP4 identico byte a byte de 120 tensores (16,88 GiB), ademas de un proyector de vision independiente (mmproj) y una cabeza de borrador MTP integrada en cada archivo.

La relevancia de esta publicacion radica en su diseno para GPU de consumo: aunque los archivos ocupan entre 31,8 GB y 66,5 GB en disco, el consumo de VRAM medido va de 19,9 GiB a 23,4 GiB, gracias a que la tabla PLE (10 millones de entradas) se lee bajo demanda desde disco y no se carga completa en memoria. El modelo base soporta un contexto nativo de 1 millon de tokens, vision nativa y decodificacion especulativa sin drafter externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa + experto compartido por capa |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_XS, Q5_0, Q6_K, Q8_0, BF16 (segun nivel) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con 256 expertos enrutados por capa mas un experto compartido por capa, combinando atencion hibrida Gated-DeltaNet con Qwen-Sparse-Attention. Incluye una tabla PLE (phrase-memory / n-gram) de 10 millones de entradas que, en BF16, ocupa 38,15 GiB y es de carga obligatoria, aunque cada token solo lee unos kilobytes desde disco. Ademas incorpora una torre de vision nativa y una cabeza de borrador MTP (multi-token prediction) de una capa, integrada en todos los archivos GGUF, lo que permite decodificacion especulativa sin necesidad de un modelo drafter separado.

La cuantizacion se realizo con la ruta nativa NVFP4 de llama.cpp para Blackwell (sm_120). Los 120 tensores de expertos enrutados (down/gate/up en 40 capas) se mantienen en NVFP4 identicos byte a byte en todos los niveles, con su escala por peso. El resto de componentes (tronco, embeddings, tabla PLE, cabeza MTP y atencion) varian su precision segun el nivel: desde IQ4_XS en LOW hasta BF16 en HIGHEST. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y multilingue.
- Razonamiento y resolucion de tareas complejas mediante arquitectura MoE con 3B parametros activos.
- Capacidades de vision nativa mediante el proyector `mmproj-Qwen4-35B-A3B-NVFP4.gguf` (se carga con `--mmproj`).
- Contexto largo de hasta 1 millon de tokens, apoyado en la tabla PLE de memoria de frases.
- Decodificacion especulativa integrada mediante cabeza MTP de una capa, sin drafter externo.
- Compatible con llama.cpp y el formato GGUF estandar.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento dedicado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 1 millon de tokens permite procesar libros completos, expedientes legales o bases de codigo en una sola pasada sin fragmentacion, con la tabla PLE mejorando la recuperacion de informacion en contextos largos.
- Asistentes con vision en GPU de consumo: combinando cualquier GGUF con el mmproj de 0,90 GB, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en equipos con 16 GB de VRAM.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o terminales mediante llama.cpp, aprovechando la decodificacion especulativa MTP para reducir la latencia en generacion autoregresiva.
- Traduccion y procesamiento multilingue: al soportar varios idiomas, es adecuado para pipelines de traduccion, resumen o clasificacion de contenido en varios idiomas en entornos sin conexion.
- Investigacion sobre cuantizacion NVFP4: la familia de seis niveles con backbone identico permite estudiar el impacto de la precision del tronco frente a la de los expertos en perplejidad y benchmarks, con puntos de comparacion controlados.
- Despliegue en estaciones de trabajo Blackwell: al requerir entre 19,9 y 23,4 GiB de VRAM, puede ejecutarse en GPUs consumer de 24 GB (por ejemplo, RTX 4090 o RTX 5090) mediante llama.cpp, ofreciendo un modelo de 35B con vision y contexto de 1M en local.
- Servicio de chat de baja concurrencia: con un rendimiento medido de 61,4 a 97,6 tok/s segun el nivel, es viable para prototipos y uso personal o de pequeno equipo, no para alta concurrencia.

## Benchmarks y rendimiento

| Metrica | Rango en la familia | Notas |
|---|---|---|
| Perplejidad | ~4,11 (ancla del checkpoint fuente); todos los niveles por encima de LOW dentro de la banda de ruido | Medido por el autor |
| MMLU | 77,2 a 78,6 | Variacion de 1,4 puntos entre niveles |
| GSM8K | 0,945 a 0,970 | Variacion de 2,5 puntos entre niveles |
| Throughput | 97,6 tok/s (LOW) a 61,4 tok/s (HIGHEST) | Medido por el autor |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM medida: 19,9 GiB (LOW) a 23,4 GiB (HIGHEST), segun el autor. El nivel LOW ocupa 31,80 GB en disco pero solo 19,9 GiB en VRAM.
- No existe ningun nivel que quepa en una GPU de 16 GB: la tabla PLE sola ocupa 38,15 GiB en BF16 y ~10 GiB en Q2_K, y es de carga obligatoria.
- GPUs recomendadas: tarjetas Blackwell (sm_120) para aprovechar la ruta NVFP4 nativa; en la practica, GPUs de 24 GB como RTX 4090 o RTX 5090 son el objetivo del autor.
- El proyector de vision anade 0,90 GB adicionales.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido: 97,6 tok/s en LOW y 61,4 tok/s en HIGHEST; el rendimiento cae a medida que sube el nivel de precision.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B (BF16, sin cuantizar) seria la alternativa directa, pero no se han proporcionado sus especificaciones de VRAM ni benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Requiere GPU Blackwell (sm_120) para la ruta NVFP4 nativa; en arquitecturas anteriores el soporte de NVFP4 puede no estar disponible o degradarse.
- No cabe en GPUs de 16 GB: el minimo medido es 19,9 GiB de VRAM, lo que excluye tarjetas como RTX 4060 Ti 16GB o RTX 4080.
- La tabla PLE es de carga obligatoria y ocupa 38,15 GiB en BF16; aunque se lee bajo demanda, depende de almacenamiento rapido (SSD) para no penalizar la latencia.
- Los archivos ocupan entre 31,8 GB y 66,5 GB en disco, lo que exige espacio de almacenamiento considerable.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El rendimiento cae con el nivel de precision (de 97,6 a 61,4 tok/s), por lo que hay que equilibrar calidad y velocidad.
- Solo se documentan idiomas ingles y multilingue sin detalle de cobertura por idioma.
- El autor indica que el recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
