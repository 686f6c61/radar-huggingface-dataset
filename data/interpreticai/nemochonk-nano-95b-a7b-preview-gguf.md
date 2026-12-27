# InterpreticAI/NemoChonk-Nano-95B-A7B-Preview-gguf

## Resumen

NemoChonk-Nano-95B-A7B-Preview-gguf es una cuantizacion GGUF de 2,125 bits del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, distribuida por InterpreticAI. El ancho de bits reducido se aplica a los pesos de los expertos enrutados, lo que permite comprimir el modelo original de 95.192.439.439 parametros totales hasta un fichero de 31,73 GiB (version Standard) o 27,52 GiB (version Compact), frente al tamanado del modelo en precision completa.

Con cerca de 95.000 millones de parametros totales y unos 7.000 millones activos (indicados por el sufijo A7B), el modelo sigue una arquitectura de mezcla de expertos (MoE) orientada a generacion de texto y conversacion. La cuantizacion agresiva busca hacer viable la inferencia local en GPU de consumo o estaciones de trabajo, manteniendo una precision media casi identica a la del modelo original: 74,38 % frente a 74,41 % en un agregado de 12 benchmarks, una diferencia de -0,03 puntos porcentuales.

Es relevante ahora porque demuestra que la compresion extrema de los pesos enrutados de un MoE de esta escala puede preservar capacidades de razonamiento, codigo y conocimiento general, a cambio de requerir un parche especifico de llama.cpp y una compilacion personalizada para CUDA o ROCm/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, backbone transformer no especificado en detalle |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aprox. 7.000 millones (segun sufijo A7B) |
| Longitud de contexto | No disponible (ejemplo de ejecucion con -c 8192) |
| Tipos de cuantizacion | GGUF de 2,125 bits en expertos enrutados; versiones Standard y Compact |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base, no disponible aqui) |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones activos segun el identificador A7B. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la profundidad, la dimension oculta ni la estrategia de enrutamiento. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview; esta publicacion es una cuantizacion de dicho base con relaion base_model_relation: quantized.

La innovacion principal de esta distribucion es la cuantizacion a 2,125 bits aplicada de forma selectiva a los pesos de los expertos enrutados. El proceso de entrenamiento original, el numero de tokens vistos, la composicion del dataset y si se uso RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se detalla la tecnica de cuantizacion (p. ej. cuantizacion ponderada o de nivel bajo) mas alla del ancho de bits declarado.

## Capacidades

- Generacion de texto y mantencion de conversaciones (pipeline_tag: text-generation y tag conversational).
- Razonamiento y resolucion de problemas: el modelo evalua con 96,06 % en GSM8K y 78,79 % en GPQA Diamond en la version cuantizada.
- Generacion de codigo: 96,95 % en HumanEval en la version cuantizada.
- Conocimiento general y dominio legal: 86,20 % en MMLU, 85,33 % en MMLU-Law y 81,25 % en LegalBench con la cuantizacion.
- Razonamiento sobre grafos y recorridos: 62,50 % en GraphWalks BFS.
- Capacidad multimodal declarada solo en el modelo base: la ficha indica que el fichero de vision usado para MMMU-Pro no esta incluido en esta distribucion.
- Modo razonamiento: el script de ejecucion recomienda --reasoning-format auto con la plantilla mistralai-NemoChonk.jinja; no se detalla el esquema exacto.
- Seguimiento de instrucciones: 81,00 % en IFEval en la version cuantizada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidad multilingue: no disponible.

## Casos de uso

- Asistencia legal automatizada: con 85,33 % en MMLU-Law y 81,25 % en LegalBench, el modelo permite clasificar consultas legales y redactar resumenes de contratos; la cuantizacion a 2,125 bits reduce el coste de despliegue frente a la version completa.
- Generacion y revision de codigo en pipelines de desarrollo: HumanEval de 96,95 % lo hace adecuado para autocompletar, generar tests y proponer refactorizaciones en entornos locales con GPU de un solo nodo.
- Razonamiento matematico asistido: GSM8K de 96,06 % permite construir tutores o validadores que resuelven problemas paso a paso, integrables en aplicaciones de escritorio con llama-server.
- Analisis de documentos largos: LongBench v2 de 52,08 % (identico al modelo original) lo hace util para resumenes y preguntas sobre documentacion extralarga en casos donde no se requiere precision extrema.
- Investigacion sobre cuantizacion de MoE: los 12 benchmarks comparados permiten usar esta distribucion como referencia reproducible para estudiar la degradacion a 2,125 bits frente a la version original con vLLM.
- Evaluacion local de capacidades de razonamiento en estaciones de trabajo: con 31,73 GiB (Standard) o 27,52 GiB (Compact), se puede ejecutar en un servidor con GPU profesional (p. ej. A100/H100 de 80 GB) o en configuraciones multi-GPU para comparar con el modelo completo.
- Despliegue de chat conversacional privado: el comando de llama-server con plantilla mistralai-NemoChonk.jinja permite servir un endpoint compatible con OpenAI en local sin enviar datos a terceros.

## Benchmarks y rendimiento

La model card proporciona una comparativa de 12 benchmarks entre la cuantizacion a 2,125 bits (ejecutada con llama.cpp) y el modelo original (ejecutado con vLLM). Cada benchmark cuenta igual en la media.

| Benchmark | Items | 2.125-bit GGUF | Original | Diferencia (pp) |
|---|---:|---:|---:|---:|
| MMMU-Pro | 100 | 74,00 % | 77,00 % | -3,00 |
| AA-Omniscience | 100 | 24,00 % | 13,00 % | +11,00 |
| GSM8K | 1.319 | 96,06 % | 97,27 % | -1,21 |
| MMLU | 500 | 86,20 % | 87,40 % | -1,20 |
| CTI-MCQ | 500 | 74,40 % | 76,40 % | -2,00 |
| GPQA Diamond | 198 | 78,79 % | 84,85 % | -6,06 |
| MMLU-Law | 150 | 85,33 % | 83,33 % | +2,00 |
| LegalBench | 160 | 81,25 % | 76,88 % | +4,37 |
| HumanEval | 164 | 96,95 % | 98,17 % | -1,22 |
| IFEval | 100 | 81,00 % | 79,00 % | +2,00 |
| LongBench v2 | 48 | 52,08 % | 52,08 % | 0,00 |
| GraphWalks BFS | 40 | 62,50 % | 67,50 % | -5,00 |
| Media (12 tareas) | 3.379 | 74,38 % | 74,41 % | -0,03 |

Los unicos datos disponibles son los de esta tabla. No se reportan resultados de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: el fichero Standard ocupa 31,73 GiB y el Compact 27,52 GiB; a estos hay que sumar el estado KV y el overhead de llama.cpp (el ejemplo usa -ctk q8_0 -ctv q8_0 y contexto de 8192 tokens).
- GPU recomendadas: el procedimiento de compilacion solo cubre CUDA y ROCm/HIP; no se enumeran modelos concretos. Una A100 o H100 de 80 GB permiten cargar el fichero completo en una sola GPU con margen para la cache KV. Para el fichero de 31,73 GiB en GPU de consumo se requiere reparto entre varias tarjetas o, como minimo, una tarjeta con 48 GB o mas.
- Cabe en GPU de consumo: no con una unica RTX 4090 (24 GB). En el caso de la version Compact (27,52 GiB), sigue sin caber integramente en 24 GB, salvo que se use reparto con CPU (--n-gpu-layers ajustado).
- Opciones de despliegue: llama.cpp compilado con un parche propio (llama-server); no se menciona soporte en vLLM, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles. El ejemplo de arranque usa -ngl 999 -fa on -c 8192 -np 1, lo que sugiere ejecucion single-session con flash attention y contexto de 8192.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados con datos en la informacion proporcionada, salvo el propio modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview), frente al cual se observa la comparativa de la seccion anterior.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---:|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.192.439.439 | Aprox. 7.000 M | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors (presumible; no disponible) |
| NemoChonk-Nano-95B-A7B-Preview-gguf (Standard) | 95.192.439.439 (cuantizados) | Aprox. 7.000 M | No disponible | mistral-5-ecosystem-open-weight-license | GGUF 31,73 GiB |
| NemoChonk-Nano-95B-A7B-Preview-gguf (Compact) | 95.192.439.439 (cuantizados) | Aprox. 7.000 M | No disponible | mistral-5-ecosystem-open-weight-license | GGUF 27,52 GiB |

## Limitaciones y advertencias

- La cuantizacion a 2,125 bits degrada especialmente GPQA Diamond (-6,06 pp) y GraphWalks BFS (-5,00 pp); no es adecuada para tareas que requieran maxima precision en razonamiento cientifico o recorridos de grafos.
- El fichero de vision no esta incluido: las capacidades multimodales del modelo base no estan disponibles en esta distribucion.
- Requiere un parche especifico de llama.cpp sobre la revision 53e4a1aa6f88a40e9046d23f43b28e9d6c32b8ee; las versiones estandar no cargan este formato, lo que complica el mantenimiento y las actualizaciones.
- Licencia "mistral-5-ecosystem-open-weight-license" con campo license: other; es necesario revisar los terminos del enlace de licencia antes de cualquier uso comercial.
- No se declaran idiomas soportados; la capacidad multilingue real no puede verificarse con la informacion disponible.
- Riesgo de alucinacion no cuantificado en la ficha; el modelo obtiene 24,00 % en AA-Omniscience, lo que indica limitaciones en conocimiento factual amplio.
- El contexto maximo no esta especificado; el ejemplo usa 8192 tokens, que no debe asumirse como limite maximo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/NemoChonk-Nano-95B-A7B-Preview-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0559a4da5683056bcc5547f0a2a18/LICENSE.md
- Revision de llama.cpp referenciada por el autor: https://github.com/ggml-org/llama.cpp/commit/53e4a1aa6f88a40e9046d23f43b28e9d6c32b8ee
- Sitio del autor: https://interpretic.ai
- Fichero de parche y GGUF: referenciados en la model card (llama.cpp.patch, NemoChonk-Nano-95B-A7B-Preview-Standard.gguf, NemoChonk-Nano-95B-A7B-Preview-Compact.gguf)
