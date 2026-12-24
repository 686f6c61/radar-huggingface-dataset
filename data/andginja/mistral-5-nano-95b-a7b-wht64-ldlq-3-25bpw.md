# andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw

## Resumen

Este repositorio no contiene un modelo completo, sino un artefacto de pesos cuantizados (`moe_wht64_ldlq_325.bin`, 34,125 GiB) para los 28 capas de expertos enrutados (MoE) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por el usuario `andginja`. Se trata de una cuantizacion post-entrenamiento a 3,25 bits por peso que emplea una matriz Bent-Hadamard (`WHT-64`) combinada con un codebook no lineal (`Q3_NL`) y calibracion Hessian-LDLQ de precision FP64 (esquema H1+D2).

El artefacto esta disenado especificamente para el motor de inferencia `spark.cu v6-crown`, un motor CUDA 13 bare-metal orientado a una unica NVIDIA DGX Spark (GB10, `sm_121a`, 273 GB/s de ancho de banda de memoria). Los tensores densos (GDP, DSA, Latent, LM-head, MTP y vision Pixtral) no se cuantizan aqui: se cargan directamente del checkpoint oficial en Hugging Face en BF16.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B parametros totales con 7B activos y ventana de 262.144 tokens en un unico dispositivo de memoria unificada, con un coste de calidad medido (KL medio de 0,0814 frente a la referencia nativa y delta de PPL de +6,00 % en el motor completo). Es el unico artefacto combinado con el motor que alcanza 93,2 tok/s en generacion de un solo flujo y 210,2 tok/s en lote C16 sobre ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`); 28 capas MoE con 512 expertos por capa; vision Pixtral integrada |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (vocabulario de 262.144 tokens) |
| Tipos de cuantizacion | 3,25 bpw no lineal (`Q3_NL`) con WHT-64 Bent-Hadamard (`0x8777788878887888ULL`) y Hessian-LDLQ H1+D2; en el motor, mezcla con INT4/FP8 |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (`license: other`) |
| Formato de pesos | Binario propio para `spark.cu` (`moe_wht64_ldlq_325.bin`, 36.641.470.272 bytes); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 95B parametros totales y 7B activos, con 28 capas MoE y 512 expertos por capa, ademas de un modulo de vision Pixtral. La derivacion de `andginja` no reentrena ni hace fine-tuning: aplica cuantizacion post-entrenamiento exclusivamente sobre los tensores de expertos enrutados (`w1`, `w3`, `w2`). El resto de pesos (densos GDP, DSA, Latent, LM-head, MTP y vision) permanecen en BF16 cargados desde el checkpoint oficial, lo que reduce el error de cuantizacion en las capas mas sensibles.

La innovacion tecnica del artefacto es la transformada Bent-Hadamard de tamano 64 aplicada antes del codebook no lineal de 3,25 bpw, combinada con una calibracion Hessian-LDLQ en FP64 de dos niveles (H1+D2) mediante `tools/calibrate_v5_ldlq.py`. El proceso busca compensar la propagacion de error capa a capa en un modelo de 28 capas MoE con 512 expertos. La model card no documenta datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO); esa informacion no esta disponible en la fuente.

## Capacidades

- Generacion de texto multilingue de proposito general en el contexto del modelo base.
- Razonamiento y conocimiento academico evaluados con GPQA-Diamond, MMLU-Pro y WikiText-2.
- Generacion de codigo evaluada con HumanEval y LiveCodeBench (`effort=low, temp=0`).
- Capacidad de vision (Pixtral Vision, activada en el motor; se reporta una prueba QA de vision de 710 ms).
- Ventana de contexto larga de 262.144 tokens con paged KV cache; la model card reporta una prueba needle en 34.729 tokens.
- Modo `effort=low` seleccionable en el motor; no se documentan otras capacidades especificas (tool calling, agentes, audio, thinking mode).
- Integracion con derivados compatibles: `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` y `Blackfrost-EAGLE3-V2`, sin modificar los tensores MoE enrutados.

## Casos de uso

- **Inferencia local en un DGX Spark**: ejecutar el modelo a 3,25 bpw con `spark.cu v6-crown` para obtener 93,2 tok/s en un flujo y hasta 210,2 tok/s en lote C16 sobre 273 GB/s de ancho de banda, sin GPUs adicionales.
- **Procesamiento de documentos largos**: aprovechar los 262.144 tokens de contexto para resumen o QA sobre informes extensos, con prefill medido de 4.641,5 tok/s en 8K en frio.
- **Asistentes de codigo en produccion**: los datos de HumanEval (92,68 %) y LiveCodeBench (61,0 %) indican un rendimiento suficiente para autocompletado y generacion de funciones en un entorno local, con el caveat de que la cuantizacion reduce el rendimiento respecto al modelo nativo.
- **Analisis de imagenes con texto**: el motor activa Pixtral Vision; un caso real es la revision automatica de capturas o diagramas con preguntas abiertas, con QA de vision en 710 ms.
- **Validacion de RAG sobre corpus extensos**: la needle-in-a-haystack sobre 34.729 tokens a 4.124 tok/s permite evaluar la recuperacion de contexto en pipelines de RAG antes de desplegar.
- **Experimentacion con cuantizacion extrema en MoE**: el par de scripts (`calibrate_v5_ldlq.py` + motor) sirve como banco de pruebas para medir el impacto de 3,25 bpw en calidad con KL y PPL frente a la referencia nativa.
- **Prototipado en lote para evaluacion**: el escalado C4/C8/C16 (137,1 / 173,6 / 210,2 tok/s) hace viable ejecutar suites de evaluacion sobre cientos de preguntas en un dispositivo.

## Benchmarks y rendimiento

La model card incluye mediciones verificadas del paquete (artefacto + motor `spark.cu v6-crown`) frente a la referencia nativa del modelo base (BF16 + MXFP4 top-10, `effort=low, temp=0`):

| Configuracion | KL medio (262K) | KL mediana | Delta PPL | GPQA-Diamond (n=198) | MMLU-Pro (n=500) | HumanEval (n=164) | LiveCodeBench (n=100) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nativa (BF16 + MXFP4 k=10) | 0,0000 | 0,0000 | +0,00 % | 78,28 % (155/198) | 81,20 % (406/500) | 93,90 % (154/164) | 65,0 % (65/100) |
| 3,25 bpw H1+D2 LDLQ (solo MoE con BF16) | 0,0483 | 0,0052 | +3,59 % | no disponible (Top-1 94,10 %, Top-5 99,90 %) | no disponible | no disponible | no disponible |
| `spark.cu v6-crown` (3,25 bpw LDLQ k=8 + INT4/FP8) | 0,0814 | 0,0178 | +6,00 % | 79,29 % (157/198) | 80,00 % (400/500) | 92,68 % (152/164) | 61,0 % (61/100) |

Rendimiento del motor sobre 1x DGX Spark (GB10, `sm_121a`, Pixtral Vision ON):

| Metrica | Valor |
|---|---:|
| Tech2Wild C1 mediana (`temp=0`, `effort=low`) | 93,2 tok/s (json 108,9; math 101,1; format 99,3; summary 98,4; coding 93,5; prose 90,4) |
| Tech2Wild C4 / C8 / C16 agregado | 137,1 / 173,6 / 210,2 tok/s (410,6 kernel) |
| Prefill 8K en frio / en caliente | 4.641,5 tok/s / 141,1 ms (54.272 efectivos) |
| Suite de paridad en produccion | 7/7 PASS (QA de vision Pixtral 710 ms; needle sobre KV paged de 34.729 tokens a 4.124 tok/s) |
| Huella de VRAM (pool KV de 1M tokens + vision) | 97,82 GiB (~45 GiB con `SPARK_FREE_MXFP4_PREFILL=1`) |

## Requisitos de hardware

- **Memoria**: el artefacto cuantizado ocupa 34,125 GiB en disco; el motor reporta 97,82 GiB de VRAM con pool KV de 1M tokens y vision activados, reducible a ~45 GiB con `SPARK_FREE_MXFP4_PREFILL=1`.
- **Dispositivo objetivo**: 1x NVIDIA DGX Spark (GB10, `sm_121a`, 273 GB/s). No se documenta soporte en otras GPUs.
- **GPU alternativas**: no disponibles; el artefacto es un binario propio de `spark.cu` y no se puede cargar en llama.cpp, vLLM, TGI ni Ollama.
- **Opciones de despliegue**: unicamente el motor `spark.cu v6-crown` (repositorio `andginja/spark.cu`, compilacion con `make -j`) mas el checkpoint oficial del modelo base descargado por Hugging Face.
- **Latencia y throughput**: 93,2 tok/s en C1, hasta 210,2 tok/s en C16, prefill 8K en 141,1 ms en caliente y 4.641,5 tok/s en frio, segun las mediciones del autor.

## Comparativa con modelos similares

No hay datos de benchmarks de terceros para comparar con otros modelos del mismo tamano en la informacion disponible. Los unicos terminos de comparacion dentro de la fuente son el modelo base nativo y los derivados compatibles.

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (nativo) | 95B totales / 7B activos | 262.144 | GPQA 78,28 %; MMLU-Pro 81,20 %; HumanEval 93,90 %; LCB 65,0 % | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Este artefacto (`andginja/...WHT64-LDLQ-3.25bpw`) | pesos MoE a 3,25 bpw | 262.144 | +6,00 % PPL y KL 0,0814 frente al nativo en el motor completo | Mistral 5 Ecosystem Open-Weight | Hugging Face (0 descargas) |
| `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` | 95B / 7B | 262.144 | no disponible | no disponible | mencionado como compatible |
| `Blackfrost-EAGLE3-V2` | no disponible | no disponible | no disponible | no disponible | mencionado como compatible |

## Limitaciones y advertencias

- **Solo expertos enrutados**: el binario no contiene los tensores densos ni la vision; el modelo no funciona sin descargar el checkpoint oficial del modelo base ademas del artefacto.
- **Perdida de calidad medible**: frente a la referencia nativa, el paquete completo pierde 1,20 puntos en GPQA-Diamond, 1,20 puntos en MMLU-Pro, 1,22 puntos en HumanEval y 4,0 puntos en LiveCodeBench, con una PPL un +6,00 % superior.
- **Ataduras al motor**: el formato no es safetensors ni GGUF y solo es utilizable con `spark.cu`, lo que impide migrar a vLLM, TGI, llama.cpp u otras plataformas sin reconvertir pesos.
- **Hardware muy especifico**: no hay evidencia de ejecucion fuera de DGX Spark (GB10, `sm_121a`); la compatibilidad con otras arquitecturas CUDA no esta documentada.
- **Idiomas no documentados**: no se listan idiomas soportados por el modelo base ni del artefacto; no se puede asumir calidad en castellano sin evaluarla.
- **Riesgo de alucinacion**: no se documentan pruebas de alucinacion, sesgo ni seguridad; procede de un modelo base de terceros sin evaluaciones de sesgo publicadas en esta ficha.
- **Licencia**: uso sujeto a la Mistral 5 Ecosystem Open-Weight License; hay que revisar `LICENSE.md` para los terminos de uso comercial.
- **Adopcion nula**: 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-20); no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- **Cifras de rendimiento del autor**: todas las metricas de velocidad y calidad provienen del propio autor, sin verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor `spark.cu`: https://github.com/andginja/spark.cu
- Script de calibracion: https://github.com/andginja/spark.cu/blob/main/tools/calibrate_v5_ldlq.py
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- Derivado compatible 1: `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` (sin URL directa en la fuente)
- Derivado compatible 2: `Blackfrost-EAGLE3-V2` (sin URL directa en la fuente)
