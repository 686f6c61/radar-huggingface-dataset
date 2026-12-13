# adityabhushannagar/Dhir-2B-think-LiteRT-ONNX

## Resumen

Dhir-2B-think-LiteRT-ONNX es una conversión del modelo zenteiq-ai/Dhir-2B-think a formatos optimizados para inferencia en dispositivos: LiteRT (TFLite) y ONNX Runtime GenAI, con cuantizaciones INT8, INT4 e híbridas. El trabajo lo publica el usuario adityabhushannagar y su objetivo es empaquetar un modelo de 2B parámetros con capacidad de razonamiento (modo think) para ejecución local en CPU y hardware de borde, eliminando la dependencia de GPUs de datacenter.

El modelo base es un transformer denso de 2B parámetros con Grouped Query Attention, normalización q/k y embeddings atados, remapeado internamente a formato Qwen3 para facilitar la conversión. Mantiene una longitud de contexto de 16384 tokens y expone firmas de prefill y decode con caché KV de 16411 posiciones, lo que permite decodificación incremental eficiente en los runtimes de destino.

La relevancia de esta ficha es doble: por un lado documenta una alternativa práctica para desplegar modelos con razonamiento en entornos sin GPU; por otro, advierte de que el autor solo ha realizado pruebas de humo con unos pocos prompts cortos en CPU y no ha publicado benchmarks de calidad, por lo que cualquier uso en producción requiere una evaluación propia antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA, q/k-norm y embeddings atados (remapeado a formato Qwen3) |
| Parametros totales | 2B (heredado del modelo base Dhir-2B-think) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | INT8; Mixed (INT4 block-32 en MLP/expertos + INT8 en atención y lm_head); INT4 block-32 completa |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT) y ONNX (MatMulNBits para onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2B parámetros con atención de consultas agrupadas (GQA), normalización sobre las proyecciones q y k, y embeddings atados entre entrada y salida. La conversión remapea la arquitectura original a un formato compatible con Qwen3, lo que facilita el uso de toolchains existentes para LiteRT y ONNX Runtime GenAI. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica de esta publicación no está en el entrenamiento sino en el empaquetado: se ofrecen tres variantes de cuantización (INT8, Mixed e INT4) para dos runtimes distintos. En LiteRT se generan ficheros `model.tflite` crudos con caché KV de 16411 slots y firmas `prefill_128`, `prefill_1024` y `decode`; en ONNX se usan modelos onnxruntime-genai con operadores MatMulNBits. La variante Mixed aplica INT4 block-32 solo a las capas MLP y mantiene INT8 en atención, lm_head y embeddings, buscando un equilibrio entre tamaño y calidad.

## Capacidades

- Generación de texto con modo de razonamiento (etiquetas think), heredado del modelo base Dhir-2B-think.
- Razonamiento multi-paso y cadenas de pensamiento, adecuado para tareas de lógica y matemáticas básicas.
- Generación de código y respuestas técnicas, sujeto a la calidad del modelo base de 2B.
- Inferencia en CPU y dispositivos de borde gracias a los formatos LiteRT y ONNX cuantizados.
- Decodificación incremental con caché KV de 16411 posiciones, lo que permite conversaciones multi-turno.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistentes locales en dispositivos móviles: la variante INT4 de LiteRT permite ejecutar el modelo en teléfonos y tablets sin conexión, gestionando conversaciones multi-turno gracias a la caché KV de 16411 posiciones.
- Aplicaciones de escritorio con privacidad estricta: el modelo ONNX INT8 se integra en herramientas de escritorio (por ejemplo, editores de texto o IDE) donde los datos no pueden salir del equipo, usando onnxruntime-genai como runtime embebido.
- Razonamiento en entornos sin GPU: la variante Mixed reduce el peso de las capas MLP a INT4 manteniendo atención en INT8, lo que permite desplegar razonamiento de 2B en servidores CPU de bajo coste.
- Prototipado rápido de pipelines de razonamiento: investigadores pueden comparar las tres cuantizaciones (INT8, Mixed, INT4) sobre el mismo modelo base para medir la degradación de calidad antes de elegir una variante para producción.
- Educación y demos offline: el modelo cabe en un repositorio de 4,5 GB y puede distribuirse con una aplicación de demostración que funcione sin red, útil en ferias, aulas o entornos air-gapped.
- Filtrado y clasificación de texto en el borde: con contexto de 16k tokens, el modelo puede resumir o clasificar documentos largos directamente en el dispositivo, evitando enviar datos a la nube.
- Evaluación de runtimes: sirve como banco de pruebas para comparar LiteRT frente a ONNX Runtime GenAI en latencia y consumo de memoria sobre el mismo modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que solo se realizaron pruebas de humo con unos pocos prompts cortos en CPU y que no se ejecutaron benchmarks de calidad.

## Requisitos de hardware

- VRAM estimada: no aplica para LiteRT/ONNX en CPU; en GPU, la variante INT4 de 2B ocupa aproximadamente 1,2-1,5 GB de VRAM, la Mixed alrededor de 1,5-2 GB y la INT8 en torno a 2-2,5 GB (estimaciones según el tamaño del repo de 4,5 GB que incluye todas las variantes).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a CPU y aceleradores de borde.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM puede alojar las variantes cuantizadas, aunque el foco del empaquetado es la inferencia en CPU.
- Opciones de despliegue: LiteRT (TFLite) con firmas prefill_128, prefill_1024 y decode; ONNX Runtime GenAI mediante `og.Model('onnx/int8')`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publicó mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Dhir-2B-think-LiteRT-ONNX | 2B | 16384 | Apache-2.0 | TFLite, ONNX | Conversión cuantizada, sin benchmarks |
| zenteiq-ai/Dhir-2B-think | 2B | 16384 | Apache-2.0 | safetensors (presumiblemente) | Modelo base original |
| Qwen3-1.7B | 1,7B | 32768 | Apache-2.0 | safetensors, GGUF | Referencia de la familia usada para el remapeo |
| Gemma-2-2B | 2B | 8192 | Gemma license | safetensors, GGUF | Alternativa de tamaño similar con licencia restrictiva |

La comparación con Qwen3-1.7B y Gemma-2-2B es orientativa: no se han publicado métricas de calidad para esta conversión que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo se han realizado pruebas de humo con unos pocos prompts cortos en CPU; no hay evidencia de calidad ni de robustez en producción.
- El autor no ha publicado benchmarks, por lo que se desconoce la degradación introducida por cada cuantización (INT8, Mixed, INT4).
- Los idiomas soportados no están documentados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a un modelo de 2B parámetros, especialmente en tareas de razonamiento largo o dominio especializado.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base con la misma licencia conviene verificar las condiciones del modelo original antes de redistribuir.
- El repositorio incluye todas las variantes (4,5 GB), lo que puede ser excesivo para despliegues con almacenamiento limitado; conviene descargar solo la carpeta necesaria.
- La conversión usa un remapeo a formato Qwen3; posibles incompatibilidades con toolchains que esperen el formato original del modelo base.
- No se confirma soporte de tool calling ni de agentes multi-paso en esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/adityabhushannagar/Dhir-2B-think-LiteRT-ONNX
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- LiteRT: https://ai.google.dev/edge/litert
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
