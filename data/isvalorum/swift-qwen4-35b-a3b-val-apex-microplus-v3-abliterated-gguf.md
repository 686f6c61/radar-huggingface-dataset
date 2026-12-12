# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una cuantización GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parámetros totales y 35B de parámetros activos por token (según la nomenclatura A3B del nombre), orientado a razonamiento y conversación multimodal (pipeline image-text-to-text). Esta versión concreta aplica una variante "abliterated" (eliminación de direcciones de rechazo) y una cuantización selectiva por tensor con matriz de importancia (imatrix) para reducir el peso a aproximadamente 9,94 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones agresivas IQ2_XS/IQ2_XXS combinadas con capas de atención en precisión alta (Q8_0, Q5_K, Q6_K). El autor documenta un mapa de cuantización por tensor auditado directamente del GGUF físico, lo que es poco habitual y facilita la reproducibilidad.

No obstante, se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, sin idiomas declarados y con la model card centrada en la promoción de la herramienta V-Agent del autor más que en las capacidades del modelo. Debe evaluarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con componentes SSM/recurrentes (tensores `ple_conv1d`, `attn_qkv_gate`) |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 35B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS (tags); cuantización mixta por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16 en capas concretas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 55,5B parámetros totales y, según la nomenclatura del nombre (A3B), 35B activos. El mapa de tensores auditado revela una arquitectura híbrida: además de proyecciones de atención estándar (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y una proyección combinada `attn_qkv_gate` presente en 30 capas, aparecen tensores de tipo SSM/recurrente (`ple_conv1d.weight` en BF16), lo que sugiere la incorporación de rutas de estado recurrente o atención lineal junto a la atención clásica. La cuantización se aplica de forma selectiva: las proyecciones de atención de las capas 3 a 39 (paso 4) se mantienen en Q8_0, la proyección QKV combinada en Q4_K, el `output.weight` en Q6_K y el `token_embd.weight` en Q4_K.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La variante "abliterated" implica la eliminación de direcciones de activación asociadas al rechazo, típicamente mediante técnicas como heretic (etiqueta presente en el repo), pero el autor no documenta el procedimiento concreto ni el impacto en la calidad. Tampoco se detalla el proceso de cuantización imatrix más allá del mapa por tensor.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado como conversational).
- Razonamiento (etiqueta `reasoning` en el repo), presumiblemente con modo de pensamiento, aunque la model card no describe etiquetas think ni su formato.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de visión, aunque no se detallan en la model card.
- Cuantización optimizada para llama.cpp, con soporte de inferencia local en CPU, CUDA y Vulkan.
- Integración con la herramienta V-Agent del autor, que incluye servidores MCP para archivos, comandos, búsqueda web, navegador autónomo y descargas.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Tool calling / function calling: no documentado en la información disponible.

## Casos de uso

- Asistente local de escritorio con acceso a herramientas: el modelo puede integrarse en V-Agent (llama.cpp con CUDA/Vulkan/CPU) para tareas de lectura de archivos, ejecución de comandos y búsqueda web mediante los servidores MCP incluidos, aprovechando su tamaño MoE para mantener latencia aceptable en hardware de consumo.
- Análisis de documentos e imágenes en local: al ser un modelo image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados sin enviar datos a la nube, lo que resulta adecuado en entornos con requisitos de privacidad.
- Prototipado de agentes autónomos: la combinación de razonamiento y tool calling (si el modelo base lo soporta) permite construir bucles de razonamiento multi-paso para automatización de tareas de escritorio, aunque la falta de benchmarks obliga a validar el comportamiento empíricamente.
- Experimentación con cuantizaciones extremas: investigadores interesados en evaluar la degradación de calidad de un MoE de 55,5B cuantizado a ~10 GiB con precisión mixta por tensor pueden usar esta release como caso de estudio reproducible gracias al mapa de tensores auditado.
- Generación de código asistida en local: si el modelo base conserva capacidades de código, puede usarse en editores o pipelines de CI/CD con llama.cpp, aunque no hay datos que confirmen su rendimiento en HumanEval u otros benchmarks.
- Investigación sobre alineación y abliteration: la variante elimina direcciones de rechazo, lo que la hace útil para estudiar el efecto de estas técnicas en el comportamiento del modelo, siempre con las advertencias éticas y legales correspondientes.
- Despliegue en estaciones de trabajo sin GPU dedicada: con ~9,94 GiB y cuantización IQ2, puede ejecutarse parcialmente en CPU mediante llama.cpp, aunque con latencia elevada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,94 GiB para el archivo MicroPlus (según la tabla de la familia), más overhead de contexto KV cache; con contexto largo la VRAM efectiva puede superar los 12-14 GiB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecución completa en GPU con contexto amplio; RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB) para contexto moderado; GPUs de 12 GB pueden alojar los pesos pero con limitaciones de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantización IQ2_XS/XXS y contexto reducido; en 8 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (herramienta del autor con motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya opcional), y cualquier frontend compatible con GGUF (LM Studio, Ollama, koboldcpp) siempre que soporte las cuantizaciones IQ2.
- Latencia y throughput: no disponibles; dependen del hardware, del número de capas offloaded y del tamaño de contexto. Al ser MoE con 35B activos, el throughput será inferior al de un modelo denso de 10B pero superior al de un denso de 55B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B MicroPlus Abliterated (este) | 55,5B totales / 35B activos | no disponible | Apache 2.0 | GGUF IQ2 mixto | ~9,94 GiB, abliterated, sin benchmarks |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 55,5B totales / 35B activos | no disponible | Apache 2.0 | GGUF | ~14,39 GiB, mayor precisión, misma base |
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus V3 | 55,5B totales / 35B activos | no disponible | Apache 2.0 | GGUF | ~11,58 GiB, compromiso intermedio |
| ukisai/Swift-Qwen4-35B-A3B (base) | 55,5B totales / 35B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar ni abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias (por ejemplo, Qwen3-MoE o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de visión, por lo que el rendimiento real es desconocido.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- La variante "abliterated" elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, sesgado o dañino; no es apta para aplicaciones orientadas al público sin filtros adicionales.
- La cuantización IQ2_XS/XXS es extremadamente agresiva y puede degradar notablemente la coherencia, el razonamiento y la precisión factual respecto al modelo base.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto del modelo base ni de la cuantización.
- La model card está centrada en la promoción de V-Agent y del soporte vía Ko-fi, con poca información técnica sobre el modelo en sí.
- Riesgo de alucinación no cuantificado; en un MoE cuantizado a 2 bits es previsible un aumento de errores factuales.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base (ukisai/Swift-Qwen4-35B-A3B) debe verificarse por separado, ya que la model card enlaza a su propio archivo LICENSE.
- El pipeline image-text-to-text sugiere visión, pero no se especifica el proyector multimodal ni su cuantización, lo que puede afectar a la calidad de las respuestas visuales.
- Fecha de creación futura (2026-12-11) en los metadatos, lo que puede indicar un error de marcado o una publicación programada; conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Mapa de tensores completo: ./tensor-map.tsv (relativo al repo)
- Variante MiniPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus base: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- V-Agent (herramienta del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Soporte del autor (Ko-fi): https://ko-fi.com/isvalorum
