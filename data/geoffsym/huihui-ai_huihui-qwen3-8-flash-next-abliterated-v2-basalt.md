# geoffsym/huihui-ai_Huihui-Qwen3.8-Flash-Next-abliterated-v2-basalt

## Resumen

`geoffsym/huihui-ai_Huihui-Qwen3.8-Flash-Next-abliterated-v2-basalt` es un empaquetado en formato Basalt del modelo `huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF`, una variante "abliterated" (con las direcciones de rechazo suprimidas quirúrgicamente) de `Qwen/Qwen3.8-Flash-Next`. El autor del empaquetado es el usuario `geoffsym`, mientras que el modelo subyacente procede del proyecto huihui-ai y el original de Qwen. El repo ocupa 87,6 GB y contiene un único pack `.basalt` de 81,59 GiB construido a partir de la cuantización `UD-IQ3_XXS` en cuatro shards GGUF.

El modelo es multimodal (pipeline `image-text-to-text`) y de arquitectura MoE, según las etiquetas de la model card. El pack incorpora proyector de visión, tokenizador y secciones de un drafter MTP (multi-token prediction) copiadas de `jesdga/Qwen3.8-Flash-Next-Basalt`, lo que permite decodificación especulativa nativa dentro del motor Basalt. Su relevancia es acotada pero específica: ofrece una ruta de inferencia optimizada para GPUs NVIDIA Blackwell (`sm_120`) con contexto de hasta 262.144 tokens y KV cache en `int8`, algo poco habitual en modelos abliterated de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer multimodal, segun tags; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | GGUF `UD-IQ3_XXS` (origen); pack Basalt con `--compat-bf16` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiquetada como `other`) |
| Formato de pesos | `.basalt` (pack unico), derivado de 4 shards GGUF |
| Tamano del pack | 87.602.085.482 bytes (81,59 GiB) |
| SHA-256 | `d13f5f4bf78a0b15c62c2b243283d030ec6364b1dbcf75a1d2a1a2025f3b3c9f` |
| Libreria / motor | Basalt 0.6.0+ (probado con 0.8.0.230.g8d3b9c4b4) |
| Hardware requerido | NVIDIA Blackwell (`sm_120`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo original. Lo que sí se explicita es la cadena de transformaciones: `Qwen/Qwen3.8-Flash-Next` fue cuantizado a GGUF por `unsloth/Qwen3.8-Flash-Next-GGUF`, después parcheado con `patch-unsloth` aplicando `--ablate-experts 2` sobre las capas 0-48 (abliteración a nivel de expertos MoE), y finalmente empaquetado en Basalt mediante `convert.py` con `--sections-from` para heredar proyector de visión, tokenizador y drafter MTP de `jesdga/Qwen3.8-Flash-Next-Basalt`.

La innovación técnica destacable es la integración del drafter MTP en el propio pack, que habilita decodificación especulativa con una tasa de aceptación medida del 72,4 %. El motor Basalt permite además KV cache en `int8` y visión en modo `dynamic`, lo que reduce la huella de VRAM frente a un KV en fp16 con contexto completo.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Procesamiento de contexto largo: hasta 262.144 tokens según la configuración de servicio de ejemplo.
- Decodificación especulativa mediante drafter MTP incluido en el pack (72,4 % de aceptación medida).
- Visión en modo `dynamic` (resolución adaptativa gestionada por el motor).
- Alineamiento "abliterated": supresión de direcciones de rechazo en las capas 0-48, orientada a reducir negativas del modelo.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: el contexto de 262.144 tokens permite ingerir manuales técnicos, informes con gráficos o expedientes completos en una sola pasada, con el proyector de visión procesando figuras en modo dinámico.
- Inferencia local en estación de trabajo con GPU Blackwell: el pack está pensado para GPUs `sm_120` (por ejemplo, RTX 5060 Ti 16 GB con 64 GB de RAM del sistema), lo que habilita despliegues on-premise sin servidores de datacenter.
- Investigación sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, útil para evaluar sesgos, robustez de filtros y eficacia de técnicas de abliteración.
- Asistente multimodal con memoria extensa: conversaciones multi-turno sobre un corpus de imágenes y texto que exceda la ventana típica de 32-128k, manteniendo coherencia gracias al KV cache en `int8`.
- Prototipado de pipelines de visión-lenguaje: el motor Basalt expone una CLI (`basalt-inference serve`) con alias y parámetros de contexto, adecuada para experimentar con prompts multimodales antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: al derivar de `UD-IQ3_XXS`, sirve para medir la degradación de calidad de una cuantización de 3 bits frente al modelo bf16 original en tareas de visión y texto.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.8.0.230.g8d3b9c4b4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación draft | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | `int8` | 2.048 | 500,3 | 51,8 | 72,4 % | 13,91 | 51,61 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 13,91 GiB con contexto de 262.144 tokens, KV `int8` y visión dinámica, medido en RTX 5060 Ti 16 GB.
- RAM del sistema: 51,61 GiB en la misma configuración, por lo que se recomienda al menos 64 GB de RAM.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) obligatoria según la model card; el ejemplo probado es RTX 5060 Ti 16 GB. No hay datos para A100, H100 ni RTX 4090 (estas últimas no son `sm_120`).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB, con el margen justo de VRAM (13,91 de 16 GiB).
- Opciones de despliegue: Basalt 0.6.0+ (`basalt-inference serve`). Al derivar de GGUF, el modelo original es ejecutable con llama.cpp/Ollama, pero el pack `.basalt` requiere el motor Basalt.
- Latencia y throughput: 500,3 t/s de prefill y 51,8 t/s de decode a 262.144 tokens de contexto y profundidad de prompt de 2.048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `geoffsym/...abliterated-v2-basalt` (este) | no disponible (MoE) | 262.144 | 51,8 t/s decode, 500,3 t/s prefill, 72,4 % draft acc (RTX 5060 Ti) | Qwen Community 1.0 | `.basalt` (81,59 GiB) |
| `huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF` | no disponible (MoE) | no disponible | no disponible | Qwen Community 1.0 | GGUF `UD-IQ3_XXS` (4 shards) |
| `Qwen/Qwen3.8-Flash-Next` (original) | no disponible (MoE) | no disponible | no disponible | Qwen Community 1.0 | safetensors (presumible) |
| `jesdga/Qwen3.8-Flash-Next-Basalt` | no disponible (MoE) | no disponible | no disponible | Qwen Community 1.0 | `.basalt` |

Los tres primeros comparten linaje y licencia; las diferencias son el formato de empaquetado, la cuantización y la presencia o no de abliteración. No hay datos de benchmarks de calidad para comparar.

## Limitaciones y advertencias

- La abliteración (`--ablate-experts 2`, capas 0-48) elimina direcciones de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- La cuantización `UD-IQ3_XXS` (aproximadamente 3 bits) introduce degradación de calidad frente al modelo bf16 original, especialmente en tareas de razonamiento y visión fina.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no es ejecutable en GPUs anteriores sin reconvertir el pack a otro formato.
- El pack ocupa 81,59 GiB en disco y necesita ~52 GiB de RAM del sistema además de ~14 GiB de VRAM, lo que limita su despliegue a estaciones de trabajo con bastante memoria.
- Licencia Qwen Community 1.0: conviene revisar las restricciones de uso comercial y de redistribución antes de producción.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- Riesgo de alucinación inherente al modelo base y agravado por la cuantización agresiva; no hay benchmarks de calidad publicados.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/huihui-ai_Huihui-Qwen3.8-Flash-Next-abliterated-v2-basalt
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización de referencia: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
