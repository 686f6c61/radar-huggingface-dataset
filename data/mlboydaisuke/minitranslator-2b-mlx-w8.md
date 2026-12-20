# mlboydaisuke/MiniTranslator-2B-MLX-w8

## Resumen

MiniTranslator-2B-MLX-w8 es una versión cuantizada a 8 bits en formato MLX del modelo Caldalis/MiniTranslator-2B, publicada por el usuario mlboydaisuke. Se trata de un modelo de generación de texto orientado a conversación, empaquetado específicamente para ejecutarse con la librería mlx-lm sobre Apple Silicon (chips M de Apple). Su propósito principal es servir como referencia reproducible en el benchmark edge-llm-bench, que compara runtimes únicamente cuando cada runtime almacena cada grupo de pesos con el mismo número de bits.

El modelo deriva del checkpoint Caldalis/MiniTranslator-2B (revisión 727585bf1101c1dceebaa837f141b1130c5ac387) y se ha cuantizado con cuantización afín de mlx-lm 0.32.2, aplicando 8 bits y group_size 32 a todas las capas lineales, embeddings y cabeza de salida, mientras que los tensores pequeños (85, como las normas) permanecen en bfloat16. El repositorio ocupa 2,8 GB y la licencia es Apache 2.0.

Su relevancia es metodológica más que de rendimiento bruto: permite comparar de forma justa el runtime MLX frente a LiteRT-LM y llama.cpp con anchos de cuantización idénticos (8 bits por grupo), algo poco habitual en las publicaciones de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros de la model card está sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín (group_size 32) en capas lineales, embeddings y cabeza de salida; bfloat16 en tensores pequeños (85, p. ej. normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo base es Caldalis/MiniTranslator-2B y que la arquitectura corresponde a la familia Llama (tag `llama`), sin que la model card detalle número de capas, dimensión oculta, mecanismo de atención ni datos de entrenamiento. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada reside en el proceso de cuantización: se parte de la revisión 727585bf1101c1dceebaa837f141b1130c5ac387 del modelo base y se aplica `mlx_lm.convert` con `q_bits=8` y `q_group_size=32` mediante un predicado que cuantiza todo módulo con método `to_quantized`, dejando el resto (normas y tensores pequeños) en bfloat16. El resultado son anchos de cuantización alineados con `MiniTranslator-2B_int8.litertlm` (litert-community) y con `MiniTranslator-2B-Q8_0.gguf` (Caldalis/MiniTranslator-2B-GGUF), lo que habilita comparaciones de runtime homogéneas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Plantilla de chat configurable: la model card muestra el uso de `--chat-template-config '{"enable_thinking": false}'`, lo que indica soporte de modo de razonamiento desactivable mediante etiquetas think.
- Ejecución nativa en Apple Silicon mediante mlx-lm (probado con mlx-lm 0.32.2 en un Apple M4 Max).
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Benchmarking de runtimes en Apple Silicon: el modelo está diseñado para edge-llm-bench, de modo que se puede medir latencia y throughput de MLX frente a LiteRT-LM y llama.cpp con anchos de cuantización idénticos (8 bits por grupo de 32).
- Prototipado local de asistentes conversacionales en Mac: al ejecutarse con mlx-lm en un M4 Max y ocupar 2,8 GB en disco, permite levantar un chatbot de pruebas sin GPU dedicada ni servicios en la nube.
- Evaluación de la plantilla de chat y del modo de razonamiento: el parámetro `enable_thinking` permite comparar respuestas con y sin razonamiento explícito en el mismo checkpoint, útil para decidir la configuración en producción.
- Integración en pipelines de CI para regresión de calidad: al ser un modelo pequeño y de licencia Apache 2.0, puede incluirse en tests automáticos que verifiquen que una actualización de mlx-lm no degrada las salidas.
- Docencia e investigación sobre cuantización: el script de conversión documentado sirve como ejemplo reproducible de cuantización afín selectiva (8 bits en capas lineales, bfloat16 en normas) para estudiar el impacto en calidad.
- Despliegue en entornos con restricciones de conectividad: al ser un paquete local de 2,8 GB con licencia permisiva, es apto para entornos aislados donde no se permite llamar a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que el modelo se probó con mlx-lm 0.32.2 en un Apple M4 Max y que forma parte de edge-llm-bench, sin cifras de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,8 GB en disco; en inferencia se requiere aproximadamente esa cantidad de memoria unificada más la caché KV, cuyo tamaño no se puede calcular al desconocerse la longitud de contexto.
- GPU recomendadas: Apple Silicon (la model card cita un Apple M4 Max como entorno probado). No se documenta soporte para GPU NVIDIA ni AMD en este formato.
- Cabe en hardware de consumo: sí, en Macs con Apple Silicon; el formato MLX no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (versión 0.32.2 probada) mediante `mlx_lm.generate`; para otros runtimes habría que usar los paquetes equivalentes del modelo base (GGUF Q8_0 para llama.cpp/Ollama o LiteRT-LM int8).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| mlboydaisuke/MiniTranslator-2B-MLX-w8 | No disponible | No disponible | 8 bits (group 32) + bfloat16 en normas | Apache 2.0 | MLX (Apple Silicon) |
| Caldalis/MiniTranslator-2B-GGUF (Q8_0) | No disponible | No disponible | Q8_0 | Apache 2.0 (heredada) | llama.cpp / Ollama |
| litert-community/MiniTranslator-2B (int8.litertlm) | No disponible | No disponible | int8 | Apache 2.0 (heredada) | LiteRT-LM |
| Caldalis/MiniTranslator-2B (original) | No disponible | No disponible | Sin cuantizar | Apache 2.0 | Múltiple |

Los tres paquetes cuantizados comparten anchos de cuantización equivalentes, por lo que la comparación relevante es de runtime y plataforma, no de calidad del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el enlace al modelo base.
- Caveat de plataforma: el formato MLX solo es ejecutable en Apple Silicon con mlx-lm; no es portable a CUDA sin reconversión.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un artefacto de benchmark sin validación comunitaria ni mantenimiento demostrado.
- El recuento de parámetros de la model card está marcado como no verificado; no debe usarse para dimensionar memoria.
- La cuantización a 8 bits introduce pérdida de precisión frente al modelo base; no se han publicado métricas que cuantifiquen esa degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/MiniTranslator-2B-MLX-w8
- Modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B
- Versión GGUF del modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B-GGUF
- Versión LiteRT-LM: https://huggingface.co/litert-community/MiniTranslator-2B
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
