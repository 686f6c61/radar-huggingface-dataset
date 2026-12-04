# hif1000/Qwen3.8-27B-SHI4-GGUF

## Resumen

Qwen3.8-27B-SHI4-GGUF es una cuantización del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario hif1000 en Hugging Face. Se trata de un checkpoint en formato GGUF generado con el esquema de cuantización Shifter (SHI4), un método de representación compacta orientado a cómputo nativo en enteros descrito en el paper arXiv:2611.33080. El modelo base es un transformer causal denso de 27B parámetros con codificador de visión, diseñado para tareas de razonamiento, código, trabajo profesional y agentes de largo horizonte.

La relevancia de esta ficha reside en que el checkpoint cuantizado no es compatible con llama.cpp estándar: requiere el runtime Shifter (Linux x86-64, glibc 2.35 o superior, CUDA y driver NVIDIA compatible) para su inferencia. Esto lo convierte en una opción específica para entornos que ya adoptan el ecosistema Shifter, y no en un GGUF intercambiable con las herramientas habituales de la comunidad.

El modelo base Qwen3.8-27B incorpora una arquitectura híbrida con capas Gated DeltaNet (atención lineal) y Gated Attention, contexto nativo de 262.144 tokens extensible hasta 1.000.000, control flexible de modo thinking y comprensión nativa de imagen y vídeo. La cuantización SHI4 reduce el peso del repositorio a 47,9 GB, aunque las especificaciones exactas de bits por parámetro no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 29.825.282.249 (dato real de safetensors del repo; el modelo base declara 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | SHI4 (Shifter, cuantización en enteros nativa); no compatible con llama.cpp estándar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Shifter) |
| Dimension oculta | 5.120 |
| Capas | 64 (16 × [3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)]) |
| Cabezas de atención | 24 Q / 4 KV, dimensión 256; DeltaNet 48 V / 16 QK, dimensión 128 |
| FFN intermedio | 17.408 |
| Embedding / salida | 248.320 (padded) |
| MTP | Entrenado con múltiples pasos (Multi-Token Prediction) |
| Tamano del repo | 47,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de visión integrado, construido sobre la base arquitectónica de Qwen3.5. Su layout híbrido alterna bloques de Gated DeltaNet (atención lineal con 48 cabezas V y 16 QK de dimensión 128) con bloques de Gated Attention clásica (24 cabezas Q, 4 KV, dimensión 256, RoPE de 64 dimensiones). Esta combinación busca eficiencia en contextos largos sin renunciar a la calidad de atención completa. El modelo incluye además Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa y acelera la generación.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento (el modelo base se distribuye como modelo post-entrenado en formato Transformers). La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO específicos. Sí se documenta el control flexible de thinking: modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`. La cuantización SHI4 aplicada por hif1000 sustituye la representación en coma flotante por enteros compactos según el método Shifter, cuyo paper describe "representaciones compactas para cómputo nativo en enteros".

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking configurable (activado por defecto, desactivable, con `reasoning_effort` ajustable).
- Comprensión nativa de imagen y vídeo, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas de código, con mejoras declaradas frente a Qwen3.5 y Qwen3.6.
- Tareas de trabajo profesional e investigación de largo horizonte.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares según la model card del modelo base.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Soporte de contexto largo: 262.144 tokens nativos, extensible a 1.000.000.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Análisis de documentos técnicos extensos: con 262.144 tokens de contexto nativo, el modelo puede ingerir manuales, papers o expedientes completos y responder preguntas con razonamiento multi-paso, útil en entornos legales, científicos o de ingeniería.
- Comprensión de vídeo de larga duración: la card declara soporte para vídeos de hasta una hora, lo que permite resumir sesiones, extraer acciones o auditar grabaciones sin segmentación manual.
- Agentes autónomos de largo horizonte: la mejora en planificación y manejo de feedback del entorno lo hace adecuado para pipelines que ejecutan tareas de varios pasos con verificación intermedia, como automatización de flujos de trabajo internos.
- Asistencia en programación en producción: integrable en herramientas de desarrollo compatibles con harnesses populares, con modo thinking ajustable para equilibrar latencia y profundidad de razonamiento según la tarea.
- Análisis de diagramas y documentos STEM: el codificador de visión nativo permite interpretar esquemas, gráficos y figuras técnicas en flujos de investigación o docencia.
- Investigación asistida: combinación de contexto largo, razonamiento configurable y retención de thinking histórico para revisiones bibliográficas o análisis comparativos de documentación extensa.
- Despliegue en infraestructura Shifter: equipos que ya operan el runtime Shifter pueden servir este GGUF con `shifter serve` para cargas de trabajo de texto y visión sin migrar a otro stack.

## Benchmarks y rendimiento

La model card del modelo base incluye una sección de resultados de benchmarks de texto, pero el contenido de la tabla no está disponible en la información proporcionada (solo se incluye el encabezado y estilos). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 47,9 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más overhead de contexto KV.
- GPU recomendadas: no especificadas en la información disponible; el runtime Shifter exige driver NVIDIA compatible y soporte CUDA.
- Cabe en consumer GPU: no confirmado; con 47,9 GB de pesos, no cabría en GPUs consumer de 24 GB sin mecanismos adicionales no documentados.
- Opciones de despliegue: exclusivamente Shifter (`pip install shifter-launcher` y `shifter serve hif1000/Qwen3.8-27B-SHI4-GGUF`). llama.cpp estándar no puede cargar estos ficheros. El modelo base en Transformers es compatible con vLLM, SGLang y TokenSpeed, pero esta cuantización concreta no.
- Entorno: Linux x86-64, glibc 2.35 o superior, Python 3.11 o superior (el launcher gestiona un entorno Python 3.12).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-SHI4-GGUF (este) | ~29,8B (declarado 27B) | 262.144 (ext. 1M) | Sí | Apache 2.0 | GGUF Shifter (solo Shifter) |
| Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | Sí | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen3.5 / Qwen3.6 (generaciones previas) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las generaciones previas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el GGUF SHI4 no carga en llama.cpp estándar ni en las herramientas habituales del ecosistema GGUF; requiere el runtime Shifter.
- Dependencia de plataforma: solo Linux x86-64 con glibc 2.35+ y driver NVIDIA compatible; no hay soporte documentado para macOS, Windows nativo ni CPU pura.
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Riesgo de alucinación: inherente a los modelos generativos; el modo thinking activado por defecto puede aumentar la latencia y no elimina errores factuales.
- Sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero el método de cuantización Shifter y su runtime pueden tener condiciones propias no detalladas en esta ficha; conviene revisar el repositorio del proyecto.
- Sin datos de benchmarks verificables para esta cuantización concreta: el rendimiento puede diferir del modelo base en Transformers.
- Contexto de 1M tokens: la extensión más allá de 262.144 requiere configuración adicional no detallada y puede degradar la calidad.
- El repositorio tiene 0 likes y 749 descargas, lo que sugiere validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Qwen3.8-27B-SHI4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión del card original: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Paper Shifter: https://arxiv.org/abs/2611.33080
- Guía de instalación de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Repositorio Shifter: https://github.com/yufenghuang/shifter
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
