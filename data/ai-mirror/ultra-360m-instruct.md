# ai-mirror/Ultra-360M-Instruct

## Resumen

Ultra-360M-Instruct es un modelo de lenguaje causal compacto de aproximadamente 360 millones de parámetros, afinado para instrucciones, desarrollado por Ultra Labs. Este repositorio concreto (`ai-mirror/Ultra-360M-Instruct`) es un espejo de `ultra-labs/Ultra-360M-Instruct`, publicado por el usuario ai-mirror; la autoría, licencia y mantenimiento corresponden al autor original. El modelo está pensado para inferencia local de baja latencia, cuantización (GGUF, ONNX, FP8) y despliegue en el borde.

Su relevancia radica en el segmento que ocupa: modelos de menos de 500M de parámetros que pueden ejecutarse en hardware muy modesto (CPU, GPUs de gama baja, dispositivos embebidos) manteniendo un formato conversacional compatible con el ecosistema transformers. Emplea la arquitectura `LlamaForCausalLM` y una plantilla de chat ChatML (`<|im_start|>` / `<|im_end|>`), lo que facilita su integración en pipelines existentes construidos alrededor de la familia Llama.

La información pública disponible sobre este modelo es limitada: la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni resultados de benchmarks. La ficha refleja únicamente los datos verificables y marca explícitamente como "no disponible" todo aquello que no figura en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parámetros totales | ~360M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF, ONNX, FP8 (soportados según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de transformers; no confirmado explícitamente en la model card) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `LlamaForCausalLM`, es decir, un transformer causal decoder-only con el stack habitual de la familia Llama (atención multi-cabeza, capas feed-forward con activación SwiGLU y normalización RMSNorm, según el diseño estándar de la familia; la model card no detalla variaciones específicas). Con ~360M de parámetros, se sitúa en el rango de los modelos compactos orientados a dispositivos con recursos limitados.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La única información de entrenamiento disponible es que se trata de un modelo afinado para instrucciones ("instruct-tuned") y que utiliza la plantilla de chat ChatML.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat ChatML.
- Seguimiento de instrucciones (instruction tuning declarado en el nombre y la model card).
- Inferencia de baja latencia gracias a su tamaño reducido (~360M de parámetros).
- Compatibilidad con cuantización a GGUF, ONNX y FP8 para despliegue en el borde.
- Integración nativa con la librería `transformers` (pipeline `text-generation`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistentes conversacionales locales en dispositivos con recursos limitados: el modelo puede gestionar diálogos multi-turno en inglés con un consumo de memoria muy bajo, adecuado para aplicaciones de escritorio o móviles que no pueden depender de la nube.
- Prototipado rápido de pipelines de chat: al usar la plantilla ChatML y la API de `transformers`, sirve para validar la lógica de conversación y el formateo de mensajes antes de migrar a modelos mayores.
- Clasificación y etiquetado de texto ligero: tareas de extracción de entidades, categorización o resumen corto que no requieren razonamiento complejo y se benefician de la baja latencia.
- Despliegue en el borde (edge computing): con cuantización GGUF u ONNX, puede ejecutarse en CPUs y GPUs integradas dentro de dispositivos IoT o sistemas embebidos para tareas de generación de texto acotadas.
- Generación de texto en entornos con restricciones de privacidad: al poder ejecutarse de forma totalmente local, permite procesar texto sensible sin enviarlo a servicios externos.
- Filtrado y preprocesado en pipelines de datos: puede actuar como modelo auxiliar para tareas de limpieza, reformateo o generación de plantillas antes de un modelo principal.
- Pruebas de integración y CI: su tamaño reducido permite incluirlo en tests automatizados de pipelines de inferencia sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~360M de parámetros, en FP16 requiere aproximadamente 0,7-0,8 GB de memoria solo para los pesos; en FP32, alrededor de 1,4 GB; en cuantización de 8 bits, ~0,4 GB; en 4 bits, ~0,2-0,3 GB (estimaciones teóricas a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en FP16; tarjetas como RTX 3060, RTX 4060 o superiores lo manejan con holgura. También es viable en GPUs de datacenter (A100, H100) para despliegues de alta concurrencia, aunque están sobredimensionadas para un solo modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en GPUs integradas.
- Ejecución en CPU: viable gracias a su tamaño, especialmente con cuantización GGUF.
- Opciones de despliegue: `transformers` (nativo), llama.cpp (vía GGUF), ONNX Runtime (vía ONNX), y potencialmente Ollama o vLLM si se generan los formatos correspondientes (no confirmado explícitamente por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Ultra-360M-Instruct | ~360M | no disponible | Apache 2.0 | en | Modelo compacto con plantilla ChatML |
| SmolLM-360M-Instruct (HuggingFaceTB) | ~360M | no disponible en esta ficha | Apache 2.0 | en | Familia compacta de Hugging Face; comparable en tamaño |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (según su model card pública) | Apache 2.0 | multilingüe | Algo mayor; mayor cobertura idiomática |
| TinyLlama-1.1B-Chat | ~1.1B | 2K (según su model card pública) | Apache 2.0 | en | Mayor tamaño y contexto documentado |

Nota: los datos de los modelos comparativos provienen de sus fichas públicas habituales; no se dispone de benchmarks comparativos directos con Ultra-360M-Instruct en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud máxima de contexto no está documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Alucinación: como todo modelo de lenguaje de tamaño reducido, es propenso a generar información incorrecta o inventada, especialmente en tareas de conocimiento factual.
- Sesgos: no se documenta ningún análisis de sesgos; es esperable que herede los sesgos presentes en sus datos de entrenamiento, que no se detallan.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero conviene conservar los avisos de atribución al autor original (ultra-labs).
- Naturaleza del repositorio: este repositorio es un espejo publicado por un tercero (ai-mirror); para garantizar la integridad y actualizaciones conviene consultar el repositorio original.
- Producción: al no haber benchmarks ni documentación de entrenamiento, no se recomienda su uso en producción sin una evaluación propia previa en las tareas objetivo.
- Capacidades avanzadas: no hay evidencia de soporte de tool calling, agentes o razonamiento multi-paso, por lo que no debería asumirse su disponibilidad.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ai-mirror/Ultra-360M-Instruct
- Repositorio original: https://huggingface.co/ultra-labs/Ultra-360M-Instruct
- Perfil del autor original: https://huggingface.co/ultra-labs
