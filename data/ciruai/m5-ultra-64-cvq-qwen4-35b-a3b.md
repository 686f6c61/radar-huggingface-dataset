# ciruai/M5-Ultra-64-CVQ-Qwen4-35B-A3B

## Resumen

M5-Ultra-64-CVQ-Qwen4-35B-A3B es una cuantizacion del modelo multimodal Qwen/Qwen4-35B-A3B (35B parametros totales, 3B activos, arquitectura MoE) realizada por el usuario ciruai mediante un formato propietario denominado CVQ (Ciru Vector Quantization). El checkpoint reduce el peso original de 113,7 GB a 38,97 GiB en 50 shards de safetensors, empleando cuantizacion de 4,13 bits por peso con Hadamard-64 ActOrder-LDLQ en las 40 capas enrutadas (MoE, GDN, QSA y LM-head) y una columna vertebral W8 sin perdida.

El objetivo declarado es ejecutar el modelo en Macs con chip Apple M5 o M6 y 64 GiB de memoria unificada o mas, con soporte de contexto nativo de hasta 1M tokens. La model card reporta una perplexity de 7,0408 frente a 7,0791 del BF16 de referencia (-0,54%), un KL medio de 0,05331 y cobertura Top-5 y Top-10 del 100% sobre 12 secuencias de validacion.

La relevancia del checkpoint es doble: por un lado, demuestra que es posible servir un MoE multimodal de 35B con contexto de 1M en hardware de consumo Apple Silicon; por otro, su formato es incompatible con Transformers, MLX y llama.cpp, ya que solo carga en el motor propietario Ciru RCS 0.2.0-beta.28 o superior sobre Metal 4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GDN (30 capas) + QSA full attention (10 capas), 4-stream Hyper-Connections, MoE con 256 expertos enrutados (top-8) + experto compartido, UMA PLE, torre de vision ViT de 27 bloques, MTP-3 integrado |
| Parametros totales | 40.599.165.531 (segun safetensors); la model card declara 35B nominales |
| Parametros activos | 3B (top-8 sobre 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1M tokens nativo; modo Balanced a 256K; hasta 16 slots concurrentes |
| Tipos de cuantizacion | CVQ-G4-H64 (4,13 bpw, Hadamard-64 ActOrder-LDLQ) + W8 spine sin perdida + Q8 UMA PLE en 8 shards + BF16 lazy en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (50 shards, 41.843.786.056 bytes); solo cargable en Ciru RCS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal GDN (Gated DeltaNet) con capas de atencion completa QSA (Query Sparse Attention) en una proporcion 30/10, sobre una pila de 40 capas. Incorpora Hyper-Connections de 4 flujos, un MoE con 256 expertos enrutados y activacion top-8 mas un experto compartido, y un mecanismo UMA PLE (probablemente embedding posicional aprendido unificado) segmentado en 8 shards Q8. La torre de vision es un ViT de 27 bloques que se mantiene en BF16 y se carga de forma perezosa, de modo que las peticiones solo de texto no consumen memoria de vision. El modelo incluye ademas un cabezal MTP-3 (Multi-Token Prediction) que actua como drafter para decodificacion especulativa.

El proceso de cuantizacion CVQ aplica una transformada de Hadamard de orden 64 con reordenamiento ActOrder y descomposicion LDLQ sobre cada capa enrutada, manteniendo en W8 sin perdida las partes sensibles (Hyper-Connections, expertos compartidos, indexador QSA y MTP-0). Se reserva una shortlist de 48K tokens en la SLC (System Level Cache) del M5 Ultra para acelerar la decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen y no se detallan en la model card del checkpoint cuantizado.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y video (pipeline image-text-to-text; la model card menciona soporte de imagenes y video via API OpenAI-compatible).
- Modo thinking integrado, con etiquetas think gestionadas por el motor.
- Tool calling y function calling a traves de la API OpenAI-compatible en `http://127.0.0.1:18753/v1` con model ID `main`.
- Razonamiento multi-paso y uso como agente, apoyado por el drafter MTP-3 para decodificacion especulativa.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Decodificacion especulativa con shortlist SLC-resident de 48K tokens (96,12% de cobertura top-48K en cache).

## Casos de uso

- Asistente local con contexto largo en Mac: cargar el checkpoint en un Mac de 96 GiB o mas y usar el modo Long Context (1M) para analizar documentacion extensa, expedientes o bases de codigo completas sin fragmentacion, aprovechando los 38,69 GiB de RSS base y los 56,52 GiB a contexto completo.
- Analisis de imagenes y video en local: la torre ViT en BF16 lazy permite procesar capturas, diagramas o fotogramas sin coste de memoria en prompts solo de texto, util para inspeccion de documentos escaneados o moderacion de contenido visual.
- Agente de codigo en estacion de trabajo Apple: con tool calling via API OpenAI-compatible, se puede integrar en editores o pipelines locales que invoquen herramientas (ejecutar tests, leer ficheros) manteniendo el contexto del repositorio en la ventana de 256K del modo Balanced.
- Servicio interno multiusuario en un unico Mac Studio: con `MAX_SLOTS=16` y 773,9 tok/s agregados en c=16, sirve como backend de un equipo pequeno para chat, resumen y extraccion de datos sin GPU dedicada.
- Preprocesado y enriquecimiento de datos a gran escala: el prefill de 11,1K a 13,3K tok/s con INT8-NAX QSA y GDN permite clasificar, resumir o etiquetar lotes de documentos e imagenes en local antes de ingestarlos en un pipeline.
- Prototipado de aplicaciones multimodales sin nube: al ejecutarse integramente en el Mac, es adecuado para desarrolladores que necesitan probar flujos image-text-to-text con datos sensibles que no pueden salir del dispositivo.
- Investigacion sobre cuantizacion extrema: sirve como referencia practica para estudiar el impacto de 4,13 bpw con Hadamard-64 y LDLQ en un MoE multimodal, comparando PPL y KL frente al BF16.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Perplexity (CVQ) | 7,0408 |
| Perplexity (BF16 oracle) | 7,0791 |
| Delta PPL | -0,54% |
| KL medio | 0,05331 |
| KL mediana | 0,00455 |
| Top-5 agreement | 100,0% |
| Top-10 agreement | 100,0% |
| Cosine de logits | 0,9733 |
| Decodificacion B=1 (AR plana) | 180,9 tok/s servidor; 175,8 tok/s HTTP E2E |
| Decodificacion B=1 (MTP-3 + shortlist 48K) | hasta 271,3 tok/s |
| Decodificacion c=16 | 773,9 tok/s agregados |
| Prefill | 11,1K-13,3K+ tok/s |
| Carga en frio | 3,48 s |
| Peso en disco | 38,97 GiB |
| RSS base | 38,69 GiB |
| RSS a contexto 1M | 56,52 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son metricas de fidelidad de cuantizacion y de rendimiento del motor.

## Requisitos de hardware

- VRAM/RAM unificada: 64 GiB minimo para modo Balanced (256K); 96 GiB o mas para contexto nativo de 1M. RSS base de 38,69 GiB y 56,52 GiB a 1M.
- GPU: exclusivamente Apple M5 o M6 Silicon con Metal 4.1; no soportado en NVIDIA, AMD ni GPUs discretas.
- Cabe en consumer: si, en Macs con 64 GiB o mas de memoria unificada (Mac Studio, MacBook Pro de gama alta).
- Despliegue: solo Ciru RCS 0.2.0-beta.28 o superior; no carga en vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: 180,9 tok/s en decodificacion B=1 plana, hasta 271,3 tok/s con MTP-3, 773,9 tok/s agregados en c=16 y prefill de 11,1K-13,3K tok/s en M5 Ultra.
- Almacenamiento: 41,9 GB de repo, 38,97 GiB de pesos en 50 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M5-Ultra-64-CVQ-Qwen4-35B-A3B | 40,6B totales / 3B activos | 1M | CVQ (solo Ciru RCS) | Apache 2.0 | Hugging Face, 0 descargas |
| M5-Ultra-W8-Qwen4-35B-A3B (hermano) | 40,6B totales / 3B activos | 1M | W8 (Ciru RCS) | Apache 2.0 | Hugging Face; requiere 96 GiB+ |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | 1M nativo | safetensors BF16 | Apache 2.0 | Hugging Face |
| Otros CVQ de ciruai (Inkling-2, DeepSeek-V4.1-Flash, GLM-5.3-Flash) | variable | variable | CVQ | segun base | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos solo cargan en Ciru RCS sobre Apple Silicon; no son portables a otros motores ni a GPUs NVIDIA.
- Dependencia de un motor en fase beta (0.2.0-beta.28+), con riesgo de cambios de API o de formato.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de las metricas reportadas.
- La model card declara 35B nominales, pero safetensors reporta 40.599.165.531 parametros; conviene verificar el conteo real segun la definicion (incluyendo torre de vision y cabezales).
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad factual en la ficha.
- Idiomas soportados no especificados: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion propia.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Ciru RCS anade una capa de licencia de software que debe revisarse por separado.
- El contexto de 1M exige 96 GiB de memoria unificada; en Macs de 64 GiB solo es viable el modo Balanced de 256K.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/M5-Ultra-64-CVQ-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Hermano W8 Flagship: https://huggingface.co/ciruai/M5-Ultra-W8-Qwen4-35B-A3B
- CVQ Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- CVQ Inkling-2-Small: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small
- CVQ DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- CVQ GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- CVQ Inkling-2-Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
