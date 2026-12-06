# lhemerly/cellgemma-e4b-q4-webgpu

## Resumen

CellGemma E4B Q4_0 WebGPU es una cuantización pre-empaquetada de `google/cellgemma-e4b`, un modelo especializado en biología de célula única y predicción de perturbaciones génicas. Lo publica el usuario `lhemerly` como artefacto de despliegue para su motor propio `cellgemma-wasm-wgpu`, escrito en Rust/Wasm y acelerado con WebGPU. No es un modelo nuevo: es el mismo Gemma 4 de 42 capas y 7,73B parámetros totales (4,5B efectivos) con pesos convertidos a Q4_0 en bloques de 32 elementos (18 bytes por bloque).

La relevancia de esta publicación es el formato: los pesos se fragmentan en 36 ficheros binarios de como máximo 128 MiB para respetar el límite `maxStorageBufferBindingSize` de WebGPU, lo que permite ejecutar el modelo dentro de un navegador o en GPUs de 8 GB. El repositorio incluye además el tokenizador extendido de 282.240 tokens (con unos 20.000 símbolos génicos HGNC), perfiles de control basal, un grafo de conocimiento génico y 13 decodificadores de expresión MLP de segunda etapa para distintos datasets de perturbación.

El modelo resuelve un problema concreto: predecir perfiles de expresión diferencial (`+GENE`/`-GENE`) ante perturbaciones CRISPR, citocinas, compuestos SMILES o intervenciones clínicas, con un motor que cabe en hardware de consumo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`, `gemma4_text`), 42 capas |
| Parametros totales | 7,73B |
| Parametros activos | 4,5B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (bloque de 32, 18 bytes/bloque, alineado a 256 bytes, little-endian) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `cellgemma-q4-v1` (36 shards `.bin` + `manifest.json`); no safetensors pese al tag del repo |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de Gemma 4 con 42 capas y un vocabulario de 282.240 tokens, ampliado respecto al Gemma base para incluir símbolos de genes HGNC. La variante E4B indica 4,5B parámetros efectivos sobre 7,73B totales, lo que sugiere una arquitectura con parámetros condicionales o embeddings de gran tamaño; el desglose de pesos del repositorio lo confirma: 1,59 GiB corresponden a tablas PLE (per-layer embeddings) de 42 entradas, 387,60 MiB a `embed_tokens` y 2,083 GiB al bloque transformer más normas y proyección PLE.

El pipeline de CellGemma combina el LLM con 13 decodificadores de expresión MLP de segunda etapa (`ExpressionDecoder`), uno por dataset: `dong`, `emeraldbay`, `hepg2`, `jurkat`, `k562`, `l1000`, `norman`, `parse`, `rpe1`, `sciplex`, `tahoe`, `tisch` y `vcc`. El LLM genera representaciones condicionadas por la perturbación y el decodificador correspondiente las traduce a un perfil de expresión diferencial. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta publicación concreta es el empaquetado: cuantización Q4_0 con bloques alineados a 256 bytes y sharding a 128 MiB para encajar en los límites de WebGPU, más un modo de offload de las tablas PLE a CPU que reduce la VRAM de 4,33 GiB a 2,74 GiB.

## Capacidades

- Predicción de expresión génica diferencial ante perturbaciones: genera listas de genes sobreexpresados (`+GENE`) y reprimidos (`-GENE`).
- Modelado de perturbaciones CRISPR (knockout/knockdown), citocinas, compuestos SMILES y intervenciones clínicas.
- Procesamiento de moléculas pequeñas en formato SMILES, con validación de descriptores y reglas de Lipinski en la interfaz del motor.
- Barridos de dosis-respuesta sobre perturbaciones apiladas.
- Selección entre 13 decodificadores de expresión según el dataset o tipo celular.
- Generación de texto condicionada por contexto biológico, apoyada en un grafo de conocimiento génico (`kg_sentences.json`).
- Inferencia en navegador vía WebGPU/Wasm y en nativo vía `wgpu` (Vulkan, Metal, DX12).
- Parámetros de muestreo ajustables: temperatura, top-p, top-k y semilla.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Descubrimiento de dianas terapéuticas: dado un knockout CRISPR, el modelo predice el perfil transcriptómico resultante y permite priorizar genes con efecto diferencial antes de validar en laboratorio.
- Reposicionamiento de fármacos: introduciendo un SMILES se obtiene la firma de expresión esperada, que puede compararse con perfiles de referencia tipo L1000 para identificar mecanismos de acción.
- Análisis de respuesta inmune: las perturbaciones de citocinas permiten simular cómo cambia la expresión génica en líneas como Jurkat o PBMC ante estímulos inflamatorios.
- Toxicología in silico: el decodificador `hepg2` permite estimar respuestas hepáticas a compuestos, útil como filtro temprano en pipelines de seguridad.
- Experimentación educativa y demos interactivas: el laboratorio en navegador con WebGPU permite a investigadores explorar perturbaciones sin infraestructura GPU dedicada.
- Prototipado en hardware de consumo: con 2,74 GiB de VRAM en modo CPU PLE, se puede desplegar en portátiles con GPU de 8 GB para iterar sobre hipótesis biológicas.
- Integración en pipelines de análisis single-cell: los 13 decodificadores cubren datasets habituales (`norman`, `parse`, `tahoe`, `sciplex`) y permiten generar expresiones sintéticas para aumento de datos o benchmarking de métodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son de memoria: 4,33 GiB de VRAM en modo GPU PLE y 2,74 GiB en modo CPU PLE, medidos en una RX 6600 XT de 8 GB. No se reportan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: 4,33 GiB en modo GPU PLE; 2,74 GiB en modo CPU PLE (tablas PLE en RAM del sistema).
- GPU recomendadas: cualquier GPU con 8 GB o más y soporte WebGPU o Vulkan/Metal/DX12; probado en RX 6600 XT 8 GB.
- Cabe en GPUs de consumo: sí, en modelos de 8 GB como RX 6600 XT, RTX 3060 Ti, RTX 4060 o superiores; también en navegadores con WebGPU habilitado.
- Despliegue: motor propio `cellgemma-wasm-wgpu` (Rust/Wasm + WebGPU, CLI nativa con `wgpu`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `cellgemma-q4-v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| cellgemma-e4b-q4-webgpu | 7,73B totales / 4,5B efectivos | no disponible | Q4_0 sharded para WebGPU | Apache 2.0 | Perturbaciones single-cell, navegador |
| google/cellgemma-e4b (base) | 7,73B totales / 4,5B efectivos | no disponible | safetensors | Apache 2.0 | Perturbaciones single-cell, GPU estándar |
| Gemma 4 E4B (generalista) | 7,73B totales / 4,5B efectivos | no disponible | safetensors / GGUF | Apache 2.0 | Texto general |

La comparativa con otros modelos de predicción de perturbaciones single-cell (por ejemplo, GEARS, scGPT o Geneformer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: no es un LLM generalista y su uso fuera de biología de célula única producirá resultados pobres.
- Riesgo de alucinación biológica: las predicciones de expresión diferencial son inferencias estadísticas, no evidencia experimental; requieren validación de laboratorio.
- Los decodificadores de expresión están entrenados por dataset; usar un decodificador inadecuado para el tipo celular o la perturbación invalida la predicción.
- La cuantización Q4_0 introduce pérdida de precisión respecto a los pesos originales en safetensors; no se documenta la degradación exacta.
- El formato `cellgemma-q4-v1` es propietario del motor `cellgemma-wasm-wgpu`; no es directamente compatible con llama.cpp, vLLM ni transformers.
- No se documentan sesgos demográficos ni de otro tipo, ni limitaciones de contexto o idioma (los idiomas soportados figuran como no disponibles).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base `google/cellgemma-e4b` y su licencia vinculada.
- El repositorio tiene 709 descargas y 1 like, con actualización reciente (diciembre de 2026); es un artefacto de un único autor, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lhemerly/cellgemma-e4b-q4-webgpu
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Motor y laboratorio interactivo: https://github.com/lhemerly/cellgemma-wasm-wgpu
- Licencia Gemma / Apache 2.0: https://ai.google.dev/gemma/apache_2
