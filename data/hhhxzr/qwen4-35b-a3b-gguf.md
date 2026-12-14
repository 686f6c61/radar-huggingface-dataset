# Hhhxzr/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con solo 3.000 millones activados por token, lo que lo sitúa en la categoría de modelos ultra-dispersos orientados a inferencia eficiente. A esto se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones de un módulo MTP (multi-token prediction) para decodificación especulativa.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está diseñado para aplicaciones agénticas de largo horizonte, generación de código visual (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de knowledge work que requieren múltiples pasos de razonamiento.

Esta ficha concreta corresponde a la cuantización GGUF publicada por el usuario Hhhxzr, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio ocupa 744,4 GB e incluye múltiples niveles de cuantización, además de soporte para offload del Engram a SSD y decodificación especulativa MTP integrada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); niveles concretos no disponibles en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 cabeza de clave compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256.

La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding). El embedding n-gram (bigramas y trigramas en la capa 2) alcanza los 10.000.000 de entradas y mejora la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y está integrado en cada cuantización para acelerar la inferencia mediante decodificación especulativa. El modelo se entrenó en dos fases (preentrenamiento y postentrenamiento); no se dispone del número exacto de tokens ni de la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes gracias al codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido código para entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples rondas de interacción y menor número de turnos por tarea.
- Soporte nativo de contexto extremadamente largo (1M tokens) para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa MTP integrada para reducir latencia.
- Offload del Engram a SSD para reducir uso de RAM/VRAM en despliegue local.
- Soporte multilingüe: no disponible en detalle en la información proporcionada.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz con contexto de repositorio completo gracias a su ventana de 1M tokens, adecuado para tareas de código visual donde se requiere coherencia entre múltiples archivos.
- Modelado 3D y desarrollo de videojuegos: la combinación de visión y generación de código permite interpretar capturas o bocetos y producir scripts para herramientas profesionales, con razonamiento multi-paso sobre el pipeline de assets.
- Agentes autónomos de knowledge work: tareas de larga duración (investigación, redacción de informes, extracción de datos) que requieren decenas de pasos con memoria de contexto extensa y bajo coste por tarea gracias a los 3B parámetros activos.
- Análisis de documentos masivos: procesamiento de contratos, expedientes o bases de conocimiento de cientos de miles de tokens en una sola pasada, sin necesidad de chunking agresivo.
- Asistencia técnica multi-turno: conversaciones prolongadas con historial extenso donde la atención lineal y la caché reducida mantienen latencia y memoria acotadas.
- Despliegue local en estaciones de trabajo: con cuantización de 3 bits y offload del Engram a SSD, el modelo puede ejecutarse en entornos con 18 GB de RAM según la documentación de Unsloth, útil para prototipado y uso personal sin GPU de datacenter.
- Generación de código en pipelines de CI/CD: integración mediante llama.cpp o Unsloth Desktop para tareas de revisión, generación de tests y parcheo automatizado, aunque el soporte de tool calling no está confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B «se están finalizando y se actualizarán en esta sección».

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio GGUF ocupa 744,4 GB e incluye múltiples niveles de cuantización. La documentación de Unsloth menciona que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM usando offload del Engram a SSD.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí en configuraciones de cuantización agresiva con offload, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); vLLM, TGI y Ollama no se confirman en la información disponible.
- Latencia y throughput: no disponibles. El modelo incorpora MTP para decodificación especulativa y atención híbrida para reducir la huella de caché, lo que debería mejorar el throughput en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | GGUF en HF (repo de terceros) |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos de tamaño similar no está verificado.
- El repositorio GGUF es una cuantización de terceros (usuario Hhhxzr) generada con herramientas de Unsloth; la calidad puede variar respecto al modelo base en safetensors.
- El tamaño del repositorio (744,4 GB) implica requisitos de almacenamiento considerables y descargas largas.
- La cuantización introduce pérdida de precisión; los niveles más agresivos pueden degradar el razonamiento y la fidelidad en contextos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que indique el modelo base.
- El soporte de tool calling y function calling no está confirmado explícitamente en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las herramientas de cuantización utilizadas.
- El uso del modo de pensamiento (etiquetas think) incrementa el consumo de tokens; los niveles de esfuerzo deben ajustarse según la tarea para controlar costes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hhhxzr/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
