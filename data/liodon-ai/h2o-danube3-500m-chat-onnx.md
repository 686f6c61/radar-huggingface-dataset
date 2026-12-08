# liodon-ai/h2o-danube3-500m-chat-ONNX

## Resumen

Esta ficha describe la exportación a ONNX de h2o-danube3-500m-chat, un modelo de lenguaje conversacional de 500 millones de parámetros desarrollado originalmente por H2O.ai. La versión aquí documentada ha sido publicada por Liodon AI, que ha convertido los pesos originales a formato ONNX mediante la librería optimum, con el objetivo de facilitar su despliegue en entornos de inferencia basados en ONNX Runtime, tanto en CPU como en GPU. El resultado es un artefacto listo para producción que expone las entradas y salidas de clave-valor (KV cache) para decodificación autorregresiva eficiente.

El modelo subyacente pertenece a la familia Danube3 de H2O.ai, una saga de modelos compactos orientados a ejecución en hardware modesto. Con 500 millones de parámetros y una arquitectura transformer tipo Llama, está pensado para tareas de generación de texto y conversación donde el coste computacional y la latencia importan más que el rendimiento en benchmarks de razonamiento complejo. Su tamaño reducido permite ejecutarlo en CPU con cuantización INT8 o en GPUs de consumo.

La relevancia de esta exportación concreta radica en el formato: al ofrecer variantes FP32, FP16 e INT8 dinámica en ONNX, permite integrar el modelo en stacks que no dependen de PyTorch, como aplicaciones .NET, Java o C++ mediante ONNX Runtime, y desplegarlo en entornos edge o servidores sin GPU dedicada. No obstante, la información pública disponible sobre esta exportación es limitada y no incluye datos de benchmarks ni detalles sobre el proceso de cuantización más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base h2oai/h2o-danube3-500m-chat) |
| Parametros totales | 500 millones (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32, FP16, INT8 dinámica (weight-only, sin calibración) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar términos de H2O.ai) |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo base h2o-danube3-500m-chat es un transformer decoder-only con arquitectura tipo Llama, según se desprende de la etiqueta "llama" asociada al repositorio. La exportación ONNX se realizó con optimum usando la tarea `text-generation-with-past`, lo que significa que el grafo computacional expone entradas y salidas de past-key-values para permitir decodificación autorregresiva con caché KV, reduciendo el coste computacional en generación token a token.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO en el modelo original. La model card de esta exportación no incluye esa información y se limita a describir el proceso de conversión. La innovación técnica destacable de esta versión es la propia exportación a ONNX con soporte de KV cache y la disponibilidad de tres variantes de precisión, lo que facilita el despliegue multiplataforma.

## Capacidades

- Generación de texto conversacional: el modelo está afinado para chat (sufijo "chat" en el nombre), por lo que puede mantener diálogos multi-turno.
- Razonamiento básico y respuesta a preguntas: adecuado para tareas de complejidad baja o media dado su tamaño de 500M.
- Generación de código y matemáticas: capacidad limitada por el tamaño del modelo; no se han publicado evaluaciones específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño reducido hace poco probable un rendimiento robusto en este ámbito.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se mencionan.
- Inferencia con caché KV: el grafo ONNX expone past-key-values, lo que permite decodificación eficiente.

## Casos de uso

- Asistentes conversacionales ligeros en entornos edge: el modelo puede desplegarse en dispositivos con recursos limitados usando la variante INT8 (0,51 GB) y ONNX Runtime, gestionando conversaciones de dominio acotado sin depender de la nube.
- Integración en aplicaciones .NET o Java: al estar en formato ONNX, puede cargarse desde ONNX Runtime en stacks empresariales que no usan Python, permitiendo añadir generación de texto a aplicaciones existentes.
- Prototipado rápido de chatbots: la variante FP32 (2,06 GB) permite validar flujos conversacionales en CPU antes de escalar a modelos mayores, con una API de inferencia estándar vía optimum.
- Generación de texto en servidores sin GPU: la cuantización INT8 dinámica reduce el uso de memoria y permite ejecutar el modelo en CPUs convencionales con latencia aceptable para tareas no interactivas.
- Filtrado y clasificación de texto asistida: el modelo puede usarse para generar resúmenes breves o reformulaciones en pipelines de preprocesamiento, donde su tamaño reducido minimiza el coste por petición.
- Educación y demos técnicas: sirve como ejemplo de exportación ONNX con KV cache para enseñar despliegue de modelos o para demos en entornos con hardware modesto.
- Procesamiento por lotes en GPU de consumo: la variante FP16 (1,10 GB) cabe en GPUs con 4 GB o más de VRAM, permitiendo generar texto en lote con un throughput razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante FP32 requiere aproximadamente 2,06 GB de pesos más overhead de activaciones y KV cache; la FP16 unos 1,10 GB; la INT8 dinámica unos 0,51 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060); para FP32 se recomienda 6 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de gama media y baja, especialmente con FP16 o INT8.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectML, etc.), optimum con ORTModelForCausalLM, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| h2o-danube3-500m-chat (ONNX, esta ficha) | 500M | no disponible | other | ONNX (FP32/FP16/INT8) | Hugging Face |
| h2oai/h2o-danube3-500m-chat (original) | 500M | no disponible | other | safetensors (PyTorch) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32K (según model card pública) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K (según model card pública) | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento comparado en la información proporcionada. La ventaja principal de esta exportación frente al modelo original es la disponibilidad en ONNX con KV cache, que amplía las opciones de despliegue fuera del ecosistema PyTorch.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación: elevado en un modelo de 500M parámetros, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en esta exportación; los idiomas soportados no se especifican, lo que dificulta garantizar calidad multilingüe.
- Restricciones de licencia: la licencia es "other", heredada del modelo base; es imprescindible revisar los términos de H2O.ai antes de uso comercial, ya que podrían existir restricciones no reflejadas en esta ficha.
- Caveat para producción: la cuantización INT8 es dinámica y sin calibración, lo que puede degradar la calidad de generación en comparación con FP16 o FP32; se recomienda evaluar la variante adecuada según la tolerancia a errores.
- Mantenimiento: la exportación tiene 0 descargas y 0 likes en el momento de la consulta, y fue creada en diciembre de 2026; no hay garantía de soporte o actualizaciones por parte de Liodon AI.
- Compatibilidad: el uso directo de ONNX Runtime requiere gestionar manualmente las entradas de past-key-values; se recomienda usar el wrapper de optimum para evitar errores.

## Enlaces

- Repositorio Hugging Face de esta exportación: https://huggingface.co/liodon-ai/h2o-danube3-500m-chat-ONNX
- Modelo base: https://huggingface.co/h2oai/h2o-danube3-500m-chat
- Librería optimum: https://github.com/huggingface/optimum
- Perfil del autor de la exportación: https://huggingface.co/liodon-ai
