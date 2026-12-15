# ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario ggufvault. Se trata de una destilación supervisada del modelo Qwen3.5-9B de Alibaba, adaptada por Xiaomi para tareas agénticas, uso de herramientas y generación de código. El repositorio ofrece una única cuantización IQ4_NL de 6,25 GB construida con llama.cpp e importancia-matrix (imatrix), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene 8.953.803.264 parámetros según los metadatos del Hub (la model card indica 9,41B, discrepancia que conviene tener en cuenta) y emplea la arquitectura Qwen3_5ForConditionalGeneration. Su relevancia actual radica en que permite ejecutar un modelo de casi 9B con capacidades de tool calling y razonamiento agéntico en hardware de consumo, gracias a una cuantización de 4 bits no lineal (~4,50 bpw) que, según el autor, supera a Q4_K_S en calidad con un tamaño similar.

La licencia es MIT, lo que facilita el uso comercial. No obstante, la información disponible sobre el modelo es limitada: no se publican idiomas soportados, benchmarks ni detalles del entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 (metadatos Hub) / 9,41B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw), proteccion Q8_0 en tensores de salida/embedding |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una destilación supervisada de Qwen3.5-9B realizada por Xiaomi (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B). La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer de la familia Qwen3.5, con pipeline image-text-to-text según las etiquetas del repositorio, lo que sugiere capacidades multimodales de entrada, aunque no se detallan en la model card. Los tags indican entrenamiento mediante destilación y supervised fine-tuning, orientado a tareas agénticas, código y uso de herramientas.

La cuantización GGUF ha sido generada por ggufvault con llama.cpp usando cuantización no lineal IQ4_NL con importancia-matrix (imatrix) y protección Q8_0 en los tensores de salida y embedding. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Razonamiento y resolución de problemas de varios pasos (etiqueta `agentic`).
- Generación de código (etiqueta `code`).
- Soporte de tool calling / function calling nativo mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades agénticas y multi-step reasoning.
- Posible soporte multimodal de entrada (etiqueta `image-text-to-text`), aunque no se detalla en la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o terminales mediante llama-server con `--jinja` para tool calling nativo, generando y modificando código sin enviar datos a la nube gracias a la cuantización IQ4_NL de 6,25 GB.
- Agentes autónomos con uso de herramientas: el formato `<tool_call>` permite encadenar llamadas a APIs externas en flujos multi-paso, adecuado para automatización de tareas de desarrollo.
- Atención al cliente automatizada: el formato ChatML con system prompt permite gestionar conversaciones multi-turno; la ventana de contexto efectiva dependerá de la configuración (`-c 8192` en los ejemplos), no confirmada por el autor.
- Despliegue en estaciones de trabajo sin GPU dedicada: al caber en ~7,7 GB de RAM/VRAM, puede ejecutarse en CPU con llama.cpp o en GPUs de consumo con offload parcial.
- Prototipado de pipelines agénticos: útil para validar arquitecturas de agentes antes de escalar a modelos mayores, dado su bajo coste de inferencia local.
- Integración en Open WebUI o LM Studio: permite ofrecer un asistente privado con conexión OpenAI-compatible a `http://127.0.0.1:8080/v1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~7,7 GB para la cuantización IQ4_NL (6,25 GB de archivo más 1-2 GB de headroom para KV-cache).
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM (con offload total), o en configuraciones híbridas GPU+RAM.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles; el autor recomienda cuBLAS (NVIDIA), rocBLAS (AMD) y Metal (Apple) para las cuantizaciones I-quant, señalando que son ligeramente más lentas en CPU que las K-quants.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-i1-GGUF (este) | ~8,95B / 9,41B | no disponible | MIT | GGUF IQ4_NL | Destilado de Qwen3.5-9B, orientado a agentes y tool use |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | no disponible | safetensors | Modelo base original del que se destila |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | MIT | safetensors | Versión sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de seguridad en la información disponible.
- Riesgo de alucinación inherente a modelos de ~9B destilados; no hay benchmarks que lo cuantifiquen.
- Idiomas soportados no especificados; el rendimiento en castellano no está verificado.
- Longitud de contexto no confirmada; los ejemplos usan 8192 tokens, pero el máximo real del modelo base no se indica.
- La model card muestra una discrepancia entre el número de parámetros (9,41B) y los metadatos del Hub (8.953.803.264); conviene verificar antes de planificar recursos.
- La cuantización IQ4_NL introduce pérdida de precisión frente al modelo original en safetensors; el autor afirma que supera a Q4_K_S, pero no aporta métricas.
- Aunque la licencia es MIT, el modelo base y su linaje (Qwen3.5-9B) podrían tener condiciones adicionales no reflejadas en este repositorio; se recomienda revisar la licencia del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Linaje upstream (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
