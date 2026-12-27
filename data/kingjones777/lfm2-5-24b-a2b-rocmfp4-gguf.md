# kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF

## Resumen

LFM2.5-24B-A2B-ROCmFP4-GGUF es una cuantizacion a 4 bits del modelo base LiquidAI/LFM2.5-24B-A2B, publicada por el usuario kingjones777. El modelo base es un mixture-of-experts (MoE) de Liquid AI con 24 mil millones de parametros totales y unos 2 mil millones activos por token, disenado para generacion de texto y uso conversacional. Esta version concreta esta empaquetada en formato GGUF y optimizada para GPUs AMD, en particular el chip Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de 24B en hardware AMD de consumo mediante un formato de cuantizacion propio del ecosistema ROCm denominado ROCmFP4, que no es compatible con las etiquetas estandar de Hugging Face. El repositorio ocupa 13,6 GB y declara 783 descargas y 1 like a fecha de actualizacion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida con 40 capas (30 double-gated short-convolution + 10 grouped-query attention), 64 expertos top-4 |
| Parametros totales | 23.971.587.712 (aprox. 24B) |
| Parametros activos | No disponible explicitamente; el nombre A2B sugiere aprox. 2B activos |
| Longitud de contexto | 131K tokens nativos (contexto nativo del base); la receta de despliegue usa 32K |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, escalas dobles por 32 pesos), Q6_K en embeddings, FP32 en routers, normas y escalas |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (other), enlace a https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE |
| Formato de pesos | GGUF (llama.cpp, ROCm) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B presenta una arquitectura MoE con 64 expertos y enrutamiento top-4, combinando 30 capas de convolucion corta con doble compuerta (double-gated short-convolution) y 10 capas de atencion grouped-query (GQA), mas 2 capas densas iniciales. El tamano oculto es de 2048, el vocabulario de 128K con embeddings enlazados (tied embeddings) y no incluye cabecera MTP (multi-token prediction). El archivo cuantizado mantiene los routers, normas, `exp_probs_b` y el estado de la convolucion corta en FP32, mientras que expertos, proyecciones de atencion, convolucion corta y capas feed-forward densas se almacenan en ROCmFP4 (4,5 bits por peso). La embedding de tokens, que tambien actua como cabecera de salida enlazada, se mantiene en Q6_K (0,21 GB). El resultado son 428 tensores y un peso medio de 4,53 bits por peso.

La cuantizacion se genero a partir del archivo Q4_0 QAD (quantization-aware) del fabricante, no desde BF16. Este detalle es relevante porque, segun la model card, aplicar la misma receta LEAN sobre BF16 produce una perplejidad de 16,0320 (1,044 veces la del fichero Q4_K_M estandar), mientras que hacerlo sobre el QAD da 14,2330 (0,927 veces). No se proporciona informacion sobre datos de entrenamiento, composicion del dataset ni si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: la model card muestra mediciones especificas de "Code generation" y solicitudes de codigo cortas.
- Soporte de tool calling: se reportan resultados de 7/7 llamadas correctas con `tool_choice` required y 6/7 con auto.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se declara soporte de vision, audio ni cabecera MTP.
- No se declara modo thinking ni etiquetas think.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente de codigo en local sobre GPU AMD: el modelo puede integrarse en un servidor `superroc serve` o llama.cpp para completar codigo corto, con una generacion medida de 101,8 tok/s en Strix Halo, lo que lo hace adecuado para autocompletado interactivo en entornos de desarrollo sin GPU NVIDIA.
- Atencion al cliente automatizada con contexto largo: dispone de 131K tokens nativos, aunque la receta de despliegue sugerida usa 32K; esto permite gestionar conversaciones multi-turno extensas y documentos de referencia largos.
- Agente con llamadas a herramientas: los resultados 7/7 y 6/7 en tool calling indican fiabilidad razonable para flujos de agente de un solo paso con seleccion de herramienta obligatoria o automatica.
- Procesamiento de prompts extensos en estacion local: la velocidad de preprocesamiento de 3.976 tok/s en prompts de 14K-20K permite ingerir documentos largos en pocos segundos y luego responder con el contexto cargado.
- Prototipado de aplicaciones sobre Ryzen AI Max+ 395: el repositorio esta etiquetado especificamente para gfx1151, Ryzen AI Max+ 395 y Radeon 8060S, siendo una opcion directa para desarrolladores que quieran evaluar modelos MoE de 24B en un portatil o mini-PC Strix Halo.
- Investigacion de cuantizacion ROCm: la model card documenta metricas de perplejidad y comparativas de recetas (LEAN desde BF16 vs LEAN desde QAD), por lo que el archivo sirve como referencia reproducible para estudiar el impacto de ROCmFP4 frente a Q4_K_M.
- Despliegue con memoria unificada en GPUs AMD de menor memoria: la model card indica que una preview para RDNA 3, RDNA 3.5 y RDNA 4 permite descargar capas a memoria de sistema a menor velocidad, lo que permite usar el modelo en GPUs con menos VRAM que la requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si proporciona metricas de perplejidad y de rendimiento de inferencia:

| Medicion | Resultado |
|---|---|
| Perplejidad wikitext-2 (contexto 512, 320 chunks), este fichero LEAN desde QAD | 14,2330 (0,927 veces stock) |
| Perplejidad vendor QAD-Q4_0 | 13,9774 (0,910 veces stock) |
| Perplejidad stock Q4_K_M | 15,3536 (1,000) |
| Perplejidad LEAN desde BF16 | 16,0320 (1,044 veces stock) |
| Perplejidad en Super ROC (decode / batched prefill) | 14,5655 / 14,5154 |
| Perplejidad en llama.cpp ROCmFPX (mismo fichero) | 14,5560 |
| Prompt processing, 1518 tokens (Super ROC) | 2.459,2 tok/s |
| Generacion tras prompt (hasta 256 tokens) | 97,8 tok/s |
| Generacion de codigo (6 prompts, media) | 101,8 tok/s (rango 101,7-101,8) |
| Prompt processing con Super Roc 0.26.6 en 14.758-20.803 tokens | 3.976 tok/s |
| Generacion con Super Roc 0.26.6 en codigo corto | 99,5 tok/s |
| Comparativa Super Roc vs llama.cpp ROCm (prompt ~2K) | 3.992 vs 1.914 tok/s (2,1x) |
| Comparativa Super Roc vs llama.cpp ROCm (prompt ~16K) | 3.740 vs 1.725 tok/s (2,2x) |
| Generacion a 16K contexto | 86,1 tok/s llama.cpp vs 79,7 Super ROC |
| Tool calls correctos (required / auto) | 7/7 / 6/7 |

## Requisitos de hardware

- Tamano del fichero: 13.578.191.040 bytes (13,57 GB), 4,53 bits por peso medio.
- Memoria recomendada: Strix Halo con 128 GB de memoria unificada es el entorno medido (Ryzen AI Max+ 395, Radeon 8060S, gfx1151, ROCm 7.13.0). No se publican requisitos minimos de VRAM para otras GPUs.
- GPU recomendadas: gfx1151 (Strix Halo / Ryzen AI Max+ 395 / Radeon 8060S) es el objetivo principal; hay una preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otra RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la release AMD Preview 1 de Super Roc.
- En GPUs con menos memoria que el modelo, se pueden mantener capas en memoria de sistema a menor velocidad.
- Opciones de despliegue: Super Roc (comando `superroc serve`) y llama.cpp con build ROCmFPX. El repositorio es GGUF compatible con llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver la seccion de benchmarks. En Strix Halo, prompt processing de 2.459 tok/s (1,5K tokens) hasta 3.976 tok/s (14K-20K tokens) y generacion entre 97,8 y 101,8 tok/s.
- Commando de ejemplo: `GPU_MAX_HW_QUEUES=2 superroc serve --host 127.0.0.1 --port 8080 llm -m /path/to/LFM2.5-24B-A2B-Q4_0_ROCMFP4_LEAN.gguf --served-model-name lfm2.5 --context 32768`.
- Nota sobre drafter: el modelo no incluye cabecera MTP y los drafters DSpark se ejecutan exactos pero a la mitad de velocidad, por lo que la recomendacion es servir sin drafter. No se midio drafter DSpark para el modelo de 24B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-ROCmFP4-GGUF (este) | ~24B, ~2B activos | 131K nativos | GGUF ROCmFP4 | lfm1.0 | Optimizado para AMD gfx1151 |
| LiquidAI/LFM2.5-24B-A2B (base) | ~24B, ~2B activos | 131K nativos | safetensors/BF16 (no confirmado en esta ficha) | lfm1.0 | Modelo original de Liquid AI; referencia de calidad |
| Vendor QAD-Q4_0 de LFM2.5-24B-A2B | ~24B | 131K | GGUF Q4_0 QAD | lfm1.0 | Perplejidad 13,9774; mejor calidad que este fichero pero no ROCmFP4 |
| Stock Q4_K_M de LFM2.5-24B-A2B | ~24B | 131K | GGUF Q4_K_M | lfm1.0 | Perplejidad 15,3536; linea base de comparacion |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ROCmFP4 es un formato propio de Super Roc/ROCm y no lo reconocen las herramientas estandar de Hugging Face; la propia etiqueta del repositorio puede mostrar un numero de bits distinto al real (4,53 bits por peso medidos del fichero).
- La calidad es ligeramente inferior a la del QAD-Q4_0 del fabricante (perplejidad 14,2330 frente a 13,9774), aunque mejor que Q4_K_M (15,3536). Es un compromiso entre rendimiento y fidelidad.
- Las velocidades publicadas estan medidas en configuracion especifica: un prompt a la vez, temperatura 0, cache de prompt cold y sin drafter. No representan necesariamente cargas concurrentes.
- En contexto largo (16K) llama.cpp es mas rapido en generacion que Super ROC (86,1 vs 79,7 tok/s); Super ROC solo es mas rapido en procesamiento de prompt.
- No hay velocidades publicadas para GPUs RDNA 3, RDNA 3.5 o RDNA 4; la model card pide a los usuarios reportar que funciona en el issue #4 de Super Roc.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni datos de entrenamiento en la informacion proporcionada.
- Licencia lfm1.0 (other): no se detallan en esta ficha las condiciones para uso comercial; deben revisarse en el enlace de licencia antes de production.
- El modelo no incluye MTP ni drafter medido para 24B; usar speculative decoding DSpark reduce la velocidad a la mitad.
- Los parametros activos no se indican de forma explicita; "A2B" sugiere aproximadamente 2B activos, dato no confirmado en la documentacion.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF)
- [Modelo base LiquidAI/LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- [Licencia lfm1.0](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE)
- [Repositorio Super Roc](https://github.com/kingjones30/superroc)
- [Release AMD Preview 1 de Super Roc](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1)
- [Issue #4 de Super Roc (reportes de GPUs AMD)](https://github.com/kingjones30/superroc/issues/4)
