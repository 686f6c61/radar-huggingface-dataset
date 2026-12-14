# Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K4-spec1

## Resumen

Darwin-180B-RSI-R3-Sushi-STQ-K4-spec1 es un pack de cuantización en formato Sushi del modelo Darwin-180B-RSI-R3, publicado por el usuario Cianidos. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión directa de los pesos BF16 originales a un formato optimizado para inferencia local en Apple Silicon, con codec STQ spec1 en tasa K4 (4 bits) para los expertos enrutados y tronco denso en 8 bits. El pack incluye la tabla n-gram en BF16, los pesos de visión y la cabeza MTP nativa.

El modelo base es un transformer MoE de tipo vision-language con capacidades de razonamiento, contexto largo y auto-mejora (RSI), según los tags del repositorio. El pack está pensado para ejecutarse con el runtime Sushi sobre Apple Silicon, con streaming de expertos desde SSD y una tabla n-gram de aproximadamente 102,4 GB residente en disco. El tamaño total del repositorio es de 170,9 GB.

La relevancia de esta ficha es doble: por un lado, documenta una conversión de cuantización específica para hardware Apple con un formato propietario (Sushi) que no es GGUF ni ExLlamaV3; por otro, sirve como referencia de las limitaciones de información disponible, ya que el autor no publica resultados de benchmarks propios de esta cuantización y remite a la model card upstream para los datos del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-language, razonamiento y contexto largo (según tags); detalles finos no disponibles |
| Parámetros totales | No disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parámetros activos | No disponible (modelo MoE, top-10 routing según la model card) |
| Longitud de contexto | 262.144 tokens nativos (prompt + respuesta); sin extensión a 1M |
| Tipos de cuantización | Expertos enrutados STQ K4 spec1 (4 bits, ventana 16); tronco denso 8 bits con group size 64; tabla n-gram en BF16 |
| Idiomas soportados | Inglés, coreano, chino, japonés y multilingüe |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Sushi pack (safetensors propietarios del runtime Sushi), no GGUF ni ExLlamaV3 |
| Runtime | Sushi 1.9.3 (mlx 0.32.3) |
| Tamaño en disco | 170,88 GB decimales (159,14 GiB) |
| Hardware de referencia | Apple M5 Max, 128 GiB de memoria unificada, SSD externo Thunderbolt |

## Arquitectura y entrenamiento

La arquitectura del modelo base Darwin-180B-RSI-R3 es un transformer MoE con capacidades de visión y lenguaje, según los tags del repositorio (moe, vision-language, reasoning, long-context, self-improvement). La model card del pack no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card upstream del modelo base, que no se incluye en la información proporcionada.

La innovación técnica de este pack concreto es la conversión a formato Sushi con codec STQ spec1 en tasa K4 para los 512 expertos por capa, manteniendo el top-10 routing sin poda ni fine-tuning adicional. El tronco denso se cuantiza a 8 bits con group size 64, y se preserva la tabla n-gram en BF16 (320.001.536 filas × 160, aproximadamente 102,4 GB) junto con la cabeza MTP nativa. La calibración se realizó con 65.536 tokens, 16 expertos por lote y factorización Hessiana en float64. El proceso de conversión tardó aproximadamente 3 horas y 15 minutos en el hardware de referencia.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (la model card menciona etiquetas think y la smoke test reporta 36 tokens de razonamiento).
- Comprensión de imagen y texto (pipeline image-text-to-text), con pesos de visión incluidos en el pack.
- Capacidades multilingües en inglés, coreano, chino y japonés, además de otros idiomas.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Cabeza MTP (multi-token prediction) nativa, incluida en el pack y activable con el flag `--mtp`.
- Tabla n-gram integrada para decodificación asistida por n-gramas.
- Servidor compatible con API OpenAI (`/v1`) y Anthropic, según la model card.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gran capacidad: el pack está diseñado para ejecutarse en un Mac con 128 GiB de memoria unificada, usando streaming de expertos desde SSD. Es adecuado para desarrolladores que quieren probar un modelo de gran tamaño sin GPU dedicada.
- Análisis de documentos largos con imágenes: gracias al contexto de 262.144 tokens y los pesos de visión, se puede usar para procesar informes, contratos o papers con figuras en una sola pasada.
- Asistente conversacional multilingüe: el soporte de inglés, coreano, chino y japonés permite desplegar un chatbot para usuarios de esas comunidades sin cambiar de modelo.
- Prototipado de agentes con razonamiento: el modo de razonamiento y la cabeza MTP permiten construir pipelines de razonamiento multi-paso, aunque el soporte de tool calling no está documentado.
- Investigación en cuantización: el pack sirve como referencia para estudiar el impacto del codec STQ K4 frente a otras tasas de la misma escalera (K2, K2.5, K5) publicadas por el mismo autor.
- Despliegue de API compatible con OpenAI en local: el servidor Sushi expone endpoints compatibles, lo que facilita integrar el modelo en herramientas existentes sin reescribir clientes.
- Evaluación de modelos vision-language en hardware de consumo: al no requerir GPU dedicada, permite a investigadores con Macs de gama alta realizar pruebas de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del pack menciona una medición de KLD (divergencia KL) frente a los brazos hermanos de la escalera STQ, pero no proporciona cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. La única medición operativa reportada es la memoria activa máxima de 68,73 GB decimales durante la prueba de KLD con streaming de expertos activado, y una smoke test de serving que respondió correctamente a un prompt simple.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico activo de 68,73 GB decimales con streaming de expertos en un M5 Max de 128 GiB. No es una cifra de VRAM de GPU dedicada, sino de memoria unificada de Apple Silicon.
- GPU recomendadas: Apple M5 Max con 128 GiB de memoria unificada (hardware de referencia). No se documenta soporte para GPU NVIDIA o AMD en este pack, ya que el runtime Sushi está orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? No se documenta para GPUs de consumo tipo RTX 4090. El autor indica que la variante EXL3 hermana (`Darwin-180B-RSI-R3-Sushi-2.5bpw`) es la que cabe en 48 GiB, no este pack K4.
- Opciones de despliegue: runtime Sushi 1.9.3 (instalable vía Homebrew con `brew install beamivalice/tap/sushi`). No compatible con vLLM, llama.cpp, Ollama ni TGI según el formato del pack.
- Almacenamiento: se requiere descargar los 170,88 GB completos, incluidos los 33 shards de la tabla n-gram, que es parte del modelo y no metadatos opcionales.
- Latencia y throughput: no disponibles. Solo se reporta que la conversión tardó unas 3 h 15 min y que la smoke test respondió con 36 tokens de razonamiento y 6 de respuesta, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-STQ-K4-spec1 | No disponible (MoE, 512 expertos/capa) | 262.144 | Sushi (MLX) | qwen-community-1.0 | Hugging Face, 0 descargas |
| Darwin-180B-RSI-R3-Sushi-2.5bpw (variante hermana) | Mismo modelo base | No disponible | Sushi (EXL3) | No disponible | Hugging Face |
| Darwin-180B-RSI-R3 (BF16 original) | No disponible | No disponible | Safetensors BF16 | No disponible | Hugging Face (FINAL-Bench) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El pack no es un checkpoint nativo de ExLlamaV3, GGUF ni Transformers; solo funciona con el runtime Sushi, lo que limita la portabilidad a otros ecosistemas.
- Requiere hardware Apple Silicon con memoria unificada abundante (128 GiB en la referencia) y almacenamiento SSD rápido para el streaming de expertos.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE incluido.
- No se han publicado benchmarks de calidad de esta cuantización; el autor advierte que las cifras de KLD frente a otros brazos mezclan cambios de codec y de mezcla de calibración, por lo que no son directamente comparables.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de los pesos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- La tabla n-gram en BF16 ocupa aproximadamente 102,4 GB y es obligatoria para el funcionamiento; no se puede omitir para ahorrar espacio.
- El soporte de tool calling y function calling no está documentado, lo que puede limitar su uso en pipelines de agentes que dependan de esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K4-spec1
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Repositorio del runtime Sushi: https://github.com/beamivalice/sushi
- Variante hermana EXL3: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Paper referenciado (arXiv 2605.14386): no disponible en la información proporcionada
- Paper referenciado (arXiv 2609.20269): no disponible en la información proporcionada
