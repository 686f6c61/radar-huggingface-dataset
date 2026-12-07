# Folly847/gemma-4-E2B

## Resumen

Gemma 4 E2B es un modelo multimodal desarrollado por Google DeepMind, perteneciente a la familia Gemma 4 de pesos abiertos. Se trata de la variante de menor tamano de la familia, disenada especificamente para ejecucion en dispositivos locales como telefonos de gama alta y portatiles. El modelo procesa texto, imagen y audio como entrada, y genera texto como salida, con una ventana de contexto de 128K tokens y soporte para mas de 140 idiomas.

La nomenclatura "E2B" hace referencia a "effective 2B": el modelo emplea una arquitectura de Per-Layer Embeddings (PLE) que da a cada capa del decodificador su propia tabla de embeddings por token. Esto eleva el total de parametros a 5.123.178.051 (aproximadamente 5,1B, incluyendo embeddings), pero el coste computacional efectivo se situa en torno a 2,3B. Esta diseno busca maximizar la eficiencia en despliegues on-device sin anadir capas ni profundidad adicional.

El modelo se publica bajo licencia Apache 2.0, con variantes preentrenada e instruida, e incorpora modos de razonamiento configurables (thinking modes), soporte nativo de function calling y soporte del rol de sistema. Es relevante ahora porque lleva capacidades frontier (razonamiento, codigo, agentes y multimodalidad audio/vision) a un rango de parametros efectivos que cabe en hardware de consumo y movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE) |
| Parametros totales | 5.123.178.051 (~5,1B, incluyendo embeddings) |
| Parametros activos | ~2,3B efectivos (no es MoE; "effective" por PLE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Mas de 140 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 35 |
| Ventana de atencion local (sliding window) | 512 tokens |
| Vocabulario | 262K tokens |
| Modalidades de entrada | Texto, imagen, audio |
| Modalidad de salida | Texto |
| Parametros del encoder de vision | ~150M |
| Parametros del encoder de audio | ~300M |
| Tamano del repositorio | 10,3 GB |

## Arquitectura y entrenamiento

Gemma 4 E2B es un transformer decoder-only que emplea un mecanismo de atencion hibrido: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan Keys y Values unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. Esta combinacion busca el bajo coste de memoria de un modelo ligero sin renunciar a la coherencia en tareas de contexto extendido.

La innovacion central de las variantes E2B y E4B es Per-Layer Embeddings (PLE): en lugar de incrementar profundidad o anchura, cada capa del decodificador dispone de su propia tabla de embeddings pequena por token. Estas tablas son grandes en numero de parametros pero solo se consultan, lo que explica la diferencia entre los ~5,1B totales y los ~2,3B efectivos. El modelo incorpora ademas encoders dedicados de vision (~150M) y audio (~300M), que proyectan las modalidades al espacio de embeddings del LLM. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa (entrada de audio procesada por encoder dedicado de ~300M de parametros).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Soporte nativo de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol de sistema (system prompt) para conversaciones estructuradas.
- Salida exclusivamente de texto (no genera imagen ni audio).

## Casos de uso

- Asistente on-device en movil: con ~2,3B parametros efectivos y contexto de 128K, puede ejecutarse en telefonos de gama alta para transcripcion y resumen de audio en local, sin enviar datos a la nube.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (128K tokens) y soporte del rol de sistema para mantener el tono y las politicas de la empresa.
- Procesamiento de documentos con imagenes: al aceptar imagen con resolucion y relacion de aspecto variables, puede extraer informacion de facturas, formularios o capturas escaneadas y devolver texto estructurado.
- Generacion de codigo en produccion: el function calling nativo permite integrarlo en pipelines de CI/CD como asistente de revision o generador de tests invocado por herramientas externas.
- Agentes autonomos ligeros: sus capacidades de razonamiento multi-paso y tool calling lo hacen apto para orquestar tareas encadenadas (busqueda, calculo, escritura de ficheros) en entornos con recursos limitados.
- Transcripcion y analisis de reuniones: la entrada de audio nativa permite resumir grabaciones y extraer acciones directamente en el dispositivo, con la ventaja de privacidad que ello implica.
- Traduccion y atencion multilingue: con mas de 140 idiomas, sirve para clasificacion, traduccion y respuesta en centros de soporte con usuarios de multiples lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~5,1B parametros totales, en FP16 el peso ronda los 10 GB, y en cuantizaciones de 8 o 4 bits podria reducirse aproximadamente a la mitad o a un cuarto, respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el modelo esta disenado para despliegue on-device (telefonos de gama alta y portatiles); en servidor cabria en GPUs de consumo como RTX 4090 y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 12-24 GB de VRAM segun cuantizacion; en moviles y portatiles mediante runtimes optimizados.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, llama.cpp, Ollama y TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E2B | ~5,1B totales (~2,3B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E4B | ~8B totales (~4,5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 |

La comparativa se limita a la propia familia Gemma 4, ya que la informacion proporcionada no incluye datos de rendimiento frente a modelos de otros fabricantes. No disponible informacion de benchmarks comparativos.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que no es posible verificar el rendimiento real frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de extraccion de datos desde imagen o audio conviene validar las salidas.
- El modelo solo genera texto: no produce imagen ni audio, pese a aceptar esas modalidades como entrada.
- Aunque soporta mas de 140 idiomas, la calidad por idioma puede variar y no se detalla en la informacion disponible.
- La licencia declarada es Apache 2.0, pero la model card enlaza a una licencia especifica de Gemma 4 (gemma_4_license); conviene revisar los terminos exactos antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicacion reciente o poco validada por la comunidad.
- Los requisitos de hardware y las cuantizaciones soportadas no estan documentados oficialmente; las estimaciones de VRAM son orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/Folly847/gemma-4-E2B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma (DeepMind): https://deepmind.google/models/gemma/
