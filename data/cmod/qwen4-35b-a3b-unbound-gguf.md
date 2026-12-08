# cmod/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la distribucion cuantizada en formato GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba Cloud. Se trata de una arquitectura MoE con 35 mil millones de parametros totales y aproximadamente 3.800 millones activos por token, distribuidos en 256 expertos, a la que se anade una tabla de embeddings por capa (PLE) de 20.500 millones de parametros para modelado n-gram. El contexto nativo alcanza 1.048.576 tokens.

La construccion corre a cargo de cmod mediante el pipeline de cuantizacion hive-mind, orientado a HiveOS. La innovacion principal es el esquema Error-Feedback Quantization (EFQ) v2, disenado especificamente para MoE dispersos con 256 expertos, cabezas no atadas (untied heads) y hyper-connections de cuatro flujos, casos donde los pipelines GPTQ densos convencionales degradan el modelo. El resultado son tres variantes (HQ3_K_XL, HQ4_K_XL y HQ5_K_XL) pensadas para GPU de consumo de 16, 24 y 32 GB respectivamente.

El modelo base Unbound elimina las politicas de rechazo en temas creativos, roleplay, seguridad y contenido tecnico sensible, manteniendo exclusiones para CSAM, autolesiones, ciberataques a infraestructura critica y armas CBRN. Es relevante ahora porque demuestra que es posible cuantizar MoE masivos manteniendo calidad medible (KLD de 0,035983 frente al BF16 de referencia) y porque incluye decodificacion especulativa MTP y vision integrada en una ventana de contexto de un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos, hyper-connections de 4 flujos, Gated DeltaNet, QSA sparse attention, PLE (Per-Layer Embedding) y MTP |
| Parametros totales | 35 B (backbone) + 20,5 B en tabla PLE |
| Parametros activos | ~3,8 B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF HQ3_K_XL (objetivo 16 GB), HQ4_K_XL (21,99 GiB), HQ5_K_XL (objetivo 32 GB+); output.weight en Q6_K (HQ4/HQ5) o Q5_K (HQ3); PLE en Q8_0; control/norm en BF16 o Q8_0 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 backbone, 00002-of-00002 PLE); mmproj-F16.gguf para vision; mtp-Qwen4 para decodificacion especulativa |

## Arquitectura y entrenamiento

El backbone es un transformer MoE con 256 expertos y enrutamiento disperso, donde solo ~3,8 B de los 35 B estan activos por token. Incorpora varias innovaciones estructurales: hyper-connections de cuatro flujos (hc_*), capas Gated DeltaNet con parametros ssm_beta_alpha, indexadores de atencion dispersa QSA, y una tabla PLE de 20,5 B de parametros que actua como memoria n-gram por capa. La cabeza de salida (lm_head.weight) esta desatada del embedding de entrada. El modelo base Unbound aplica SFT y DPO multietapa (s2-s5) tras la abliteration, mas una calibracion ridge de rango 29 en lm_head para corregir la fuga de tokens CJK/Hanzi (de 28,43 % a 1,23 %).

El pipeline de cuantizacion hive-mind aplica EFQ v2 con cuatro tecnicas principales: Hessians por experto ponderados por afinidad del router con shrinkage empirical Bayes (evita sobreajuste en expertos con pocas muestras); soft forced-routing solo en expertos con n_eff < 2048 para down_proj, con compensacion de error intra-experto (C_dn); cuantizacion EFQ post-mixer del lm_head con Cholesky completo; y preservacion literal en BF16/Q8_0 de todas las proyecciones de control (mixers, routers, indexadores QSA, ssm_beta_alpha). El total son 371 grupos de tensores convertidos en 341 tensores GGUF, con 570 tensores de control preservados y cero tensores ausentes. La tabla PLE se separa en un segundo shard Q8_0 que puede mantenerse fuera de VRAM.

## Capacidades

- Generacion de texto y razonamiento multi-paso con ventana de 1M tokens.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, mmproj-F16.gguf incluido).
- Generacion de codigo y matematicas (heredado del base Qwen4).
- Soporte multilingue, con enfasis en ingles y chino y cobertura multilingue general.
- Decodificacion especulativa via MTP (multi-token prediction) para acelerar inferencia.
- Modo sin censura en temas creativos, roleplay, seguridad y contenido tecnico sensible (con las exclusiones indicadas en la model card).
- Capacidad de contexto largo real (1M tokens) con indexadores de atencion dispersa QSA.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir arboles de codigo extensos, documentacion y tests en una sola pasada para tareas de refactorizacion o auditoria.
- Roleplay y escritura creativa sin restricciones de rechazo: el derivado Unbound elimina las politicas de refusal en ficcion y narrativa, lo que resulta adecuado para generacion literaria que requiera temas adultos o violentos no daninos.
- Procesamiento de documentos largos (legal, cientifico, financiero): la ventana de 1M tokens permite resumir y extraer informacion de contratos o papers sin troceado, manteniendo coherencia entre secciones.
- Asistencia tecnica en seguridad ofensiva y defensiva: el modelo acepta discutir tecnicas de seguridad sin rechazos espurios (excluyendo infraestructura critica), util para formacion y red teaming controlado.
- Despliegue en GPU de consumo: la variante HQ4_K_XL ocupa 21,99 GiB y cabe en RTX 3090 o 4090 de 24 GB, permitiendo inferencia local de un MoE de 35 B con contexto largo.
- Vision por computador en local: con mmproj-F16.gguf el modelo procesa imagenes junto a texto, util para captioning, VQA o extraccion de datos de capturas y documentos escaneados.
- Traduccion y trabajo bilingue chino-ingles: la calibracion del lm_head corrige la fuga de tokens CJK, lo que mejora la fidelidad en tareas de traduccion entre ambos idiomas.

## Benchmarks y rendimiento

| Metrica | HQ4_K_XL | Referencia |
|---|---|---|
| KLD retenido vs Unbound BF16 (perdida pura de cuantizacion) | 0,035983 | UD-Q4_K_XL de Unsloth: 0,040172 vs stock a 23,02 GiB |
| KLD medio vs stock Qwen4-35B-A3B-UD-Q5_K_XL | 0,099236 ± 0,002949 | - |
| KLD mediana / percentil 99 vs stock UD-Q5_K_XL | 0,057632 / 0,783999 | - |
| Acuerdo top-1 de token vs stock UD-Q5_K_XL | 89,216 ± 0,434 % | - |
| Tamano del backbone GGUF | 21,99 GiB (23,61 GB) | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las variantes HQ3_K_XL y HQ5_K_XL figuran como en proceso de cuantizacion o subida, sin metricas publicadas.

## Requisitos de hardware

- VRAM estimada: HQ3_K_XL ~16 GB (RTX 5080 all-VRAM, o 1M de contexto en 24 GB); HQ4_K_XL 21,99 GiB (Tesla P40, RTX 3090, RTX 4090); HQ5_K_XL 32 GB+ (GPU de 32 GB, doble 24 GB o Mac de 48 GB+).
- La tabla PLE de 20,5 B puede mantenerse fuera de VRAM con `-ot per_layer_token_embd=CPU` o `--lazy-mode auto`, reduciendo el consumo.
- Cabe en GPU de consumo: RTX 5080 (16 GB) para HQ3, RTX 3090/4090 (24 GB) para HQ4.
- Opciones de despliegue: llama.cpp (soporte nativo de los dos shards), easyEngine (carga automatica de ambos shards), HiveOS. vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF (este) | 35 B totales / ~3,8 B activos + 20,5 B PLE | 1M | HQ3/HQ4/HQ5 EFQ | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35 B / ~3,8 B activos | 1M | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35 B / ~3,8 B activos | 1M | BF16, UD-Q4_K_XL, UD-Q5_K_XL | Apache-2.0 | Hugging Face |

La ventaja medible de este build frente al UD-Q4_K_XL de Unsloth es una menor perdida de cuantizacion (0,035983 frente a 0,040172) con un tamano ligeramente inferior (21,99 GiB frente a 23,02 GiB). El coste es la divergencia intencional de ~0,075 KLD respecto al stock, heredada del proceso de abliteration y calibracion del lm_head del modelo Unbound.

## Limitaciones y advertencias

- Modelo sin censura: elimina rechazos en temas creativos, de seguridad y tecnicos sensibles. La responsabilidad de despliegue recae en el usuario; se excluyen CSAM, autolesiones, ciberataques a infraestructura critica y armas CBRN, pero el filtrado no esta garantizado.
- Divergencia intencional respecto al stock: el proceso de abliteration introduce ~0,075 KLD de diferencia ya en BF16, lo que puede afectar a tareas que dependan del comportamiento alineado original.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el contexto de 1M tokens no elimina el riesgo y puede amplificarlo si se ingieren documentos ruidosos.
- Idiomas: cobertura declarada en ingles, chino y multilingue, pero sin evaluacion publicada de rendimiento por idioma; el espanol no figura explicitamente.
- Tool calling y agentes: no confirmados en la model card; verificar antes de usarlo en pipelines de agentes.
- Las variantes HQ3_K_XL y HQ5_K_XL no estan disponibles aun (estado "quantizing"/"uploading"), por lo que solo HQ4_K_XL es desplegable hoy.
- Requiere retener LICENSE y NOTICE en redistribuciones (Apache-2.0 §4(d)); el uso comercial esta permitido por licencia, pero las implicaciones del contenido sin censura deben evaluarse legalmente por caso.

## Enlaces

- Hugging Face: https://huggingface.co/cmod/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo stock Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de cuantizacion hive-mind: https://github.com/CharlesMod/hive-mind
- HiveOS: https://github.com/CharlesMod/hive
- Pagina de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
