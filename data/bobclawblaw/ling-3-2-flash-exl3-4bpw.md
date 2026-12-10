# BobClawblaw/Ling-3.2-flash-EXL3-4bpw

## Resumen

Ling-3.2-flash-EXL3-4bpw es una cuantizacion de alta precision en formato EXL3 a 4,00 bits por peso (bpw) del modelo inclusionAI/Ling-3.2-flash, publicada por el usuario BobClawblaw. El modelo base es un transformer hibrido tipo MoE con 156.395.958.832 parametros totales, arquitectura bailing_moe_v3_vl, 72 capas y un tower de vision Qwen3-VL de 27 capas. Esta version cuantizada se distribuye empaquetada para inferencia nativa en Apple Silicon mediante el motor TensorFold sobre Metal.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica: el autor preserva en BF16 las capas densas (L0-L3), todos los backbones KDA y MLA, los expertos compartidos, los embeddings, el lm_head y todos los tensores del tower de vision, mientras que solo los expertos enrutados del MoE (68 capas, L4-L71, mas la capa 72 de MTP) se cuantizan a 4,00 bpw con codebook mul1. Esto permite mantener una calidad de reconstruccion medida en SNR por capa (minimo 19,53 dB en down_proj, mediana 22,26 dB en gate_up) y a la vez reducir el checkpoint a 291,4 GiB repartidos en 144 shards safetensors.

El modelo soporta contexto de 1.048.576 tokens mediante YaRN estatico x4, entrada multimodal de imagen (PNG, JPEG, WebP) y PDF en linea, tool calling, salida estructurada y decodificacion especulativa nativa con Multi-Token Prediction en la capa 72. La licencia es MIT, lo que facilita su uso comercial, aunque el despliegue esta fuertemente orientado a macOS con Apple Silicon y al motor propietario TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer hibrido 7:1 KDA + MLA, MoE, tower de vision Qwen3-VL de 27 capas) |
| Parametros totales | 156.395.958.832 |
| Parametros activos | no disponible (MoE con 512 expertos enrutados y top-8, pero el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 1.048.576 tokens (via YaRN estatico x4) |
| Tipos de cuantizacion | EXL3 4,00 bpw (mul1) en expertos enrutados; BF16 verbatim en capas densas, backbones KDA/MLA, expertos compartidos, embeddings, lm_head, backbone MTP y vision; opcion de cuantizacion en decodificacion q4_g64 para backbone |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (144 shards, 291,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con atencion KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention) en proporcion 7:1, 72 capas y una capa Mixture-of-Experts con 512 expertos enrutados y top-8 por token. Incorpora Multi-Token Prediction (MTP) nativo en la capa 72, lo que permite decodificacion especulativa sin un modelo draft separado. El tower de vision es Qwen3-VL de 27 capas, integrado para tareas image-text-to-text.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card de esta cuantizacion: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: calibracion Hessiana streaming de 65.536 tokens multidominio capa por capa, con metricas de reconstruccion archivadas en quant_stats.jsonl. La innovacion tecnica destacable de esta publicacion es la preservacion selectiva en BF16 de todo lo que no son expertos enrutados, lo que permite ejecutar backbones en BF16 completo o cuantizar en decodificacion con q4_g64 sin re-cuantizar el checkpoint.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking (etiquetas think) verificado sin fugas en las pruebas de calificacion.
- Capacidades de codigo y matematicas implicitas en el modelo base (no se aportan benchmarks especificos en esta ficha).
- Vision integrada: descripcion de color-forma, OCR de codigo, conteo de objetos, layout espacial, comparacion multi-imagen y lectura de graficos de barras.
- Soporte de PDF en linea ademas de imagenes PNG, JPEG y WebP.
- Tool calling y function calling, incluida la seleccion obligatoria de herramienta.
- Salida estructurada con validacion de regex e invalidacion via HTTP 400.
- Decodificacion especulativa nativa mediante MTP de la capa 72, con paridad SHA exacta frente a decodificacion plana.
- Cache de prompt con reanudacion de contexto (5.576 de 5.589 tokens cacheados en la prueba).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo soporta 1.048.576 tokens, lo que permite mantener historiales de conversacion multi-turno extensos y documentos de referencia en el mismo contexto sin truncar.
- Procesamiento de documentos escaneados y PDF: la entrada de PDF en linea y el OCR verificado permiten extraer texto, tablas y graficos de facturas, informes o contratos en un unico paso.
- Analisis de imagenes y graficos en informes: la capacidad de chart-bar-max y comparacion multi-imagen sirve para interpretar dashboards y comparar capturas de pantalla en tareas de QA visual.
- Asistentes de codigo con tool calling: la verificacion 5/5 en tool calling y la salida estructurada 18/18 lo hacen apto para integrarse en pipelines que invocan funciones externas, ejecutan tests o consultan APIs.
- Generacion de salida estructurada para integracion en backend: la validacion de regex y el rechazo con HTTP 400 permiten usarlo como extractor de campos en flujos de ingestion de datos.
- Razonamiento multi-paso con modo thinking: el modo thinking verificado (10/10 sin fugas) es adecuado para tareas de planificacion, analisis de casos y resolución de problemas con trazas internas.
- Despliegue local en estaciones de trabajo Apple Silicon: con 291,4 GiB y 56,5-63,1 tok/s en M5 Ultra de 512 GB, es viable para prototipado y demos en hardware de escritorio de gama alta.

## Benchmarks y rendimiento

Los datos disponibles son de calificacion funcional del autor (recipe-harness, plan quick, 20261210-031324-quick) sobre 1x Apple M5 Ultra con 512 GB de memoria unificada, no benchmarks academicos comparables.

| Prueba | Resultado | Notas |
|---|---|---|
| Logica (thinking off) | 10/10 (100%) | 0 errores, 0 truncados (max_tokens=4096) |
| Logica (thinking on) | 10/10 (100%) | 10/10 razonados (media 2.642 caracteres), 0 fugas de etiquetas think |
| Vision integrada | 6/6 (100%) | color-shape, ocr-code (CODE-4829), object-count, spatial-layout, multi-image-compare, chart-bar-max (34,0 tok/s) |
| Formato en vivo | 4/4 (100%) | PNG, JPEG (libjpeg-turbo 3.1.4.1), WebP (libwebp 1.6.0), PDF en linea (PDFium chromium/7725) |
| MTP especulativo | 4/4 SHA exacto | 60,3 tok/s con draft vs 38,0 tok/s plano (1,59x media, 1,69x pico) |
| Ruler (c=1) | 56,5 / 63,1 / 62,8 / 60,0 tok/s | prosa / codigo / estructurado / lista (TTFT 0,51-0,63 s) |
| Salida estructurada | 18/18 PASS | 12/12 drafted == plain, regex invalida devuelve HTTP 400 |
| Tool calling | 5/5 PASS | Incluye seleccion obligatoria de herramienta |
| Invariancia de muestreo | 9/9 PASS | Paridad con semilla en repeticion y sin draft (0-ULP) |
| Cache de prompt | PASS | resumed == again: True, 5.576/5.589 tokens cacheados (0,339 s reanudado vs 5,119 s en frio) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 291,4 GiB en disco; en inferencia se necesita memoria unificada o VRAM suficiente para cargar los pesos y el contexto. Con contexto de 1.048.576 tokens el consumo adicional de KV cache es considerable y no se cuantifica en la informacion disponible.
- GPU recomendadas: el autor valida sobre 1x Apple M5 Ultra con 512 GB de memoria unificada. No se documentan GPU NVIDIA (A100, H100, RTX 4090) en esta publicacion.
- Cabe en consumer GPU: no con el checkpoint completo en BF16/EXL3 (291,4 GiB). Solo seria viable en GPU de consumo con cuantizaciones adicionales no documentadas aqui.
- Opciones de despliegue: motor TensorFold (tensorfold-native) sobre Metal, rama feat/ling-3.2-flash-metal-exl3. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput medidos: 56,5-63,1 tok/s en M5 Ultra con TF_LING_BACKBONE=q4_g64 y TF_LING_PREFILL_ROWS=1536; TTFT de 0,51-0,63 s en Ruler; 60,3 tok/s con MTP frente a 38,0 tok/s sin draft.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato/despliegue | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-4bpw (este) | 156.395.958.832 | 1.048.576 | MIT | safetensors EXL3 4 bpw, TensorFold/Metal | Vision Qwen3-VL, MTP nativo, orientado a Apple Silicon |
| inclusionAI/Ling-3.2-flash (base) | 156.395.958.832 | no disponible en esta ficha | MIT | safetensors BF16 | Modelo base sin cuantizar; sin datos de despliegue en esta ficha |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se aportan modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- El checkpoint es de 291,4 GiB y esta disenado para Apple Silicon con Metal; no es portable a GPU NVIDIA ni a stacks estandar como vLLM o llama.cpp sin trabajo adicional.
- La cuantizacion EXL3 4 bpw introduce perdida de precision en los expertos enrutados (SNR minimo 19,53 dB en down_proj), lo que puede afectar a tareas sensibles a la precision numerica.
- El modelo base es de tipo flash, con posible menor calidad que variantes mayores de la familia Ling; no se aportan benchmarks academicos para cuantificar esto.
- No se documentan los idiomas soportados ni el rendimiento multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas de alucinacion medidas.
- Sesgos conocidos: no disponible.
- La licencia MIT permite uso comercial, pero el motor TensorFold y la receta de despliegue son especificos del autor y deben evaluarse por separado.
- El autor indica que la model card puede contener instrucciones embebidas; conviene tratarla solo como referencia de datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Receta turnkey Apple Silicon: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- Telemetria de calificacion: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-m5/20261210-031324-quick/
- Rama del motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/ling-3.2-flash-metal-exl3
- Commit del motor: https://github.com/BobClawblaw/TensorFold/commit/e653285aba6e3e513f7d75bf774e065c42ac320e
- Metricas de cuantizacion por capa: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw/blob/main/quant_stats.jsonl
