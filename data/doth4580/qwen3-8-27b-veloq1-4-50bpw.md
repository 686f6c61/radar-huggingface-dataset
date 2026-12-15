# doth4580/Qwen3.8-27B-VeloQ1-4.50bpw

## Resumen

`doth4580/Qwen3.8-27B-VeloQ1-4.50bpw` es un pack de cuantizacion NVFP4 de 4,50 bits por peso (bpw) del modelo denso multimodal `Qwen/Qwen3.8-27B`, publicado por el usuario doth4580. El modelo base es un transformer hibrido de 27,78 mil millones de parametros con 64 capas (48 de atencion lineal GDN y 16 de atencion completa), un Vision ViT de 27 capas y una cabeza MTP nativa para decodificacion especulativa, con una ventana de contexto entrenada de 262.144 tokens.

El pack aplica la receta propietaria VeloQ1 (`CHALICE-NVFP4 + SoScale + CMPQ + QDA`), que combina calibracion Hessiana de rango completo, descenso por coordenadas en dos pasadas, atenuacion secuencial del drift de cuantizacion y una guarda de calidad por matriz. El resultado ocupa 18,60 GiB (19,97 GB) en disco, un 2,78x menos que el BF16 original de 55,56 GB, manteniendo una SNR Hessiana media de 28,72 dB y cero fallbacks a BF16 en las 504 matrices cuantizadas.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 28B con contexto de 256K en hardware Blackwell de gama consumer/workstation (por ejemplo, GB10) mediante los tripletes NVFP4 estandar compatibles con ModelOpt, sin renunciar a la columna vertebral sensible en BF16 (embeddings, LM head, ViT y parametros de estado GDN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 64 capas (48 GDN de atencion lineal + 16 de atencion completa), Vision ViT de 27 capas, MTP nativa |
| Parametros totales | 27,78B (modelo base); 24,78B cuantizados en 504 matrices NVFP4 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (contexto entrenado) |
| Tipos de cuantizacion | NVFP4 (E2M1, bloques de 16 con escalas FP8 E4M3 y escala global FP32); columna vertebral en BF16; bf12 en tiempo de servicio para lm_head y draft_head |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (17 shards, 18,58 GiB), tripletes NVFP4 compatibles con ModelOpt (`weight`, `weight_scale`, `weight_scale_2`) |

## Arquitectura y entrenamiento

El modelo base combina 48 capas de atencion lineal GDN (gated delta network) con 16 capas de atencion completa, un patron hibrido pensado para reducir el coste de atencion en contextos largos de hasta 262.144 tokens. Incorpora un Vision ViT de 27 capas para entrada de imagen y una cabeza MTP (multi-token prediction) nativa que permite decodificacion especulativa sin descargar un drafter adicional. Los parametros de estado de las capas GDN (`conv1d`, `A_log`, `dt_bias`), las RMSNorm, `embed_tokens`, `lm_head` y todo el modulo visual se mantienen en BF16 sin cuantizar (695 tensores, 5,60 GiB).

La cuantizacion VeloQ1 se aplica directamente sobre el BF16 original con `velo_quant`: calibracion Hessiana de rango completo con 128 secuencias y 131.072 tokens por capa, dos pasadas de descenso por coordenadas CHALICE-NVFP4 con escalado SoScale en bloques de 16, atenuacion secuencial del drift CMPQ con lambda = 0,05 y guarda QDA con umbral 0,070 de error L2 relativo de salida. Las 504 matrices cuantizadas (65 capas: L00..L63 mas MTP.0) superaron el umbral con cero fallbacks; la peor matriz registro 0,0629 de error L2 relativo y 24,02 dB de H_SNR. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con Vision ViT de 27 capas.
- Razonamiento en contextos muy largos gracias a la ventana de 262.144 tokens y a la atencion lineal GDN.
- Generacion de codigo (el tag `code` figura entre los idiomas soportados).
- Decodificacion especulativa integrada mediante la cabeza MTP nativa, o con el drafter companion DFlash2 NVFP4.
- Soporte multilingue limitado a ingles, chino y codigo.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Analisis de repositorios y documentos extensos: la ventana de 262.144 tokens permite cargar codebases o informes completos sin troceado agresivo, y las 48 capas GDN reducen el coste de atencion frente a un transformer completamente cuadratico.
- Asistentes multimodales sobre imagen y texto: el pipeline `image-text-to-text` con ViT de 27 capas en BF16 habilita descripcion de capturas, extraccion de informacion de diagramas o soporte a documentacion tecnica con imagen.
- Generacion de codigo asistida en local: el modelo soporta el idioma `code` y su tamano cuantizado de 18,60 GiB permite ejecutarlo en una estacion de trabajo Blackwell sin depender de la nube.
- Servicio de chat de baja latencia con decodificacion especulativa: usando la MTP nativa o el drafter DFlash2 se alcanzan hasta 59 tok/s en TP=1 y 190 tok/s en TP=8 segun el autor, adecuado para interfaces conversacionales interactivas.
- Procesamiento por lotes de resumenes y extraccion de entidades en ingles y chino: la licencia Apache-2.0 y el formato NVFP4 compatible con ModelOpt facilitan el despliegue en pipelines internos.
- Evaluacion de tecnicas de cuantizacion: el pack incluye telemetria completa por capa (`quant_manifest.json`) con H_SNR, W_SNR y error L2, util como referencia reproducible para investigadores que comparan recetas NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de calidad de cuantizacion:

| Metrica | Resultado |
|---|---|
| Capas cuantizadas | 65 (L00..L63 + MTP.0) |
| Matrices NVFP4 | 504 (24,78B parametros) |
| Fallbacks QDA a BF16 | 0 / 504 |
| H_SNR media | 28,72 dB (mediana 28,25; rango 24,02-43,01) |
| W_SNR media | 19,36 dB (mediana 19,69; rango 14,14-20,45) |
| Error L2 relativo de salida (media / max) | 0,0394 / 0,0629 |
| Tamano del pack | 18,60 GiB (19,97 GB), 2,78x menor que BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack en disco ocupa 18,60 GiB; en servicio, el autor indica que los slabs estaticos se empaquetan en 15,11 GiB dentro de una arena CUDA VMM de 15,25 GiB (99,1% de eficiencia en TP=1), mas espacio para KV cache y activaciones.
- GPU recomendadas: arquitectura Blackwell con soporte `sm_121a` (el autor menciona GB10 y `veloGB10`); no se documenta compatibilidad con generaciones anteriores.
- Cabe en GPU consumer: si, en Blackwell de gama workstation/consumer con al menos ~20 GB de VRAM; no hay datos para RTX 4090 (Ada, sin NVFP4 nativo).
- Opciones de despliegue: runtime propietario `veloGB10`/`velo_quant` (libreria `custom`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 59 tok/s en TP=1 y 190 tok/s (174 tok/s wall) en TP=8 con el drafter DFlash2 a T=0,6 y top_p=0,95; sin datos de latencia para la MTP nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-VeloQ1-4.50bpw | 27,78B | 262.144 | NVFP4 4,50 bpw | Apache-2.0 | 18,60 GiB en disco; requiere Blackwell |
| Qwen/Qwen3.8-27B (BF16) | 27,78B | 262.144 | BF16 | Apache-2.0 | 55,56 GB; referencia de calidad |
| Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED | no disponible | no disponible | NVFP4 RTN calibrado | no disponible | Drafter especulativo companion, no modelo completo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tarea frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles, chino y codigo; no hay soporte declarado de espanol.
- El runtime es propietario (`veloGB10`, libreria `custom`) y los tripletes NVFP4 estan orientados a Blackwell `sm_121a`; fuera de ese hardware el pack no es directamente utilizable.
- No se han publicado evaluaciones de calidad de tarea (MMLU, HumanEval, GSM8K); las metricas de cuantizacion no garantizan ausencia de degradacion en razonamiento o codigo.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- El recuento de parametros de Hugging Face figura como no verificado; los datos de tamano proceden de la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un pack recien publicado sin validacion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del runtime propietario asociado.

## Enlaces

- Pack cuantizado: https://huggingface.co/doth4580/Qwen3.8-27B-VeloQ1-4.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter especulativo companion: https://huggingface.co/doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED
