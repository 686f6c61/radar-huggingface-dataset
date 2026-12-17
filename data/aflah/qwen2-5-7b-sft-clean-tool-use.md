# aflah/Qwen2.5-7B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo sobre Qwen/Qwen2.5-7B-Instruct, publicado por el usuario aflah. Su proposito declarado es servir como modelo de estudio para investigar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference), un fenomeno relevante en sistemas de agentes donde el modelo debe decidir si confia en la salida de una funcion o la cuestiona.

El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Emplea la arquitectura Qwen2 de 7.615.616.512 parametros en precision BF16, con una unica epoca de entrenamiento (625 pasos de optimizador) y una longitud maxima de secuencia de 4.096 tokens.

Es relevante ahora porque proporciona un punto de referencia reproducible y limpio para comparar el comportamiento de modelos ajustados en tool calling frente a variantes con ruido o errores inyectados en las respuestas de herramientas, dentro de una coleccion de modelos orientada al analisis de errores en tool use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo de Qwen2.5-7B-Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; cuantizaciones GGUF/INT8/INT4 no disponibles en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 15,2 GB, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros. El ajuste es de parametro completo (full-parameter SFT) en precision BF16, con FlashAttention 2, FSDP2 con sharding completo en 2 GPU y activation checkpointing de FSDP. El checkpoint publicado es consolidado (no es un estado de entrenamiento shardeado) e incluye tokenizer y plantilla de chat.

La receta de entrenamiento usa 10.000 ejemplos del dataset aflah/dolci-tool-use-10k-clean, con 1 epoca y 625 pasos de optimizador, longitud maxima de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos, batch efectivo de 16, learning rate de 1e-5, scheduler coseno, weight decay de 0,1 y semilla 42. El dataset se muestrea de forma determinista con semilla 42 y se limita a 4.096 tokens renderizados. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el checkpoint.
- Tool calling y function calling: el ajuste se realiza sobre trayectorias de uso de herramientas, por lo que el modelo esta especializado en invocar herramientas y procesar sus respuestas.
- Razonamiento multi-paso dentro de trayectorias de tool use (hasta 4.096 tokens renderizados por trayectoria en entrenamiento).
- Capacidad de estudio de tool deference: el checkpoint sirve para analizar si el modelo acepta o cuestiona respuestas de herramientas incorrectas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre tool deference: usar este checkpoint como brazo "limpio" de control frente a variantes entrenadas con respuestas de herramientas erroneas, midiendo la tasa con la que el modelo acepta informacion incorrecta devuelta por una funcion.
- Evaluacion de robustez en agentes: integrar el modelo en un pipeline de agente con herramientas simuladas que devuelvan errores controlados y comparar su comportamiento con el modelo base Qwen2.5-7B-Instruct.
- Generacion de trayectorias de tool use de referencia: el modelo puede producir llamadas a funciones y respuestas finales coherentes en dominios cubiertos por el dataset Dolci, util para construir datos sinteticos o validar anotaciones.
- Fine-tuning posterior: al ser un checkpoint consolidado con tokenizer y plantilla de chat, sirve como punto de partida para ajustes adicionales en tareas de agentes o tool calling especificos de dominio.
- Analisis reproducible de entrenamiento: la receta completa (semilla, hiperparametros, dataset) permite replicar el entrenamiento y estudiar el efecto de cada hiperparametro en el comportamiento de tool use.
- Prototipado de asistentes con funciones: desplegar el modelo en entornos de desarrollo para probar flujos de function calling antes de pasar a modelos mayores o con licencia comercial clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, por lo que se necesitan en torno a 16-18 GB de VRAM contando overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia comoda en BF16; en consumer, una RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen limitado.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB seria necesario cuantizar a INT8/INT4, aunque no se proporcionan cuantizaciones publicadas.
- Opciones de despliegue: transformers (uso mostrado en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-7B-SFT-Clean-Tool-Use | 7,6 B | 4.096 tokens en entrenamiento | SFT de parametro completo en tool use limpio | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible en la informacion proporcionada | Modelo base instructivo general | no disponible en la informacion proporcionada | Hugging Face |
| Variantes de la coleccion tool-error-analysis-finetuning | no disponible | no disponible | Variantes con errores inyectados en herramientas | no disponible | Hugging Face (coleccion del autor) |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen2.5-7B-Instruct antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens: el modelo puede degradarse en trayectorias de tool use mas largas que las vistas durante el SFT.
- Riesgo de alucinacion: como todo modelo de 7 B ajustado con SFT, puede generar llamadas a herramientas inexistentes o argumentos incorrectos; el entrenamiento con trayectorias limpias no elimina este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen2.5-7B-Instruct.
- Uso previsto de investigacion: el autor lo presenta como checkpoint para estudiar tool deference, no como modelo listo para produccion; no hay benchmarks publicados que respalden su rendimiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validacion ni reportes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-7B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
