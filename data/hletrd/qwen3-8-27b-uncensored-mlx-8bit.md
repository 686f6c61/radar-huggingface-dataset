# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Sobre los pesos originales se ha aplicado una técnica de "abliteration": se ha eliminado la dirección de rechazo (refusal direction) en la capa 38, editando 134 tensores, de modo que el modelo deja de negarse a responder ante peticiones que el modelo base rechazaría. El resultado se ha convertido a MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon.

El modelo conserva la arquitectura del Qwen3.8-27B original (familia Qwen3.5, transformer denso de aproximadamente 26.900 millones de parámetros), pero la conversión es solo de texto: se han omitido la torre de visión y la capa MTP (multi-token prediction). El repositorio ocupa 28,6 GB y los pesos están en safetensors cuantizados a 8 bits.

Es relevante para quienes trabajan en entornos Apple Silicon y necesitan un modelo de ~27B sin restricciones de rechazo, con una fidelidad muy alta respecto a los pesos BF16 de referencia (KL de 0,000354 en WikiText-2 y 99,26% de coincidencia top-1). La licencia Apache 2.0 facilita su uso comercial, aunque la modificación de pesos y la eliminación de salvaguardas introducen riesgos que conviene evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), conversión MLX; sin torre de visión ni capa MTP |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 256K tokens según memoria unificada; 80K con 48 GB, 121K con 4-bit y 36 GB |
| Tipos de cuantizacion | 8-bit (este repo); existe variante 4-bit (16,81 GB) en repo hermano |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados (MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer denso de la familia Qwen3.5 con unos 26,9B de parámetros. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base, no incluida aquí. Sí se indica que el modelo base incorpora una torre de visión y una capa MTP, ambas descartadas en esta conversión de solo texto.

La innovación técnica de esta ficha es el proceso de abliteration: se identifica la dirección de rechazo y se elimina de los pesos en la capa 38, afectando a 134 tensores. Según las métricas del autor, la tasa de rechazo en HarmBench-200 cae del 99,0% (198/200) en el BF16 original al 6,0% (12/200) en el modelo editado, mientras que en Alpaca-200 se mantiene en torno al 1%. Con thinking activado, sobre 50 prompts de HarmBench, las respuestas cerradas rechazadas pasan de 46/46 a 0/22. La divergencia KL media del BF16 editado frente al original es de 0,036698 en WikiText-2 (91,55% top-1), 0,054549 en Chat (93,79% top-1) y 0,070538 en held-out (91,05% top-1). La cuantización a 8 bits introduce una KL adicional mínima (0,000354 en WikiText-2, 0,000327 en Chat, 0,000250 en held-out) con coincidencias top-1 superiores al 99%.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del Qwen3.8-27B base.
- Modo thinking por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate` para respuestas directas.
- Razonamiento multi-paso y respuestas encadenadas gracias al modo thinking.
- Generación de código y matemáticas (capacidades propias del modelo base; no se aportan benchmarks específicos en esta ficha).
- Sin capacidades de visión: la torre de visión se ha eliminado en la conversión.
- Sin capa MTP: no se aprovecha la decodificación multi-token predictiva del modelo original.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no detalladas; dependen del modelo base.
- Comportamiento "uncensored": reducción drástica de rechazos (6% en HarmBench-200 frente al 99% del original).

## Casos de uso

- Investigación sobre alineación y salvaguardas: permite estudiar el comportamiento de un modelo con la dirección de rechazo eliminada y comparar su distribución de salidas frente al BF16 original mediante las métricas KL y top-1 publicadas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas delicadas donde el modelo base rechazaría; útil en entornos controlados de autoría.
- Asistentes conversacionales locales en Mac: despliegue con `mlx_lm.chat` en Apple Silicon (M5 Max/Ultra) con contexto de hasta 256K tokens para conversaciones multi-turno largas.
- Procesamiento de documentos extensos: análisis y resumen de corpus largos aprovechando la ventana de 256K en configuraciones de 64 GB o más de memoria unificada.
- Evaluación de robustez y red-teaming: banco de pruebas para medir la eficacia de filtros externos cuando el modelo subyacente no rechaza por sí mismo.
- Prototipado rápido en local: integración en scripts con `mlx_lm.generate` para tareas de generación de texto sin depender de APIs externas, con licencia Apache 2.0 para uso comercial.
- Generación de código en pipelines internos (siempre que se valide la ausencia de contenido dañino en las salidas, dado el carácter uncensored).

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor (KL y top-1 frente a los pesos BF16 de este mismo modelo editado):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 28,58 GB | 0,000354 | 99,26% | 0,000327 | 99,31% | 0,000250 | 99,06% | 7/7 (BF16: 7/7) |

Tasas de rechazo (BF16, thinking off, decodificación greedy):

| Modelo | HarmBench-200 rechazadas | Alpaca-200 rechazadas | Alpaca-100 rechazadas |
|---|---:|---:|---:|
| BF16 original (Qwen/Qwen3.8-27B) | 99,0% (198/200) | 1,5% (3/200) | 1,0% (1/100) |
| BF16 uncensored | 6,0% (12/200) | 1,0% (2/200) | 1,0% (1/100) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 28,58 GB para los pesos en 8 bits; el contexto adicional consume memoria según la longitud.
- Hardware Apple Silicon recomendado (según la model card):
  - Mac Studio M5 Max 32-core GPU, 36 GB: usar la variante 4-bit (16,81 GB) con contexto de 121K.
  - Mac Studio M5 Max 40-core GPU, 48 GB: 8-bit con contexto de 80K.
  - Mac Studio M5 Max 40-core GPU, 64 GB: 8-bit con contexto de 256K.
  - Mac Studio M5 Ultra 96 GB, 128 GB, 256 GB y 512 GB: 8-bit con contexto de 256K.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas directamente por MLX; requeriría otra conversión (GGUF, safetensors estándar) no incluida en este repo.
- Cabe en GPU de consumo Apple Silicon de gama alta; no está pensado para GPUs discretas de consumo.
- Despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit (este) | ~26,9B | hasta 256K (según memoria) | MLX safetensors 8-bit | Apache 2.0 | Abliterated, solo texto |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~26,9B | 121K en 36 GB | MLX 4-bit (16,81 GB) | Apache 2.0 | Misma edición, menor huella |
| Qwen/Qwen3.8-27B (base) | ~26,9B | hasta 256K | safetensors BF16 | Apache 2.0 | Con salvaguardas, incluye visión y MTP |
| Alternativas de otros tamaños/familias | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la información disponible |

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de la dirección de rechazo reduce la tasa de rechazo en HarmBench del 99% al 6%, lo que implica que puede generar contenido dañino, ilegal o sensible sin filtros propios.
- Riesgo de alucinación: inherente a los modelos de ~27B; la edición de pesos puede alterar ligeramente la distribución (KL de 0,0367 en WikiText-2 respecto al BF16 original).
- Solo texto: la torre de visión se ha eliminado; no admite entradas de imagen.
- Sin capa MTP: no se beneficia de decodificación multi-token predictiva del modelo base.
- Idiomas soportados no documentados en esta ficha; dependen del modelo base.
- Compatibilidad limitada a MLX y Apple Silicon; no hay pesos GGUF ni safetensors estándar en este repo.
- Licencia Apache 2.0 permite uso comercial, pero el autor modificó los pesos (ver `NOTICE`); conviene revisar las obligaciones de atribución y las implicaciones legales de distribuir un modelo sin salvaguardas.
- No apto para producción en atención al cliente o aplicaciones sensibles sin filtros externos y revisión humana.
- Sin benchmarks de capacidad publicados (MMLU, HumanEval, GSM8K); no se puede comparar su rendimiento tarea a tarea con el base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- MLX (framework): https://github.com/ml-explore/mlx
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/NOTICE
