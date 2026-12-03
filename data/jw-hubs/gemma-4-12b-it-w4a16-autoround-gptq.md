# JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ

## Resumen

Gemma 4 12B IT W4A16 AutoRound GPTQ es una versión cuantizada a 4 bits de pesos y 16 bits de activaciones del modelo google/gemma-4-12B-it, publicada por el usuario JW-Hubs. La cuantización se ha realizado con el framework AutoRound de Intel y posteriormente se ha convertido al formato GPTQ para su uso con motores de inferencia compatibles. El objetivo es reducir el peso en memoria del modelo base manteniendo la mayor parte de su calidad, de modo que pueda desplegarse en GPUs con menos VRAM que las requeridas por los pesos originales en bf16.

El modelo base, Gemma 4 12B Unified, destaca por una arquitectura multimodal sin encoders separados: las imágenes y el audio se proyectan directamente al espacio de embeddings del transformer decoder-only mediante capas lineales ligeras, en lugar de usar un ViT o un encoder de audio independiente. Esta característica hace que la cuantización weight-only sea especialmente atractiva, ya que el coste multimodal se concentra en el propio LLM y no en módulos auxiliares pesados.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de la familia Gemma 4 en infraestructura modesta, con licencia Apache 2.0 y compatibilidad con vLLM mediante el contenedor específico `vllm-openai:gemma4-unified`. No obstante, el repositorio tiene un volumen de descargas muy bajo y no incluye datos de benchmarks propios, por lo que debe evaluarse con cautela antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal unificado (sin encoders separados de visión ni audio) |
| Parámetros totales | 1.059.782.656 según safetensors del repo cuantizado; el modelo base se denomina comercialmente 12B (el recuento exacto del base no está disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantización | W4A16, group_size 128, simétrico, formato GPTQ (variantes AutoRound nativa y AWQ en la misma serie) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tensor_type q4), empaquetado para GPTQ |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4 en su variante Unified, que integra modalidades de texto, imagen y audio sin encoders dedicados. Las señales visuales (parches de imagen) y de audio (formas de onda) se proyectan mediante capas lineales ligeras directamente al espacio de embeddings del LLM, de forma que un único decoder procesa las tres modalidades. Esta decisión de diseño reduce el número de módulos y hace que la cuantización de los pesos del LLM principal tenga un impacto directo y proporcionado en el coste total de inferencia.

La cuantización de esta ficha se realizó con AutoRound de Intel en modo RTN (`iters: 0`), que el autor indica como obligatorio para mantener la estabilidad en las capas multimodales nativas de Gemma 4. La configuración emplea group_size 128, simetría, 256 muestras de calibración con longitud de secuencia 2048, y desactiva la cuantización de módulos no textuales (`quant_nontext_module: False`) para preservar intactas las proyecciones lineales de visión y audio. El entorno de cuantización fue PyTorch 2.10.0+cu128 con CUDA 12.8 sobre una NVIDIA L40 de 48 GB. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en un transformer decoder-only de tipo instruct (`-it`).
- Procesamiento multimodal de imágenes: acepta parches de imagen proyectados al espacio de embeddings del LLM.
- Procesamiento multimodal de audio: acepta formas de onda proyectadas directamente al modelo.
- Conversación multi-turno en modo instruct.
- Compatibilidad con el motor vLLM mediante el contenedor `vllm-openai:gemma4-unified`, que expone una API compatible con OpenAI.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para desarrolladores: el modelo puede recibir texto, imágenes y audio en una única pasada gracias a su arquitectura unificada, lo que permite construir prototipos de asistente que describan imágenes o transcriban audio sin encadenar modelos separados.
- Despliegue en GPUs de gama media: al estar cuantizado a W4A16 con group_size 128, el peso en memoria se reduce frente al bf16 del base, lo que facilita servirlo en tarjetas con 24-48 GB de VRAM mediante vLLM con `--quantization gptq`.
- Servicio de API compatible con OpenAI: el contenedor `vllm-openai:gemma4-unified` permite levantar un endpoint HTTP en el puerto 8000 y conectarlo a clientes existentes que ya hablan el protocolo de OpenAI.
- Análisis de documentos con imágenes: para pipelines de extracción de información donde el texto va acompañado de capturas, diagramas o figuras, el modelo procesa ambos en el mismo decoder sin un ViT externo.
- Procesamiento de audio en aplicaciones de accesibilidad: la proyección directa de formas de onda permite integrar el modelo en flujos de subtitulado o descripción de audio sin un encoder de audio adicional.
- Evaluación comparativa de cuantizaciones: al existir variantes AutoRound nativa, AWQ y GPTQ en la misma serie, sirve para medir la degradación de calidad y latencia entre formatos sobre el mismo modelo base.
- Investigación sobre cuantización weight-only en modelos multimodales: la receta con `quant_nontext_module: False` es un punto de partida reproducible para estudiar cómo preservar las capas de proyección multimodal al cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,8 GB en safetensors, por lo que los pesos en W4A16 caben holgadamente en GPUs de 12-16 GB; el espacio adicional para KV cache y activaciones depende de la longitud de contexto configurada (el ejemplo usa 4096 tokens).
- GPU recomendadas: NVIDIA L40 (usada para la cuantización, 48 GB), A100, H100 para producción con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para los pesos cuantizados con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM, siempre que se ajuste `--max-model-len` al presupuesto de KV cache disponible.
- Opciones de despliegue: vLLM con el contenedor `vllm/vllm-openai:gemma4-unified` y `--quantization gptq` (o `autoround`/`awq` según la variante); no se documentan opciones con llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B IT W4A16 AutoRound GPTQ (esta ficha) | 1.059.782.656 en safetensors; base comercializado como 12B | no disponible | W4A16 GPTQ, group_size 128 | apache-2.0 | Hugging Face, 38 descargas |
| google/gemma-4-12B-it (base) | 12B (denominación comercial) | no disponible | bf16 original | apache-2.0 según este repo | Hugging Face |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound | mismo base | no disponible | W4A16 AutoRound nativo | apache-2.0 | Hugging Face |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ | mismo base | no disponible | W4A16 AWQ | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación de calidad respecto al modelo base en bf16; el autor no publica métricas que cuantifiquen esa pérdida.
- El repositorio tiene un volumen muy bajo de descargas (38) y cero likes, sin validación comunitaria ni benchmarks propios; conviene evaluarlo antes de usarlo en producción.
- El recuento de parámetros reportado por safetensors (1.059.782.656) no coincide con la denominación comercial "12B" del modelo base; el dato exacto de parámetros del base no está disponible y debe verificarse.
- Los idiomas soportados no están documentados en esta ficha; el comportamiento multilingüe heredado del base no puede confirmarse con la información disponible.
- La licencia es Apache 2.0 según el repositorio, pero conviene revisar los términos del modelo base google/gemma-4-12B-it, ya que las condiciones de Gemma pueden imponer restricciones adicionales de uso comercial.
- El despliegue requiere el contenedor específico `vllm-openai:gemma4-unified`; versiones estándar de vLLM pueden no interpretar correctamente las entradas multimodales unificadas.
- El ejemplo de despliegue limita el contexto a 4096 tokens; no se documenta la longitud de contexto nativa del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta variante cuantizada.
- No se documentan sesgos conocidos específicos de esta cuantización; deben asumirse los del modelo base, no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante AutoRound nativa: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound
- Variante AWQ: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ
- Framework AutoRound de Intel: no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
