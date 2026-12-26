# moomooai/moollm-1.1-llama2-1024ctx-29.5m

## Resumen

MooLLM-1.1-llama2-1024ctx-29.5M es un modelo de lenguaje causal compacto de 29,5 millones de parametros desarrollado por moomooai y entrenado desde cero sobre un corpus local Common Pile en formato parquet. Emplea la arquitectura de decoder solo transformer de Llama 2 (`LlamaForCausalLM`) con 8 capas, anchura 512 y una ventana de contexto de 1024 tokens, y se distribuye tanto en formato Transformers (safetensors) como en GGUF para llama.cpp.

Su interes radica en ser un ejercicio reproducible de entrenamiento end-to-end de un LM pequeno: tokenizador BPE a nivel de byte entrenado ad hoc con vocabulario de 8192 tokens, presupuesto Chinchilla de 20 tokens por parametro (589.998.080 tokens procesados) y entrenamiento completo en 38,99 horas sobre una GPU AMD Radeon RX 570 usando el framework Burn con backend Vulkan. Es un modelo orientado a prototipado local, investigacion sobre escalado de modelos diminutos y pruebas de despliegue en hardware muy modesto.

La relevancia actual es limitada en terminos de calidad de generacion, pero resulta util como referencia de coste minimo (0,2 GB de repositorio) y como ejemplo de pipeline completo de entrenamiento, exportacion y publicacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 2 decoder-only transformer (`LlamaForCausalLM`) |
| Parametros totales | 29.499.904 (29,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF F32 publicado; cuantizaciones adicionales (Q4\_0, Q8\_0, etc.) no disponibles en la informacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Decoder solo transformer de estilo Llama 2 con 8 capas, `hidden_size` de 512, FFN intermedio de 1376 con SwiGLU (proyecciones gate/up/down), 8 cabezas de atencion y 8 cabezas KV (head dim 64), RoPE con theta 10000, normalizacion RMSNorm con epsilon 0,00001 y embeddings de entrada/salida atados con vocabulario de 8192 tokens. La longitud de contexto es de 1024 tokens.

El entrenamiento partio de cero (sin inicializacion desde otro modelo) sobre 176.104 documentos del Common Pile en parquet, con un flujo unico de 589.998.080 tokens (20 tokens por parametro, presupuesto Chinchilla) y una epoca. Se optimizo con AdamW (weight decay 0,0001, clipping de norma de gradiente 1), pico de learning rate 0,0003, warmup de 500 pasos y decaimiento coseno hasta 0,1x el pico, con batch de 2 y contexto de 1024 (2048 tokens por paso) durante 288.085 pasos. La perdida final registrada fue 2,8070 y la minima 0,2625. El entrenamiento completo duro 38,9875 horas (38:59:15) en una maquina con CPU Intel Xeon X5650, 31,4 GiB de RAM y GPU AMD Radeon RX 570 (Polaris 10), ejecutando Rust/Burn sobre Vulkan con un throughput medio de 4204 tokens/s. No se documenta uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto causal token a token en ingles.
- Continuacion de prompts narrativos y de estilo literario (los ejemplos de la model card muestran continuaciones de frases como "Once upon a time," o "It was a dark and stormy night,").
- Muestreo greedy y muestreo estandar (top-k/top-p segun el sampler de llama.cpp o Transformers).
- Exportacion a GGUF para inferencia con llama.cpp y compatibilidad con Transformers y text-generation-inference (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento estructurado, codigo, matematicas, tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido. La model card no menciona etiquetas think.

## Casos de uso

- Prototipado de pipelines de entrenamiento: sirve como referencia reproducible para validar un flujo completo de tokenizacion BPE, entrenamiento en Burn/Vulkan, exportacion a GGUF y publicacion en el Hub antes de escalar a modelos de mayor tamano.
- Docencia e investigacion sobre leyes de escala: con 20 tokens por parametro y curva de perdida documentada, permite ilustrar experimentalmente el presupuesto Chinchilla en un modelo de 29,5 M.
- Pruebas de infraestructura de inferencia: su tamano (0,2 GB) y sus dos formatos permiten validar configuraciones de vLLM, TGI, llama.cpp u Ollama en entornos sin GPU dedicada.
- Generacion de continuaciones literarias de baja exigencia: puede producir fragmentos de estilo narrativo en ingles para demos o pruebas de interfaz de usuario, siempre con revision humana dado su reducido tamano.
- Benchmarking de cuantizacion: util como modelo de juguete para medir la degradacion de perplejidad al convertir F32 a cuantizaciones de 4 y 8 bits.
- Filtrado y saneamiento de corpus: puede emplearse como referencia de corpus/entrenamiento en ejercicios academicos de deteccion de contaminacion o de analisis de distribucion de tokens con vocabulario de 8192.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de entrenamiento final (2,8070), la perdida minima registrada (0,2625) y el throughput de entrenamiento (4204 tokens/s en AMD RX 570).

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en F32 (29,5 M de parametros, aproximadamente 118 MB de pesos mas estados KV); menos de 200 MB en cuantizacion de 4 bits.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 3050, RTX 4090, integradas con Vulkan o CUDA) puede ejecutarlo con holgura. La model card documenta entrenamiento en AMD Radeon RX 570.
- Cabe en GPU consumer y tambien en CPU de gama baja o incluso en Raspberry Pi.
- Opciones de despliegue: llama.cpp (archivo `model.gguf` F32 incluido), Ollama, Transformers con PyTorch, y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no hay datos de inferencia publicados; a titulo orientativo, el throughput de entrenamiento medido fue de 4204 tokens/s en una RX 570.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MooLLM-1.1-llama2-1024ctx-29.5M | 29,5 M | 1024 | Ingles | MIT | safetensors + GGUF | Hub (0 descargas) |
| Llama 2 (7B) | 7 B | 4096 | Multilingue (predom. ingles) | Llama 2 Community License | safetensors, GGUF | Ampliamente disponible |
| TinyLlama-1.1B | 1,1 B | 2048 | Ingles | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |
| GPT-2 (small) | 124 M | 1024 | Ingles | MIT | safetensors, GGUF | Ampliamente disponible |

Los modelos comparables en el rango de 29 M no estan disponibles en la informacion proporcionada; la tabla usa referencias cercanas por tipo de tarea (generacion de texto en ingles) y familia arquitectonica (Llama 2). No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Tamano muy reducido (29,5 M) y contexto de 1024 tokens: la calidad de generacion es muy limitada, con fragmentos incoherentes en varios ejemplos de la model card y tendencia a repetir o emitir caracteres de relleno en decodificacion greedy.
- Alucinacion: alta probabilidad de texto factualmente incorrecto o sin sentido; no debe usarse para respuestas informativas sin revision.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado a 1024 tokens y vocabulario de 8192 tokens, lo que restringe la cobertura linguistica y la memoria de conversaciones.
- Sesgos: al entrenar sobre Common Pile, hereda los sesgos del corpus; no se documenta mitigacion (no hay RLHF ni DPO).
- Licencia MIT permite uso comercial y modificacion sin restricciones conocidas, pero el modelo se publica sin garantias ni evaluaciones de seguridad.
- En produccion, no dispone de evaluaciones de robustez, seguridad ni resistencia a jailbreaks; con 0 descargas y 0 likes no existen reportes comunitarios de uso.
- La model card contiene las etiquetas `<unk>` no explicitas; el texto incluye fragmentos como `_Special` atribuibles al tokenizador BPE a nivel de byte, lo que puede degradar las generaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moomooai/moollm-1.1-llama2-1024ctx-29.5m
- Artefactos incluidos en el repositorio: `hf/` (checkpoint Transformers, config y tokenizer), `model.gguf` (llama.cpp F32), `tokenizer.json`, `loss.svg`.
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
