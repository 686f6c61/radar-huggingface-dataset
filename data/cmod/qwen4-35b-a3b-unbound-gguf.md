# cmod/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es una compilación cuantizada en formato GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.2, un derivado sin alineación de rechazo del Qwen4-35B-A3B original de Alibaba Cloud. La publica el usuario cmod mediante el pipeline de cuantización hive-mind, orientado a despliegues en HiveOS y en llama.cpp. El modelo base es un MoE de 256 expertos con unos 35B parámetros totales y aproximadamente 3,8B activos por token, más una tabla de embeddings por capa (PLE) de 20,5B parámetros y contexto nativo de 1.048.576 tokens.

El interés de esta ficha reside en dos frentes. Por un lado, el modelo base incorpora arquitectura híbrida con mezcladores de hiperconexión, atención dispersa QSA y componentes Gated DeltaNet, además de decodificación especulativa mediante MTP. Por otro, la cuantización aplica una técnica propia denominada Error-Feedback Quantization (EFQ) con Hessianos ponderados por afinidad de router y contracción empírica de Bayes, pensada para evitar el colapso de expertos poco alimentados que sufren los pipelines GPTQ/imatrix convencionales en MoEs dispersos.

Los pesos se distribuyen en tres variantes (HQ3_K_XL, HQ4_K_XL y HQ5_K_XL) con objetivos de 16, 24 y 32 GB de VRAM respectivamente, y una licencia Apache-2.0 que obliga a conservar los archivos LICENSE y NOTICE en redistribuciones. El modelo es multimodal (image-text-to-text) y está pensado para inglés, chino y uso multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso híbrido: 256 expertos, mezcladores de hiperconexión, atención dispersa QSA, componentes Gated DeltaNet (SSM), tabla PLE por capa y cabezas MTP para decodificación especulativa |
| Parametros totales | 56.376.690.560 (según safetensors del repo); ~35B en el backbone y 20,5B en la tabla PLE |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | HQ3_K_XL (objetivo 16 GB), HQ4_K_XL (objetivo 24 GB), HQ5_K_XL (objetivo 32 GB+); control, normas y proyecciones PLE en BF16/Q8_0; lm_head en Q6_K (HQ4/HQ5) o Q5_K (HQ3) |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 (con obligación de conservar LICENSE y NOTICE) |
| Formato de pesos | GGUF dividido en dos shards (00001-of-00002 backbone y 00002-of-00002 tabla PLE); mmproj-F16.gguf y mtp para multimodal y decodificación especulativa |

## Arquitectura y entrenamiento

El backbone es un MoE disperso de 256 expertos con unos 35B parámetros totales y aproximadamente 3,8B activos por token, sobre el que se superponen mezcladores de hiperconexión (hc_*), atención dispersa QSA con indexadores propios, componentes Gated DeltaNet (ssm_beta_alpha) y una tabla de embeddings por capa (PLE) de 20,5B parámetros. El modelo incorpora además cabezas MTP (multi-token prediction) para decodificación especulativa y un proyector visual (model.visual.*) que lo habilita como modelo image-text-to-text. El contexto nativo alcanza 1.048.576 tokens.

El modelo base Unbound v1.2 aplica un post-entrenamiento en varias etapas: SFT tras abliteración, DPO y una calibración ridge de rango 29 sobre lm_head.weight (07_s5_lm_head_r29) que reduce la fuga de tokens CJK/Hanzi del 28,43% al 1,23%. La cuantización hive-mind EFQ v2 procesa 371 grupos de tensores y produce 341 tensores GGUF, preservando 570 tensores de control, normas y PLE sin tocar. Sus innovaciones incluyen Hessianos por experto ponderados por afinidad de router con contracción empírica de Bayes, forzado suave de routing solo en expertos con tamaño efectivo de muestra menor que 2048, compensación intra-experto del error en down_proj, y cuantización con feedback de error vía Cholesky sobre el Hessiano del estado oculto final para lm_head. La tabla PLE se separa en un shard Q8_0 descargable a CPU para ahorrar VRAM.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-F16.gguf.
- Razonamiento matemático y generación de código, heredado del Qwen4 base.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Modo sin censura: elimina las políticas de rechazo en temas creativos, roleplay, seguridad y técnicos sensibles, excluyendo CSAM, autolesiones, ciberataques a infraestructura crítica y armas CBRN.
- Decodificación especulativa nativa mediante cabezas MTP empaquetadas en mtp-Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y escritura creativa sin restricciones de rechazo: el modelo está diseñado para mantener personajes y tramas en conversaciones largas, y el contexto de 1M tokens permite conservar arcos narrativos completos sin truncar.
- Análisis de documentos extensos: informes, expedientes o repositorios de código de cientos de miles de tokens caben en una sola ventana, lo que evita pipelines de recuperación fragmentada.
- Asistencia técnica en seguridad ofensiva y análisis de vulnerabilidades: al no rechazar temas técnicos sensibles, puede discutir exploits, configuraciones y contramedidas en entornos de pentesting autorizados.
- Procesamiento multimodal de documentación: con el proyector mmproj puede extraer información de capturas, diagramas y páginas escaneadas junto al texto asociado.
- Despliegue local en estaciones de trabajo: la variante HQ3_K_XL cabe en una RTX 5080 de 16 GB con todos los pesos en VRAM, lo que habilita asistentes privados sin conexión a la nube.
- Servicio de inferencia con contexto largo en GPUs de 24 GB: HQ4_K_XL está pensado para Tesla P40, RTX 3090 o RTX 4090, con soporte de MTP para reducir latencia en generación.
- Traducción y generación bilingüe inglés-chino: la calibración ridge sobre lm_head corrige la fuga de tokens CJK, lo que mejora la coherencia en salidas en chino.
- Investigación sobre cuantización de MoEs: los artefactos EFQ y sus métricas KLD permiten reproducir y comparar pipelines de cuantización en arquitecturas dispersas.

## Benchmarks y rendimiento

| Metrica | HQ3_K_XL | HQ4_K_XL | HQ5_K_XL |
|---|---|---|---|
| Tamano del backbone GGUF | 17,12 GiB (18,38 GB) | 21,99 GiB (23,61 GB) | 25,93 GiB (27,84 GB) |
| KLD retenido frente a Unbound v1.2 BF16 | 0,060137 | 0,030775 | en construcción |
| KLD medio frente a stock Qwen4-35B-A3B-UD-Q5_K_XL | 0,114832 ± 0,003010 | 0,093416 ± 0,002580 | evaluación pendiente |
| KLD mediana / percentil 99 frente a stock UD-Q5_K_XL | 0,060021 / 0,925882 | 0,050429 / 0,710684 | pendiente |
| Acuerdo top-1 de token frente a stock UD-Q5_K_XL | 85,961 ± 0,486 % | 87,000 ± 0,471 % | evaluación pendiente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden divergencia de cuantización, no calidad de tarea.

## Requisitos de hardware

- HQ3_K_XL: objetivo de 16 GB de VRAM, cabe completo en una RTX 5080; también permite contexto de 1M en una GPU de 24 GB.
- HQ4_K_XL: objetivo de 24 GB de VRAM; pensado para Tesla P40, RTX 3090 o RTX 4090 con MTP activado.
- HQ5_K_XL: objetivo de 32 GB o más; también válido en configuraciones de doble GPU de 24 GB o Mac con 48 GB o más.
- La tabla PLE (20,5B parámetros, shard 00002-of-00002 en Q8_0) puede descargarse a CPU con `-ot per_layer_token_embd=CPU` o `--lazy-mode auto` para liberar VRAM.
- Opciones de despliegue: llama.cpp y easyEngine (carga automática de ambos shards); HiveOS como plataforma de referencia. Otros motores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF (este) | 56,4B / ~3,8B | 1.048.576 | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (stock, Alibaba Cloud) | ~35B / ~3,8B | 1.048.576 | no disponible en la información | pesos originales |
| Qwen4-35B-A3B-UD-Q5_K_XL (stock cuantizado) | ~35B / ~3,8B | 1.048.576 | no disponible en la información | GGUF de referencia usado en las métricas KLD |

La comparación se limita a las variantes citadas en la model card. No se dispone de datos de benchmarks de tarea que permitan comparar calidad frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo sin censura: elimina las políticas de rechazo en temas creativos, de seguridad y técnicos sensibles. El despliegue en producción exige filtros y políticas de uso propios.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La calibración ridge de lm_head reduce la fuga CJK del 28,43% al 1,23%, pero persiste una divergencia intencional de aproximadamente 0,075 KLD respecto al Qwen4 stock ya en BF16.
- El contexto de 1M tokens es nativo, pero el rendimiento real en ventanas extremas no está documentado en la información disponible.
- La licencia Apache-2.0 obliga a conservar los archivos LICENSE y NOTICE en cualquier redistribución, y a mantener la atribución a nokeep y a Alibaba Cloud.
- El repositorio ocupa 174,9 GB, por lo que la descarga requiere espacio en disco considerable aunque solo se use una variante.
- La variante HQ5_K_XL figuraba en construcción en el momento de la model card; sus métricas KLD están pendientes.
- El soporte de tool calling y de agentes no está confirmado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cmod/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline hive-mind: https://github.com/CharlesMod/hive-mind
- Plataforma HiveOS: https://github.com/CharlesMod/hive
- Página del autor del modelo base: https://nokeep.ai/labs/models/qwen4-unbound/
