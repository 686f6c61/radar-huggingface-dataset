# EthicalSecurity-Agency-ceo/gemma-4-E4B-it-qat-mobile-ct

## Resumen

Gemma 4 E4B-it-qat-mobile-ct es una variante cuantizada del modelo multimodal Gemma 4 E4B en su version instruction-tuned, publicada por Google DeepMind y redistribuida en el repositorio de Hugging Face de EthicalSecurity-Agency-ceo. El checkpoint emplea Quantization-Aware Training (QAT) en el esquema "mobile-optimized" (wNa8o8) y se serializa en formato compressed-tensors (w4a16), lo que permite ejecutar inferencia optimizada con vLLM manteniendo una calidad cercana a bfloat16 y reduciendo de forma significativa los requisitos de memoria.

El modelo procesa entradas multimodales (texto, imagen y audio en el tamano E4B) y genera texto, con una ventana de contexto de 128K tokens y soporte de mas de 140 idiomas. Su arquitectura es un transformer hibrido con atencion de ventana deslizante intercalada con atencion global y Per-Layer Embeddings (PLE) para maximizar la eficiencia en dispositivos.

Es relevante ahora porque la familia Gemma 4 apuesta por el despliegue en dispositivo (moviles, portatiles, GPUs de consumo) con razonamiento configurable, soporte nativo de function calling y decodificacion especulativa mediante modelos drafter, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion sliding-window + global), con Per-Layer Embeddings (PLE) |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | QAT mobile-optimized (wNa8o8) con capas de decodificacion de 2 bits; serializado en compressed-tensors w4a16 |
| Idiomas soportados | mas de 140 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors w4a16) |

## Arquitectura y entrenamiento

El modelo es una variante densa de la familia Gemma 4 con 42 capas, ventana deslizante de 512 tokens intercalada con capas de atencion global (la ultima capa siempre global) y vocabulario de 262K tokens. Incluye codificadores multimodales: ~150M de parametros para vision y ~300M para audio. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir memoria en contextos largos. Los Per-Layer Embeddings permiten que cada capa de decodificacion tenga su propia tabla de embedding pequena por token.

El entrenamiento parte de la pipeline QAT (Quantization-Aware Training) del modelo base `google/gemma-4-E4B-it-qat-mobile-transformers`, que preserva calidad cercana a bfloat16 con menor huella de memoria. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso explicito de RLHF/DPO para esta variante. La cuantizacion mobile-optimized incluye capas de decodificacion de 2 bits, caches KV optimizadas y activaciones estaticas para maximizar el ahorro de VRAM en hardware movil.

## Capacidades

- Generacion de texto y razonamiento con modos de "thinking" configurables.
- Comprension multimodal de imagenes con soporte de aspecto y resolucion variables, ademas de video.
- Entrada de audio nativa (disponible en el tamano E4B).
- Generacion y asistencia de codigo, con mejoras en benchmarks de programacion respecto a generaciones anteriores.
- Function calling nativo para construccion de agentes y flujos multi-paso.
- Soporte de rol `system` nativo para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Compatible con endpoints y con decodificacion especulativa mediante modelos drafter de la misma familia.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes o audio adjuntos (capturas, notas de voz) aprovechando la ventana de 128K tokens para mantener historial extenso.
- Asistente en dispositivo movil: la cuantizacion wNa8o8 con capas de 2 bits y caches KV optimizadas permite ejecutar el modelo en telefonos de gama alta, habilitando resumen de textos, traduccion y asistencia sin conexion.
- Agentes autonomos con function calling: integracion en orquestadores que encadenen llamadas a APIs (calendario, correo, busqueda) mediante soporte nativo de herramientas y razonamiento multi-paso.
- Analisis de documentos con imagenes: extraccion y resumen de informacion en PDFs escaneados, tickets o formularios, combinando comprension visual y contexto largo.
- Generacion de codigo asistida: completado y explicacion de codigo en IDE local, con cuantizacion w4a16 para vLLM que reduce el coste de memoria en GPUs de consumo.
- Traduccion y localizacion: cobertura de mas de 140 idiomas para flujos de traduccion automatica de contenido web o documental.
- Transcripcion y analisis de audio: en el tamano E4B, entrada de audio permite resumir reuniones o generar subtitulos en entornos locales.
- Asistente de accesibilidad: descripcion de imagenes y lectura de texto para usuarios con discapacidad visual en dispositivos portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,8 GB; el esquema w4a16 con activaciones estaticas reduce la huella a un rango aproximado de 3-4 GB en carga (los parametros efectivos de 4,5B mas codificadores multimodales).
- GPU recomendadas: RTX 3060/4060 con 8 GB o superior para uso comodo; A100, H100 o L40S para servido en produccion con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM en funcion del contexto usado; la ventana de 128K puede requerir mas memoria si se llena.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors w4a16), inferencia en dispositivo con el esquema mobile-optimized (wNa8o8), y posible conversion a GGUF a partir de los checkpoints Q4_0 de la familia. llama.cpp y Ollama no se mencionan explicitamente para esta variante concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it-qat-mobile-ct (esta variante) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (formato compressed-tensors) |
| Gemma 4 E4B-it (bfloat16) | 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (pesos completos) |
| Gemma 4 E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

La variante QAT mobile-ct conserva las capacidades del E4B bfloat16 con menor huella de memoria, pensada para despliegues con vLLM o en dispositivo. El E2B reduce tamano a costa de capacidad; el 12B amplia parametros y contexto a 256K.

## Limitaciones y advertencias

- La cuantizacion QAT mobile-optimized puede introducir degradacion sutil de calidad frente al modelo en bfloat16 en tareas de razonamiento complejo o codigo largo.
- La model card no especifica el dataset de entrenamiento ni sesgos conocidos; se recomienda evaluacion propia en dominios sensibles.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente en tareas de razonamiento factual sin contexto.
- Disponibilidad de audio limitada al tamano E4B (no aplica a otros tamanos de la familia).
- El autor del repositorio es EthicalSecurity-Agency-ceo, no Google DeepMind: conviene verificar integridad de los pesos frente al checkpoint base `google/gemma-4-E4B-it-qat-mobile-transformers`.
- Estado del repo: 0 descargas y 0 likes; sin validacion comunitaria.
- Licencia Apache 2.0, pero la model card enlaza a la "Gemma 4 License" en ai.google.dev; confirmar terminos de uso comercial aplicables al modelo base.
- No se han publicado benchmarks especificos para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B-it-qat-mobile-ct
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Coleccion Gemma 4 QAT Mobile: https://huggingface.co/collections/google/gemma-4-qat-mobile
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
