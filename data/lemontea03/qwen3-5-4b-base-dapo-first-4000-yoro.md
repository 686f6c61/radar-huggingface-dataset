# LemonTea03/Qwen3.5-4B-Base-dapo-first-4000-yoro

## Resumen

Qwen3.5-4B-Base es un modelo fundacional multimodal de 4B de parámetros desarrollado por el equipo Qwen (Alibaba). Combina un codificador de visión con un modelo de lenguaje causal construido sobre una arquitectura híbrida de Gated Delta Networks (atención lineal) y mecanismos de atención con compuertas, lo que reduce el coste computacional frente a un transformer denso clásico manteniendo calidad de razonamiento. La ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000.

Se trata de la versión *base* preentrenada, orientada a fine-tuning, experimentos de in-context learning e investigación, no a interacción directa. Incluye tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para facilitar LoRA/PEFT con la plantilla de chat oficial. La publicación que nos ocupa es un derivado de terceros (`LemonTea03/Qwen3.5-4B-Base-dapo-first-4000-yoro`) con pesos en safetensors y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.539.265.536 (metadatos Hub); 4B según model card |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM y SGLang |

Otros datos arquitectónicos: dimensión oculta 2560, 32 capas, embedding de 248.320 tokens (con padding, atado a la salida LM), layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), FFN intermedio de 9216, 32 cabezas lineales V / 16 QK con dimensión 128, 16 cabezas Q / 4 KV con dimensión 256 y RoPE de 64, MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida: capas de Gated DeltaNet (atención lineal con estado recurrente) intercaladas con capas de Gated Attention clásica, en un patrón de tres bloques DeltaNet por cada bloque de atención. Esta combinación busca alto throughput de inferencia y baja latencia, especialmente en contextos largos. El codificador de visión se integra mediante fusión temprana (*early fusion*) sobre tokens multimodales, lo que permite paridad con Qwen3 en texto y superar a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual según el autor.

El entrenamiento incluye preentrenamiento y postentrenamiento, con RL escalado en entornos de millones de agentes y distribuciones de tareas progresivamente complejas. El vocabulario de 248.320 tokens y los tokens de control entrenados permiten PEFT tipo LoRA sin reentrenar embeddings. La model card menciona MTP (multi-token prediction) entrenado con múltiples pasos, una técnica que suele emplearse para decodificación especulativa. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset. La publicación concreta (`dapo-first-4000-yoro`) no documenta su proceso de ajuste.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen).
- Comprensión visual mediante fusión temprana de tokens de imagen.
- Razonamiento, código, matemáticas y tareas de agentes (según la model card).
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Contexto largo: 262.144 tokens nativos, extensible a ~1M.
- Compatibilidad con plantilla de chat oficial y tokens de control para PEFT/LoRA.
- Compatible con vLLM y SGLang para despliegue de alto throughput.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo base con tokens de control entrenados, se puede adaptar con LoRA a tareas concretas (clasificación, extracción, resumen) sin reentrenar el vocabulario.
- Procesamiento de documentos largos con imágenes: análisis de informes, contratos o expedientes de cientos de miles de tokens combinando texto y figuras.
- Investigación en arquitecturas híbridas: reproducción de experimentos sobre Gated DeltaNet y atención lineal frente a transformers densos.
- Asistentes multimodales de nicho: punto de partida para construir agentes que interpretan capturas, diagramas o gráficos y responden en varios idiomas.
- Evaluación de in-context learning: experimentos con few-shot en contextos de 262K tokens sin reentrenamiento.
- Despliegue en entornos con restricciones de latencia: la arquitectura híbrida reduce coste por token frente a modelos densos de tamaño similar, útil en servicios de alto QPS.
- Pipelines de visión-lenguaje en producción: integración con vLLM/SGLang para servir peticiones image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,1 GB en FP16/BF16 para los pesos (tamaño del repo 9,1 GB); en cuantización de 8 bits ~4,5 GB y en 4 bits ~2,3 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: A100/H100 para contexto largo y alto throughput; RTX 4090 viable en FP16 para contextos moderados.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 3090/4090) en FP16 con contexto corto; en cuantización 4/8 bits cabría en GPUs de 8-12 GB (estimación).
- Despliegue: Transformers, vLLM, SGLang (confirmados en la model card); llama.cpp/Ollama no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-Base (este) | 4B | 262K (ext. 1M) | Apache-2.0 | Híbrido DeltaNet + atención, multimodal |
| Qwen3-VL (referencia citada) | no disponible | no disponible | no disponible | Superado por Qwen3.5 en benchmarks según la model card |
| Qwen3 (referencia citada) | no disponible | no disponible | no disponible | Paridad cross-generacional en texto según la model card |

No se dispone de datos comparativos detallados (parámetros, contexto, rendimiento) de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base preentrenado: no está alineado para interacción directa; puede producir salidas incoherentes o no seguir instrucciones sin fine-tuning.
- Riesgo de alucinación inherente a modelos de lenguaje; sin datos de mitigación específicos.
- Sesgos conocidos: no documentados en la información disponible.
- El derivado `LemonTea03/...` no documenta su proceso de ajuste ni evaluación; su comportamiento puede diferir del Qwen3.5-4B-Base oficial.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (enlazada en la model card).
- El contexto extensible a 1M requiere técnicas adicionales no detalladas; el rendimiento efectivo en esa longitud no está verificado.
- Idiomas: aunque se declaran 201, el rendimiento por idioma no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/LemonTea03/Qwen3.5-4B-Base-dapo-first-4000-yoro
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
