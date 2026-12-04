# BleabAI-Lab/finetune_lora

## Resumen

`BleabAI-Lab/finetune_lora` es un ajuste fino mediante LoRA del modelo base `unsloth/Qwen3.5-0.8B`, publicado por el laboratorio BleabAI-Lab bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de aproximadamente 0,8 mil millones de parámetros, derivado de la familia Qwen 3.5 y entrenado con la librería Unsloth, que el autor declara haber utilizado para acelerar el entrenamiento "2x más rápido". El repositorio ocupa 0,3 GB, lo que es coherente con un checkpoint de pesos en safetensors de ese tamaño.

La relevancia de esta ficha es limitada: el modelo no tiene descargas ni interacciones en el momento de la consulta, no incluye model card sustantiva más allá de los metadatos de entrenamiento y no aporta información sobre el dataset de ajuste, hiperparámetros, número de tokens de entrenamiento ni evaluación. Es, por tanto, un artefacto de experimentación más que un modelo listo para producción.

Aun así, resulta útil como ejemplo de flujo de trabajo de ajuste fino ligero sobre un modelo pequeño de la familia Qwen 3.5, y por su compatibilidad con `text-generation-inference` y `transformers`, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, según tag `qwen3_5`) |
| Parametros totales | ~0,8 mil millones (heredados del modelo base `unsloth/Qwen3.5-0.8B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,3 GB |
| Modelo base | unsloth/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA (según el identificador del repositorio y la mención a Unsloth) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre `unsloth/Qwen3.5-0.8B`. La arquitectura subyacente es la del modelo base, un transformer decoder-only de la familia Qwen 3.5 con aproximadamente 0,8 mil millones de parámetros. No se especifican en la información disponible detalles sobre la configuración de capas, atención, cabezas ni ventana de contexto del modelo base.

En cuanto al entrenamiento, la model card únicamente indica que se utilizó Unsloth para acelerar el proceso (declara "2x faster") y que el ajuste se realizó con TRL, según los tags del repositorio. No se documentan el dataset de ajuste, el número de tokens, la composición de los datos, la presencia de RLHF/DPO ni hiperparámetros de LoRA (rango, alpha, capas objetivo). Tampoco se indica si el adaptador LoRA se fusionó con los pesos base o se distribuye por separado; el tamaño del repositorio (0,3 GB) sugiere pesos completos en safetensors más que un adaptador aislado.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen 3.5 de 0,8B.
- Razonamiento básico y respuesta a instrucciones, presumiblemente reforzado por el ajuste fino, aunque no se documenta la tarea concreta del ajuste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Compatible con `text-generation-inference` y `transformers`, según los tags.

## Casos de uso

- Experimentación con ajuste fino ligero: el modelo sirve como referencia para reproducir un pipeline de LoRA con Unsloth y TRL sobre un modelo base pequeño, útil en docencia o prototipado rápido.
- Generación de texto de bajo coste en inglés: con 0,8B de parámetros, puede ejecutarse en CPU o GPU de gama baja para tareas de completado simple, resumen o reescritura donde la latencia no sea crítica.
- Pruebas de integración con TGI: al estar etiquetado como compatible con `text-generation-inference`, permite validar despliegues de serving en entornos de desarrollo antes de migrar a modelos mayores.
- Filtrado y clasificación de texto aproximada: puede emplearse como generador de etiquetas o reformulaciones en pipelines internos, siempre con validación humana.
- Generación de datos sintéticos de baja calidad para aumentar datasets de prueba en inglés, asumiendo revisión posterior.
- Base para nuevos ajustes: al ser Apache 2.0, puede servir como punto de partida para ajustes adicionales en proyectos académicos o internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,6 GB para los pesos (0,8B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos cortos.
- Cuantización a 8 bits: aproximadamente 0,8-1 GB de pesos; a 4 bits: en torno a 0,5 GB. No se publican versiones GGUF en el repositorio, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer y en CPU (con llama.cpp u Ollama, previa conversión a GGUF).
- Opciones de despliegue: `transformers`, `text-generation-inference` (según tags), y previsiblemente vLLM y llama.cpp tras conversión, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BleabAI-Lab/finetune_lora | ~0,8B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32k (según documentación pública de Qwen) | Apache 2.0 | Hugging Face, ampliamente extendido |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32k (según documentación pública de Qwen) | Apache 2.0 | Hugging Face, ampliamente extendido |
| SmolLM2-1.7B-Instruct | ~1,7B | 8k (según documentación pública) | Apache 2.0 | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado y los modelos alternativos se citan por conocimiento general de la familia, no por información proporcionada en esta ficha.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de ajuste, lo que impide evaluar sesgos, calidad y alineación del modelo.
- Riesgo elevado de alucinación, especialmente por el tamaño reducido (0,8B) y la falta de evaluación publicada.
- Contexto y comportamiento multilingüe no documentados; el campo `language` solo declara inglés.
- Solo se distribuyen pesos en safetensors; no hay cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que obliga a generarlas para despliegue en CPU o GPUs muy limitadas.
- Licencia Apache 2.0 permite uso comercial, pero la falta de información sobre los datos de entrenamiento traslada al usuario la responsabilidad sobre posibles infracciones o sesgos heredados.
- Cero descargas y cero interacciones en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.
- No se documenta si el adaptador LoRA está fusionado; si no lo estuviera, el repositorio podría no cargarse directamente con `transformers` sin pasos adicionales.
- No apto para tareas de alta precisión (código crítico, matemáticas avanzadas, decisiones médicas o legales) sin validación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BleabAI-Lab/finetune_lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (repositorio): https://github.com/huggingface/trl
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
