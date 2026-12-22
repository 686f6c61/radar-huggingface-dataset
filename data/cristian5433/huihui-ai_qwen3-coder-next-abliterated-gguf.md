# cristian5433/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo Huihui-Qwen3-Coder-Next-abliterated, una variante "abliterated" (sin mecanismos de rechazo) del Qwen3-Coder-Next de Alibaba Qwen. El trabajo de cuantización corresponde a bartowski mediante llama.cpp (release b7966) con el método imatrix, y el repositorio está alojado bajo la cuenta de usuario cristian5433. El modelo está orientado a generación de texto y código, con la particularidad de haber eliminado las capas de censura del modelo original para permitir respuestas sin filtros de contenido.

El tamaño del repositorio (1038.9 GB) refleja la inclusión de múltiples variantes cuantizadas que van desde Q8_0 (84.81 GB) hasta IQ3_M (36.44 GB). El modelo base es huihui-ai/Huihui-Qwen3-Coder-Next-abliterated, y la licencia declarada es Apache 2.0, heredada del Qwen3-Coder-Next original. No se dispone de información sobre parámetros, contexto o datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_1, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_XL, Q3_K_L, Q3_K_M, IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo en la documentación proporcionada. El modelo base es Qwen3-Coder-Next, un modelo de la familia Qwen3 orientado a código, pero no se detallan en la ficha datos sobre número de parámetros, tipo de transformer, datos de entrenamiento, tokens de preentrenamiento ni procesos de alineación (RLHF/DPO).

La particularidad técnica conocida es el proceso de "abliteration": una técnica que modifica los pesos del modelo para eliminar la dirección de rechazo en el espacio de activaciones, permitiendo que el modelo genere respuestas que el modelo original rechazaría. Las cuantizaciones se han generado con llama.cpp b7966 usando el método imatrix con un dataset de calibración específico (gist de bartowski1182).

## Capacidades
- Generación de texto y código, orientado a tareas de programación (herencia de Qwen3-Coder-Next).
- Comportamiento "uncensored": al estar abliterated, el modelo no aplica los filtros de rechazo del modelo original, lo que permite generar contenido que el modelo base rechazaría.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, visión, audio) en la documentación proporcionada.
- Formato de prompt ChatML estándar (`<|im_start|>system ... <|im_end|>`).

## Casos de uso
- Generación de código sin restricciones de filtrado: el modelo puede utilizarse en entornos de desarrollo donde se necesita asistencia de código sin que el modelo rechace solicitudes por motivos de contenido, gracias a la eliminación de la dirección de rechazo mediante abliteration.
- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para evaluar cómo la abliteration afecta al comportamiento del modelo, la calidad de las respuestas y los sesgos resultantes.
- Despliegue local con llama.cpp: al estar en formato GGUF, puede ejecutarse en estaciones de trabajo con LM Studio, koboldcpp, Jan AI o Text Generation Web UI, permitiendo inferencia local sin dependencia de API externas.
- Evaluación de cuantizaciones: el repositorio ofrece 17 variantes de cuantización (desde Q8_0 hasta IQ3_M) para comparar el impacto de la compresión en la calidad de las respuestas en tareas de código.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que es adecuado para procesar código propietario o información sensible.
- Experimentación con modelos abliterated: para desarrolladores que quieren comparar el comportamiento de un modelo con y sin mecanismos de rechazo en tareas de código y texto general.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización:
  - Q8_0: ~85 GB (no cabe en GPU consumer; requiere múltiples GPU o CPU con RAM abundante).
  - Q6_K / Q6_K_L: ~65.6 GB.
  - Q5_K_M: ~56.9 GB.
  - Q4_K_M: ~48.6 GB.
  - IQ4_XS: ~42.7 GB.
  - Q3_K_M: ~36.4 GB.
  - IQ3_M: ~36.4 GB (el más pequeño disponible).
- GPU recomendadas: no se especifican en la documentación. Por el tamaño de los archivos, las cuantizaciones más pequeñas (Q3/IQ3) requieren al menos 36-40 GB de VRAM, lo que implica GPUs de clase profesional (A100 80GB, H100, A6000) o configuraciones multi-GPU. No cabe en GPUs consumer estándar (RTX 4090 con 24 GB, RTX 3090 con 24 GB) sin offloading a CPU.
- Opciones de despliegue: llama.cpp, LM Studio, koboldcpp, Jan AI, Text Generation Web UI, LoLLMs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-Coder-Next-abliterated (este repo, GGUF) | no disponible | no disponible | Apache 2.0 | GGUF | Variante abliterated cuantizada por bartowski |
| huihui-ai/Huihui-Qwen3-Coder-Next-abliterated | no disponible | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Qwen/Qwen3-Coder-Next | no disponible | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de rechazo |

No se dispone de datos de benchmarks ni de parámetros para realizar una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- El modelo es una variante "abliterated": se han eliminado los mecanismos de rechazo, lo que implica que puede generar contenido dañino, ofensivo o inapropiado que el modelo original bloquearía. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- La abliteration puede degradar la calidad general del modelo y aumentar la tasa de alucinación en comparación con el modelo original.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad conlleva responsabilidad legal y ética para el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- El tamaño del repositorio (1038.9 GB) es muy elevado; descargar el repositorio completo no es práctico, debe descargarse únicamente el archivo de cuantización deseado.
- No se dispone de información sobre la fecha de entrenamiento ni sobre la versión exacta de Qwen3-Coder-Next utilizada como base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cristian5433/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-abliterated
- Modelo original Qwen3-Coder-Next: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release llama.cpp b7966: https://github.com/ggml-org/llama.cpp/releases/tag/b7966
- Dataset de calibración imatrix: https://gist.github.com/bartowski1182/82ae9b520227f57d79ba04add13d0d0d
- LM Studio: https://lmstudio.ai/
- koboldcpp: https://github.com/LostRuins/koboldcpp
- Jan AI: https://www.jan.ai/
- Text Generation Web UI: https://github.com/oobabooga/text-generation-webui
- LoLLMs: https://github.com/ParisNeo/lollms
