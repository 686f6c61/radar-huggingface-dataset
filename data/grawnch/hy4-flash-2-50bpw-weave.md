# Grawnch/Hy4-Flash-2.50bpw-Weave

## Resumen

Hy4-Flash-2.50bpw-Weave es una cuantización de precisión extrema del modelo multimodal `tencent/Hy4-flash`, publicada por el usuario Grawnch bajo el formato propietario Weave (WV-v6.6). El modelo base es un transformer MoE multimodal de Tencent con 283.000 millones de parámetros totales, de los cuales 156.000 millones corresponden a la parte no-Engram, 127.000 millones a un módulo Engram (memoria lateral fuera de GPU) y 850 millones a un drafter especulativo DFly2, más un codificador visual SigLIP2. La cuantización reduce el backbone a unos 2,50 bits por peso (2,425 bpw en las capas MoE enrutadas), lo que permite ejecutar el modelo completo en una sola GPU Blackwell SM120 de 96 GB o, con offload de Engram a memoria anfitriona, en una RTX 5090 de 32 GB.

El interés de esta ficha no está en el modelo base en sí, sino en la ingeniería de compresión y despliegue: el paquete incluye un runtime universal (`wv_universal_runtime` v1.5.2) con servidor compatible con OpenAI y Open-WebUI, decodificación especulativa sin pérdida de paridad codiciosa (96/96) y un esquema de cuantización calibrado que, según el autor, mejora la perplejidad respecto al BF16 de referencia en los conjuntos evaluados. Es relevante para investigadores que quieran ejecutar un MoE multimodal de escala frontier en hardware de consumo o de una sola GPU profesional, aceptando el coste de un ecosistema cerrado y una licencia restrictiva.

La licencia es `tencent-hy-license`, no estándar y orientada a restricciones de uso comercial, por lo que cualquier despliegue en producción debe revisarse legalmente antes de adoptarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (sparse MLA) con módulo Engram, drafter especulativo DFly2 y ViT SigLIP2 |
| Parametros totales | 283B (156B no-Engram + 127B Engram + 0,85B DFly2) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens verificados en prefill; 21.606 tokens probados en multi-needle |
| Tipos de cuantizacion | WV-v6.6 a 2,50 bpw de backbone y 2,425 bpw en MoE enrutado (SASS-only para SM120) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | paquete propietario Weave; runtime `wv_universal_runtime` v1.5.2 (wheel Python) |
| Tamaño en disco | 118,66 GB totales (53,98 GB en GPU + 64,68 GB de sidecars Engram en host) |
| Hardware objetivo | NVIDIA Blackwell SM120 (`sm_120a`), SASS-only |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4-flash |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de mezcla de expertos con atención MLA dispersa, diseñado para entrada multimodal (texto e imagen) mediante un codificador SigLIP2. La particularidad arquitectónica más destacable es el módulo Engram de 127B, que actúa como memoria lateral almacenada en sidecars mapeados en memoria del host y no ocupa VRAM; el resto del modelo (156B no-Engram) se ejecuta en GPU. Sobre el modelo objetivo se añade un drafter especulativo DFly2 de 0,85B que comparte la caché KV MLA dispersa del modelo principal, de modo que no consume VRAM adicional para su propia caché.

La cuantización WV-v6.6 aplica un esquema calibrado de 2,50 bpw con evaluación contra logits BF16 de referencia publicados por el autor. No se dispone de información sobre el dataset de entrenamiento original de Hy4-flash (número de tokens, composición, fases de RLHF/DPO) en la documentación proporcionada. La innovación técnica del paquete es doble: por un lado, la compresión a 2,50 bpw con calibración por dominio (WikiText-2, código y autogeneración matemática/código); por otro, la decodificación especulativa con paridad codiciosa exacta y muestreo estocástico sin sesgo (0,0 KLD), con un factor de aceleración medio (`tau`) de 2,714 a 512 tokens y 5,222 a 21.600 tokens.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo verificado hasta 21.606 tokens en pruebas de multi-needle (3/3 de recall exacto).
- Entrada multimodal imagen-texto mediante el codificador SigLIP2 incluido en el paquete.
- Razonamiento matemático y generación de código: el autor reporta velocidades de decodificación especulativa diferenciadas para código (59,12 tok/s), matemáticas (82,36 tok/s) y JSON (77,81 tok/s).
- Generación de JSON estructurado validado por FSM en GPU: 4/4 esquemas válidos (`financial_summary`, `k8s_autoscale`, `compiler_diag`, `db_migration`).
- Servidor compatible con la API de OpenAI y con Open-WebUI a través del runtime `qfn_sm120_unified` v22.6.0.
- Decodificación especulativa integrada con paridad codiciosa exacta (96/96) y CUDA Graphs exactos (64/64).
- Soporte de decodificación en lote (B=4, B=8, B=16) con throughput escalado.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de 283B en una sola GPU profesional: con 53,98 GB de pesos en GPU y 64,68 GB de Engram en host, encaja en una RTX PRO 6000 de 96 GB o en una A100/H100 de 80 GB con offload, lo que permite servir el modelo sin clúster multi-GPU.
- Inferencia en hardware de consumo: con `--vram-budget-gb 12.0` y `--offload-cold`, el runtime está diseñado para ejecutarse en una RTX 5090 de 32 GB, adecuado para prototipado e investigación individual.
- Generación de código asistida en pipelines de CI/CD: el modelo produce código a 59,12 tok/s en modo especulativo y admite salida JSON validada por FSM, lo que facilita la integración con herramientas de automatización y revisión.
- Extracción estructurada de información: los 4/4 esquemas JSON válidos en pruebas FSM indican que el modelo es apto para tareas de parsing de documentos, migraciones de bases de datos o diagnósticos de compilador con salida garantizada por gramática.
- Análisis de documentos largos: con contexto verificado de 21.606 tokens y recall exacto 3/3 en multi-needle, sirve para resumen y QA sobre contratos, informes o bases de código extensas.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas de pantalla o documentos escaneados, aunque la licencia debe revisarse antes de un uso comercial.
- Evaluación comparativa de cuantizaciones: los logits BF16 de referencia publicados por el autor permiten reproducir las métricas KLD y perplejidad, útil para investigadores que estudien el impacto de la compresión extrema en MoE.

## Benchmarks y rendimiento

Calidad frente a BF16 de referencia (medida por el autor):

| Split | Tokens | PPL BF16 | PPL WV-v6.6 | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K global | 16.376 | 13,3976 | 10,3273 | 0,40875 | 84,593% | 95,976% |
| 2K WikiText-2 prosa | 4.094 | 29,2078 | 19,4025 | 0,47994 | 81,143% | 95,896% |
| 2K código held-out | 4.094 | 42,3502 | 29,4143 | 0,87631 | 74,963% | 90,303% |
| 2K self-gen math/code | 8.188 | 5,1036 | 4,4644 | 0,13938 | 91,133% | 98,852% |
| Blind-Val 8K global | 16.382 | 34,8908 | 22,2144 | 0,724 | 75,058% | 93,505% |

Throughput medido en RTX PRO 6000 (96 GB, sm_120a):

| Métrica | Contexto / lote | Resultado |
|---|---|---|
| Decode simple M=1 | B=1 | 50,05 tok/s |
| Decode especulativo | B=1 | código 59,12; math 82,36; JSON 77,81; prosa 57,29 tok/s |
| Decode por lotes | B=4 / 8 / 16 (2K) | 121,7 / 168,7 / 224,5 tok/s |
| Prefill | 512 tokens | 1.943,8 tok/s (263,41 ms) |
| Prefill | 2.048 tokens | 2.388,1 tok/s (857,58 ms) |
| Prefill | 8.192 tokens | 2.064,0 tok/s (3.969,00 ms) |
| Prefill | 32.768 tokens | 1.665,9 tok/s (19.670,32 ms) |
| Multi-needle 21.606 tokens | B=1 | 3/3 recall, prefill 34,58 s, decode 53,64 tok/s, tau 5,222 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de compresión y rendimiento, no de capacidad.

## Requisitos de hardware

- VRAM para inferencia: 53,98 GB en GPU (50,27 GiB) para pesos del backbone, DFly2 y ViT; el módulo Engram (64,68 GB) se mapea en memoria del host y no consume VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (referencia medida), A100/H100 de 80 GB con offload parcial, RTX 5090 de 32 GB con `--vram-budget-gb 12.0 --offload-cold`.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con offload de Engram a memoria anfitriona; requiere al menos 64,68 GB de RAM del sistema para los sidecars.
- Restricción de hardware: SASS-only para SM120 (`sm_120a`); no funciona en arquitecturas anteriores sin recompilación o binarios específicos.
- Opciones de despliegue: `wv_universal_runtime` v1.5.2 (wheel universal para `sm_80`–`sm_120a`, Linux y Windows), servidor `qfn_sm120_unified` v22.6.0 con API OpenAI y Open-WebUI. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; prefill de 1.665,9 a 2.388,1 tok/s según longitud, decode de 50,05 a 82,36 tok/s según dominio y modo especulativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-2.50bpw-Weave | 283B (MoE) | hasta 32K | tencent-hy-license | Weave propietario | Cuantización 2,50 bpw; multimodal; drafter DFly2 |
| tencent/Hy4-flash (BF16) | 283B (MoE) | no disponible | tencent-hy-license | safetensors | Referencia sin comprimir; requiere mucho más VRAM |
| Hy4-Flash-BF16-Reference-Logits | n/a | n/a | no disponible | logits | Solo logits de referencia para evaluación KLD |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~280B) en la documentación proporcionada; los datos de la tabla se limitan a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` no estándar: revisar restricciones de uso comercial antes de cualquier despliegue en producción.
- Formato y runtime propietarios: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; la integración depende del wheel `wv_universal_runtime` del autor.
- Restricción de hardware severa: SASS-only para SM120; no ejecutable en GPUs anteriores (Ampere, Hopper, Ada) sin binarios específicos.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas son de compresión (KLD, PPL) y no de veracidad factual.
- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la información proporcionada.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- La mejora de perplejidad frente a BF16 en los conjuntos evaluados no implica superioridad en tareas generativas; puede reflejar calibración sobre dominios concretos.
- El uso de Engram en memoria anfitriona exige al menos 64,68 GB de RAM y puede degradar la latencia si el ancho de banda PCIe es limitado.
- El paquete tiene 104 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las métricas reportadas por el autor.
- La fecha de creación (2026-11-20) y el modelo base (`tencent/Hy4-flash`) no son verificables de forma independiente con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-2.50bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime universal: https://huggingface.co/Grawnch/wv-runtime-binaries
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
