# 987w7ywt78w87/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por Alibaba Qwen, publicado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones adicionales de embeddings n-gram y 2.000 millones para decodificación especulativa MTP. Su arquitectura híbrida combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida.

La ficha que nos ocupa corresponde a una cuantización GGUF del modelo base, generada con la metodología Unsloth Dynamic v3.1, orientada a inferencia local y autoalojada. El repositorio tiene un tamaño de 734,9 GB y, pese a su nombre comercial, los pesos en safetensors del modelo base suman 56.376.690.560 parámetros reales, lo que refleja la inclusión de los embeddings n-gram y las capas MTP en el recuento.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte: tareas de conocimiento sostenidas, desarrollo de frontend, modelado 3D, desarrollo de videojuegos y flujos con herramientas profesionales. Su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen relevante para equipos que necesitan desplegar un modelo multimodal de contexto millonario en infraestructura propia sin costes de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y Gated Residual |
| Parametros totales | 56.376.690.560 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente un GGUF de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); el modelo base en safetensors |
| Dimension oculta | 2048 |
| Capas | 40, en layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Expertos | 256 totales, 8 enrutados + 1 compartido, dimensión intermedia 512 |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas en capa 2) |
| Cabezas de atención lineal | 32 para V, 16 para QK, dimensión 128 |
| Cabezas de atención dispersa | 16 para Q, 2 para KV, dimensión 256, presupuesto 512 bloques / 2048 tokens |
| MTP | 1 capa, entrenada con múltiples pasos |
| Pipeline | image-text-to-text (multimodal con codificador de visión) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention (atención dispersa con indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). Esta combinación reduce el coste de atención en secuencias largas y disminuye el footprint de caché KV, lo que permite sostener el contexto nativo de 1.048.576 tokens. La capa MoE tiene 256 expertos con 8 enrutados más 1 compartido y dimensión intermedia 512, lo que mantiene el coste de cómputo por token en torno a los 3.000 millones de parámetros activos. Se añade un Gated Residual con 4 ramas y rango de cuello de botella 256.

Una innovación destacable son los embeddings n-gram: una tabla de 10.000.000 de bigramas y trigramas insertada en la capa 2, que mejora la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador. La decodificación especulativa MTP (multi-token prediction) está integrada en una capa entrenada con múltiples pasos y se incluye en cada cuantización para acelerar la inferencia. El modelo se entrena en dos fases, preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. El modelo base incluye un codificador de visión, por lo que el pipeline es image-text-to-text.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modos de esfuerzo (effort levels) claramente separados y pensamiento más conciso.
- Comprensión de imágenes gracias al codificador de visión del modelo base (pipeline image-text-to-text).
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas de conocimiento.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más breve por ronda.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y repositorios extensos.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Decodificación especulativa MTP integrada para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener tareas de productividad sostenidas durante muchas interacciones gracias a su ventana de 1.048.576 tokens, lo que permite arrastrar todo el contexto de un proyecto sin truncar.
- Desarrollo de frontend asistido: con capacidades declaradas para código visual y creativo, puede generar y revisar componentes de interfaz integrados en pipelines de CI/CD, usando el contexto largo para razonar sobre todo el repositorio.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento con software y herramientas profesionales, por lo que encaja en flujos que combinan código, activos y documentación técnica extensa.
- Análisis de documentos multimodales: al ser image-text-to-text, puede procesar capturas, diagramas y documentación escaneada junto con texto largo en una sola ventana.
- Despliegue local y autoalojado: la cuantización GGUF de Unsloth Dynamic v3.1 y el offload de Engram a SSD permiten ejecutar un GGUF de 3 bits en 18 GB de RAM, lo que habilita estaciones de trabajo sin GPU de datacenter.
- Agentes autónomos con muchas rondas: la eficiencia de tokens y la reducción de rondas de interacción abaratan tareas agénticas de varias horas frente a modelos que requieren más iteraciones.
- Atención al cliente técnica multi-turno: el contexto millonario permite conservar historial completo, manuales y tickets previos sin resumir, reduciendo pérdida de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo GGUF ocupa 734,9 GB, lo que sugiere múltiples variantes de cuantización; la model card menciona explícitamente un GGUF de 3 bits ejecutable en 18 GB de RAM gracias al offload de Engram a SSD.
- GPU recomendadas: no disponible en la información proporcionada. Por el perfil (3B activos, contexto millonario), se beneficiaría de GPU con memoria amplia para KV cache, pero no hay lista oficial.
- ¿Cabe en GPU de consumo? El GGUF de 3 bits se cita como ejecutable en 18 GB de RAM, lo que apunta a que puede correr en equipos con 24 GB o más combinando RAM y VRAM; no hay confirmación oficial por modelo de GPU.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop son las vías indicadas en la model card. vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: no disponible. La model card afirma que MTP acelera la inferencia y que la arquitectura reduce el footprint de caché, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (MoE multimodal con contexto millonario) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No hay benchmarks publicados: cualquier afirmación de rendimiento relativo debe tomarse con cautela hasta que Qwen publique resultados.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe fuera del inglés sin validación propia.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas agénticas de largo horizonte conviene añadir verificación externa.
- El recuento de parámetros real (56,4B) incluye embeddings n-gram y MTP, por lo que el tamaño en disco y en memoria es mayor de lo que sugiere el nombre "35B-A3B".
- El offload de Engram a SSD introduce dependencia de almacenamiento rápido; en discos lentos el rendimiento puede degradarse.
- La cuantización GGUF puede reducir precisión frente al modelo base en safetensors; Unsloth afirma superior accuracy para su método Dynamic v3.1, pero no hay cifras independientes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si añaden restricciones adicionales.
- Repositorio con 0 descargas y 1 like: es una cuantización recién publicada, sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/987w7ywt78w87/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (offload a SSD): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
