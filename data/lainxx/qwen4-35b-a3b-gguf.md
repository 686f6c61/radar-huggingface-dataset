# lainxx/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, lo que lo sitúa en la gama de modelos eficientes para despliegue local y autoalojado. Esta ficha concreta corresponde a la cuantización GGUF publicada por el usuario lainxx, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs).

La relevancia del modelo radica en su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Además, incorpora embeddings de n-gramas (20.000 millones de parámetros adicionales) y un módulo MTP (Multi-Token Prediction) de 2.000 millones de parámetros para decodificación especulativa, orientado a mejorar la eficiencia en inferencia sin incrementar el coste computacional por token.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y tareas que requieren mantener contexto extenso durante múltiples interacciones. La licencia Apache 2.0 facilita su uso comercial, y el formato GGUF lo hace desplegable en hardware de consumo mediante llama.cpp o Unsloth Desktop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) + MoE, con codificador de visión |
| Parametros totales | 35B (modelo de lenguaje) + 20B embeddings de n-gramas + 2B MTP; 56.376.690.560 parámetros reales según safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona un GGUF de 3 bits que funciona con 18 GB de RAM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura combina 40 capas organizadas en un patrón de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La atención lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimensión de cabeza 128. La atención dispersa usa 16 cabezas para Q y 2 para KV con dimensión 256, presupuesto de 512 bloques (2048 tokens) y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida. La dimensión oculta es 2048, con embedding de tokens de 248.320 (padded) y embedding de n-gramas de 10.000.000 bigramas/trigramas en la capa 2.

El MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256. El módulo MTP consta de una capa entrenada con múltiples pasos para decodificación especulativa. El modelo se entrena en dos fases (preentrenamiento y postentrenamiento), aunque la model card no detalla el número de tokens ni la composición del dataset ni si se aplicó RLHF/DPO. La innovación principal es la combinación de atención lineal y dispersa para reducir la caché KV y habilitar contexto de un millón de tokens, junto con los embeddings de n-gramas que mejoran la calidad sin coste adicional de cómputo o memoria de acelerador.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento claramente separados y modo de razonamiento más conciso.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas sostenidas de productividad y conocimiento.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Ventana de contexto nativa de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificación especulativa integrada vía MTP en todas las cuantizaciones.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener una tarea de productividad durante muchas interacciones gracias a su contexto de 1M tokens y a su entrenamiento orientado a entregas sostenidas, lo que encaja en flujos de trabajo de conocimiento que duran horas o días.
- Desarrollo frontend asistido: genera componentes y código de interfaz, y su capacidad para manejar contexto extenso permite incluir toda la base de código relevante en la ventana sin truncar.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras específicas en el uso de software y herramientas profesionales para entregables visuales y creativos, por lo que puede asistir en la generación de scripts y assets.
- Análisis de documentos largos con visión: al combinar codificador de visión y contexto de 1M tokens, puede procesar informes escaneados, diagramas y texto extenso en una sola pasada.
- Despliegue local en hardware de consumo: la cuantización GGUF de 3 bits funciona con 18 GB de RAM según la model card, lo que permite ejecutarlo en estaciones de trabajo sin GPU de datacenter mediante llama.cpp o Unsloth Desktop.
- Automatización de atención al cliente multi-turno: la ventana de contexto permite conservar historiales largos y el modo de razonamiento conciso reduce el coste por interacción.
- Generación de código en pipelines de CI/CD: su eficiencia de tokens y su naturaleza MoE de 3B activos permiten integrarlo en tareas de revisión y generación de código con coste contenido, aunque el soporte de tool calling no está confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/RAM estimada: la model card menciona que un GGUF de 3 bits funciona con 18 GB de RAM mediante el offload de Engram a SSD que ofrece Unsloth Desktop. No se especifican cifras para otras cuantizaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? El dato de 18 GB de RAM sugiere que una cuantización de 3 bits podría caber en GPUs de consumo con 24 GB (por ejemplo, RTX 4090), aunque no está confirmado explícitamente.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop; el tag endpoints_compatible sugiere compatibilidad con endpoints, pero no se detallan otros motores como vLLM o TGI.
- Latencia y throughput: no disponible. La model card menciona que MTP acelera la inferencia, pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones específicas.
- Idiomas soportados: no disponibles; se desconoce la cobertura multilingüe real.
- Limitaciones de contexto: aunque la ventana nativa es de 1M tokens, el rendimiento efectivo en contextos muy largos no está verificado con benchmarks publicados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la cuantización de terceros.
- Caveat de producción: esta cuantización GGUF la publica un usuario independiente (lainxx) con 0 descargas y 0 likes en el momento de la ficha; no es una publicación oficial de Qwen, por lo que conviene validar la integridad y calidad de la cuantización antes de usarla en producción.
- El soporte de tool calling y function calling no está confirmado explícitamente en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lainxx/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
