# jjmm/Qwen3.6-35B-A3B-abliterated

## Resumen

`jjmm/Qwen3.6-35B-A3B-abliterated` es un derivado "abliterado" (sin mecanismos de rechazo) del modelo multimodal Qwen3.6-35B-A3B de Qwen, publicado por el usuario jjmm en Hugging Face. El modelo base es una arquitectura MoE (Mixture of Experts) de tipo `qwen3_5_moe` con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token, según indica el sufijo "A3B" del nombre. Soporta entrada de imagen y texto (`image-text-to-text`) y se distribuye en formato safetensors para la librería `transformers`.

La modificación consiste en una abliteración aplicada sobre el modelo base, técnica que elimina la dirección de activación asociada al rechazo para reducir las negativas del modelo ante peticiones sensibles. El autor del modelo original abliterado es huihui-ai, y jjmm publica una réplica o variante del mismo. La licencia declarada es Apache-2.0, heredada del modelo base.

Es relevante ahora porque los modelos abliterados permiten investigar el comportamiento de los mecanismos de seguridad en LLMs y explorar casos de uso sin filtrado, aunque con riesgos importantes de contenido inapropiado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 71.9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 (~35.95B) |
| Parametros activos | ~3B (según el sufijo "A3B" del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; existe una versión Ollama en huihui_ai/qwen3.6-abliterated:35b) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `qwen3_5_moe`, con 35.95B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El pipeline es `image-text-to-text`, lo que indica capacidad multimodal de entrada (imagen y texto). No se dispone de información sobre la longitud de contexto, el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La innovación técnica principal de esta variante es la abliteración: una técnica que identifica y suprime la dirección de activación responsable de los rechazos en el modelo, mediante la modificación de los pesos de las capas de atención/MLP. Según la model card, se realizó con una implementación "cruda" de prueba de concepto sin usar TransformerLens (referencia: repositorio `remove-refusals-with-transformers` de Sumandora). No se especifica si hubo entrenamiento adicional, RLHF o DPO tras la abliteración.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código (heredadas del modelo base Qwen3.6-35B-A3B, aunque no se detallan en la model card).
- Capacidad de respuesta sin filtrado de rechazo ante peticiones sensibles (efecto de la abliteración).
- No se documenta soporte explícito de tool calling, function calling ni modo "thinking" en la información disponible.
- Capacidades multilingües: no disponibles en los metadatos.

## Casos de uso

- Investigación sobre seguridad en LLMs: el modelo sirve para estudiar cómo la abliteración afecta a la tasa de rechazos y a la calidad de las respuestas, comparando con el modelo base Qwen3.6-35B-A3B en entornos controlados de laboratorio.
- Evaluación de robustez de filtros: permite analizar qué tipos de peticiones generan contenido sensible y calibrar sistemas de moderación externos, dado que el modelo no tiene filtrado interno.
- Red teaming y pruebas adversarias: útil para generar casos de prueba de contenido inapropiado que alimenten pipelines de evaluación de seguridad de otros sistemas.
- Generación de texto creativo sin restricciones en entornos de investigación: escritura de ficción o guiones con temáticas que modelos estándar rechazan, siempre en contextos controlados y con revisión humana.
- Análisis de documentos e imágenes en investigación: gracias al pipeline image-text-to-text, puede extraer y describir contenido de imágenes en flujos de análisis exploratorio.
- Experimentación con arquitecturas MoE eficientes: con ~3B parámetros activos sobre 35.95B totales, es adecuado para probar despliegues MoE en hardware limitado dentro de proyectos de investigación.
- Benchmarking de técnicas de desbloqueo: comparar métricas de calidad (perplejidad, coherencia) antes y después de la abliteración frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): ~72 GB (35.95B parámetros × 2 bytes), lo que requiere GPUs de gama alta como A100 80GB o H100 80GB.
- En cuantización de 8 bits: ~36 GB de VRAM, viable en A100 40GB o dos RTX 4090.
- En cuantización de 4 bits: ~18-20 GB de VRAM, posible en una RTX 4090 (24 GB) o RTX 3090.
- Al ser MoE con ~3B parámetros activos, el throughput por token es menor que el de un modelo denso de 35B, pero la memoria total sigue dependiendo de los 35.95B parámetros.
- Opciones de despliegue: `transformers` (formato safetensors), Ollama (versión `huihui_ai/qwen3.6-abliterated:35b`), y potencialmente vLLM o llama.cpp si se generan conversiones GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jjmm/Qwen3.6-35B-A3B-abliterated | 35.95B (MoE, ~3B activos) | no disponible | Apache-2.0 | Variante abliterada, multimodal |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35.95B (MoE) | no disponible | Apache-2.0 | Modelo original abliterado del que deriva |
| Qwen/Qwen3.6-35B-A3B | 35.95B (MoE, ~3B activos) | no disponible | Apache-2.0 | Modelo base con filtrado de seguridad estándar |

La diferencia principal entre las tres variantes es el nivel de filtrado: el modelo base mantiene los mecanismos de rechazo, mientras que las dos versiones abliteradas los eliminan. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- La abliteración reduce significativamente el filtrado de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran altos estándares de seguridad.
- Riesgo elevado de alucinación y de respuestas dañinas sin las salvaguardas del modelo base.
- La model card recomienda uso exclusivamente en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- No hay garantías de seguridad por defecto; el autor declara no responsabilizarse de las consecuencias de su uso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el propio autor desaconseja el uso comercial directo por los riesgos de contenido.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjmm/Qwen3.6-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo abliterado original (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Repositorio de abliteración (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Versión Ollama: https://ollama.com/huihui_ai/qwen3.6-abliterated:35b
- Repositorio Ollama: https://github.com/ollama/ollama/releases
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
