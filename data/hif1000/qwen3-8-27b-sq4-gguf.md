# hif1000/Qwen3.8-27B-SQ4-GGUF

## Resumen

Qwen3.8-27B-SQ4-GGUF es una cuantización del modelo denso Qwen3.8-27B, publicada por el usuario hif1000 mediante el esquema de cuantización Shifter, que da lugar a un fichero GGUF de 53,1 GB. El modelo base, desarrollado por el equipo Qwen, es un transformer causal denso de 27.332.234.240 parámetros (unos 27B) con codificador de visión nativo, 64 capas y una disposición híbrida que alterna bloques Gated DeltaNet (atención lineal) y Gated Attention. Su contexto nativo es de 262.144 tokens, extensible hasta 1.000.000.

La relevancia de esta ficha concreta no está en el modelo base, sino en el formato: SQ4 es una cuantización de 4 bits que, según el autor, no es cargable por llama.cpp estándar y requiere el runtime Shifter (Linux x86-64, CUDA). El checkpoint se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, pero la dependencia de un runtime específico condiciona por completo su despliegue en producción.

El modelo resuelve tareas de generación de texto, razonamiento, código, trabajo profesional y agentes de horizonte largo, además de comprensión de imágenes y vídeo. Incluye control flexible de modo thinking (activo por defecto, desactivable por petición y ajustable mediante `reasoning_effort`), lo que lo hace adecuado para pipelines donde se quiere equilibrar latencia y profundidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.332.234.240 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | SQ4 (Shifter, 4 bits); el repo solo publica el fichero SQ4 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-SQ4.gguf`), 53,1 GB de repo |
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Cabezas de atencion (GQA) | 24 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V, 16 para QK; dimension de cabeza 128 |
| FFN intermedio | 17.408 |
| Embedding / LM output | 248.320 (padded) |
| MTP (Multi-Token Prediction) | Entrenado con múltiples pasos |
| Runtime requerido | Shifter (Linux x86-64, glibc ≥ 2.35, CUDA); llama.cpp estándar no carga estos ficheros |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con codificador de visión, entrenado en dos etapas (pre-entrenamiento y post-entrenamiento). La innovación estructural principal es la disposición híbrida de capas: por cada cuatro bloques, tres usan Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK) y uno usa Gated Attention clásica con GQA (24 cabezas Q, 4 KV). Esta combinación reduce el coste de atención en contextos largos manteniendo la calidad de la atención completa en una de cada cuatro capas. El modelo incorpora además Multi-Token Prediction (MTP) entrenado con varios pasos, lo que habilita decodificación especulativa nativa y mejora el throughput.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación posteriores. La model card del modelo base menciona mejoras en tareas agénticas de horizonte largo y en el manejo de feedback del entorno, lo que sugiere un post-entrenamiento orientado a agentes, pero sin cifras publicadas. La cuantización SQ4 es una transformación del checkpoint original: no reentrena el modelo, sino que compacta las representaciones para cómputo entero nativo según el paper de Shifter (arXiv:2611.33080).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activado por defecto y desactivable por petición.
- Control de profundidad de razonamiento mediante el parámetro `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Generación y edición de código, con mejoras declaradas en tareas de programación y trabajo profesional.
- Comprensión nativa de imágenes y vídeo: diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Ejecución agéntica: planificación autónoma, manejo de feedback del entorno y finalización fiable de tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (sin detallar cuáles en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica del modelo lo hace probable.
- Decodificación especulativa nativa gracias al entrenamiento con MTP.

## Casos de uso

- Agentes autónomos de horizonte largo: el modelo puede planificar y ejecutar tareas de varios pasos con feedback del entorno, apoyándose en su contexto de 262.144 tokens para mantener el estado de la tarea y el historial de acciones.
- Análisis de documentos técnicos y diagramas STEM: el codificador de visión permite extraer información de figuras, tablas y esquemas en informes de ingeniería o papers, combinándola con razonamiento textual.
- Procesamiento de vídeo de larga duración: con soporte de vídeos de hasta una hora, es adecuado para resumir reuniones, analizar grabaciones de clases o auditar material audiovisual.
- Generación de código en pipelines de integración: el modelo puede integrarse en flujos de revisión de código y generación de parches, con el modo thinking desactivado para reducir latencia en tareas simples.
- Asistencia en investigación: síntesis de literatura, extracción de datos de figuras y comparación de resultados entre papers, aprovechando contexto largo y visión.
- Atención al cliente técnica multi-turno: conversaciones prolongadas con historial extenso gracias a la ventana de contexto, con razonamiento ajustable según la complejidad de la consulta.
- Despliegue en hardware limitado: la cuantización SQ4 reduce el peso a 53,1 GB, lo que permite ejecutar un modelo de 27B en GPUs de gama alta de consumo o en nodos con menos VRAM que el checkpoint original, siempre que se use el runtime Shifter.

## Benchmarks y rendimiento

La model card del modelo base incluye una sección de benchmarks de rendimiento textual, pero los datos numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero SQ4 ocupa 53,1 GB, por lo que la inferencia requiere al menos ~54-56 GB de VRAM para cargar pesos y overhead de contexto; con contexto largo, la KV cache añade varios GB adicionales.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU en GPUs de 24 GB (RTX 4090, RTX 3090) mediante reparto de capas, si el runtime Shifter lo soporta.
- Cabe en consumer GPU: una sola RTX 4090 (24 GB) no es suficiente para el fichero completo; sería necesario repartir entre dos o más GPUs de 24 GB.
- Runtime: exclusivamente Shifter (Linux x86-64, glibc ≥ 2.35, driver NVIDIA compatible). No es compatible con llama.cpp estándar, Ollama ni, presumiblemente, vLLM o TGI en formato GGUF.
- Instalación: `pip install shifter-launcher` en Python 3.11+ y `shifter serve hif1000/Qwen3.8-27B-SQ4-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-SQ4-GGUF (este) | 27B | 262.144 (ext. 1M) | GGUF SQ4 | Apache 2.0 | Shifter |
| Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | Safetensors | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Cuantizaciones GGUF convencionales (Q4_K_M, etc.) | 27B | Según modelo base | GGUF | Según modelo base | llama.cpp, Ollama |

La comparativa con otras alternativas de la misma categoría (por ejemplo, otros modelos densos de ~27B con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Shifter: los ficheros no cargan en llama.cpp estándar, lo que limita la portabilidad y obliga a usar Linux x86-64 con CUDA. No hay soporte declarado para macOS, Windows nativo ni CPU.
- La cuantización SQ4 puede degradar la calidad respecto al checkpoint original en tareas sensibles (matemáticas, código complejo); no se han publicado evaluaciones comparativas del impacto de la cuantización.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de investigación y extracción de datos de documentos.
- Idiomas soportados no documentados en esta ficha; el rendimiento fuera de inglés y chino puede ser inferior.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime Shifter (distribuido aparte desde GitHub Releases), que puede tener su propia licencia.
- El repo tiene solo 1 like y 1.437 descargas, con una comunidad muy reducida; el soporte y la validación por terceros son escasos.
- El modelo base se describe como "post-trained" y con modo thinking por defecto, lo que puede aumentar la latencia y el consumo de tokens si no se ajusta `reasoning_effort`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Qwen3.8-27B-SQ4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Guía de instalación de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Repositorio de Shifter: https://github.com/yufenghuang/shifter
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
