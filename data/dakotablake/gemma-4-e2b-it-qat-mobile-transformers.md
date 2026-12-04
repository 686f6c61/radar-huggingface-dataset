# dakotablake/gemma-4-E2B-it-qat-mobile-transformers

## Resumen

Gemma 4 E2B IT QAT Mobile Transformers es una versión cuantizada y optimizada para dispositivos móviles del modelo Gemma 4 E2B en su variante instruction-tuned, desarrollada por Google DeepMind y publicada en Hugging Face por el usuario dakotablake. Se trata de un checkpoint de 2.335.794.755 parámetros totales (2,3B efectivos según la model card, que distingue entre parámetros efectivos y parámetros con embeddings) que emplea Quantization-Aware Training (QAT) para preservar una calidad cercana a bfloat16 reduciendo drásticamente los requisitos de memoria. El esquema de cuantización es wNa8o8, diseñado específicamente para hardware móvil, con capas de decodificación a 2 bits, cachés KV optimizadas y activaciones estáticas.

El modelo base es google/gemma-4-E2B-it, un modelo multimodal any-to-any que procesa texto, imagen y audio, y genera texto. La familia Gemma 4 introduce ventanas de contexto de 128K tokens para los modelos pequeños, soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables y soporte nativo de function calling y system prompt. Este checkpoint concreto está empaquetado en formato transformers con safetensors y etiquetado como 8-bit, con un tamaño de repositorio de 2,5 GB.

La relevancia de esta ficha radica en que representa una de las primeras distribuciones de Gemma 4 orientadas a ejecución en dispositivo (on-device), un segmento donde la eficiencia de memoria y el rendimiento por vatio son críticos. Al estar bajo licencia Apache 2.0, el modelo es apto para uso comercial, aunque conviene verificar los términos del enlace de licencia específico de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (sliding window local + atención global), Per-Layer Embeddings (PLE) y Proportional RoPE (p-RoPE) en capas globales |
| Parametros totales | 2.335.794.755 (2,3B efectivos; 5,1B con embeddings según model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | wNa8o8 (esquema móvil con capas de decodificación a 2 bits, KV cache optimizada y activaciones estáticas); etiquetado como 8-bit en Hugging Face |
| Idiomas soportados | Más de 140 idiomas (según model card del modelo base); no se detalla lista específica |
| Licencia | Apache 2.0 (con license_link a los términos de Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer multimodal con atención híbrida que intercala atención local de ventana deslizante (512 tokens en E2B) con atención global, garantizando que la capa final sea siempre global. Esta combinación busca el bajo coste de memoria de un modelo ligero sin renunciar a la comprensión de contexto largo. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos extensos. El modelo incorpora Per-Layer Embeddings (PLE), que otorgan a cada capa decodificadora su propio embedding pequeño por token; estas tablas son grandes pero solo se usan para búsquedas rápidas, lo que explica la diferencia entre parámetros efectivos y parámetros con embeddings.

El checkpoint ha pasado por Quantization-Aware Training, un proceso que simula la cuantización durante el entrenamiento para que el modelo cuantizado mantenga una calidad similar a bfloat16. La model card indica que existen cuatro variantes de checkpoints QAT (sin cuantizar Q4_0, GGUF Q4_0, móvil wNa8o8 y compressed-tensors w4a16); esta ficha corresponde a la variante móvil wNa8o8 en formato transformers. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen (con soporte de relación de aspecto y resolución variable) y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y capacidades agénticas mejoradas según la model card del modelo base.
- Soporte nativo de function calling y tool calling.
- Soporte nativo del rol system para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Procesamiento de vídeo (mencionado en las capacidades extendidas de la familia Gemma 4).
- Ejecución optimizada en dispositivo móvil gracias al esquema de cuantización wNa8o8.

## Casos de uso

- Asistentes en dispositivo móvil: el esquema wNa8o8 con capas de decodificación a 2 bits y activaciones estáticas reduce la huella de memoria, lo que permite ejecutar el modelo en teléfonos de gama alta sin conexión a la nube.
- Atención al cliente multimodal: el modelo puede procesar texto e imagen en conversaciones multi-turno dentro de su ventana de 128K tokens, útil para soporte técnico que requiera adjuntar capturas o fotos de producto.
- Transcripción y comprensión de audio en local: al soportar entrada de audio de forma nativa, puede emplearse en aplicaciones de notas de voz, accesibilidad o análisis de reuniones sin enviar datos a servidores externos.
- Asistentes de código en el editor: con soporte de function calling y capacidades de coding, puede integrarse en plugins de IDE para autocompletado, explicación de fragmentos y generación de tests.
- Agentes autónomos ligeros: la combinación de razonamiento configurable y tool calling permite construir agentes multi-paso que consulten APIs y ejecuten acciones en entornos con recursos limitados.
- Traducción y procesamiento multilingüe en el borde: con más de 140 idiomas, es adecuado para aplicaciones de traducción en dispositivos sin depender de servicios en la nube.
- Análisis de documentos con imagen y texto: la ventana de 128K tokens y la entrada de imagen permiten procesar documentos escaneados y extraer información estructurada en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,5 GB en formato safetensors; la variante móvil wNa8o8 está diseñada para minimizar el uso de VRAM mediante capas de decodificación a 2 bits y cachés KV optimizadas, aunque no se especifica una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño (2,3B efectivos) y el enfoque on-device, es previsible que funcione en hardware móvil y GPUs de consumo, pero no se confirman modelos concretos.
- Cabe en GPU de consumo: no confirmado explícitamente; el diseño móvil y el tamaño del repositorio (2,5 GB) sugieren que sí, pero no se dispone de datos verificados.
- Opciones de despliegue: transformers (librería declarada); la model card menciona variantes GGUF y compressed-tensors para vLLM, pero esta ficha concreta es el checkpoint móvil en transformers. No se confirman otras opciones como llama.cpp u Ollama para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E2B IT QAT Mobile (esta ficha) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | safetensors (transformers) |
| Gemma 4 E4B IT QAT Mobile | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | safetensors (transformers) |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | safetensors / GGUF / compressed-tensors |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | safetensors / GGUF / compressed-tensors |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks en la información disponible, por lo que no es posible verificar la calidad real frente a bfloat16 ni frente a modelos comparables.
- El esquema de cuantización wNa8o8 con capas de decodificación a 2 bits puede introducir degradación en tareas sensibles a la precisión numérica (matemáticas, código complejo), aunque el QAT está diseñado para mitigarlo.
- La model card no detalla sesgos conocidos ni el proceso de alineación (RLHF/DPO) del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación en esta ficha.
- La lista completa de idiomas soportados no está disponible; solo se indica "más de 140 idiomas".
- La licencia es Apache 2.0, pero el enlace de licencia apunta a los términos específicos de Gemma 4; conviene revisar dichos términos antes de uso comercial.
- El modelo está optimizado para hardware móvil; su rendimiento en servidores con GPUs de datacenter no está documentado.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dakotablake/gemma-4-E2B-it-qat-mobile-transformers
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección Gemma 4 QAT Mobile en Hugging Face: https://huggingface.co/collections/google/gemma-4-qat-mobile
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT para Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
