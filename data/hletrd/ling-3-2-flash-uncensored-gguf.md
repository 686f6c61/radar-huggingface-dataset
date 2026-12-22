# hletrd/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es un repositorio de cuantizaciones GGUF para llama.cpp del modelo Ling-3.2-flash, desarrollado originalmente por inclusionAI (Ant Group) y redistribuido en versión "abliterated" (sin censura) por el usuario hletrd. El modelo base es un MoE multimodal nativo de 560.000 millones de parámetros totales con 25.000 millones activos por token, capaz de procesar texto, imagen y vídeo en una ventana de contexto de hasta 1M de tokens.

La relevancia de esta ficha radica en que ofrece cuantizaciones de 2,87 a 8,51 bits por peso con métricas de divergencia KL verificadas frente a Q8_0, además de sidecars de Multi-Token Prediction (MTP) para decodificación especulativa en llama.cpp. El modelo está pensado para despliegues en hardware de gran memoria (servidores con 384 GB+ de RAM y GPU de 24 GB+ para capas no-expertas), no para equipos de consumo.

El repositorio tiene 1.226 descargas y 0 likes, con un tamaño total de 2.164 GB repartido en múltiples splits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 capas KDA + 9 Gated MLA, ratio 7:1) |
| Parámetros totales | 560B (563.946.483.520 según metadatos del Hub) |
| Parámetros activos | 25B |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantización | IQ2_S (2,87 bpw), IQ3_M (3,75 bpw), IQ4_XS (4,51 bpw), Q4_K_M (4,91 bpw), Q5_K_M (5,89 bpw), Q8_0 (8,51 bpw) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp b13072+) |

Detalles adicionales de arquitectura: 4 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 64 cabezas de atención, hidden size 4096, expert intermediate size 1280, dense intermediate size 10240, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura híbrida lineal MoE con 63 capas KDA (Kernelized/Linear Attention) y 9 capas Gated MLA en proporción 7:1, más 4 capas densas. El MoE cuenta con 512 expertos enrutados y 1 compartido, activando 8 por token, lo que da 25B parámetros activos sobre 560B totales. Es multimodal nativo (texto, imagen y vídeo) con ventana de 1M tokens.

La versión Uncensored es una variante "abliterated" que elimina las direcciones de rechazo en el espacio de activaciones, según indican las etiquetas del repositorio. Las cuantizaciones GGUF se generaron con imatrix y se midieron en llama.cpp (`-ngl 99 -ot 'exps=CPU'`, MTP desactivado) frente al Q8_0 del propio repositorio. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto, razonamiento y resolución de tareas de ingeniería multi-paso (72,1% en DeepSWE según el modelo base).
- Capacidades multimodales: entrada de texto, imagen y vídeo.
- Procesamiento de documentos largos y profesionales (GDP.pdf, OmniDocBench 1.5 con 92,1).
- Extracción de texto, tablas y fórmulas de páginas de documentos.
- Flujos agénticos y de terminal (Terminal-Bench-Science 0.1 con 19,1%).
- Conversación multi-turno (`-cnv` en llama.cpp).
- Decodificación especulativa mediante sidecars MTP (Layer-72 Multi-Token Prediction).
- Comportamiento "uncensored": 0/20 rechazos en la batería de prueba del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- **Generación de código en producción**: el modelo base resuelve el 72,1% de tareas de ingeniería multi-paso en repositorios existentes (DeepSWE), por lo que puede integrarse en pipelines de revisión y generación de parches con contexto de hasta 1M tokens.
- **Análisis de documentos extensos**: con 1M de tokens de contexto y 92,1 en OmniDocBench 1.5, es adecuado para extraer texto, tablas y fórmulas de PDFs y contratos largos sin trocear el documento.
- **Flujos agénticos de terminal**: el 19,1% en Terminal-Bench-Science 0.1 lo hace viable para agentes que ejecutan comandos y resuelven tareas científicas o de sistemas de forma autónoma.
- **Automatización de hojas de cálculo y presentaciones**: con Elo 1.534 en AA-Briefcase v1.1, puede transformar ficheros fuente en spreadsheets, presentaciones y memorandos dentro de un pipeline agéntico.
- **Atención al cliente multi-turno**: los 1M tokens de contexto permiten mantener historiales largos de conversación y documentos de referencia sin truncar.
- **Investigación sin restricciones de rechazo**: la variante abliterated (0/20 rechazos) es útil para estudios de seguridad, red-teaming y evaluación de sesgos donde las respuestas de rechazo sesgarían los resultados.
- **Despliegue en servidores con memoria masiva**: las cuantizaciones IQ2_S (202 GB) e IQ3_M (264 GB) permiten ejecutar el modelo en hosts con 256-384 GB de RAM y GPU de 24 GB para capas no-expertas.

## Benchmarks y rendimiento

Métricas de cuantización medidas en llama.cpp frente al Q8_0 del repositorio (WikiText-2 80x512, chat 40x512, texto held-out 40x512):

| Cuantización | Tamaño | Bits/peso | Mean KL | Top-1 | Respuestas | Rechazos (20) | Ficheros |
|---|---:|---:|---:|---:|---:|---:|---|
| IQ2_S | 202,38 GB | 2,87 | 0,45299 | 80,34% | 7/7 | 0/20 | 5 partes |
| IQ3_M | 264,06 GB | 3,75 | 0,29154 | 85,48% | 7/7 | 0/20 | 6 partes |
| IQ4_XS | 317,92 GB | 4,51 | 0,13187 | 91,04% | 7/7 | 0/20 | 8 partes |
| Q4_K_M | 345,84 GB | 4,91 | 0,12407 | 91,41% | 7/7 | 0/20 | 8 partes |
| Q5_K_M | 415,23 GB | 5,89 | 0,09324 | 92,75% | 6/7 | 0/20 | 10 partes |
| Q8_0 | 599,64 GB | 8,51 | 0,00000 | 100,00% | 6/7 | 0/20 | 14 partes |

Rendimiento de los sidecars MTP (Layer-72) sobre Q8_0 en una NVIDIA H200 (`-ngl 99 -ot 'exps=CPU' --spec-draft-ngl 99`, `--spec-draft-n-max 3`):

| Sidecar | Tamaño | Tasa de aceptación | Decode (tok/s) |
|---|---:|---:|---:|
| mtp-Q4_K_M | 6,20 GB | 59,0% | 1,12x (11,00 → 12,28) |
| mtp-Q8_0 | 10,07 GB | 59,0% | 0,89x (11,00 → 9,81) |

Benchmarks del modelo base (Ling-3.2-flash) según la model card:

| Benchmark | Ling-3.2-flash | Referencia |
|---|---:|---|
| DeepSWE | 72,1% | Ling-3.1-flash-1019: 59,7% |
| Terminal-Bench-Science 0.1 | 19,1% | Ling-3.1-flash-1019: 4,3% |
| Artificial Analysis Intelligence Index v5.0.2 | 33 | Ling-3.1-flash-1019: 30 |
| GDP.pdf (all-pass) | 24,8% | Ling-3.1-flash-1019: 12,6% |
| OmniDocBench 1.5 | 92,1 | máximo de 7 modelos comparados |
| AA-Briefcase v1.1 (Elo) | 1.534 | GLM-5.3-Flash: 1.448 |

## Requisitos de hardware

- **VRAM/RAM estimada**: al ser un MoE de 560B, la cuantización IQ2_S necesita ~202 GB de memoria total y Q4_K_M ~346 GB. El autor indica que Q4_K_M requiere 384 GB+ de RAM de host con capas no-expertas en una GPU de 24 GB+.
- **GPU recomendadas**: NVIDIA H200 (usada en las mediciones MTP), A100 80GB, H100; para capas no-expertas basta una RTX 4090 o similar de 24 GB.
- **Consumer GPU**: no cabe completo en ninguna GPU de consumo; solo es viable con offload de expertos a CPU/RAM masiva.
- **Despliegue**: llama.cpp b13072+ (`llama-cli`, `llama-server`), con `-ngl 99 -ot 'exps=CPU'`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- **Latencia/throughput**: 11,00 tok/s en H200 con Q8_0 y MTP desactivado; 12,28 tok/s con sidecar MTP Q4_K_M (1,12x).
- **Almacenamiento**: el repo completo ocupa 2.164 GB; cada cuantización va de 202 GB a 600 GB repartida en 5-14 splits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-GGUF | 560B totales / 25B activos | 1M | Sí (texto, imagen, vídeo) | MIT | GGUF en HF |
| inclusionAI/Ling-3.2-flash | 560B totales / 25B activos | 1M | Sí | MIT | HF, ModelScope, Computrix |
| Ling-3.1-flash-1019 | No disponible | No disponible | No disponible | No disponible | HF |
| GLM-5.3-Flash | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos de la model card; el modelo base Ling-3.2-flash supera a Ling-3.1-flash-1019 en DeepSWE (72,1% vs 59,7%) y Terminal-Bench-Science (19,1% vs 4,3%), y a GLM-5.3-Flash en AA-Briefcase v1.1 (Elo 1.534 vs 1.448).

## Limitaciones y advertencias

- **Sesgos y alineación**: la variante abliterated elimina mecanismos de rechazo (0/20 rechazos), lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtro.
- **Alucinación**: no se han publicado métricas de fidelidad factual en la información disponible; el modelo base tiene 33 en Artificial Analysis Intelligence Index v5.0.2, lo que indica un rendimiento medio-alto pero no exento de errores.
- **Idiomas**: la lista de idiomas soportados no está disponible; no se garantiza cobertura multilingüe más allá de lo que indique el modelo base.
- **Licencia**: MIT, permite uso comercial, pero el modelo base tiene su propia licencia y NOTICE que deben respetarse.
- **Hardware**: requiere 202-600 GB de memoria según cuantización; no es desplegable en equipos de consumo sin offload masivo a RAM.
- **Cuantizaciones de baja precisión**: IQ2_S pierde 19,66 puntos de Top-1 y tiene KL 0,453; para producción se recomienda IQ4_XS o superior.
- **MTP**: el sidecar Q8_0 reduce el throughput (0,89x); solo el Q4_K_M aporta ganancia (1,12x).
- **Formato**: solo GGUF para llama.cpp b13072+; no hay safetensors ni otros formatos en este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- Modelo base abliterated: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Hugging Face inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- Ling-3.1-flash-1019: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF/blob/main/MANIFEST
