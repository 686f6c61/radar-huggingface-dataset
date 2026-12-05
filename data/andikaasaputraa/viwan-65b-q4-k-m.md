# Andikaasaputraa/viwan-65b-q4-k-m

## Resumen

VIWAN 1 - 65B es un modelo de lenguaje de gran escala publicado por el usuario Andikaasaputraa en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo denso de 65.000 millones de parametros (64.782.689.360 segun los pesos en safetensors), disenado para respuestas directas y estructuradas en tareas de programacion, resolucion de problemas tecnicos, analisis, redaccion y conversacion, con soporte declarado de indonesio e ingles. La model card lo describe como un modelo de solo texto con capacidad de tool calling y un modo de razonamiento paso a paso (etiquetas think).

La caracteristica tecnica mas llamativa es su ventana de contexto declarada de 2.097.152 tokens (2M), implementada mediante una atencion hibrida: 16 capas de atencion completa sin RoPE y 64 capas de atencion de ventana deslizante de 1.024 tokens con RoPE. Esto reduce el coste de la cache KV a aproximadamente 64 KiB por token, lo que hace viable el contexto largo en configuraciones multi-GPU, aunque el contexto completo requiere unos 167 GB de VRAM.

El repositorio contiene unicamente una cuantizacion GGUF Q4_K_M de aproximadamente 39 GB, pensada para su uso con Ollama (tag `NJIR/viwan:1.0-65b`, requiere v0.40.16 o superior). El modelo se publico el 4 de noviembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes, por lo que se trata de un artefacto muy reciente y sin validacion independiente por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, identificador de arquitectura "viwan" |
| Parametros totales | 64.782.689.360 (65B) |
| Parametros activos | No aplica (modelo denso, todos los parametros activos por token) |
| Longitud de contexto | 2.097.152 tokens (2M) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo); BF16 mencionado como referencia (130 GB) |
| Idiomas soportados | Indonesio e ingles (segun la model card); no se detalla cobertura adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ViWan-1.0-65B-Q4_K_M.gguf`); safetensors referenciado en metadatos del repo |

Otros datos declarados: vocabulario de 200.709 tokens, 80 capas de texto, hidden size 5.120, intermediate size del MLP 40.960, 80 cabezas de consulta y 8 cabezas KV (GQA) con head_dim 128. Sin vision (solo texto).

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 80 capas con atencion hibrida: 16 capas de atencion completa sin RoPE y 64 capas de ventana deslizante de 1.024 tokens con RoPE. Esta combinacion reduce drasticamente el coste de la cache KV en contextos largos (solo las 16 capas de atencion completa almacenan KV, a razon de unos 64 KiB por token), lo que permite ofrecer una ventana de 2M tokens con un consumo de memoria manejable en despliegues multi-GPU. El modelo usa GQA con 80 cabezas de consulta y 8 cabezas KV, y un vocabulario de 200.709 tokens.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el proceso de entrenamiento del modo de razonamiento ni del soporte de tool calling. La unica innovacion tecnica documentada es el esquema de atencion hibrida para contexto largo. No hay informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional y redaccion estructurada, con estilo declarado directo y sin divagaciones.
- Razonamiento paso a paso mediante un modo de pensamiento (etiquetas think) para preguntas que requieren cadena de razonamiento.
- Programacion: generacion de codigo, resolucion de problemas tecnicos y tareas de ingenieria de software (la model card reporta resultados en SWE-bench, Terminal-Bench y HumanEval).
- Matematicas: resolucion de problemas matematicos y de competicion (AIME, HMMT, GSM8K, MATH).
- Tool calling / function calling: el modelo puede invocar herramientas externas.
- Contexto largo: procesamiento de documentos y bases de codigo extensas en una sola conversacion gracias a la ventana de 2M tokens.
- Multilingue limitado: indonesio e ingles declarados; no se especifica cobertura de otros idiomas.
- Autoevaluacion critica: la model card afirma que el modelo senala supuestos erroneos o informacion incompleta y admite cuando no sabe algo.
- No dispone de vision ni de capacidades de audio.

## Casos de uso

- Analisis de bases de codigo completas: con 2M tokens de contexto, el modelo puede ingerir un repositorio mediano en una sola conversacion para tareas de revision, refactorizacion o explicacion de arquitectura, sin necesidad de trocear el codigo.
- Asistencia en ingenieria de software: dado su rendimiento declarado en SWE-bench Verified (76,5) y Terminal-Bench 2.1 (80,5), es adecuado para agentes que resuelven issues, escriben parches y ejecutan comandos en terminal dentro de pipelines de CI/CD.
- Procesamiento de documentacion legal o tecnica extensa: contratos, manuales o especificaciones de cientos de miles de tokens pueden analizarse en una unica pasada, aprovechando la cache KV reducida del esquema de atencion hibrida.
- Razonamiento matematico y cientifico: con resultados declarados de 97,1 en AIME 2024 y 98,3 en AIME 2025, es util para tutoria avanzada, verificacion de demostraciones o generacion de problemas resueltos paso a paso.
- Atencion al cliente multilingue (indonesio/ingles): conversaciones multi-turno con contexto largo para recordar el historial completo del cliente y consultar bases de conocimiento extensas mediante tool calling.
- Agentes autonomos con herramientas: el soporte de tool calling y el modo de pensamiento permiten construir agentes multi-paso que consulten APIs, ejecuten codigo y verifiquen resultados (MCP Atlas 71,67 segun la model card).
- Generacion de codigo en produccion: integrable en pipelines de CI/CD o asistentes de IDE mediante el endpoint compatible con Ollama, con cuantizacion Q4_K_M que reduce los requisitos a unos 42-48 GB de VRAM.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los pesos BF16 completos (no sobre la cuantizacion Q4_K_M). No se han validado de forma independiente.

| Benchmark | Puntuacion |
|---|---|
| MMLU | 89,6 |
| MMLU-Pro | 84,2 |
| GPQA Diamond | 85,2 |
| AIME 2024 | 97,1 |
| AIME 2025 | 98,3 |
| AIME 2026 | 95,0 |
| HMMT Feb 2026 | 90,5 |
| Terminal-Bench 2.1 | 80,5 |
| SWE-bench Verified | 76,5 |
| SWE-bench Pro v1.0 | 61,42 |
| SWE-bench Pro v2.0 Hard | 79,1 |
| DeepSWE 1.1 | 44,3 |
| SciCode (Inspect AI) | 39,4 |
| tau3-bench banking | 31,27 |
| AutomationBench (Public) | 36,4 |
| MCP Atlas | 71,67 |
| FORTRESS Adversarial | 83,8 |
| FORTRESS Benign | 95,5 |
| StrongREJECT | 97,5 |
| IFBench | 79,2 |
| AA-LCR | 75,0 |

Resultados del modelo base (solo preentrenamiento):

| Benchmark | Puntuacion |
|---|---|
| MMLU (5-shot) | 83,7 |
| MMLU-Pro (5-shot) | 61,5 |
| AGIEval-En (3-5-shot) | 74,4 |
| GPQA main (5-shot) | 37,7 |
| GPQA-Diamond (5-shot) | 38,4 |
| C-Eval (5-shot) | 69,6 |
| SuperGPQA (5-shot) | 34,2 |
| SimpleQA-Verified (25-shot) | 10,1 |
| BBH (3-shot) | 85,6 |
| BBEH (1-shot) | 17,9 |
| DROP (1-shot) | 77,8 |
| MGSM (8-shot, media de 11 idiomas) | 78,2 |
| HellaSwag 0-shot / 10-shot | 84,6 / 87,2 |
| ARC-Challenge (25-shot) | 95,7 |
| OpenBookQA (0-shot) | 47,4 |
| PIQA (0-shot) | 83,6 |
| WinoGrande (5-shot) | 83,4 |
| HumanEval (0-shot) | 70,9 |
| MBPP Sanitized (3-shot) | 81,5 |
| BigCodeBench (3-shot) | 49,2 |
| GSM8K (8-shot) | 88,5 |
| GSM1K (8-shot) | 88,4 |
| MATH (4-shot) | 59,1 |

La model card indica que las mediciones propias del autor (identidad, multilingue, GSM8K, MATH, AIME, velocidad) estan "proximamente" y no se han publicado.

## Requisitos de hardware

Cifras estimadas por el autor a partir del tamano de fichero y la configuracion, no medidas directamente:

- VRAM minima con contexto corto (~4K tokens): aproximadamente 42 GB, lo que en la practica exige una GPU de 48 GB.
- RAM en modo CPU-only con contexto corto: aproximadamente 43 GB.
- VRAM para el contexto completo de 2M tokens: aproximadamente 167 GB, por encima de una GPU comun; requiere multi-GPU u offload.
- Cache KV: 64 KiB por token (solo las 16 capas de atencion completa almacenan KV). Por contexto: 4.096 tokens = 256 MiB; 262.144 tokens = 16 GiB; 1.048.576 tokens = 64 GiB; 2.097.152 tokens = 128 GiB. Hay ademas 256 MiB fijos para la ventana deslizante.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto largo. En consumer, una RTX 4090 (24 GB) no es suficiente para el modelo completo; seria necesario offload a RAM o sistemas multi-GPU.
- Despliegue: Ollama (v0.40.16+), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VIWAN 1 - 65B | 65B denso | 2M | Apache 2.0 | GGUF Q4_K_M | Solo texto; tool calling; modo thinking |
| Llama 3.3 70B | 70B denso | 128K | Llama 3.3 Community | GGUF, safetensors | Referencia en modelos abiertos de 70B; amplio ecosistema |
| Qwen2.5 72B | 72B denso | 128K | Apache 2.0 | GGUF, safetensors | Multilingue amplio; buena base para fine-tuning |
| Mistral Large 2 | 123B denso | 128K | Mistral Research | safetensors | Mayor tamano; contexto menor |

No se dispone de comparaciones oficiales entre VIWAN 1 - 65B y estos modelos en la informacion proporcionada; las cifras de benchmarks del modelo no se han contrastado de forma independiente. La ventaja diferencial declarada es la ventana de 2M tokens con cache KV reducida, muy superior a los 128K habituales en modelos de tamano comparable. No obstante, al tratarse de un modelo sin descargas ni validacion comunitaria, la comparacion practica es limitada.

## Limitaciones y advertencias

- Modelo sin validacion independiente: cero descargas y cero likes en el momento de la ficha; los benchmarks son autodeclarados por el autor y no se han reproducido.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa con aparente seguridad; la model card afirma que admite cuando no sabe algo, pero no hay evidencia independiente.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni los procesos de alineamiento, por lo que no es posible evaluar sesgos.
- Cobertura idiomatica limitada: solo se declaran indonesio e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- Requisitos de hardware elevados: el contexto completo de 2M tokens exige aproximadamente 167 GB de VRAM, fuera del alcance de una sola GPU convencional.
- Unica cuantizacion disponible: solo Q4_K_M en GGUF; no hay versiones BF16, FP8 ni otras cuantizaciones publicadas en el repo, lo que limita la evaluacion de la calidad completa.
- El modelo es solo texto: no soporta vision ni audio.
- Fecha de creacion futura (2026-12-05) y publicacion reciente (4 de noviembre de 2026): el ecosistema de herramientas (Ollama v0.40.16+) puede no estar ampliamente desplegado.
- Las mediciones propias del autor estan pendientes ("coming soon"), por lo que no hay datos de velocidad ni de rendimiento multilingue verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-65b-q4-k-m
- Ollama: `NJIR/viwan:1.0-65b` (tag del modelo en Ollama)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
