# fiveflow/gemma-4-26B-A4B-it-AWQ-4bit

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0. Se trata de la variante de arquitectura Mixture-of-Experts (MoE) de la familia Gemma 4: cuenta con 25,2B parámetros totales y solo 3,8B parámetros activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste de inferencia mucho menor. Procesa entradas de texto, imagen y vídeo, y genera texto.

El repositorio analizado, `fiveflow/gemma-4-26B-A4B-it-AWQ-4bit`, es una cuantización AWQ de 4 bits del modelo instruction-tuned original `google/gemma-4-26B-A4B-it`, generada con la librería compressed-tensors y distribuida en formato safetensors para transformers. Su objetivo es reducir la huella de memoria del modelo para facilitar el despliegue en GPUs con menos VRAM sin renunciar a la ventana de contexto de 256K tokens ni a las capacidades multimodales del modelo base.

La relevancia de esta ficha radica en que combina tres factores poco habituales en modelos abiertos: arquitectura MoE eficiente, contexto de 256K tokens y soporte nativo de tool calling y modo de razonamiento configurable. La cuantización AWQ 4-bit lo hace accesible en hardware de gama alta de consumo, aunque con las advertencias de fidelidad que implica toda cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts y atención híbrida (sliding window local + atención global), p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 26.519.623.246 (según safetensors del repo); 25,2B según la model card del modelo base |
| Parametros activos | 3,8B (MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | AWQ 4 bits (compressed-tensors); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; no se detalla lista en el repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 30 capas, ventana deslizante de 1024 tokens y atención híbrida que intercala capas de atención local con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El vocabulario es de 262K tokens. La variante 26B A4B activa 3,8B parámetros por token, lo que la sitúa en un régimen de cómputo similar a un modelo denso de ~4B pero con la capacidad representacional de 25,2B.

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del modelo base indica que la familia incluye variantes pre-entrenadas e instruction-tuned, y que todos los modelos están diseñados como razonadores con modos de pensamiento configurables. La cuantización AWQ 4-bit del repo se generó con compressed-tensors y está pensada para inferencia con transformers; no se documentan en el repo detalles del proceso de calibración AWQ (tamaño del dataset de calibración, granularidad de grupo, etc.).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Procesamiento de imagen con soporte de relación de aspecto y resolución variables.
- Procesamiento de vídeo (según la model card del modelo base).
- Generación de código y tareas de programación, con mejoras declaradas en benchmarks de coding.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso para flujos autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas.
- No soporta audio en esta variante (el audio es nativo solo en E2B, E4B y 12B).

## Casos de uso

- Atención al cliente automatizada: la ventana de 256K tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos sin truncar, y el soporte del rol `system` facilita la configuración de políticas de respuesta.
- Análisis de documentos largos con imágenes: informes financieros, contratos o papers con figuras se pueden procesar en una sola pasada gracias a la entrada multimodal y al contexto extendido, extrayendo texto y datos de tablas o gráficos.
- Generación de código en producción: el soporte nativo de tool calling permite integrar el modelo en pipelines de CI/CD para revisión de parches, generación de tests o resolución de incidencias con acceso a herramientas externas.
- Agentes autónomos multi-paso: el modo de razonamiento y el function calling habilitan bucles de planificación-acción sobre APIs, con la ventaja de que solo 3,8B parámetros activos reducen el coste por paso en comparación con modelos densos equivalentes.
- Procesamiento de vídeo para moderación o catalogación: la entrada de vídeo permite clasificar y describir clips, generar metadatos o detectar contenido inapropiado en pipelines de moderación.
- Asistente multilingüe: con más de 140 idiomas, es adecuado para soporte global, traducción asistida o generación de contenido localizado sin modelos auxiliares.
- Despliegue en estación de trabajo con una sola GPU: la cuantización AWQ 4-bit reduce el peso a ~17 GB, lo que permite servir el modelo en GPUs de 24 GB para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base menciona mejoras en coding y capacidades agénticas, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,2 GB en safetensors AWQ 4-bit; en la práctica se necesita margen para el contexto KV y las activaciones, por lo que se recomienda al menos 20-24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la versión cuantizada; el modelo base sin cuantizar requiere bastante más memoria.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contextos limitados; en GPUs de 16 GB no es viable con esta cuantización.
- Opciones de despliegue: transformers con compressed-tensors (soporte declarado en el repo); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta cuantización AWQ concreta en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con 3,8B parámetros activos debería ofrecer un throughput superior a un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (este repo, AWQ 4-bit) | 26,5B / 3,8B | 256K | Texto, imagen, vídeo | Apache 2.0 | Hugging Face |
| Gemma 4 31B Dense | 30,7B / 30,7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B / 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | 4,5B efectivos / 4,5B | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Gemma 4 porque la información proporcionada no incluye datos de benchmarks ni de modelos de otros fabricantes. El 26B A4B se posiciona como la opción MoE de coste intermedio: más capaz que el 12B y el E4B, y con menor coste de inferencia que el 31B denso gracias a sus 3,8B parámetros activos.

## Limitaciones y advertencias

- La cuantización AWQ 4-bit puede degradar la fidelidad en tareas sensibles a precisión (matemáticas, código complejo, razonamiento largo) respecto al modelo base en BF16; no se han publicado evaluaciones de la degradación en este repo.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en contextos largos y en tareas de recuperación de hechos.
- No se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con datos web multilingües, es esperable que herede sesgos de esos datos.
- El soporte de audio no está disponible en esta variante; solo en E2B, E4B y 12B.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google y las condiciones de la cuantización del autor del repo.
- El repo tiene muy pocas descargas (40) y ningún like, y la model card está en coreano y es escasa; no hay garantías de mantenimiento ni de soporte por parte del autor.
- No se confirma compatibilidad con vLLM, llama.cpp u Ollama para esta cuantización concreta; el despliegue validado es transformers con compressed-tensors.
- El contexto de 256K requiere memoria KV considerable; en GPUs de 24 GB habrá que limitar la longitud efectiva de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiveflow/gemma-4-26B-A4B-it-AWQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
