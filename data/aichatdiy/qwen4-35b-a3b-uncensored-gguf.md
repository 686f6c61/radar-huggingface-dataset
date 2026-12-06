# aichatdiy/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario aichatdiy (firmada por "Shrike" en la model card). El modelo base lo desarrolla el equipo Qwen de Alibaba y emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta variante se distribuye como pesos cuantizados para inferencia local con llama.cpp y LM Studio, con el objetivo de hacer viable el despliegue en GPU de consumo.

La particularidad tecnica de este repositorio es doble. Por un lado, incluye una tabla de embeddings PLE/ngram de gran tamano (descrita como de 41 GB en la model card, con una version forzada a q8_0 de unos 22 GB que se puede mantener en memoria RAM o SSD sin penalizacion apreciable de velocidad). Por otro, ofrece variantes con y sin cabecera MTP de decodificacion especulativa, ademas de un proyector de vision (`mmproj-f16.gguf`) que habilita entrada multimodal.

Es relevante ahora porque demuestra una estrategia de despliegue realista para modelos MoE de gran tamano en hardware modesto: la model card incluye una tabla de recomendacion por VRAM que va desde 8 GB de VRAM hasta 64 GB de RAM en CPU pura. Conviene senalar que el repositorio presenta inconsistencias de datos (el conteo de parametros reportado en safetensors es de 460 millones, muy inferior a los 35B que sugiere el nombre) y que la model card esta redactada en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con atencion hibrida y tabla de embeddings PLE/ngram por capa |
| Parametros totales | 35B segun el nombre del modelo; el conteo reportado en safetensors es de 460.730.096 (dato inconsistente) |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B y la model card) |
| Longitud de contexto | 32.768 tokens recomendados en la configuracion de ejemplo; capacidad maxima no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes con engram_Q8 y noMTP; KV cache q8_0 |
| Idiomas soportados | Chino e ingles principalmente (tag `chinese`); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj-f16.gguf` para vision, `draft-*.gguf` para decodificacion especulativa e `imatrix.dat`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y unos 3B activos por token, lo que reduce drasticamente el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta cuantizacion menciona una capa oculta de 1536 dimensiones, atencion hibrida y una tabla de embeddings por capa (`per_layer_token_embd.weight`) de acceso aleatorio por filas, lo que permite ubicarla en RAM o SSD con impacto minimo en latencia. Tambien se incluye una cabecera MTP (multi-token prediction) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. La model card no documenta el proceso de entrenamiento del modelo base, solo el de cuantizacion. La variante "uncensored" sugiere un ajuste fino orientado a eliminar restricciones de rechazo, pero no se detalla el metodo ni los datos empleados para ello.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Comprension de imagenes mediante el proyector de vision `mmproj-f16.gguf`, que debe montarse junto al modelo.
- Decodificacion especulativa mediante cabecera MTP o borradores externos (`draft-Q8_0.gguf`, `draft-Q4_0.gguf`).
- Soporte de contexto largo (32k tokens recomendados) con KV cache cuantizado a q8_0.
- Capacidades multilingues centradas en chino e ingles; cobertura de otros idiomas no documentada.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la denominacion del autor, sin especificacion tecnica del ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con 16 GB de VRAM y 32 GB de RAM se puede cargar Q4_K_M-engram_Q8 y obtener entre 30 y 50 tok/s segun la model card, suficiente para asistentes interactivos.
- Analisis de documentos con imagenes: montando el proyector de vision, el modelo puede procesar capturas, diagramas o paginas escaneadas junto a texto, util para extraccion de informacion en pipelines de digitalizacion.
- Procesamiento por lotes en CPU: con 64 GB de RAM y cuantizacion IQ4_XS o Q4_K_M se obtienen 8-15 tok/s, adecuado para tareas offline como resumen o clasificacion de grandes volumenes de texto.
- Servidor de inferencia con llama-server: la configuracion de ejemplo permite exponer una API compatible para aplicaciones internas con contexto de 32k, apropiada para prototipos y entornos de investigacion.
- Investigacion sobre alineacion y filtrado: la variante "uncensored" resulta util para estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas frente al modelo base.
- Experimentacion con decodificacion especulativa: las cabeceras MTP y los borradores externos permiten medir ganancias de throughput en frameworks compatibles.
- Ajuste fino o evaluacion academica: al ser Apache 2.0 y formato GGUF, sirve como banco de pruebas para tecnicas de cuantizacion (imatrix incluida) y comparativas de calidad por nivel de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estimaciones de velocidad de inferencia por configuracion de hardware:

| Configuracion | Version recomendada | Velocidad estimada |
|---|---|---|
| 8 GB VRAM + 32 GB RAM | IQ4_XS-engram_Q8 | 15-25 tok/s |
| 12 GB VRAM + 32 GB RAM | IQ4_XS-engram_Q8 | 20-35 tok/s |
| 16 GB VRAM + 32 GB RAM | Q4_K_M-engram_Q8 | 30-50 tok/s |
| 24 GB VRAM + 32 GB RAM | Q5_K_M-engram_Q8 | 45-70 tok/s |
| 32 GB+ VRAM + 64 GB RAM | Q6_K | 50-80 tok/s |
| CPU pura + 64 GB+ RAM | IQ4_XS o Q4_K_M | 8-15 tok/s |

## Requisitos de hardware

- VRAM estimada: la parte "caliente" del modelo que debe residir en GPU va de unos 19,7 GB (IQ4_XS-engram_Q8) a 38,3 GB (Q8_0). La tabla de embeddings PLE/ngram (unos 22 GB en q8_0) puede quedarse en RAM o SSD.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M-engram_Q8; A100 o H100 para Q8_0 con todo en GPU; GPUs de 8-12 GB (por ejemplo RTX 3060, RTX 4070) para IQ4_XS con descarga de expertos a RAM.
- Cabe en GPU de consumo con cuantizaciones IQ4_XS, Q4_K_M y Q5_K_M siempre que se descargue la tabla de embeddings a memoria del sistema.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio; otros frameworks como Ollama, vLLM o TGI no estan documentados en la model card.
- KV cache: se recomienda cuantizar a q8_0 (`-ctk q8_0 -ctv q8_0`), con un consumo estimado de 150-250 MB por cada 1000 tokens de contexto; 32k tokens suponen aproximadamente 5-8 GB adicionales.
- Latencia y throughput: ver tabla de benchmarks; las cifras son estimaciones del autor, no mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 35B (segun nombre) | ~3B | 32k recomendado | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia de datos: el conteo de parametros en safetensors (460 millones) no cuadra con el nombre del modelo (35B); conviene verificar el contenido real del repositorio antes de confiar en las cifras.
- La model card esta en chino y no documenta el proceso de ajuste "uncensored"; el origen y la calidad de ese ajuste son desconocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que permitan acotarlo.
- La variante "uncensored" puede generar contenido inapropiado, ofensivo o inseguro; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Cobertura limitada de idiomas documentada (chino e ingles); el rendimiento en castellano no esta verificado.
- El repositorio tiene cero descargas y cero likes, sin validacion de la comunidad; la calidad de las cuantizaciones no esta contrastada de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino deben verificarse por separado; el autor no aclara la procedencia exacta de los pesos ajustados.
- El despliegue requiere gestion manual de la ubicacion de la tabla de embeddings (`-ot per_layer_token_embd.weight=CPU`); una configuracion incorrecta puede agotar la VRAM.
- Soporte de tool calling y de agentes no confirmado; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal del ajuste (ModelScope, citado en la model card): https://modelscope.cn/models/dadsvsd/Qwen4-35B-A3B-unlocked
