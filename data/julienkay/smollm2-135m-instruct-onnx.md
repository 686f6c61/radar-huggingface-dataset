# julienkay/SmolLM2-135M-Instruct-onnx

## Resumen

SmolLM2-135M-Instruct-onnx es una exportación no oficial a formato ONNX del modelo SmolLM2-135M-Instruct desarrollado por Hugging Face. La exportación la firma julienkay y está orientada específicamente al Unity Inference Engine (anteriormente conocido como Sentis) y al paquete de herramientas tools.doji.transformers del mismo autor. El modelo base es un transformer decoder-only de 135 millones de parámetros entrenado por Hugging Face para generación de texto e instrucciones.

La relevancia de esta variante concreta no está en el modelo en sí, sino en el formato: el ONNX oficial del repositorio original emplea operadores contrib de Microsoft (GroupQueryAttention, RotaryEmbedding, SkipSimplifiedLayerNormalization) que Unity Inference Engine no puede importar. Esta exportación reescribe el grafo con operadores estándar de ONNX (opset 17) y pesos en float32, lo que permite ejecutar el modelo dentro de aplicaciones Unity sin dependencias externas de runtime.

El modelo resultante ocupa 0,61 GiB de pesos y está pensado para inferencia en dispositivo, prototipado rápido de NPCs conversacionales o pruebas de pipelines de generación de texto dentro del motor de videojuegos. No es una alternativa a modelos grandes de servidor, sino una pieza de infraestructura para desarrolladores de Unity que necesitan un LLM pequeño y autónomo integrado en su proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Llama, según tag del repo) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base; consultar la model card original de Hugging Face) |
| Tipos de cuantizacion | float32 en esta exportación ONNX; existe una variante float16 en formato .sentis del mismo autor |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, operadores estándar); el AI Model Hub de Unity lo convierte a .sentis al importar |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 135 millones de parámetros, base del SmolLM2-135M-Instruct de Hugging Face. Esta exportación concreta no modifica la arquitectura interna, sino la representación del grafo: el autor reescribe el modelo con operadores estándar de ONNX (opset 17) eliminando los operadores contrib de Microsoft presentes en el ONNX oficial del repositorio original. El modelo exportado mantiene las entradas y salidas típicas de las exportaciones de optimum: `input_ids`, `attention_mask`, `position_ids` y las `past_key_values.{i}.key/value` como entrada, y `logits` y `present.{i}.key/value` como salida. Pesos, caché KV y logits se mantienen en float32.

Un único modelo ejecuta tanto el prompt como cada token nuevo, gestionando internamente la caché KV entre pasos. No hay información en la model card sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esos datos corresponden a la model card original de HuggingFaceTB/SmolLM2-135M-Instruct y no se reproducen aquí. La innovación técnica de esta variante es exclusivamente de compatibilidad: hacer que el modelo sea importable por Unity Inference Engine sin operadores no soportados.

## Capacidades

- Generación de texto autoregresiva con decodificación token a token y caché KV persistente entre pasos.
- Conversación multi-turno mediante plantilla de chat (`ApplyChatTemplate`) con roles de usuario y asistente.
- Generación con streaming de tokens a través de `TextStreamer`, útil para mostrar texto progresivamente en UI de Unity.
- Control de longitud de generación mediante `GenerationConfig` (por ejemplo, `MaxNewTokens`).
- Integración nativa con C# a través del paquete tools.doji.transformers y las clases `AutoTokenizer` y `AutoModelForCausalLM`.
- Capacidad de ejecución en dispositivo dentro del motor Unity, sin servidor externo.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- NPCs conversacionales en videojuegos Unity: el modelo puede generar respuestas de personajes no jugadores en tiempo de ejecución dentro del propio motor, con un peso de 0,61 GiB que cabe en memoria de dispositivo y sin necesidad de backend externo.
- Prototipado rápido de mecánicas de diálogo: los desarrolladores pueden iterar sobre prompts y plantillas de chat en el editor de Unity usando el paquete tools.doji.transformers antes de decidir si escalan a un modelo mayor.
- Generación de texto contextual en herramientas de autor: descripciones de objetos, misiones o líneas de guion generadas dinámicamente durante el diseño de niveles.
- Asistente embebido en aplicaciones de escritorio o móviles construidas con Unity: al ejecutarse en dispositivo, no requiere conexión a internet ni expone datos del usuario a un servidor.
- Pruebas de integración de pipelines de inferencia ONNX en C#: sirve como modelo de referencia para validar la compatibilidad de Unity Inference Engine con grafos ONNX de transformers antes de portar modelos mayores.
- Demostraciones educativas de LLMs en Unity: el tamaño reducido y la licencia Apache 2.0 permiten incluirlo en tutoriales, talleres y ejemplos de código abiertos sin restricciones de redistribución.
- Sustituto ligero en entornos con restricciones de memoria: cuando un modelo de 1B o 7B no cabe en el dispositivo objetivo, esta variante de 135M ofrece una alternativa funcional para tareas de generación simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. La única cifra objetiva proporcionada es el tamaño de los pesos: 0,61 GiB en float32.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 0,61 GiB en float32; sumando la caché KV y los buffers de activación, el consumo total es del orden de 1 GB o inferior para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; el modelo está diseñado para ejecutarse en dispositivo, por lo que también es viable en GPUs integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3050, RTX 4060, GTX 1660, etc.) e incluso en muchos dispositivos móviles con soporte de cómputo.
- Opciones de despliegue: Unity Inference Engine (principal), y al ser un ONNX estándar con operadores opset 17, es compatible con ONNX Runtime, aunque la model card solo documenta el flujo de Unity. Existe una variante .sentis en float16 para evitar la conversión al importar.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-onnx (este) | 135M | no disponible | ONNX opset 17, float32 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (original) | 135M | no disponible | safetensors / ONNX con operadores contrib | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct-sentis-float16 | 135M | no disponible | .sentis float16 | Apache 2.0 | Hugging Face |

La comparación con alternativas fuera de la familia SmolLM2 (por ejemplo, Qwen2.5-0.5B o TinyLlama-1.1B en ONNX) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de 135 millones de parámetros: la calidad de generación, el razonamiento y el conocimiento factual son limitados en comparación con modelos de mayor tamaño; no es adecuado para tareas que requieran precisión factual alta.
- Riesgo de alucinación elevado: como cualquier LLM pequeño, puede generar afirmaciones falsas con fluidez, especialmente en dominios especializados.
- Exportación no oficial: el autor de la exportación es julienkay, no Hugging Face; aunque la licencia Apache 2.0 se mantiene, no hay garantía de soporte ni de paridad exacta con el modelo original.
- Idiomas soportados no documentados en esta ficha: la model card no especifica la cobertura lingüística, por lo que conviene verificar el comportamiento en castellano antes de usarlo en producción.
- Longitud de contexto no indicada en la información disponible: debe consultarse la model card del modelo base para conocer el límite real.
- Dependencia del ecosistema Unity: el flujo de uso documentado está atado a Unity Inference Engine y al paquete tools.doji.transformers; fuera de ese entorno habrá que validar la compatibilidad con otros runtimes ONNX.
- Sin datos de benchmarks: no es posible evaluar su rendimiento relativo con cifras objetivas a partir de la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se debe conservar el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/SmolLM2-135M-Instruct-onnx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Variante .sentis float16: https://huggingface.co/julienkay/SmolLM2-135M-Instruct-sentis-float16
- Paquete tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
