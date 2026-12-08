# jacksrim/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos. El modelo activa 3.000 millones de parámetros por token sobre un total de 35.000 millones, e incorpora además 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). La versión aquí descrita es una cuantización GGUF publicada por el usuario jacksrim, derivada del modelo base Qwen/Qwen4-35B-A3B.

La relevancia del modelo reside en su ventana de contexto nativa de 1.048.576 tokens, posible gracias al diseño de atención híbrida que reduce drásticamente la huella de caché KV en secuencias largas. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de conocimiento que requieren múltiples rondas de interacción. La eficiencia de tokens se presenta como una mejora sustancial respecto a generaciones anteriores.

Esta ficha describe la cuantización GGUF publicada en el repositorio jacksrim/Qwen4-35B-A3B-GGUF, que ocupa 743,7 GB e incluye variantes de cuantización generadas con la metodología Unsloth Dynamic v3.1. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y módulo MTP |
| Parámetros totales | 35B (lenguaje) + 20B (embeddings n-gram) + 2B (MTP); 56.376.690.560 según safetensors del modelo base |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente una variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con una disposición de 10 bloques compuestos, cada uno formado por 3 subcapas de Gated DeltaNet seguidas de MoE y 1 subcapa de Qwen Sparse Attention seguida de MoE. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión RoPE de 64 y una estructura de indexador MQA (4 cabezas de query, 1 cabeza de clave compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

Los embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa opcional integrada en cada cuantización para acelerar la inferencia. El modelo se sometió a preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card indica que los resultados de benchmarks están pendientes de finalización.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en distintos niveles de esfuerzo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión.
- Generación de código, incluido código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos y múltiples rondas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto extremadamente largo de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificación especulativa mediante MTP opcional para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones prolongadas gracias a su contexto de 1M tokens y a su entrenamiento orientado a productividad sostenida, adecuado para automatizar flujos de trabajo de conocimiento.
- Análisis de repositorios y documentación extensa: con 1.048.576 tokens de contexto nativo, puede procesar bases de código completas o corpus documentales sin fragmentación, reduciendo la pérdida de coherencia entre archivos.
- Desarrollo frontend y prototipado visual: al combinar codificador de visión y generación de código, puede interpretar capturas o maquetas y producir código de interfaz, lo que lo hace útil en pipelines de diseño a código.
- Generación de código en producción: su capacidad de razonamiento multi-paso y su eficiencia de tokens permiten integrarlo en pipelines de CI/CD para revisión, generación de tests y corrección de errores con menos rondas de interacción.
- Despliegue local en hardware de consumo: la cuantización GGUF de 3 bits con offload de Engram a SSD permite ejecutar el modelo con 18 GB de RAM, habilitando asistentes privados en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos largos con imagen: al aceptar entrada imagen-texto, puede extraer y razonar sobre información de informes escaneados, gráficos y tablas dentro de un mismo contexto extenso.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras en el uso de herramientas profesionales para estos dominios, aplicable a la generación de scripts y assets en pipelines creativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD. Para cuantizaciones mayores se requiere más memoria; el repositorio completo ocupa 743,7 GB.
- El modelo base tiene 56.376.690.560 parámetros según safetensors, por lo que la inferencia en precisión completa requiere múltiples GPUs de datacenter (A100 80 GB, H100 80 GB) o agregados de memoria muy superiores.
- GPU de consumo: la variante de 3 bits con offload a SSD está pensada para hardware de consumo con 18 GB de RAM; no se especifican modelos de GPU concretos.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop, según la model card. No se mencionan vLLM ni TGI para esta cuantización.
- Latencia y throughput: no disponibles. La model card menciona que el MTP integrado acelera la inferencia, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados; no es posible verificar el rendimiento real frente a modelos comparables.
- La model card no detalla la composición del dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- El repositorio GGUF no registra descargas ni interacciones, por lo que no hay validación comunitaria de la cuantización.
- El tamaño del repositorio (743,7 GB) implica requisitos de almacenamiento considerables y descargas prolongadas.
- El offload de Engram a SSD introduce dependencia de la velocidad del disco y puede afectar la latencia en comparación con la inferencia en memoria.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen/Qwen4-35B-A3B y las condiciones de la cuantización.
- La cuantización a 3 bits puede degradar la calidad respecto al modelo en precisión completa; la model card afirma que Unsloth Dynamic v3.1 preserva la precisión, pero no aporta métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos v3.0 (Unsloth): https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (Unsloth): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP (Unsloth): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
