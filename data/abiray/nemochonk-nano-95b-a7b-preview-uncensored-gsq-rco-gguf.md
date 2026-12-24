# Abiray/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF publicada por Abiray sobre el modelo base ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO (Mistral 5 Nano Preview), un modelo de arquitectura Mixture-of-Experts de 95.192.439.439 parametros totales y aproximadamente 6,7B activos, con ventana de contexto de 1M tokens y capacidad multimodal (pipeline image-text-to-text). Sobre esa base, el autor aplica una edicion quirurgica de pesos ("abliteration") para eliminar el comportamiento de rechazo (refusal) sin usar LoRA, inspirandose en el proyecto OpenUncensored.

La relevancia de esta version concreta radica en el compromiso entre tamano y calidad: se ofrecen dos unicos ficheros GGUF, IQ3_XXS (37,21 GB, 3,00 bits por peso, recuperacion del 99,8% segun la evaluacion del modelo base) e IQ2_S (34,28 GB, 2,75 bits por peso, 98,7% de recuperacion), disenados para caber en GPUs de consumo de gama alta con offload casi completo y para ejecutarse en llama.cpp en un unico fichero. El proceso de abliteracion toca exactamente 72 de los 1.048 tensores densos residuales y deja intactos, bit a bit, los 56 tensores enrutados de expertos GSQ, con una divergencia media medida de 0,013 nats de KLD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 Nano Preview, Mixture-of-Experts (40 bloques) |
| Parametros totales | 95.192.439.439 (95.2B) |
| Parametros activos | 6.7B (segun la model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF IQ3_XXS (3.00 bpw) e IQ2_S (2.75 bpw), con los tensores editados en Q8_0; vision encoder mmproj en BF16/Q8_0 y borrador MTP en MXFP4 opcionales desde ISTA-DASLab |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`, enlace LICENSE.md) |
| Formato de pesos | GGUF (llama.cpp); repo de 80,2 GB con dos builds |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 40 bloques con 95,2B de parametros totales y 6,7B activos por token, que enpandare a una ventana de contexto de 1M tokens y se distribuye como modelo multimodal (texto e imagen). Los tags y la documentacion identifican la familia como Mistral 5 Nano Preview. La cuantizacion de origen proviene de ISTA-DASLab con el metodo GSQ-RCO (etiqueta `gsq`, `rco`), y la model card asocia el proyecto a dos referencias, arxiv:2604.18556 y arxiv:2605.00649; el contenido detallado de esos articulos no esta disponible en la informacion proporcionada. No se describen en la ficha los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion especifica de esta publicacion es la abliteracion integrada en pesos, sin LoRA: se aplica una base ortonormal de rechazo de rango 3 (procedente de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored v2, con direcciones `low` y `high` de refusa y eliminacion de la "sustitucion segura" al inicio de respuesta) sobre exactamente 72 de los 1.048 tensores densos residuales, en los bloques `blk.8..35`, que pasan a cuantizarse en Q8_0 nativo. El diseno anti-snapback deja intactos los 976 tensores restantes, incluidos los 56 tensores enrutados de expertos GSQ (14.336 expertos), verificados como identicos bit a bit mediante BLAKE2b. El autor reporta una divergencia media de 0,013 nats de KLD respecto a la base y compatibilidad directa con el mmproj de vision y el borrador MTP-MXFP4 de ISTA-DASLab para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables via `reasoning_effort` (`low`, `high` por defecto, `max`), gestionados con la plantilla de chat Jinja (`--jinja`). Si la plantilla requiere etiquetas think, el archivo las incluye y se activan por configuracion.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), requiriendo el `mmproj` de ISTA-DASLab (BF16 o Q8_0) como fichero adicional.
- Capacidades agente y de razonamiento multi-paso, evaluadas por la base en Terminal-Bench 2.1 y DeepSWE 1.1, segun la model card.
- Razonamiento matematico y de codigo evaluado en AIME25, GPQA-Diamond y LiveCodeBench v6.
- Multilingue en 12 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi.
- Decodificacion especulativa opcional mediante el borrador MTP-MXFP4 upstream, que se coloca junto al GGUF.
- Comportamiento sin rechazo ("uncensored"), con menos direcciones de refusal en el espacio residual; esto no elimina el riesgo de alucinacion ni el sesgo de los datos.

## Casos de uso

- Asistente local de programacion con contexto muy largo: con 1M de ventana puede cargar repositorios completos o largas pilas de errores y sostener conversaciones de depuracion; IQ3_XXS conserva el 99,8% de la recuperacion de la evaluacion base, segun el autor, lo que lo hace adecuado para tareas de codigo agente (Terminal-Bench, DeepSWE).
- Atencion al cliente automatizada en 12 idiomas: el soporte multilingue y la ventana de 1M permiten arrastrar el historial completo y documentacion de producto; requiere mitigaciones propias por el comportamiento sin censura.
- Analisis de documentos extensos y generacion de informes en un solo paso: contratos, expedientes o transcripciones de cientos de miles de tokens sin trocear ni resumir, reduciendo perdidas de informacion entre fragmentos.
- Procesamiento de imagenes con texto asociado (capturas, diagramas, pantallas) usando el mmproj oficial: extraccion estructurada de informacion de imagenes combinada con razonamiento textual.
- Investigacion sobre abliteracion y seguridad: el modelo sirve como objeto de estudio reproducible (rango 3, 72 tensores editados, KLD medido) para medir el efecto de eliminar direcciones de rechazo en un MoE de 95B.
- Servidor OpenAI-compatible local: llama-server expone el modelo como endpoint de chat completions para integrarse en pipelines internos o herramientas de agentes con `--jinja` y plantilla de chat.
- Escenarios creativos o de redaccion sin restricciones de refusal, con licencia open-weight de Mistral 5; siempre con revision humana en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card unicamente aporta dos cifras agregadas de la base ISTA-DASLab: recuperacion media sobre cinco benchmarks (AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1) de 99,8% para IQ3_XXS (85,69 de media) y 98,7% para IQ2_S (84,77 de media), frente a 85,88 de la base sin cuantizar; el autor situa el "escalon" de calidad en IQ2_XS (95,0%).

| Build | bpw | Recuperacion base | Media (5 benchmarks) | Tamano | KLD medio |
|---|---|---|---|---|---|
| IQ3_XXS | 3.00 | 99,8% | 85,69 | 37,21 GB | ~0,013 nats (declarado) |
| IQ2_S | 2.75 | 98,7% | 84,77 | 34,28 GB | no disponible |
| Base (referencia) | - | 100% | 85,88 | no disponible | 0 |

## Requisitos de hardware

- VRAM para IQ3_XXS: aproximadamente 35,58 GB en GPU con `-ngl 99`, mas 1,61 GB de embeddings que, segun el autor, permanecen en RAM del sistema.
- VRAM para IQ2_S: aproximadamente 32,65 GB en GPU con `-ngl 99`, mas 1,61 GB de embeddings en RAM.
- GPUs compatibles: A100 80GB, H100 80GB o multiples GPUs de 40-48 GB; en consumer cabe en RTX 4090/5090 solo si se reparte con offload parcial de capas a RAM o se usa IQ2_S por debajo de 32 GB sin los embeddings.
- Opciones de despliegue: llama.cpp (verificado en el commit 7c3a212, con soporte `mistral5`/`nemochonk`), `llama-cli` y `llama-server` (API OpenAI-compatible). No se mencionan otros runners compatibles en la ficha.
- Ajustes recomendados de muestreo: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, `--jinja`, `reasoning_effort` configurable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (este) | 95,2B total / 6,7B activo | 1M | mistral-5-ecosystem-open-weight-license | IQ3_XXS, IQ2_S (37,2 / 34,3 GB) | Abliterado rango 3, 72 tensores editados |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B total / 6,7B activo | 1M | misma licencia (base) | GGUF upstream, multiples quants | Version base con refusal intacto; media 85,88 en 5 benchmarks |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B total / 6,7B activo | 1M | no disponible | no detallado en la ficha | Fuente de la base de rechazo rango 3 usada aqui |
| Qwen3-235B-A22B | 235B / 22B activo | 128K (tipico) | Apache 2.0 (verificar) | disponible en comunidad | Mayor tamano y activos; contexto inferior; datos no verificados aqui |

## Limitaciones y advertencias

- Alucinaciones: el modelo base no las elimina y la abliteracion no modifica el sesgo factual; no hay evidencia en la informacion disponible sobre calibracion tras la edicion.
- Seguridad: al eliminar direcciones de rechazo, el modelo puede producir contenido danino, legalmente sensible o inseguro; es necesario aplicar filtros o revision humana en produccion.
- Cuantizacion agresiva: IQ2_S e IQ3_XXS pierden entre un 0,2% y un 1,3% de recuperacion y, segun el autor, IQ2_XS supone un escalon adicional; no se recomiendan para tareas de coding agente si se puede usar un build mayor.
- Licencia: `mistral-5-ecosystem-open-weight-license` (campo `license: other`); hay que revisar LICENSE.md para veredicto sobre uso comercial y redistribucion, cosa que no se detalla en la ficha.
- Compatibilidad: requiere una version reciente de llama.cpp con soporte `mistral5`/`nemochonk` (probado en el commit 7c3a212); otras herramientas (vLLM, TGI, Ollama) no se mencionan como soportadas para esta cuantizacion.
- Vision y decodificacion especulativa: dependen de ficheros externos (mmproj y MTP-MXFP4) del modelo base; sin ellos no funcionan.
- Contexto de 1M: usar toda la ventana con un MoE de 95B requiere memoria de KV grande y no se documentan resultados de calidad en ese extremo.
- Datos sin verificar: no hay benchmarks propios de este build abliterado, solo de la base ISA-DASLab; los metadatos de arxiv no se han consultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abiray/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GSQ-RCO-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Base de abliteracion (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Licencia: LICENSE.md en la carpeta del modelo (https://huggingface.co/Abiray/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GSQ-RCO-GGUF/blob/main/LICENSE.md)
- Referencias arXiv declaradas en los tags: arxiv:2604.18556 y arxiv:2605.00649 (contenido no consultado)
- llama.cpp (soporte verificado en el commit 7c3a212): https://github.com/ggml-org/llama.cpp
