# Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.625-pair1

## Resumen

Darwin-760B-RSI-Sushi-STQ-K1.625-pair1 es un pack cuantizado del modelo Darwin-760B-RSI, un mixture-of-experts (MoE) vision-language de 763B parametros (257.073.898.194 parametros reales en safetensors) desarrollado por Cianidos, en la linea del DeepSeek-V4.1-Flash. El modelo resuelve tareas de razonamiento de nivel avanzado (ciencia, matematicas, derecho) y razonamiento multimodal sobre imagenes, con un contexto declarado de 1.048.576 tokens. Es relevante porque declara resultados de primer nivel en MMMU-Pro y LEXam segun el autor, y porque este pack en concreto esta pensado para inferencia en Apple Silicon mediante el runtime Sushi 1.9.2, con un presupuesto de memoria de aproximadamente 112 GiB fisicos frente a 301 GiB logicos.

El pack no es una reexportacion del checkpoint nativo MXFP4/FP8, sino una captura cuantizada y "streamed" del mismo. La arquitectura es un transformer MoE con 40 capas de decoder, 384 expertos enrutados por capa, hidden size 5120, tamano intermedio de experto 2304 y 6 expertos enrutados por token mas uno compartido. Incluye ademas expertos drafter DSpark en las capas 37-39, tablas Engram en las capas 1 y 14 y 3 capas MTP.

La licencia es MIT y los idiomas declarados son ingles, coreano, chino y multilingue. El repo ocupa 323,7 GB en 105 archivos, con 92 safetensors. La cuantizacion emplea esquemas STQ `PAIR1` `K1.625` en expertos enrutados, `SPEC1` `K4` en el tronco, `SPEC1` `K6` en la cabeza y 4-bit affine g64 en embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse), vision-language, lineage DeepSeek-V4.1-Flash; 40 capas de decoder, 384 expertos enrutados por capa, hidden size 5120, expert intermediate size 2304, 6 expertos enrutados por token + 1 compartido; expertos drafter DSpark en capas 37-39 (128 expertos); tablas Engram en capas 1 y 14 (~384M embeddings cada una); 3 capas MTP |
| Parametros totales | 763B (declarado); 257.073.898.194 en safetensors |
| Parametros activos | 6 expertos enrutados por token + 1 compartido (no se publica el computo exacto de parametros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | STQ `PAIR1` `K1.625` (expertos enrutados, pair1 obligatorio en `deepseek_v41`); `SPEC1` `K4` (tronco); `SPEC1` `K6` (cabeza); 4-bit affine g64 (embeddings); `PAIR1` `K2` (expertos drafter/MTP); orden de tiles `pair_major` |
| Idiomas soportados | Ingles, coreano, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors (92 archivos), pack Sushi; repo de 323,7 GB / 105 archivos |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso con 40 capas, 384 expertos enrutados por capa y activacion de 6 expertos mas uno compartido por token. La configuracion incluye expertos drafter DSpark en las capas 37-39 (128 expertos), tablas Engram en las capas 1 y 14 con aproximadamente 384M embeddings cada una, y 3 capas MTP (multi-token prediction). El contexto maximo declarado es de 1.048.576 tokens. La model card no detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles.

El pack se genero por captura, no por conversion desde un forward. La calibracion uso wikitext-103-raw con 496 ventanas de 2048 tokens, aproximadamente 1.015.808 tokens nominales y 905.162 tokens reales registrados en config y metadatos de shard. 691 de 15.360 expertos (4,5%) se cuantizaron con el fallback de Hessian identidad tras recibir menos de 64 activaciones en calibracion; el autor lo describe como artefacto de cobertura de calibracion (menos del 1% de las activaciones), no como defecto del modelo. El archivo `expert_usage.json` recoge los conteos de uso (905.162 tokens, top_k 6, 40 x 384 en orden del pack); 543 expertos tienen menos de 64 activaciones. Incluye ademas un graft opcional Looped-DeepSeek-V4.1-Flash para razonamiento con bucle, con parametros `loop`, `loop_depth` y `loop_cd_omega`.

## Capacidades

- Generacion de texto y razonamiento de nivel avanzado en ciencia, matematicas y STEM.
- Razonamiento multimodal image-text-to-text: procesa imagenes junto con texto.
- Razonamiento juridico, incluyendo preguntas de opcion multiple y preguntas abiertas.
- Modo de razonamiento con cadena de pensamiento (etiquetas think) y razonamiento eficiente con menos tokens de salida (el autor declara un 26% menos de tokens de salida que el modelo padre).
- Capacidades multilingues en ingles, coreano y chino, con soporte multilingue adicional.
- Compatibilidad con vLLM y endpoint compatible con OpenAI (segun tags del repo).
- Inferencia en Apple Silicon mediante el runtime Sushi 1.9.2, con soporte de `--drop-expert`, presupuesto de memoria y razonamiento con bucle opcional.
- Capacidad de decodificacion especulativa mediante expertos drafter DSpark.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede responder preguntas de nivel posgrado en fisica, quimica y biologia, apoyandose en su contexto de 1.048.576 tokens para incorporar articulos completos y multiples fuentes en una sola consulta.
- Analisis juridico: uso en revision de contratos y preguntas de opcion multiple tipo LEXam, con la ventaja de su rendimiento declarado en LEXam y LEXam-hard para tareas de derecho comparado.
- Razonamiento multimodal sobre documentos: interpretacion de graficos, diagramas y figuras tecnicas junto a texto, adecuado para informes cientificos o material academico con soporte de imagenes.
- Investigacion en razonamiento eficiente: el pack permite experimentar con el graft Looped-DeepSeek-V4.1-Flash y con modos de razonamiento con bucle, util para estudiar el efecto del bucle en calidad frente a coste.
- Despliegue en estaciones Apple Silicon: con Sushi 1.9.2 y un presupuesto de 115 GB, el pack cabe en 112,57 de 119,5 GiB, lo que permite ejecutar un MoE de 763B en hardware de escritorio de gama alta con memoria unificada.
- Evaluacion de cuantizacion: el pack sirve para comparar KLD, acuerdo top-1 y coseno frente al teacher nativo FP4/FP8, util en lineas de investigacion sobre esquemas STQ y calibracion.
- Generacion de codigo y tareas topologicas: el autor reporta un KLD de 0,025 en Python topological sort, lo que sugiere uso en tareas de codigo estructurado donde la fidelidad del pack es alta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GPQA Diamond | Accuracy | 92,93 | Muestra unica, contexto 65K |
| LEXam (MCQ, 4 opciones) | Accuracy | 71,84 | Voto mayoritario, 4 a 8 muestras |
| LEXam-hard | Judge score | 45,28 | Muestra unica, juez DeepSeek-R1-0528 |
| MMMU-Pro (standard, 4 opciones) | Accuracy | 86,71 | Muestra unica |
| MMMU-Pro (standard, 10 opciones) | Accuracy | 80,52 | Muestra unica |

Calidad del pack frente al teacher nativo FP4/FP8 (no BF16, porque no existe teacher BF16) en la pantalla 4x64 `standard4` con `sushi kld compare`:

| Metrica | Valor |
|---|---|
| KLD medio | 0,367 |
| Acuerdo top-1 | 85,5% (219/256) |
| Coseno | 0,926 |
| KLD Python topological sort | 0,025 |
| KLD Zig byte reader | 0,161 |
| KLD water cycle (prosa) | 0,743 |
| KLD navigation (prosa) | 0,540 |

Con el decoder en bucle activado: KLD medio 0,341, top-1 84,4%, coseno 0,900 (compara pack con bucle frente a teacher sin bucle, por lo que no responde si el bucle ayuda).

## Requisitos de hardware

- VRAM/memoria: el pack ocupa 301 GiB logicos y aproximadamente 112 GiB fisicos; `sushi memory-bill` reporta 112,57 de 119,5 GiB con 6,93 GiB de margen y contexto hasta 1.048.576.
- GPU recomendadas: el tag del repo menciona H200; no se detallan otras GPU en la informacion disponible.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el tamano fisico; el escenario documentado es Apple Silicon con memoria unificada de al menos 119,5 GiB mediante Sushi 1.9.2.
- Opciones de despliegue: Sushi 1.9.2 (`sushi serve`, `sushi run`), vLLM y endpoint compatible con OpenAI segun tags; no se documenta llama.cpp, Ollama ni TGI.
- Optimizacion de memoria: `--drop-expert 16` descarta 640 expertos (4,17%) y libera unos 4,3 GB, con un re-routing medido del 0,52% de las selecciones; `n` debe ser multiplo de 8 y se conserva el experto mas usado de cada grupo de tasa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-760B-RSI-Sushi-STQ-K1.625-pair1 | 763B (MoE, 384 expertos) | 1.048.576 | GPQA Diamond 92,93; MMMU-Pro 86,71; LEXam 71,84 | MIT | Hugging Face (pack Sushi) |
| DeepSeek-V4.1-Flash (modelo padre) | no disponible | no disponible | referencia del teacher nativo FP4/FP8 | no disponible | no disponible |
| Looped-DeepSeek-V4.1-Flash (graft) | no disponible | no disponible | no disponible | no disponible | graft descargable por Sushi |

No se dispone de datos suficientes de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks del model-index estan marcados como no verificados (`verified: false`); son resultados declarados por el autor.
- La calidad del pack se mide frente a un teacher nativo FP4/FP8, no BF16, porque no existe teacher BF16; las cifras de KLD no son directamente comparables con evaluaciones sobre BF16.
- La prosa es el area mas degradada por la cuantizacion (KLD 0,743 en water cycle y 0,540 en navigation), mientras que tareas estructuradas como Python topological sort se mantienen casi exactas (0,025).
- 691 expertos (4,5%) se cuantizaron con fallback de Hessian identidad por baja cobertura de calibracion; el autor lo considera artefacto de calibracion, pero conviene tenerlo en cuenta en evaluaciones finas.
- El razonamiento con bucle compara un pack con bucle frente a un teacher sin bucle, por lo que no permite concluir si el bucle mejora la calidad.
- El contexto declarado de 1.048.576 tokens no se ha validado de forma independiente en la informacion disponible.
- Idiomas soportados limitados a ingles, coreano, chino y multilingue; el comportamiento en castellano no esta documentado.
- Licencia MIT permite uso comercial, pero se requiere atribucion segun el archivo `NOTICE`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- El despliegue esta documentado principalmente para Sushi 1.9.2 en Apple Silicon; el soporte en otras plataformas (vLLM, H200) aparece solo como tag, sin instrucciones detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.625-pair1
- Paper referenciado en tags: arXiv:2605.14386
- Repo relacionado (graft Looped-DeepSeek-V4.1-Flash): no disponible como enlace directo; se descarga automaticamente en el directorio `loop/` del pack mediante Sushi.
- Runtime Sushi 1.9.2: no disponible como enlace en la informacion proporcionada.
- Model card del modelo padre Darwin-760B-RSI: incluida como footer en la model card de este pack.
