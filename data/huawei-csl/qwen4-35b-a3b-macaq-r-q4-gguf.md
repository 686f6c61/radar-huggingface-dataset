# huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-Q4-GGUF es una cuantizacion oficial publicada por Huawei Computing Systems Lab (huawei-csl) del modelo Qwen4-35B-A3B, un transformer de arquitectura mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen. La versión aquí descrita aplica la técnica MACaQ-R, un método de cuantizacion calibrada y agnóstica al modelo que refina pesos GGUF ya existentes manteniendo su formato nativo (en este caso Q4_K_M). El resultado es un único archivo GGUF de 35,18 GB compatible con llama.cpp estándar.

El modelo resuelve el problema de desplegar un MoE de gran tamaño (56.376.690.560 parámetros totales según los metadatos del Hub, con aproximadamente 3.000 millones activos según la nomenclatura A3B) en hardware con VRAM limitada, manteniendo calidad conversacional y de generación de texto mediante calibración específica para la carga de trabajo. La relevancia actual radica en que la cuantizacion se ha convertido en el mecanismo principal para llevar modelos de decenas de miles de millones de parámetros a GPUs de consumo y a servidores de inferencia con presupuesto de memoria acotado.

La ficha se centra en la versión cuantizada Q4_GGUF; los detalles del modelo base (datos de entrenamiento, composición del dataset, alineamiento) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere en torno a 3.000 millones, sin dato confirmado) |
| Longitud de contexto | no disponible (ejemplos de uso con -c 8192; el modelo base no especifica longitud en la información disponible) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo de 35,18 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts. Cada token activa solo una fracción de los parámetros expertos, de modo que el coste de cómputo por token es mucho menor que el de un modelo denso del mismo tamaño total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO o alineamiento por preferencias.

La cuantizacion MACaQ-R (MacQ, *Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations*, arXiv:2611.10649) refina los pesos GGUF preexistentes aplicando calibración estadística sobre la carga de trabajo, pero preservando el formato nativo GGUF. La consecuencia práctica es que el archivo resultante se carga con releases recientes de llama.cpp con soporte para Qwen4, sin necesidad de kernels ni librerías adicionales. El método MACaQ combina cuantizacion de pesos y activaciones de forma calibrada, aunque no se aportan en la información disponible métricas de degradación de perplejidad respecto al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (el tag `conversational` está presente).
- Generación de texto general (pipeline `text-generation`).
- Razonamiento y escritura asistida sobre contexto medio (los ejemplos usan ventanas de 8.192 tokens).
- Capacidad de ejecución en local mediante llama.cpp, incluyendo CLI (`llama-cli`) y servidor HTTP (`llama-server`).
- Compatibilidad con endpoints de Inferencia compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Razonamiento multi-paso y uso de herramientas: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Despliegue local de un MoE de 35B en servidores con una GPU de 48 GB o dos GPUs de consumo: el archivo Q4_K_M de 35,18 GB cabe en GPUs como RTX 6000 Ada (48 GB) o A6000, y parcialmente en configuraciones de dos RTX 4090 con offload de capas (`-ngl 99`).
- Asistente conversacional autoalojado: el modelo se sirve con `llama-server` en el puerto 8080 y se expone una API compatible con OpenAI, permitiendo sustituir a APIs en la nube para chats de soporte o uso interno.
- Prototipado de agentes y pipelines locales: la compatibilidad con la API de OpenAI permite integrarlo en frameworks de agentes mediante un `base_url` local, a coste cero por token.
- Evaluación de cuantizaciones para un MoE: investigadores pueden comparar la versión MACaQ-R Q4 contra el modelo base o cuantizaciones estándar Q4_K_M para medir el impacto de la calibración en sus tareas concretas.
- Refinamiento de cuantizaciones para una carga de trabajo específica: el repositorio MACaQ incluye una guía para crear cuantizaciones MACaQ-R propias; este modelo sirve como referencia de partida.
- Generación de texto en entornos aislados o air-gapped: al ser un único archivo GGUF sin dependencias de red, encaja en instalaciones sin acceso a internet.
- Clasificación, resumen y redacción de documentos de hasta ~8k tokens con calidad de modelo de 35B, aprovechando la estructura MoE para reducir el cómputo por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 35,18 GB, por lo que se necesitan aproximadamente 36-42 GB de memoria total para pesos y KV cache en ventanas de 8.192 tokens.
- GPU recomendadas: RTX 6000 Ada (48 GB), A6000 (48 GB), L40S (48 GB), L40 (48 GB) o A100/H100 (80 GB) para margen cómodo. Dos RTX 4090 (24 GB + 24 GB) permiten cargar todos los capas con `-ngl 99` si se gestiona la memoria con cuidado; una sola RTX 4090 (24 GB) obliga a offload parcial a RAM y degrada el rendimiento.
- Cabe en GPU de consumo: no en una sola GPU de 24 GB a cuantizacion Q4_K_M; sí en configuraciones de dos o más GPUs de 24 GB, o en sistemas Apple Silicon con memoria unificada de 48 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), cualquier runtime compatible con GGUF (por ejemplo Ollama o fork derivados de llama.cpp). No hay datos disponibles sobre vLLM, TGI u otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-Q4-GGUF | 56,4B (MoE) | no disponible | GGUF Q4_K_M, 35,18 GB | Apache-2.0 | Disponible en HF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (MoE) | no disponible | safetensors | Apache-2.0 | Disponible en HF |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 56,4B (MoE) | no disponible | GGUF Q4 | Apache-2.0 | no disponible |
| MoE densos equivalentes de 30-40B (p. ej. familia Qwen3-30B-A3B) | ~30B (MoE) | no disponible | GGUF, safetensors | Apache-2.0 | no disponible |

La comparativa con Qwen3-30B-A3B se incluye meramente por categoría; no se dispone en la información proporcionada de datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks; no es posible cuantificar la pérdida de calidad de la cuantizacion Q4_K_M respecto al modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada. Como en cualquier modelo entrenado con datos web masivos, existe riesgo de sesgos sociales; no hay documentación de mitigación en la información disponible.
- Riesgo de alucinación: no cuantificado; el tag `conversational` no incluye información sobre alineamiento o moderación.
- Idiomas soportados: no declarados; no se garantiza un rendimiento multilingüe uniforme.
- La cuantizacion Q4 puede degradar el razonamiento de precisión y la estabilidad en herramientas/agentes; conviene validar con evaluaciones propias antes de producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial y derivados, siempre que se respete la licencia y se incluya el aviso correspondiente. La cuantizacion MACaQ-R no añade restricciones adicionales según la model card.
- El modelo requiere una release reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar correctamente el archivo.
- La arquitectura MoE tiene un pico de memoria durante la carga mayor que el tamaño del archivo; conviene prever margen adicional en sistemas con poca VRAM o RAM.
- No se especifica longitud de contexto máxima nativa; usar ventanas superiores a las probadas (los ejemplos muestran 8.192) puede reducir la calidad o aumentar el consumo de KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Colección de modelos MACaQ: https://huggingface.co/collections/huawei-csl/macaq
- Guía MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Web de Huawei Computing Systems Lab: https://huawei-csl.com
