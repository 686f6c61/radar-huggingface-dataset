# MediaAtlas/Qwen4-35B-A3B-Slovenian

## Resumen

Qwen4-35B-A3B-Slovenian es un ajuste fino del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token) desarrollado por MediaAtlas para mejorar el rendimiento en esloveno. El proceso combina un preentrenamiento continuado sobre textos eslovenos (Wikipedia eslovena y Wikipedia traducida automaticamente) seguido de un ajuste por instrucciones sobre un corpus limpio en cuanto a licencias, con 151.940 conversaciones y 206 millones de tokens.

El modelo conserva la arquitectura completa del original: atencion, capas Gated DeltaNet, 256 expertos, vision (imagenes y video), tabla n-gram y una capa MTP para decodificacion especulativa. Los pesos se publican fusionados en BF16 (un unico repositorio de 113,7 GB), sin adaptadores LoRA. Su relevancia radica en que mejora de forma medible el esloveno respecto al modelo base en tareas linguisticas (morfologia, NLI, evaluacion SLE) y en llamadas a herramientas, manteniendo la licencia Apache 2.0 y el soporte multimodal del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, Gated DeltaNet, 256 expertos, vision y capa MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 3B (segun la model card del autor) |
| Longitud de contexto | 32.768 tokens (configuracion de servido recomendada en la model card) |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | Esloveno (sl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~114 GB, modelo completo en un solo repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, que combina atencion clasica con capas Gated DeltaNet y un enrutador de 256 expertos. Incluye ademas un modulo de vision (`model.visual.*`) para imagenes y video, una tabla n-gram (Engram) con offload a CPU en vLLM, y una capa MTP (`mtp.*`) para decodificacion especulativa.

El entrenamiento se dividio en dos fases. La primera fue un preentrenamiento continuado en esloveno sobre Wikipedia eslovena, Wikipedia traducida automaticamente y datos de identidad, durante 1 epoca con documentos empaquetados en lineas de 2048 tokens sin cruzar fronteras de documento; se uso LoRA en BF16 (rango 256 en atencion y Gated DeltaNet, rango 16 en cada uno de los 256 expertos) que despues se fusiono en la base. La segunda fue un ajuste por instrucciones con 151.940 conversaciones (206 millones de tokens), conversaciones completas empaquetadas hasta 16.384 tokens, perdida solo en las respuestas del asistente y 1 epoca; las trayectorias agenticas largas (Nemotron, Toucan) se incluyeron integras sin recortes. Quedaron sin tocar las embeddings de tokens, la tabla n-gram, el enrutador de expertos, el indexador de atencion dispersa, la vision y la MTP, que son identicas bit a bit a la base.

## Capacidades

- Generacion de texto y razonamiento en esloveno e ingles, con modo de razonamiento controlable mediante el parametro `reasoning_effort` (`off` para respuestas directas).
- Comprension de imagenes y video mediante el modulo de vision heredado de la base (las pesos de vision no se reentrenaron en esloveno, pero las respuestas sobre imagenes se generan en esloveno).
- Llamada a herramientas y function calling con parser dedicado (`qwen4`) y soporte de auto tool choice en vLLM.
- Razonamiento agentico multi-paso, entrenado con trayectorias largas de Nemotron y Toucan.
- Morfologia eslovena: formacion de formas, reconocimiento, uso en oracion y correccion (Sloleks).
- Traduccion EN↔SL y clasificacion de inferencia natural (SI-NLI).
- Generacion de codigo y tareas de matematicas, heredadas del modelo base.
- Decodificacion especulativa integrada mediante la capa MTP (1,90 tokens aceptados de media con 2 tokens especulativos en texto esloveno).

## Casos de uso

- Atencion al cliente en esloveno: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, con `reasoning_effort` desactivado para respuestas rapidas y consistentes en registro formal.
- Generacion y revision de codigo en produccion: soporta function calling y se integra en pipelines de CI/CD mediante el servidor OpenAI-compatible de vLLM con `--enable-auto-tool-choice`.
- Agentes autonomos con herramientas MCP: entrenado especificamente con trayectorias agenticas reales y esquemas de function calling, con precision de seleccion de herramienta del 0,843 en el conjunto held-out del autor.
- Correccion morfologica y edicion de textos eslovenos: el modelo alcanza 0,703 en el benchmark Sloleks (frente a 0,213 de la base y 0,467 de Sraka v3), adecuado para herramientas de correccion gramatical.
- Traduccion automatica EN↔SL en documentos tecnicos o administrativos: el ajuste incluye tareas de traduccion en el corpus de instrucciones.
- Analisis de imagenes con descripcion en esloveno: el modulo de vision permite responder preguntas sobre imagenes y video en esloveno aunque la vision no se haya ajustado especificamente.
- Clasificacion de pares de oraciones (NLI) en esloveno: util para sistemas de verificacion de hechos y deteccion de contradicciones en corpus eslovenos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos congelados, con razonamiento desactivado y decodificacion codiciosa:

| Benchmark | Qwen4-35B-A3B | Qwen4-35B-A3B-Slovenian | Sraka v3 (27B) |
|---|---:|---:|---:|
| SLE loglik | 0,603 | 0,654 | 0,671 |
| SLE generativo | 0,796 | 0,842 | 0,874 |
| SI-NLI loglik | 0,748 | 0,759 | 0,848 |
| SI-NLI generativo (F1) | 0,794 | 0,796 | 0,838 |
| Seleccion de herramienta (held-out, n=1496) | 0,704 | 0,843 | 0,798 |
| Argumentos de herramienta (held-out, n=1496) | 0,481 | 0,594 | 0,566 |
| Sloleks (coincidencia estricta, n=300) | 0,213 | 0,703 | 0,467 |

En el conjunto completo con fuente apigen (n=2413), el modelo obtiene 0,821 en seleccion de herramienta y 0,651 en argumentos (base: 0,700 / 0,549; Sraka v3: 0,745 / 0,588). El propio autor senala que el modelo es peor que Sraka v3 en comprension de texto (SLE) y razonamiento (SI-NLI), y mejor en llamadas a herramientas y morfologia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en BF16; con el modulo de vision cargado se recomienda al menos 1 GPU de 80 GB (A100/H100) o 2 GPU de 48 GB. La opcion `--language-model-only` elimina la vision y reduce el consumo.
- Memoria del sistema: vLLM mantiene la tabla n-gram en RAM del host (Engram CPU offload); el autor reporta ~70 GB de memoria compartida necesarios.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 40-48 GB. No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantizacion, y no se documentan versiones cuantizadas.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`, `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 256`, parser `qwen4` para tool calling y reasoning, y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'` para activar MTP. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; con MTP activado, el autor reporta una longitud media de aceptacion de 1,90 tokens (aceptacion por posicion de 0,57 y 0,33) sobre texto esloveno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SLE generativo | Tool calling (seleccion) | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B-Slovenian | 35B MoE (3B activos) | 32.768 | 0,842 | 0,843 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | 0,796 | 0,704 | Apache 2.0 |
| Sraka v3 | 27B | no disponible | 0,874 | 0,798 | no disponible |

El ajuste esloveno supera a la base en todas las metricas publicadas y supera a Sraka v3 en llamadas a herramientas y morfologia, aunque queda por detras en comprension de texto y NLI. No se dispone de datos de otros modelos eslovenos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es peor que Sraka v3 en comprension de texto (SLE: 0,842 frente a 0,874) y en razonamiento (SI-NLI: 0,796 frente a 0,838), segun el propio autor.
- El modulo de vision no se reentreno en esloveno: las respuestas sobre imagenes se generan en esloveno, pero la comprension visual es la de la base.
- La ventana de contexto practica recomendada en la model card es de 32.768 tokens; no se documenta soporte para contextos mayores.
- Posible riesgo de alucinacion en tareas de conocimiento factual, no cuantificado en la informacion disponible.
- El despliegue con vLLM requiere ~70 GB de memoria del host para la tabla n-gram, lo que puede ser un cuello de botella en nodos con RAM limitada.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) para reducir requisitos de VRAM.
- Licencia Apache 2.0 apta para uso comercial segun el autor, que afirma haber excluido corpus con licencia NC del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MediaAtlas/Qwen4-35B-A3B-Slovenian
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark SLE (`slovenian-llm-eval`): no disponible
- Benchmark SI-NLI: https://huggingface.co/datasets/cjvt/si_nli
- Sraka v3: no disponible
