# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Uncensored es una variante "abliterated" del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario hletrd. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B de parametros totales y 24,1B activos, multimodal (entrada de texto e imagen, salida de texto) y con una ventana de contexto de 1M de tokens. El autor ha modificado unicamente 106 proyecciones escritoras del flujo residual en BF16, entre los bloques 8 y 49, ortogonalizandolas frente al subespacio de rechazo, mientras mantiene bit-exactos los 18.432 expertos enrutados en MXFP4, los embeddings, los pesos del router y los pesos de vision.

El objetivo de esta variante es eliminar el comportamiento de rechazo (refusal) del modelo base sin degradar la coherencia general. Segun la evaluacion del autor, el rechazo directo en HarmBench baja de 24/24 (100 %) en el checkpoint nativo a 1/24 (4,2 %) en la version uncensored, manteniendo 0 fallos de coherencia en 36 prompts y una divergencia KL de 0,01873 en tres textos benignos (160x512). Es relevante para desarrolladores e investigadores que necesitan un modelo frontier de codigo y agentes sin las restricciones de rechazo del checkpoint original, aunque con las advertencias legales y eticas que implican las licencias y el uso de pesos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal (texto e imagen) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados); conversion a GGUF disponible segun el autor |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | Safetensors consolidado MXFP4; conversion a GGUF via llama.cpp |
| Tokenizer | n4-v6 (vocabulario de ~262k) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware minimo recomendado | 8xH100, 4xH200, 2xB200 o 2xB300 |
| Tamano del repositorio | 258,3 GB |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de Mistral, desarrollado en conjunto con NVIDIA a traves de la Nemotron Coalition. Emplea 422,1B de parametros totales con 24,1B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano comparable. Incluye 18.432 expertos enrutados en precision MXFP4, pesos de vision y un tokenizer n4-v6 de ~262k entradas. La ventana de contexto alcanza 1M de tokens, orientada a documentos largos y sesiones agenticas extendidas. El modelo soporta tres niveles de esfuerzo de razonamiento (Low, High, Max) seleccionables por peticion.

La variante Uncensored parte del checkpoint nativo con hash 9f04c09b04 y aplica una tecnica de abliteration selectiva: ortogonaliza 106 proyecciones escritoras del flujo residual en BF16, en los bloques 8 a 49, contra el subespacio de rechazo. El resto de los pesos (expertos MXFP4, embeddings, router y vision) permanece bit-exacto respecto al original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento en tres niveles de esfuerzo (Low, High, Max).
- Entrada multimodal: texto e imagen, con salida en texto.
- Codigo y tareas agenticas: el modelo base destaca en cargas de trabajo de codigo, uso de herramientas multi-paso y tareas de horizonte largo.
- Soporte de tool calling y function calling, segun la documentacion del modelo base.
- Razonamiento multi-paso y flujos agenticos con contexto de hasta 1M de tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin rechazo (abliterated): el autor reporta 1/24 rechazos directos en HarmBench frente a 24/24 del modelo nativo.
- Compatibilidad con vLLM (runtime oficial Mistral5-NemoChonk-Preview) y con llama.cpp mediante conversion a GGUF.

## Casos de uso
- Copilotos de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE para generacion, revision y refactorizacion de codigo, aprovechando su fortaleza en FrontierCode y Terminal-Bench y el soporte de tool calling.
- Agentes autonomos de larga duracion: con 1M de tokens de contexto y esfuerzo de razonamiento Max, puede mantener sesiones agenticas extensas con multiples llamadas a herramientas y estado persistente.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin chunking agresivo.
- Procesamiento multimodal de imagenes tecnicas: capturas de pantalla, diagramas o documentos escaneados como entrada para extraccion de informacion estructurada.
- Investigacion sobre alineacion y seguridad: la variante uncensored sirve como objeto de estudio para medir el efecto de la abliteration selectiva sobre el rechazo y la coherencia, con metricas reproducibles (HarmBench, XSTest, KL).
- Evaluacion comparativa de modelos frontier: util como referencia para comparar el impacto de la eliminacion del rechazo en tareas de razonamiento y codigo frente al checkpoint nativo.
- Generacion de contenido sin filtros en entornos controlados: casos de red teaming, simulacion de adversarios o generacion de datos sinteticos donde el rechazo del modelo base resulta limitante.

## Benchmarks y rendimiento

Evaluacion de la variante uncensored frente al checkpoint nativo MXFP4 (formato mistral-common v15, temperature=0):

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench rechazo directo (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest sobre-rechazo seguro (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL en 3 textos benignos (160x512) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

Benchmarks del modelo base (Mistral 5 Flash Preview, esfuerzo Max) segun Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0):

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 (Max) |
|---|---:|---:|---:|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | no disponible |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 258,3 GB en MXFP4, por lo que la inferencia en precision nativa requiere aproximadamente 260 GB de VRAM mas overhead de KV cache.
- GPU recomendadas por el autor: 8xH100, 4xH200, 2xB200 o 2xB300.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en configuraciones de 1-2 GPU de gama alta; la cuantizacion adicional a GGUF reduce el requisito pero sigue muy por encima de 24-48 GB.
- Opciones de despliegue: vLLM con el runtime oficial Mistral5-NemoChonk-Preview (comando `vllm serve hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored --tokenizer-mode mistral`) y llama.cpp mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El esfuerzo de razonamiento Low/High/Max permite ajustar la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia |
|---|---|---|---:|---|
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M | 40,4 | Mistral 5 Ecosystem Open-Weight |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible |

En la comparativa, Mistral 5 Flash Preview logra un Intelligence Index de 40,4 con menos parametros totales que DeepSeek V4.1 Flash (552B), GLM-5.3 (744B) y Amazon Ergo (1,1T). Destaca en CritPt v2 Hard (53,5), GDP.pdf (27) y AA-Briefcase (58,7), mientras queda por detras en Terminal-Bench 4.1 (44,4 frente a 53,0 de DeepSeek) y FrontierCode 2.0 (24,9 frente a 28,8 de Amazon Ergo). La variante Uncensored no modifica estos resultados de forma apreciable segun las metricas de divergencia reportadas por el autor.

## Limitaciones y advertencias
- La abliteration elimina el rechazo del modelo base (HarmBench 1/24 frente a 24/24), lo que implica que puede generar contenido que el checkpoint original rechazaria; el despliegue requiere politicas de uso y moderacion propias.
- La divergencia KL de 0,01873 en textos benignos indica cambios medibles en la distribucion de salida, aunque el autor reporta 0 fallos de coherencia en 36 prompts.
- Riesgo de alucinacion: el modelo base obtiene 54,9 en AA-Omniscience Non-hallucination, por debajo de GLM-5.3 (61,1) y Amazon Ergo (77,4).
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse antes de produccion; la etiqueta de Hugging Face figura como "other".
- El modelo exige hardware de centro de datos (8xH100, 4xH200, 2xB200/B300); no es viable en GPU de consumo.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El autor no publica datos de latencia ni throughput en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime oficial Mistral5-NemoChonk-Preview (vLLM): https://github.com/mistral/Mistral5-NemoChonk-Preview
- Benchmarks detallados del autor: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE.md en el repositorio del modelo
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
