# Aitherium/AitherBits-4B-v3-Omni

## Resumen

AitherBits-4B-v3-Omni es un checkpoint multimodal nativo de 4B parámetros derivado de Qwen/Qwen3.5-4B y publicado por Aitherium. Combina una base densa cuantizada con un esquema propio denominado PTQ2_A32 con rotación Hadamard-128 (1,40 GiB), un proyector de audio basado en Whisper Base (79,2 MiB), un proyector de visión Q8_0 (349,9 MiB) y un adaptador LoRA conjunto de audio y visión (58,2 MiB), sumando 1,91 GiB en total. El objetivo declarado es ejecutar voz, visión y texto de forma nativa en GPU de portátil o teléfono con 4-6 GB de VRAM.

El modelo no es un GGUF estándar: emplea el tipo de tensor 145 (PTQ2_A32 con rotación Hadamard-128) y un formato propio `.audioproj.gguf` que solo decodifica el motor `awzeal-core` del autor. Esto lo hace interesante como propuesta de cuantización ternaria agresiva para edge, pero también lo ata a un runtime no estándar y a un formato no compatible con `llama.cpp` de serie.

La ficha se basa únicamente en los metadatos del Hub y la model card proporcionada; los benchmarks y la mayoría de las especificaciones del modelo base no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.5-4B, con cuantización PTQ2_A32 y rotación Hadamard-128, más proyectores de visión y audio acoplados |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la configuración de referencia del autor |
| Tipos de cuantizacion | PTQ2_A32 (tipo GGUF 145, ternario con rotación Hadamard-128), Q8_0 (proyector de visión y codificador Whisper Base), LoRA en GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipo 145 no estándar) + `.audioproj.gguf` + LoRA GGUF |

## Arquitectura y entrenamiento

La base es un transformer denso de 4B parámetros procedente de Qwen/Qwen3.5-4B, cuantizado mediante un esquema de post-entrenamiento ternario denominado PTQ2_A32 con bloques Hadamard de 128 elementos y un factor de escala de 32. El autor reporta que la base ocupa 1.502.550.848 bytes (1,40 GiB) y que no incluye embeddings por capa (PLE), lo que reduce el peso residente. Sobre esa base se acoplan tres componentes: un proyector de audio WhisperBase (27.298.784 bytes), un adaptador LoRA conjunto de audio y visión (60.976.320 bytes, escala 1.0) y un proyector de visión Q8_0 de 366.894.624 bytes, además del codificador Whisper Base en Q8_0 (83.019.616 bytes).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se describe la arquitectura interna del proyector de audio ni del LoRA conjunto más allá de su función declarada (acoplar audio y visión al modelo base). La innovación técnica destacable es el esquema de cuantización ternaria con rotación Hadamard y el formato de grafting de audio, ambos propietarios del ecosistema Aitherium.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Comprensión de audio nativa: el modelo acepta cargas `input_audio` y las procesa con el codificador Whisper Base acoplado, sin necesidad de un servicio STT externo.
- Comprensión de imagen: acepta entradas `data:image/...;base64,...` mediante el proyector de visión Q8_0.
- Interfaz compatible con la API OpenAI `/v1/chat/completions` a través del runtime `awzeal-core`.
- Pipeline declarado en el Hub: `audio-text-to-text`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento explícito.

## Casos de uso

- Asistente de voz en dispositivo móvil: el modelo puede recibir audio directamente y responder en texto con 1,91 GiB de pesos residentes, lo que permite ejecutarlo en un teléfono o portátil con 4-6 GB de VRAM sin depender de la nube.
- Transcripción y comprensión de audio en local: al integrar Whisper Base en el propio bundle, se evita el round-trip a un servicio STT externo, útil en entornos con requisitos de privacidad o sin conectividad.
- Descripción y pregunta-respuesta sobre imágenes: el proyector de visión Q8_0 permite consultas visuales en un modelo de 4B, adecuado para aplicaciones de accesibilidad o inspección de imágenes en edge.
- Atención al cliente en inglés con contexto de 8.192 tokens: suficiente para conversaciones multi-turno moderadas con historial y documentos cortos adjuntos.
- Prototipado de pipelines multimodales con API OpenAI-compatible: el servidor `awzeal-d` expone `/v1/chat/completions`, lo que facilita integrar el modelo en aplicaciones existentes que ya hablan ese protocolo.
- Investigación en cuantización ternaria: el checkpoint sirve como referencia reproducible de PTQ2_A32 con rotación Hadamard-128 para estudiar el impacto de la cuantización agresiva en tareas multimodales.
- Despliegue en flotas de dispositivos con GPU de portátil: el autor reporta 84,38 tok/s en decodificación de un solo flujo sobre una RTX 5070 Laptop de 12 GiB, lo que permite uso interactivo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de inferencia medidas en una NVIDIA GeForce RTX 5070 Laptop GPU (12 GiB) con `awzeal-d`, KV en fp16 y contexto de 8.192:

| Metrica | Valor medido |
|---|---|
| Decodificacion single-stream (batch=1, greedy, temp=0.0) | 84,38 tok/s (pico 93,62 tok/s) |
| Time-To-First-Token (sin cache) | 180,7 ms |
| Media de produccion en 13 horas (212 peticiones, 392.429 tokens) | 47,01 tok/s decodificacion · 469,97 tok/s prefill |
| VRAM de pesos base | 1,399 GiB |
| VRAM del proyector de vision | 345,4 MiB |
| VRAM del graft de audio (AudioProj + Whisper Base) | 116,3 MiB |
| VRAM total residente | 1,85 GiB |

## Requisitos de hardware

- VRAM estimada: 1,85 GiB de pesos residentes en el bundle completo (texto + visión + audio) según el autor; el archivo base aislado ocupa 1,40 GiB.
- GPU recomendadas: el autor valida sobre NVIDIA GeForce RTX 5070 Laptop GPU de 12 GiB. Por tamaño de pesos, cualquier GPU con al menos 4 GB de VRAM libre debería poder alojar el bundle completo.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB de VRAM o más (el objetivo declarado del autor es teléfono o portátil con 4-6 GB).
- Opciones de despliegue: exclusivamente `awzeal-core` (`awzeal-d`), el motor del autor. El autor indica explícitamente que `llama.cpp` estándar no decodifica el tipo 145 (PTQ2_A32) ni el formato `.audioproj.gguf`. No hay soporte documentado en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 180,7 ms de TTFT sin cache, 84,38 tok/s de decodificación single-stream y 469,97 tok/s de prefill en la configuración de referencia del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de sus alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| AitherBits-4B-v3-Omni | 4,2B | 8.192 | Apache-2.0 | awzeal-core (propietario) | Audio + visión + texto, cuantización ternaria PTQ2_A32 |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible en la informacion | Apache-2.0 | llama.cpp, vLLM, etc. | Modelo base sin proyectores multimodales; formato estándar |
| Aitherium/AitherBits-4B-v2-PTQ1_0 | no disponible | no disponible | no disponible | awzeal-core / WASM | Variante PTQ1_0 orientada a CPU/WebGPU según el autor |

## Limitaciones y advertencias

- Solo inglés: el campo `language` del Hub declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Dependencia de un runtime propietario: sin `awzeal-core` no se puede cargar el modelo; `llama.cpp`, vLLM, Ollama y TGI no lo soportan según el autor.
- Formato no estándar: el tipo GGUF 145 (PTQ2_A32) y `.audioproj.gguf` no forman parte del estándar GGUF público, lo que dificulta la portabilidad y el soporte a largo plazo.
- Contexto limitado a 8.192 tokens en la configuración de referencia, inferior a los modelos de la misma familia orientados a contexto largo.
- La cuantización ternaria PTQ2_A32 puede degradar la calidad respecto al modelo base; no se publican benchmarks que permitan cuantificar la pérdida.
- Riesgo de alucinación no evaluado: no hay datos de benchmarks ni de evaluación de seguridad en la información disponible.
- Adopción mínima: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario y de corrección de errores.
- Licencia Apache-2.0 permisiva para uso comercial, heredada de Qwen/Qwen3.5-4B, pero conviene verificar las obligaciones de atribución al redistribuir el bundle completo con componentes de terceros (Whisper Base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor de inferencia awzeal-core: https://github.com/Aitherium/awzeal-core
- Familia de modelos Aitherium en Hugging Face: https://huggingface.co/Aitherium
- Pool de dispositivos del autor: https://aitherium.com/pool
- Variante PTQ1_0: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo de estación de trabajo de la misma familia: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
