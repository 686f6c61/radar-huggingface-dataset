# greenery-scenery/slm-487m-base

## Resumen

SLM 487M Base es un modelo de lenguaje de tipo transformer denso de 486,7 millones de parámetros publicado por el usuario greenery-scenery en Hugging Face. Se trata de un modelo base orientado a completado de texto sin formato (raw text completion), no a conversación con plantillas de chat, distribuido en formatos ONNX y GGUF para su ejecución en navegador y en llama.cpp.

La arquitectura emplea 32 capas, RoPE analítico con una corrección fija (fixed analytical RoPE) y embeddings de entrada y salida separados. El contexto de entrenamiento declarado es de 2047 tokens incluyendo el prompt, una ventana muy reducida en comparación con los modelos actuales. El checkpoint publicado corresponde a una instantánea del entrenamiento en el paso 1104 del proyecto greenery-nus/jax-rope-recovery (fixed-rope-v2-t4), por lo que el entrenamiento podría seguir en curso.

Su relevancia es limitada pero concreta: es un modelo pequeño, exportado a formatos de inferencia en navegador (wllama con GGUF q4_0, ONNX con q4_b128), lo que lo hace útil para experimentación con inferencia local en WebAssembly y para estudiar técnicas de recuperación de RoPE en modelos pequeños. No hay evaluación de calidad tipo chatbot publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas, RoPE analítico fijo, embeddings de entrada y salida separados |
| Parametros totales | 486.736.896 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2047 tokens (incluyendo el prompt) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_0; ONNX: Q4 (bloques de 128 valores "Compact" y de 32 valores "Balanced"), Q8 (WASM CPU), FP16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX y GGUF (safetensors no mencionado) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con RoPE analítico fijo y embeddings de entrada y salida no compartidos. La model card destaca que la corrección de RoPE es fija ("fixed analytical RoPE"), lo que sugiere un trabajo de recuperación o corrección de la codificación posicional durante el entrenamiento, en línea con el nombre del proyecto de Weights & Biases (jax-rope-recovery, fixed-rope-v2-t4).

El checkpoint publicado es la instantánea del paso 1104 (update-00001104) y el autor advierte explícitamente de que el entrenamiento puede continuar. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única referencia a datos es el dataset chat-mix-0.1 de greenery-scenery, citado como procedencia de los datos de chat. El autor indica que la paridad de compresión entre formatos no constituye una evaluación de calidad como chatbot.

## Capacidades

- Generación de texto sin formato (raw text completion); no está ajustado para seguir plantillas de chat.
- Ejecución en navegador mediante wllama (GGUF q4_0) y ONNX Runtime (q4_b128 por defecto).
- Ejecución en llama.cpp con los ficheros GGUF.
- Soporte de cuantización a 4 y 8 bits, con dos esquemas de bloques en ONNX (128 y 32 valores).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento (thinking).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Completado de texto en navegador: el modelo está exportado a GGUF y ONNX con manifiesto de tamaños y hashes (browser-manifest.json) y caché de navegador para evitar descargas repetidas; encaja en demos de inferencia local en WebAssembly con wllama u ONNX Runtime.
- Pruebas de cuantización en modelos pequeños: al ofrecer F16, Q8_0, Q4_0 y variantes ONNX Q4 Compact/Balanced, permite comparar degradación de calidad entre esquemas de compresión, aunque el propio autor advierte de que la paridad de compresión no es una evaluación de calidad.
- Investigación sobre RoPE: el modelo sirve como banco de pruebas para estudiar correcciones analíticas de RoPE y su efecto en contextos de hasta 2047 tokens.
- Integración en llama.cpp para prototipos: los GGUF permiten cargar el modelo en llama.cpp y en herramientas compatibles para experimentos de generación offline con recursos muy limitados.
- Evaluación de pipelines de exportación ONNX/GGUF: el repo incluye provenance.json y validation.json con comprobaciones numéricas, útil para validar herramientas de conversión de pesos.
- Educación y demostraciones: por su tamaño reducido y su contexto corto, es adecuado para ilustrar el funcionamiento interno de un transformer y de la cuantización en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones numéricas de humo (validation.json) y advierte de que la paridad de compresión no equivale a una evaluación de calidad.

## Requisitos de hardware

- VRAM estimada: en F16, aproximadamente 1 GB para los pesos (486,7 M de parámetros); en Q8_0, en torno a 0,5 GB; en Q4_0, alrededor de 0,25-0,3 GB, más la caché KV para 2047 tokens de contexto.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060 o superiores) es sobrada. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, y en CPU mediante llama.cpp o WASM.
- Opciones de despliegue: llama.cpp (GGUF), wllama en navegador (GGUF q4_0), ONNX Runtime en navegador (WASM CPU para Q8; FP16 con activaciones y cachés en float32).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, modelos densos de tamaño similar (en torno a 400-500 M de parámetros, como la familia GPT-2 medium o Qwen2.5-0.5B) operan con contextos de 1024 a 32 000 tokens y licencias publicadas, mientras que SLM 487M Base declara 2047 tokens de contexto y no publica licencia ni idiomas. No se puede establecer comparación de rendimiento sin datos.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para chat ni para seguir instrucciones; la model card indica explícitamente que se use para completado de texto.
- Contexto muy corto: 2047 tokens incluyendo el prompt, lo que limita tareas de razonamiento largo o documentos extensos.
- Checkpoint intermedio: es una instantánea del paso 1104 y el entrenamiento puede seguir en curso; no hay garantía de calidad final.
- Cuantización agresiva: Q4_0 es un formato de 4 bits simple, no Q4_K_M, y el autor advierte de que puede reducir la calidad, especialmente en un modelo pequeño.
- Licencia no disponible: la model card indica que la conversión no otorga nueva licencia y que siguen aplicando los términos del modelo original y de los datos de entrenamiento; sin licencia publicada no se puede confirmar el uso comercial.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Riesgo de alucinación: no evaluado; al ser un modelo base pequeño, la generación puede ser incoherente fuera de dominios vistos en entrenamiento.
- Sin evaluación de calidad publicada: no hay benchmarks ni evaluación humana; la paridad de compresión entre formatos no sustituye a una evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/greenery-scenery/slm-487m-base
- Dataset de procedencia de datos de chat: https://huggingface.co/datasets/greenery-scenery/chat-mix-0.1
- Proyecto de entrenamiento en Weights & Biases (referenciado en la model card): greenery-nus/jax-rope-recovery, run fixed-rope-v2-t4, update-00001104
- Ficheros citados en el repo: provenance.json, validation.json, browser-manifest.json
