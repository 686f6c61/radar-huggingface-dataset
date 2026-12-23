# goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX

## Resumen

`goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX` es un checkpoint cuantizado de forma experimental del modelo `google/gemma-4-26B-A4B-it` de Google, preparado por el usuario goodmai para ejecutarse en Apple Silicon mediante la librería MLX. La cuantización emplea QTIP (Quantization with Trellis-Informed Permutations) a 3,0 bits por peso (bpw) con trellis Bitshift (L=16, V=2, HYB Q=9), rotación Hadamard aleatoria de Kronecker (RHT) y retroalimentación Hessiana BlockLDLQ sobre 205 proyecciones densas, mientras que los expertos enrutados del modelo MoE se mantienen en 4 bits.

El modelo base es un Mixture-of-Experts de 26B parámetros totales con 4B activos, orientado a generación de texto conversacional. Esta variante reduce el peso en disco a 15,04 GB, lo que permite cargarlo en equipos Apple con 24 GB de memoria unificada (medido en un M4 Pro), un espacio que el checkpoint original en precisión completa no ocupa. Es relevante para desarrolladores que quieran ejecutar localmente un MoE de esta escala en macOS sin depender de GPU dedicadas, aceptando la pérdida de calidad asociada a una cuantización agresiva de 3 bpw.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y de la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el modelo base `google/gemma-4-26B-A4B-it` |
| Parámetros totales | 26B (nombre del modelo base; recuento no verificado) |
| Parámetros activos | 4B (nombre del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QTIP 3,0 bpw trellis (L=16, V=2, HYB Q=9) en 205 proyecciones densas; expertos enrutados en 4 bits |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | safetensors (MLX); tamaño del repositorio 15,1 GB |
| Librería | mlx |
| Pipeline | text-generation |
| Autor del checkpoint | goodmai |
| Modelo base | google/gemma-4-26B-A4B-it |
| Fecha de creación / actualización | 2026-11-15 / 2026-12-22 |
| Descargas / likes | 39 / 0 |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `google/gemma-4-26B-A4B-it`, un Mixture-of-Experts de 26B parámetros totales y 4B activos. La model card no describe la arquitectura interna del modelo base (número de capas, dimensión de atención, número de expertos, mecanismo de enrutamiento) ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Tampoco se indica la longitud de contexto soportada.

La aportación de este repositorio es el proceso de cuantización. Se aplica QTIP con trellis Bitshift (L=16, V=2, HYB Q=9) a 3,0 bpw sobre 205 proyecciones lineales densas, combinado con una rotación Hadamard aleatoria de Kronecker (RHT) y retroalimentación Hessiana mediante BlockLDLQ (referencia #409). Los expertos enrutados del MoE no se cuantizan a 3 bpw, sino que permanecen en 4 bits. El resultado son 15,04 GB de pesos. La model card incluye un comando reproducible para regenerar el checkpoint a partir de `mlx-community/gemma-4-26B-A4B-it-qat-4bit` con la herramienta Basalt (`basalt models convert ... --experimental-qtip 3.0`).

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Razonamiento, código y matemáticas: no se documentan capacidades específicas en la model card; se heredan, en su caso, del modelo base, pero no hay confirmación en la información disponible.
- Soporte de tool calling / function calling: no disponible en la model card; el servidor Basalt expone APIs compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP, pero eso es una capacidad del servidor, no una garantía del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local en Apple Silicon mediante MLX y Basalt (Swift 6.4, macOS 27+).

## Casos de uso

- Asistente conversacional local en un Mac con 24 GB de memoria unificada: el checkpoint ocupa 15,04 GB, por lo que cabe en un M4 Pro de 24 GB y permite mantener conversaciones multi-turno sin conexión a servicios externos.
- Prototipado de aplicaciones de chat con API compatible con OpenAI: el servidor Basalt expone `/v1/*`, lo que permite sustituir llamadas a una API remota por inferencia local durante el desarrollo.
- Integración con clientes MCP: `basalt serve --mcp` permite conectar el modelo a herramientas locales mediante el protocolo MCP, útil para flujos de automatización en escritorio.
- Evaluación de técnicas de cuantización: el repositorio documenta el método QTIP, la métrica de perplejidad y el comando de reproducción, por lo que sirve como caso de estudio reproducible para comparar 3 bpw frente a 4 bits en un MoE.
- Inferencia privada en entornos sin GPU dedicada: al ejecutarse sobre Apple Silicon con MLX, encaja en equipos de desarrollo o portátiles donde no hay acceso a A100/H100.
- Servidor local de generación de texto para pruebas de integración: el modo REST de Basalt permite levantar un endpoint de generación en la propia máquina para tests de pipelines.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de calidad y huella del propio checkpoint, medidas en un Apple M4 Pro de 24 GB:

| Métrica | Valor medido |
|---|---|
| Método de cuantización | QTIP 3,0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ (#409) |
| Huella de pesos | 15,04 GB (205 lineales densas a 3,0 bpw; expertos enrutados a 4 bits) |
| WikiText-2 16k PPL (4×4096) | 176,46 (Step-0 KL 0,354) |
| System One Accuracy (N=300) | 280/300 (93,3 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con el modelo base en precisión completa o con otras cuantizaciones.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 15,04 GB; hay que añadir el espacio de la caché KV y del contexto, que depende de la longitud de contexto y no está documentada. La medición publicada se hizo en un Apple M4 Pro con 24 GB de memoria unificada, por lo que 24 GB es el mínimo práctico observado.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o más (M4 Pro 24 GB es la referencia medida). No hay datos para GPUs NVIDIA (A100, H100, RTX 4090); el formato MLX está pensado para Apple Silicon.
- ¿Cabe en GPU de consumo? No hay información sobre GPUs de consumo NVIDIA; en Apple Silicon cabe en equipos con 24 GB de memoria unificada.
- Opciones de despliegue: Basalt v0.11.0 y v0.23.0 (Swift 6.4, macOS 27+, Apple Silicon) con `basalt serve --model ... --rest` y modo MCP (`basalt serve --mcp`); MLX como librería de inferencia. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX | 26B totales / 4B activos (no verificado) | No disponible | QTIP 3,0 bpw (densas) + 4 bits (expertos) | Gemma | Hugging Face, MLX |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (no verificado) | No disponible | Original (precisión completa) | Gemma | Hugging Face |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 26B totales / 4B activos (no verificado) | No disponible | QAT 4 bits | Gemma | Hugging Face, MLX |

La comparativa se limita a los modelos citados en la model card. No hay datos de rendimiento comparativo entre ellos en la información disponible; la única referencia es que el checkpoint QTIP se genera a partir del qat-4bit y reduce la huella de pesos a 15,04 GB.

## Limitaciones y advertencias

- Cuantización experimental: la propia model card la etiqueta como "experimental". La perplejidad medida (WikiText-2 16k, 176,46) no se acompaña de comparación con el modelo base, por lo que no se puede cuantificar la degradación.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Gemma, que no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están publicados en el repositorio.
- Restricciones de licencia: licencia Gemma; la model card advierte de que cada repositorio de modelo tiene su propia licencia de pesos. Es necesario revisar los términos de la licencia Gemma antes de uso comercial.
- Compatibilidad restringida: formato MLX y herramienta Basalt para Apple Silicon (macOS 27+, Swift 6.4); no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- Repositorio con muy poca tracción (39 descargas, 0 likes) y sin verificación de parámetros; conviene validar el comportamiento antes de usarlo en producción.
- El servidor Basalt expone APIs compatibles con OpenAI, Anthropic y MCP, pero la model card no confirma que el modelo tenga capacidades de tool calling o agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo de partida para la conversión: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-QTIP-3.0bpw-MLX&role=chat
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
