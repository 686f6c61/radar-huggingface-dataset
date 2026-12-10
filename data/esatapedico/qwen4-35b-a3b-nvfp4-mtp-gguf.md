# esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros con 3 mil millones activos por token, desarrollado originalmente por el equipo Qwen de Alibaba. Esta publicacion, mantenida por el usuario esatapedico, convierte el checkpoint original a formato NVFP4 nativo para GPUs Blackwell (sm_120) mediante la ruta NVFP4 de llama.cpp, e incluye una cabeza de decodificacion especulativa MTP (multi-token prediction) integrada en cada archivo, una torre de vision nativa y una tabla de n-gramas PLE de 10 millones de entradas.

El modelo resuelve el problema de desplegar un MoE de 35B con contexto de 1 millon de tokens en hardware de consumo. La familia se organiza en seis niveles de precision (LOW, MEDIUM, MID-HIGH, HIGH, VERY-HIGH, HIGHEST) que comparten un backbone de expertos NVFP4 byte a byte identico de 16,88 GiB y difieren en la precision del tronco, los embeddings, la tabla PLE y la cabeza MTP. El rango va de 31,8 GB en disco y 19,9 GB de VRAM en LOW a 66,5 GB en disco y 23,4 GiB de VRAM en HIGHEST.

La relevancia actual reside en que combina tres tecnicas poco frecuentes juntas en un solo artefacto: cuantizacion NVFP4 de cuarto orden para los expertos en Blackwell, decodificacion especulativa con cabeza MTP embebida (sin necesidad de un drafter separado) y una tabla de memoria de frases PLE que se lee desde disco sin consumir VRAM. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa mas experto compartido por capa |
| Parametros totales | 35B (MoE); el repo safetensors declara 446.571.248 parametros en el artefacto de cuantizacion |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_XS, Q5_0, Q6_K, Q8_0, BF16 segun nivel |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar de vision mmproj |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y un experto compartido por capa. Combina atencion hibrida Gated-DeltaNet (un mecanismo de espacio de estados) con Qwen-Sparse-Attention, lo que reduce el coste computacional del contexto largo. Incorpora una tabla PLE (phrase-level embedding) de 10 millones de entradas que actua como memoria de frases para retrieval y calidad en contexto largo, y una cabeza MTP de una capa para decodificacion especulativa.

Esta publicacion no entrena el modelo, sino que lo cuantiza. El backbone de 120 tensores NVFP4 correspondientes a los expertos enrutados (down/gate/up de las 40 capas) es byte a byte identico en los seis niveles, con 16,88 GiB. El resto de componentes (tronco, embeddings, tabla PLE, cabeza MTP, atencion) se cuantiza con recetas distintas por nivel. El checkpoint original consta de 1.174 tensores: 120 NVFP4, 599 BF16 y 455 F32. La tabla PLE en BF16 ocupa 38,15 GiB y es obligatoria en carga, lo que impide ofrecer un nivel que quepa en una sola GPU de 16 GB. La conversion se realizo con la ruta NVFP4 nativa de llama.cpp para Blackwell (sm_120).

## Capacidades

- Generacion de texto y razonamiento multi-paso con contexto de hasta 1 millon de tokens.
- Capacidades de vision nativa mediante el proyector `mmproj-Qwen4-35B-A3B-NVFP4.gguf` (0,90 GB) que se acopla con `--mmproj`.
- Decodificacion especulativa integrada: la cabeza MTP de una capa esta embebida en cada archivo, sin necesidad de un modelo drafter separado.
- Memoria de frases PLE de 10 millones de entradas para retrieval y calidad en contexto largo, leida desde disco sin coste de VRAM.
- Soporte multilingue (ingles y otros idiomas, segun la model card).
- Capacidad de ejecucion en GPUs de consumo gracias a la cuantizacion NVFP4 y a la lectura de la tabla PLE desde disco.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en un equipo con dos GPUs de 16 GB, usando el nivel LOW (19,9 GB de VRAM) para iteracion rapida y el nivel HIGHEST cuando se requiera maxima fidelidad al checkpoint original.
- Analisis de documentos largos: con 1 millon de tokens de contexto y la tabla PLE de 10 millones de entradas, es adecuado para resumir o consultar corpus extensos (informes, expedientes, bases de conocimiento) sin trocear el texto.
- Procesamiento de imagenes y documentos escaneados: la torre de vision permite extraer informacion de capturas, diagramas o PDF renderizados combinando el GGUF con el proyector mmproj.
- Despliegue en estaciones de trabajo con Blackwell: al usar la ruta NVFP4 nativa de llama.cpp en sm_120, aprovecha las GPUs RTX 50 o equivalentes para inferencia de un MoE de 35B con throughput de 61 a 97 tok/s.
- Prototipado de agentes con contexto largo: la cabeza MTP embebida acelera la generacion autoregresiva, lo que resulta util en bucles de razonamiento multi-paso donde cada token cuenta.
- Servicio de traduccion y generacion multilingue en local: el soporte multilingue y la licencia Apache 2.0 permiten integrarlo en productos comerciales sin restricciones de uso.
- Investigacion en cuantizacion: los seis niveles con backbone identico permiten estudiar el impacto de la precision del tronco y de la tabla PLE en perplejidad y benchmarks manteniendo fijos los expertos.

## Benchmarks y rendimiento

Datos medidos por el autor de la publicacion:

| Metrica | Rango entre niveles |
|---|---|
| Perplejidad | Todos los niveles por encima de LOW dentro de la banda de ruido en torno al ancla del checkpoint original de 4,11 |
| MMLU | 77,2 a 78,6 |
| GSM8K | 0,945 a 0,970 |
| Throughput | 97,6 tok/s (LOW) a 61,4 tok/s (HIGHEST) |
| VRAM | 19,9 GiB (LOW) a 23,4 GiB (HIGHEST) |
| Tamano en disco | 31,8 GB (LOW) a 66,5 GB (HIGHEST) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 19,9 GiB (LOW) a 23,4 GiB (HIGHEST) por nivel; el autor indica que todos los niveles requieren dos tarjetas de 16 GB en su configuracion.
- GPU recomendadas: GPUs Blackwell (sm_120), como las RTX 50 o equivalentes profesionales; la ruta NVFP4 nativa de llama.cpp esta optimizada para esta arquitectura.
- No cabe en una sola GPU de consumo de 16 GB: la tabla PLE es obligatoria en carga y ocupa 38,15 GiB en BF16 o unos 10 GiB en Q2_K.
- Opciones de despliegue: llama.cpp con soporte NVFP4 para Blackwell; para vision, anadir `--mmproj mmproj-Qwen4-35B-A3B-NVFP4.gguf`.
- Throughput medido: 97,6 tok/s en LOW y 61,4 tok/s en HIGHEST.
- No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 35B MoE (3B activos) | 1M | Apache 2.0 | GGUF NVFP4 | Vision, MTP embebido, PLE |
| Qwen4-35B-A3B (original) | 35B MoE (3B activos) | 1M | Apache 2.0 | safetensors | Checkpoint base sin cuantizar |
| Otros GGUF de Qwen4-35B-A3B | 35B MoE (3B activos) | 1M | Apache 2.0 | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa de rendimiento.

## Limitaciones y advertencias

- La tabla PLE es obligatoria en carga y muy voluminosa; no existe ningun nivel que quepa en una sola GPU de 16 GB, lo que limita el despliegue en equipos de gama media.
- La cuantizacion NVFP4 esta optimizada para Blackwell (sm_120); en arquitecturas anteriores el rendimiento puede degradarse o no ser compatible.
- Solo se declaran idiomas ingles y multilingue de forma generica; no se detalla la cobertura por idioma.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion en la model card.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion en produccion.
- El rendimiento varia entre niveles: HIGHEST es el mas fiel al checkpoint original pero el mas lento (61,4 tok/s frente a 97,6 tok/s en LOW).

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
