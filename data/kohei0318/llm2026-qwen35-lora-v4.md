# Kohei0318/llm2026-qwen35-lora-v4

## Resumen

`Kohei0318/llm2026-qwen35-lora-v4` es un ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-0.8B-Base` de Alibaba Qwen. Se publica como un modelo de tipo image-text-to-text (vision-lenguaje) con pesos en formato safetensors y 873.438.784 parámetros reales, lo que lo sitúa en la categoría de modelos ultracompactos de menos de mil millones de parámetros. El autor del ajuste es el usuario Kohei0318 y la licencia declarada es Apache 2.0.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención clásica (Gated Attention) y un codificador de visión, sobre un transformer causal con 24 capas, dimensión oculta de 1024 y una ventana de contexto nativa de 262.144 tokens. Esta combinación está pensada para ofrecer inferencia de alto rendimiento con baja latencia en entornos con recursos limitados.

Su relevancia actual reside en que permite prototipado rápido, ajuste específico de tareas y experimentación en investigación sobre un modelo multimodal de contexto muy largo que cabe en hardware de consumo. Al ser un fine-tune LoRA de un base de 0,8B, su utilidad práctica depende en gran medida del dataset y del proceso de ajuste aplicado por el autor, del que la model card no ofrece detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Gated Attention) con codificador de visión |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (no se declara configuración MoE en este tamaño) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | no disponible en esta ficha; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5-0.8B: un transformer causal con 24 capas organizadas en un layout híbrido de 6 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 subcapa de Gated Attention (8 cabezas Q, 2 cabezas KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La dimensión oculta es 1024, el FFN intermedio es 3584, el embedding de tokens es 248.320 (con padding) y la salida LM está atada al embedding. Incorpora un codificador de visión para el procesamiento image-text-to-text y se entrenó con multi-token prediction (MTP) en varios pasos.

El modelo base Qwen3.5-0.8B fue preentrenado y postentrenado por Qwen con fusión temprana de tokens multimodales, entrenamiento de RL escalado en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo texto. Sobre este base, el autor Kohei0318 aplicó un ajuste LoRA (versión v4) del que no se documentan en la información disponible el dataset, el número de tokens de entrenamiento, la configuración de hiperparámetros ni si hubo RLHF o DPO adicional. No se dispone de detalles sobre la innovación técnica específica del fine-tune.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (el modelo base reporta resultados en MMLU-Pro, MMLU-Redux y C-Eval).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con codificador de visión integrado.
- Razonamiento multimodal y respuesta a preguntas sobre imágenes.
- Capacidades de código y matemáticas heredadas del base Qwen3.5, aunque no se detallan métricas específicas para este fine-tune.
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos declarados), si bien la ficha del fine-tune no especifica idiomas.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para este fine-tune.
- Soporte de agentes y razonamiento multi-paso: el base Qwen3.5 lo declara, pero no se verifica en este ajuste concreto.
- Modo thinking: el base Qwen3.5 distingue modos thinking y no-thinking; no se confirma que el fine-tune preserve esta capacidad.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede procesar imágenes y texto en una sola pasada gracias a su codificador de visión y su contexto de 262.144 tokens, lo que permite construir demos de descripción de imágenes o VQA sin infraestructura pesada.
- Ajuste específico de tareas (task-specific fine-tuning): al ser un base de 0,8B con licencia Apache 2.0, sirve como punto de partida para especializar en dominios concretos (por ejemplo, clasificación de documentos escaneados) con coste de entrenamiento bajo.
- Investigación en eficiencia de arquitecturas híbridas: su combinación de Gated DeltaNet y Gated Attention permite estudiar el equilibrio entre latencia y calidad en modelos pequeños, útil para publicaciones sobre atención lineal.
- Procesamiento de documentos largos con imágenes: con 262.144 tokens de contexto, puede ingerir contratos, informes o expedientes completos que incluyan figuras y tablas, y responder preguntas sobre ellos.
- Despliegue en hardware de consumo: al tener menos de mil millones de parámetros, cabe en GPUs de gama media y permite experimentar con cuantizaciones en llama.cpp u Ollama para entornos de desarrollo local.
- Generación de descripciones accesibles: puede emplearse para generar texto alternativo o descripciones de imágenes en pipelines de accesibilidad, con la ventaja de un modelo pequeño que se ejecuta en servidores modestos.
- Evaluación comparativa de fine-tunes: sirve como caso de estudio para medir cómo un ajuste LoRA sobre un base multimodal pequeño afecta al rendimiento en benchmarks frente al modelo original.

## Benchmarks y rendimiento

Los únicos datos disponibles corresponden al modelo base Qwen3.5-0.8B en modo no-thinking, según la model card heredada. No se han publicado resultados de benchmarks específicos del fine-tune `llm2026-qwen35-lora-v4` en la información disponible.

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B (base) |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se dispone de resultados de HumanEval, GSM8K ni benchmarks multimodales en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,8 GB solo para pesos (873M parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en contexto corto; para contexto de 262.144 tokens se requiere gestión eficiente de caché KV y probablemente GPUs con 16 GB o más (RTX 4090, A100, H100) según la implementación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares para contextos moderados; el contexto máximo requiere hardware superior.
- Opciones de despliegue: transformers (librería declarada), vLLM, SGLang y KTransformers según la model card del base; también es compatible con llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Kohei0318/llm2026-qwen35-lora-v4 | 0,8B | 262.144 | Apache 2.0 | Sí (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | 262.144 | Apache 2.0 | Sí | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | Apache 2.0 | Sí | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | No | Hugging Face |

El fine-tune comparte arquitectura y licencia con el base Qwen3.5-0.8B; la diferencia principal es el ajuste LoRA aplicado por Kohei0318, cuyos efectos no están documentados con métricas. Frente a Qwen3.5-2B, el modelo es más pequeño y con menor rendimiento esperado en benchmarks (29,7 vs 55,3 en MMLU-Pro para el base), pero con menor coste de inferencia. Frente a Qwen3-1.7B, la comparación no es directa porque este último no es multimodal.

## Limitaciones y advertencias

- Rendimiento limitado por tamaño: con 0,8B parámetros, el base obtiene 29,7 en MMLU-Pro y 48,5 en MMLU-Redux, muy por debajo de modelos de 4B o 7B; no es adecuado para tareas de razonamiento complejo en producción sin validación.
- Falta de documentación del fine-tune: no se detallan dataset, hiperparámetros ni evaluación del ajuste LoRA, por lo que se desconoce si mejora o degrada las capacidades del base.
- Riesgo de alucinación: inherente a modelos pequeños; la menor capacidad de parametrizar conocimiento aumenta la probabilidad de respuestas incorrectas en dominios especializados.
- Idiomas no confirmados: aunque el base declara 201 idiomas, la ficha del fine-tune no especifica idiomas soportados; el ajuste podría haber reducido la cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B (enlazada en la model card) por si hubiera condiciones adicionales.
- Contexto largo no garantizado en la práctica: aunque el base soporta 262.144 tokens, el fine-tune no documenta evaluación en contextos extensos; el rendimiento puede degradarse con la longitud.
- Tool calling y modo thinking no confirmados: no hay evidencia de que el fine-tune preserve estas capacidades del base.
- Repo con muy poca tracción: 7 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria y el soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kohei0318/llm2026-qwen35-lora-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
