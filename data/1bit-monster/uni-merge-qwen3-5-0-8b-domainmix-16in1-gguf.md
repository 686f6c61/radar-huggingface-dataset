# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF es la conversion a formato GGUF del checkpoint Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 de inclusionAI, publicada por 1bit-MONSTER el 25 de diciembre de 2026. El modelo base es un modelo denso de 0,8B de parametros derivado de Qwen/Qwen3.5-0.8B, obtenido mediante la fusion de dieciseis checkpoints comunitarios Apache-2.0 (10 generales y 6 verticales, entre modelos de lenguaje y modelos multimodales) con la tecnica ModuleFit de ajuste jerarquico de activaciones en FP64.

Esta version GGUF elimina la torre de vision multimodal del modelo original y conserva el bloque MTP (multi-token prediction) base, resultando en un artefacto de solo texto apto para inferencia local. El autor publica dos cuantizaciones: Q8_0 (794,98 MiB), que cumple su criterio de calidad del 95 % de coincidencia top-1 frente a la referencia F32 con un 98,382 ± 0,279 %, y Q4_K_M (521,96 MiB), que no alcanza dicho umbral (87,402 ± 0,735 %) y se distribuye con una advertencia explicita.

Su relevancia radica en que ofrece un modelo de arquitectura hibrida (atencion lineal gated delta-net + atencion completa) con 262.144 tokens de contexto en un tamano inferior a 1 GB, desplegable en CPU o en hardware de consumo como el AMD Strix Halo (Ryzen AI MAX+ 395), con licencia Apache-2.0 y trazabilidad completa de conversion y mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen35), hibrida: 18 capas de atencion lineal gated delta-net + 6 capas de atencion completa; 24 capas, hidden 1024, 8 cabeceras de atencion, 2 cabeceras KV, 16 cabeceras key/value de atencion lineal |
| Parametros totales | 772.845.888 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (cuantizacion maxima anunciada) y GGUF Q4_K_M (con advertencia por debajo del 95 % de calidad) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde safetensors BF16 del autor original; sin archivo mmproj ni MTP separado) |
| Vocabulario | 248.320 tokens |
| Tamano de archivos | Q8_0: 833.594.240 B (794,98 MiB); Q4_K_M: 547.312.512 B (521,96 MiB) |
| Repositorio | 1.4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 24 capas que combina 18 capas de atencion lineal con convolucion delta-net con puerta (gated delta-net) y 6 capas de atencion completa, con dimension oculta de 1024, 8 cabeceras de atencion y 2 cabeceras KV, mas 16 cabeceras key/value en las capas de atencion lineal. El vocabulario, la plantilla, la configuracion y el tokenizador son identicos byte a byte a los de Qwen/Qwen3.5-0.8B en la revision de origen. Esta distribucion mayoritaria de atencion lineal explica la ventana de contexto de 262.144 tokens con un coste de memoria gestionable para un modelo de 0,77B de parametros.

El checkpoint original de inclusionAI se genero fusionando dieciseis modelos comunitarios Apache-2.0 sobre la base Qwen/Qwen3.5-0.8B (10 generales y 6 verticales, abarcando tanto LLM como MLLM) mediante ModuleFit, una tecnica de ajuste jerarquico de activaciones en precision FP64. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La conversion a GGUF la realizo 1bit-MONSTER con `convert_hf_to_gguf.py` de llama.cpp (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`) y posterior `llama-quantize`; esta version es solo texto y excluye la torre de vision del modelo multimodal original.

## Capacidades

- Generacion de texto conversacional en un formato compatible con plantilla Qwen3.5 y pipeline `text-generation`.
- Razonamiento multi-paso de caracter general, heredado de la base Qwen3.5-0.8B y de la fusion de 10 checkpoints generales.
- Soporte de tool calling / function calling: la model card documenta una prueba de humo satisfactoria en una ruta local Loom (llamada `get_weather` correcta).
- Capacidades verticales especificas aportadas por los 6 checkpoints verticales fusionados: el autor no detalla cuales son, por lo que se indica no disponible el desglose.
- Modo thinking (etiquetas think): la ruta local se evaluo con thinking desactivado, lo que indica que la plantilla admite control del modo de razonamiento.
- El bloque MTP (multi-token prediction) esta presente en los pesos GGUF.
- No incluye capacidades de vision: la torre multimodal fue excluida en la conversion.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes locales en portatiles o mini-PC con CPU: con 522-795 MiB de pesos en Q4_K_M o Q8_0 el modelo se ejecuta integramente en CPU con `llama-server`, adecuado para chat privado sin GPU dedicada.
- Despliegue en AMD Strix Halo (Ryzen AI MAX+ 395): el autor publica una guia especifica para ejecutar el modelo en la Radeon 8060S y la NPU XDNA 2 con su motor 1bit, con una ruta de inferencia verificada.
- Agentes ligeros con tool calling en entornos de borde: el soporte documentado de llamada a funciones permite integrar el modelo en flujos que obtengan datos externos (meteorologia, consultas API) con un presupuesto de memoria inferior a 1 GB.
- Enrutado y clasificacion de prompts en pipelines RAG locales: los 262.144 tokens de contexto permiten procesar documentos largos para resumir, clasificar o extraer informacion sin dividir el contexto.
- Prototipado rapido de aplicaciones conversacionales de formato JSON estructurado: al ser compatible con endpoints (`endpoints_compatible`) y con `llama-server`, encaja en servidores locales tipo OpenAI API para desarrollo.
- Evaluacion e investigacion sobre fusion de modelos: el repositorio documenta hashes SHA-256, commits fijados de conversion y mediciones reproducibles de KL-divergence, util para estudiar el impacto de la cuantizacion en una fusion de 16 checkpoints.
- Educacion y demos en entornos restringidos: el tamano reducido y la licencia Apache-2.0 permiten distribuir el modelo con material docente o demos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de fidelidad de cuantizacion frente a la referencia F32 del mismo checkpoint, evaluadas con `llama-perplexity --kl-divergence` (CPU, 4 hilos, llama.cpp commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`), corpus wikitext-2, 8 fragmentos de 512 tokens (2.040 tokens evaluados):

| Archivo | Tamano (B) | Coincidencia top-1 vs F32 | Peor fragmento | Veredicto |
|---|---:|---|---:|---|
| Q8_0 | 833.594.240 | 98,382 ± 0,279 % | 98,039 % | PASS — cuantizacion maxima anunciada |
| Q4_K_M | 547.312.512 | 87,402 ± 0,735 % | 87,059 % | FAIL — por debajo del 95 % |
| BF16 (referencia) | 1.557.664.640 | 99,412 ± 0,169 % | 99,328 % | Por debajo del criterio interno del 99,5 % del conversor, muy por encima del 95 % |

Ruta local Loom (no subida a este repositorio), sobre copia Q4_K_M con layout dividido, 24 prompts x 24 tokens, greedy, thinking desactivado, frente a la ruta HRX llama.cpp del motor 1bit: coincidencia top-1 por posicion 87,990 % (359/408), por debajo del 95 % de referencia; posicion 0: 23/24; prompts identicos: 21/24; texto 8x64: 7/8. La prueba de humo de tool calling paso.

## Requisitos de hardware

- Inferencia en CPU: viable con Q4_K_M (522 MiB) y Q8_0 (795 MiB) en cualquier CPU x86 o ARM con suficiente RAM para el contexto elegido; el autor midio con 4 hilos en CPU.
- GPU de consumo: el modelo cabe en cualquier GPU con 1-2 GB de VRAM libre (por ejemplo, GTX 1660, RTX 3060, RTX 4090); con KV cache para 262.144 tokens la VRAM crecera, pero la mayoria de las 24 capas usan atencion lineal, cuyos estados crecen mucho menos que en atencion completa.
- AMD Strix Halo: soportado mediante el motor 1bit (`1bit serve -m ... --device hrx`) y la guia publicada para Ryzen AI MAX+ 395.
- Despliegue: `llama.cpp` (`llama-server -m ... -c 4096`), el motor 1bit (compatible, Apache-2.0 en GitHub), y cualquier cargador GGUF; la libreria declarada en el Hub es transformers (para el checkpoint origiario, no para el GGUF).
- Latencia y throughput: no disponibles (el autor no publica tokens/s).
- Nota: la ruta Loom local no se anuncia para este checkpoint porque quedo por debajo del 95 % de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF (este) | 772,8 M | 262.144 | GGUF, Apache-2.0 | Fusion de 16 checkpoints; Q8_0 con 98,4 % de coincidencia top-1 vs F32 |
| Qwen/Qwen3.5-0.8B (base original) | ~0,8B | 262.144 (segun el checkpoint fuente) | safetensors, Apache-2.0 | Modelo base sin fusion; referencia de arquitectura |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 772,8 M | 262.144 | safetensors BF16, Apache-2.0 | Version multimodal completa con torre de vision, 1,75 GB de safetensors |
| Alternativas de ~0,8B de otros fabricantes | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M queda por debajo del criterio de calidad del autor: 87,402 ± 0,735 % de coincidencia top-1 frente a F32 (umbral 95 %). Para uso en el que la fidelidad al checkpoint importe, debe preferirse Q8_0.
- La ruta local Loom evaluada con Q4_K_M obtuvo 87,990 % de coincidencia top-1 y no se anuncia como soportada; solo la ruta HRX llama.cpp esta verificada.
- Este GGUF es solo texto: se excluyo la torre de vision del modelo original multifuncional, por lo que no admite entrada de imagenes.
- El repositorio original de safetensors pesa 1,75 GB y la referencia F32 3,10 GB; la cuantizacion supone una perdida de precision documentada y medible.
- Sesgos conocidos: no disponible; al ser una fusion de dieciseis checkpoints comunitarios el comportamiento puede variar entre dominios, pero no hay evaluaciones publicadas al respecto.
- Riesgo de alucinacion: inherente a los modelos de 0,8B de parametros en razonamiento y generacion abierta; no hay datos de evaluacion de hallucinations disponibles.
- Restricciones de licencia: Apache-2.0, pero sujeta a las licencias de los 16 checkpoints comunitarios fusionados, que el autor indica tambien como Apache-2.0; conviene conservar la atribucion a inclusionAI, Qwen y 1bit-MONSTER al redistribuir.
- La medicion de calidad se realizo sobre 2.040 tokens de wikitext-2, muestra limitada; las cifras de coincidencia top-1 tienen intervalos de confianza de ±0,279 % (Q8_0) y ±0,735 % (Q4_K_M).
- El modelo no declara idiomas soportados; no se garantiza comportamiento en castellano ni en idiomas distintos del ingles sin evaluacion previa.
- No hay paquete mmproj ni archivo MTP separado: el bloque MTP esta integrado en el GGUF y cualquier herramienta que espere artefactos separados debera adaptarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo base original de inclusionAI: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Perfil de inclusionAI: https://huggingface.co/inclusionAI
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Repositorio del conversor y motor llama.cpp: https://github.com/ggml-org/llama.cpp (commit de conversion `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`)
