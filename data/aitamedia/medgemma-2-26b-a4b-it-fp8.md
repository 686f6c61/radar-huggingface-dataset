# aitamedia/medgemma-2-26B-A4B-it-FP8

## Resumen

MedGemma 2 26B-A4B-it-FP8 es una versión cuantizada a 8 bits (FP8, E4M3) del modelo multimodal médico google/medgemma-2-26B-A4B-it, publicada por el usuario aitamedia. No es un modelo nuevo ni un fine-tune: la arquitectura, el tokenizador y la plantilla de chat son idénticos al checkpoint original, y únicamente los pesos de las capas lineales del decodificador de texto se han convertido de BFloat16 a FP8 mediante cuantización post-entrenamiento con llm-compressor.

El modelo base es un Gemma 4 multimodal de tipo Mixture-of-Experts disperso (26B parámetros totales, aproximadamente 4B activos) con un codificador de visión, orientado a tareas de image-text-to-text conversacional en el ámbito sanitario. La cuantización reduce el tamaño en disco de unos 51,6 GB (BF16) a unos 27,2 GB, un 47% menos, lo que facilita el despliegue en infraestructura con soporte nativo de FP8.

Su relevancia radica en que permite servir un modelo médico multimodal de 26B con menor huella de memoria y mayor rendimiento en GPUs Ada, Hopper o Blackwell, manteniendo la fidelidad del enrutamiento de expertos y del codificador visual al dejar esas componentes en BFloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4: decodificador de texto Mixture-of-Experts disperso + codificador de visión (multimodal) |
| Parametros totales | 26B (25.805.936.206 según metadatos del Hub) |
| Parametros activos | ~4B |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de uso emplean max_model_len=8192) |
| Tipos de cuantizacion | FP8 (E4M3) en pesos de capas lineales con escala simétrica por canal de salida; activaciones FP8 dinámicas por token; embeddings, lm_head, routers MoE, vision tower y proyector multimodal en BFloat16 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use de Google) |
| Formato de pesos | safetensors en formato compressed-tensors; librería vllm |

## Arquitectura y entrenamiento

El checkpoint deriva de google/medgemma-2-26B-A4B-it, un modelo Gemma 4 multimodal que combina un decodificador de texto con arquitectura Mixture-of-Experts dispersa (26B parámetros totales, ~4B activos por token) y un codificador de visión con proyector multimodal. El pipeline declarado es image-text-to-text en modo conversacional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de este repositorio es la cuantización: se aplicó llm-compressor en modo one-shot con el modificador QuantizationModifier y el esquema FP8_DYNAMIC. Los pesos de las capas lineales se cuantizan a FP8 (E4M3) con escala simétrica por canal de salida calculada directamente a partir de los pesos, sin dataset de calibración (cuantización data-free). Las activaciones se cuantizan dinámicamente en inferencia, por token. Se excluyen explícitamente de la cuantización lm_head, los routers MoE, el vision tower, el proyector multimodal y los embeddings, con el objetivo de preservar el enrutamiento de expertos y la fidelidad de las características de imagen. La receta exacta está en recipe.yaml y el esquema serializado en quantization_config de config.json.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text): el modelo acepta imágenes y texto como entrada.
- Razonamiento clínico y asistencia médica conversacional, según el propósito del modelo base MedGemma.
- Procesamiento de imágenes médicas a través del codificador de visión y el proyector multimodal, ambos mantenidos en BFloat16.
- Enrutamiento de expertos MoE preservado al no cuantizar las capas router.
- Soporte de conversaciones multi-turno mediante plantilla de chat heredada del modelo base.
- Compatibilidad con servidores OpenAI-compatible a través de vLLM.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia médica conversacional con imágenes: el modelo puede recibir radiografías, fotografías clínicas o informes escaneados junto con preguntas en lenguaje natural y generar respuestas conversacionales, gracias a su pipeline image-text-to-text y a su codificador visual intacto en BFloat16.
- Triaje y orientación clínica preliminar: integrado en un servidor vLLM OpenAI-compatible, puede atender consultas multi-turno donde el usuario describe síntomas y adjunta imágenes, sirviendo como primera capa de orientación antes de derivar a un profesional.
- Análisis de documentación clínica con imágenes: extracción y resumen de información de informes, recetas o resultados de laboratorio escaneados, aprovechando la combinación de visión y decodificador de texto.
- Despliegue en infraestructura con GPUs Ada, Hopper o Blackwell: la cuantización FP8 reduce la huella de memoria en un 47% respecto al BF16, lo que permite servir el modelo de 26B en GPUs con soporte nativo de FP8 y menor número de dispositivos.
- Investigación en IA médica multimodal: el checkpoint sirve como referencia reproducible para estudiar el impacto de la cuantización FP8 en tareas clínicas, ya que la receta de cuantización es pública y regenerable.
- Evaluación comparativa de cuantizaciones: al mantener routers, visión y embeddings en BF16, es adecuado para medir la degradación introducida por FP8 en el decodificador de texto frente al checkpoint original.
- Servicio de chat médico con API compatible con OpenAI: mediante vllm serve con --max-model-len 8192, se puede exponer el modelo como endpoint estándar para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 27,2 GB en disco en FP8, frente a unos 51,6 GB del BF16. La VRAM real depende de la longitud de contexto y del tamaño del KV-cache; el autor menciona la opción kv_cache_dtype="fp8" para reducir a la mitad la memoria del KV-cache.
- GPU recomendadas: hardware con soporte nativo de FP8, es decir, Compute Capability ≥ 8.9 (Ada, Hopper, Blackwell y generaciones posteriores). Ejemplos: RTX 4090 (Ada), L40S, A100 no tiene FP8 nativo (Ampere, CC 8.0), H100 (Hopper), B200 (Blackwell).
- Cabe en consumer GPU: sí, en GPUs Ada como la RTX 4090 (24 GB) siempre que el tamaño de contexto y el KV-cache se ajusten al presupuesto de memoria; con contextos largos puede requerir cuantizar el KV-cache o usar GPUs de mayor VRAM.
- Opciones de despliegue: vLLM (librería declarada en el repositorio, con servidor OpenAI-compatible y API Python). No se mencionan otras opciones como llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aitamedia/medgemma-2-26B-A4B-it-FP8 | 26B totales, ~4B activos (MoE) | No disponible | FP8 (E4M3), compressed-tensors | health-ai-developer-foundations | Público en Hugging Face |
| google/medgemma-2-26B-A4B-it | 26B totales, ~4B activos (MoE) | No disponible | BFloat16 | health-ai-developer-foundations | Acceso restringido (access-gated) en Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al checkpoint base: misma arquitectura, tokenizador y plantilla de chat, pero con pesos FP8 y un 47% menos de tamaño en disco. No se dispone de información sobre otros modelos médicos multimodales comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: hereda los Health AI Developer Foundations Terms of Use de Google, con restricciones de uso en la Sección 3.2 y políticas de uso prohibido. La cuantización no altera ni relaja dichos términos.
- El repositorio incluye copia de LICENSE y NOTICE conforme a la Sección 3.1 de los términos; es obligatorio revisarlos antes de cualquier uso.
- Requiere hardware con FP8 nativo (Compute Capability ≥ 8.9); en GPUs Ampere o anteriores no se puede aprovechar la cuantización FP8 de forma nativa.
- Al ser una cuantización data-free sin calibración, no se han publicado evaluaciones del impacto en precisión clínica frente al checkpoint BF16; existe riesgo de degradación no medida en tareas médicas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en un dominio clínico donde errores pueden tener consecuencias graves; no debe usarse como sustituto del juicio profesional.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- El modelo base está access-gated en Hugging Face, lo que afecta a la reproducibilidad de la receta de cuantización sin solicitar acceso previo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- Las advertencias sobre uso médico responsable del modelo base aplican igualmente a esta versión cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aitamedia/medgemma-2-26B-A4B-it-FP8
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia (Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- config.json del checkpoint: https://huggingface.co/aitamedia/medgemma-2-26B-A4B-it-FP8/blob/main/config.json
- recipe.yaml del checkpoint: https://huggingface.co/aitamedia/medgemma-2-26B-A4B-it-FP8/blob/main/recipe.yaml
- LICENSE del checkpoint: https://huggingface.co/aitamedia/medgemma-2-26B-A4B-it-FP8/blob/main/LICENSE
- NOTICE del checkpoint: https://huggingface.co/aitamedia/medgemma-2-26B-A4B-it-FP8/blob/main/NOTICE
