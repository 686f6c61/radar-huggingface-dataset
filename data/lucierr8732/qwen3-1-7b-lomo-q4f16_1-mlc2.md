# Lucierr8732/Qwen3-1.7B-LOMO-q4f16_1-MLC2

## Resumen

Este repositorio contiene los pesos del modelo Qwen3-1.7B de Alibaba, reformateados y cuantizados por Lucierr8732 para su ejecución en dispositivos mediante el runtime MLC-LLM. El objetivo es facilitar la inferencia on-device en Android (vía Vulkan) y CPU, un formato que no es directamente compatible con Hugging Face Transformers pero que permite desplegar el modelo en aplicaciones móviles con un footprint reducido.

El modelo base, Qwen3-1.7B, pertenece a la familia Qwen3 lanzada por QwenLM, que incluye modelos densos y MoE desde 0.6B hasta 235B-A22B. Qwen3 destaca por su modo de pensamiento híbrido (thinking y non-thinking), mejoras en razonamiento, seguimiento de instrucciones, uso de herramientas y soporte multilingüe. Esta variante concreta aplica una cuantización q4f16_1 (pesos int4 con escala en f16 y grupo de 32) y ocupa aproximadamente 1.0 GB, lo que la hace viable para smartphones y dispositivos con memoria limitada.

La relevancia actual de esta ficha radica en la creciente demanda de modelos de lenguaje ejecutables en el dispositivo, sin dependencia de la nube, para aplicaciones de asistente personal, chat privado o análisis de texto offline. El repositorio está orientado a desarrolladores que integran MLC-LLM en sus aplicaciones móviles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B, serie Qwen3) |
| Parametros totales | 1.7B (aprox., no se indica el valor exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en el repo (el Qwen3-1.7B oficial soporta 32K) |
| Tipos de cuantizacion | q4f16_1 (int4 weights + f16 scales, group size 32) |
| Idiomas soportados | No disponibles (el Qwen3 base es multilingüe, pero no se detalla en este repo) |
| Licencia | other (no especificada en el repo; el modelo base Qwen3 usa Apache 2.0) |
| Formato de pesos | MLC-LLM (params_shard_*.bin, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3 que se entrena con una mezcla de datos multilingüe y un pipeline que incluye preentrenamiento y ajuste fino con supervisión (SFT) y optimización por preferencias (RLHF). Qwen3 introduce un mecanismo de pensamiento híbrido: el modelo puede operar en modo "thinking" (razonamiento paso a paso antes de responder) o en modo "non-thinking" (respuesta directa), controlable mediante un token especial o parámetro de configuración. La versión actualizada Qwen3-Instruct-2507 mejora significativamente el seguimiento de instrucciones, razonamiento lógico, matemáticas, ciencia, codificación y uso de herramientas.

En este repositorio, los pesos del modelo se han convertido al formato MLC-LLM y se han cuantizado con q4f16_1, que usa pesos de 4 bits con escalas en punto flotante de 16 bits y un tamaño de grupo de 32. Esta cuantización reduce el tamaño del modelo a aproximadamente 1.0 GB y permite su ejecución en GPU móvil (Vulkan) y CPU. La plantilla de conversación se configura como `chatml`, que coincide con el formato de entrenamiento del modelo base para garantizar un prompt correcto en tiempo de ejecución.

## Capacidades

- Generación de texto en modo "thinking" y "non-thinking" (razonamiento paso a paso o respuesta directa, según la configuración del runtime).
- Seguimiento de instrucciones complejas y razonamiento lógico y matemático, mejorado en la versión Qwen3-Instruct-2507.
- Generación de código y soporte de tool calling / function calling (capacidad del modelo base Qwen3, no específica de esta cuantización).
- Soporte multilingüe (el modelo base Qwen3 cubre más de 119 idiomas, aunque no se detalla en este repositorio).
- Inferencia on-device en Android (Vulkan) y CPU mediante el runtime MLC-LLM, sin conexión a red.
- Compatibilidad con la aplicación MLCChat para Android: se puede añadir el modelo como remoto mediante el ID del repo.

## Casos de uso

- Asistente de conversación en móvil: el modelo puede integrarse en aplicaciones Android mediante MLCChat o MLC-LLM para ofrecer un chatbot local con plantilla chatml, sin depender de servidores externos.
- Procesamiento de texto privado: permite analizar documentos, resumir texto o redactar respuestas en el propio dispositivo, ideal para entornos donde la privacidad de los datos es crítica.
- Herramienta de desarrollo offline: los desarrolladores pueden probar el modelo en local con el comando `mlc_llm chat` para evaluar respuestas sin conexión, útil para iterar rápidamente en entornos sin GPU potente.
- Aplicaciones de soporte técnico embebido: el modelo puede actuar como un asistente de ayuda en apps de campo, respondiendo preguntas frecuentes o guiando al usuario con razonamiento paso a paso.
- Generación de código en entornos móviles: dado que Qwen3 tiene capacidades de codificación, puede ofrecer sugerencias de código o explicaciones de snippets en una app de desarrollo móvil.
- Prototipado rápido de agentes conversacionales: el formato MLC permite integrar el modelo en aplicaciones de agentes que necesiten ejecutarse en hardware de bajo consumo, como tablets o portátiles con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de rendimiento para esta versión cuantizada. Los benchmarks del modelo base Qwen3-1.7B están disponibles en el repositorio oficial de Qwen3, pero no se citan en este repo y no se pueden extrapolar directamente al formato MLC y a la cuantización q4f16_1.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado ocupa 1.0 GB en disco; en memoria, la inferencia en GPU móvil puede requerir alrededor de 1.2–1.5 GB de VRAM (no especificado por el autor, estimación razonable).
- GPU recomendadas: GPU integrada con soporte Vulkan en Android (Adreno, Mali, etc.) o GPU de escritorio compatible con Vulkan (RTX 20/30/40, AMD RX, etc.). También puede ejecutarse en CPU.
- Compatibilidad con consumer GPU: sí, cabe en GPU de gama baja y en móviles con al menos 2 GB de VRAM.
- Opciones de despliegue: MLC-LLM (CLI, `mlc_llm chat`), MLCChat para Android (añadir modelo remoto), y API de MLC-LLM en aplicaciones personalizadas.
- Latencia y throughput: no disponible en la información proporcionada; depende del dispositivo y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B (oficial) | 1.7B | 32K | safetensors (HF) | Apache 2.0 | Modelo base con modos thinking y non-thinking |
| Qwen3-1.7B-LOMO-q4f16_1-MLC2 (este repo) | 1.7B | 32K (heredado) | MLC-LLM (bin) | other | Cuantizado q4f16_1 para on-device |
| Qwen3-1.7B en Ollama (sam860/qwen3:1.7b) | 1.7B | 32K | GGUF (Ollama) | Apache 2.0 | Formato GGUF para Ollama, ejecución en CPU/GPU |

La comparativa muestra que este repo es una de las variantes de cuantización para el mismo modelo base, junto a formatos GGUF. La diferencia clave es el formato MLC, específico para el runtime MLC-LLM, y la licencia "other" que no está claramente definida en el repo.

## Limitaciones y advertencias

- El formato MLC-LLM no es compatible con Hugging Face Transformers; requiere el runtime MLC-LLM para ejecutarse.
- La cuantización q4f16_1 (int4) puede degradar ligeramente la calidad de generación respecto al modelo en FP16, especialmente en tareas complejas de razonamiento.
- La licencia "other" no está especificada en el repo; se recomienda verificar los términos del modelo base Qwen3 (Apache 2.0) y del repo antes de un uso comercial.
- El modelo puede presentar sesgos y alucinaciones heredados del modelo base, sobre todo en temas de actualidad o en idiomas de baja representación en los datos de entrenamiento.
- No se garantiza el rendimiento en todos los dispositivos Android; la velocidad de inferencia dependerá de la GPU Vulkan y de la memoria disponible.
- El autor del repo (Lucierr8732) no proporciona información sobre el proceso de entrenamiento o evaluación de esta cuantización, por lo que se recomienda validar su comportamiento en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucierr8732/Qwen3-1.7B-LOMO-q4f16_1-MLC2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GitHub de Qwen3 (QwenLM): https://github.com/QwenLM/Qwen3
- Página de Qwen3 en ModelScope (unsloth): https://www.modelscope.cn/models/unsloth/Qwen3-1.7B
- Qwen3:1.7b en Ollama: https://ollama.com/sam860/qwen3:1.7b</think>## Resumen

Este repositorio contiene los pesos del modelo Qwen3-1.7B de Alibaba, reformateados y cuantizados por Lucierr8732 para su ejecución en dispositivos mediante el runtime MLC-LLM. El objetivo es facilitar la inferencia on-device en Android (GPU Vulkan) y CPU, sin necesidad de servidores externos ni de una conexión de red. La cuantización q4f16_1 (int4 con escalas f16 y grupo de 32) reduce el tamaño del modelo a aproximadamente 1.0 GB, lo que lo hace viable para móviles y dispositivos de bajo consumo.

El modelo base, Qwen3-1.7B, pertenece a la familia Qwen3 de Alibaba, que incluye modelos densos y MoE desde 0.6B hasta 235B parámetros. Qwen3 introduce un modo de pensamiento híbrido: puede razonar paso a paso antes de responder o generar directamente, y la versión actualizada Qwen3-Instruct-2507 mejora significativamente el seguimiento de instrucciones, razonamiento, matemáticas, codificación y uso de herramientas. Esta variante concreta está pensada para aplicaciones móviles como MLCChat, donde se puede añadir el modelo como remoto mediante el ID del repositorio.

La relevancia actual de esta ficha radica en la tendencia hacia la ejecución local de LLM en dispositivos, por razones de privacidad, latencia y coste. El formato MLC-LLM es una alternativa a GGUF para este fin, con soporte específico para Android y Vulkan.
