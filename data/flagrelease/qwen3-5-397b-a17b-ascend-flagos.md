# FlagRelease/Qwen3.5-397B-A17B-ascend-FlagOS

## Resumen

Qwen3.5-397B-A17B es un modelo de lenguaje multimodal de tipo causal con codificador de visión, desarrollado por Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina Gated Delta Networks (atención lineal) con una mezcla de expertos dispersa (MoE) de 512 expertos, de los cuales se activan 10 enrutados más 1 compartido, lo que da un total de 397.000 millones de parámetros con solo 17.000 millones activos por token. Esta configuración busca alto rendimiento con coste de inferencia reducido.

El modelo destaca por su fusión temprana de tokens multimodales, que según la model card le permite igualar a Qwen3 en razonamiento y superar a Qwen3-VL en tareas de visión, razonamiento, código y agentes. Su ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens, y declara soporte para 201 idiomas y dialectos. La versión publicada en este repositorio, FlagRelease/Qwen3.5-397B-A17B-ascend-FlagOS, es una conversión de los pesos para el stack Ascend/FlagOS, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con MoE disperso |
| Parametros totales | 397B (403.397.928.944 según metadatos del Hub) |
| Parametros activos | 17B |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 806,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal multimodal con 60 capas organizadas en un patrón repetido de 15 bloques: tres bloques de (Gated DeltaNet → MoE) seguidos de un bloque de (Gated Attention → MoE). La dimensión oculta es 4096, con embedding de tokens de 248.320 (con padding). Las Gated DeltaNet tienen 64 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128; las Gated Attention tienen 32 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64. La MoE tiene 512 expertos, con dimensión intermedia de 1024, activando 10 expertos enrutados más uno compartido por token. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (visión y texto) y un escalado de RL en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La model card menciona una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto, y frameworks de RL asíncronos para orquestación de agentes a gran escala. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multilingüe en 201 idiomas y dialectos.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión con fusión temprana.
- Razonamiento avanzado, código y matemáticas, con paridad declarada frente a Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento y visión.
- Soporte de tool calling y uso adaptativo de herramientas (según la versión gestionada Qwen3.5-Plus).
- Capacidades de agente y razonamiento multi-paso, respaldadas por el entrenamiento de RL en entornos multiagente.
- Contexto largo: 262.144 tokens nativos y hasta 1.010.000 tokens extensibles.
- Decodificación especulativa mediante MTP (multi-token prediction).
- Modo de pensamiento (thinking) disponible en la familia Qwen3.5; la model card no detalla etiquetas concretas para esta variante.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) y en 201 idiomas, lo que permite mantener historiales extensos y atender usuarios de múltiples regiones sin cambiar de modelo.
- Generación de código en producción: con soporte de tool calling y razonamiento multi-paso, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos de larga duración: el entrenamiento con RL en entornos de millones de agentes y la ventana extensible a 1M de tokens lo hacen adecuado para tareas que requieren planificación y ejecución de muchos pasos con estado persistente.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas, facturas o documentación técnica combinando visión y razonamiento.
- Investigación multimodal: la fusión temprana de tokens y la paridad con modelos solo de texto lo convierten en una base para experimentos que mezclan visión y lenguaje en un mismo modelo.
- Despliegue en infraestructura Ascend: esta variante FlagOS está pensada para ejecutarse en el stack Ascend, lo que facilita su uso en entornos con aceleradores Huawei.
- Asistencia en investigación científica y matemáticas: el razonamiento de contexto largo permite trabajar con papers extensos y derivaciones complejas en una sola pasada.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con GPT5.2, Claude 4.5 Opus, Gemini-3 Pro, Qwen3-Max-Thinking y K2.5-1T-A32B. Los datos disponibles en la información proporcionada se limitan a la categoría Knowledge:

| Benchmark | GPT5.2 | Claude 4.5 Opus | Gemini-3 Pro | Qwen3-Max-Thinking | K2.5-1T-A32B | Qwen3.5-397B-A17B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 87,4 | 89,5 | 89,8 | 85,7 | 87,1 | no disponible |

El resto de categorías y benchmarks de la tabla original no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 397B parámetros totales y 17B activos, el peso completo en safetensors ocupa 806,8 GB, por lo que la inferencia en precisión completa requiere múltiples aceleradores de gran memoria.
- GPU recomendadas: no disponible en la información proporcionada. Esta variante está orientada al stack Ascend/FlagOS, por lo que se espera su despliegue en aceleradores Ascend de Huawei.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio (806,8 GB) no es viable en GPU de consumo sin cuantización agresiva, y no se documentan cuantizaciones para esta variante.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-397B-A17B (esta variante) | 397B totales / 17B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Hugging Face (FlagRelease) |
| Qwen3-Max-Thinking | no disponible | no disponible | no disponible | API de Alibaba Cloud |
| K2.5-1T-A32B | 1T totales / 32B activos | no disponible | no disponible | no disponible |
| Qwen3.5-Plus | no disponible | 1M por defecto | no disponible | API de Alibaba Cloud Model Studio |

En la tabla de benchmarks de la model card, Qwen3.5-397B-A17B se compara con GPT5.2, Claude 4.5 Opus, Gemini-3 Pro, Qwen3-Max-Thinking y K2.5-1T-A32B; en MMLU-Pro, Qwen3.5-397B-A17B no tiene valor publicado en la información disponible, mientras que sus competidores se sitúan entre 85,7 y 89,8.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; como todo modelo generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens y la extensión hasta 1.010.000 tokens puede degradar la calidad; el soporte de 201 idiomas no garantiza el mismo rendimiento en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es una conversión de terceros (FlagRelease) y no se detalla si los pesos originales tienen condiciones adicionales; el enlace de licencia apunta al repositorio oficial de Qwen.
- Caveats para producción: esta variante está optimizada para Ascend/FlagOS; el despliegue en GPU NVIDIA puede requerir conversiones adicionales. El modelo no tiene descargas ni likes en el Hub en el momento de la consulta, lo que sugiere una validación comunitaria limitada. No se documentan cuantizaciones oficiales para esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-397B-A17B-ascend-FlagOS
- Repositorio oficial del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio: https://modelstudio.alibabacloud.com/
- Guía de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation
