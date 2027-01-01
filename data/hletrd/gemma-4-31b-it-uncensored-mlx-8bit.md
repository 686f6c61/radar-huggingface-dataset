# hletrd/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

`gemma-4-31B-it-Uncensored-MLX-8bit` es una versión cuantizada a 8 bits en formato MLX del modelo Gemma 4 31B Instruct de Google, publicada por el usuario `hletrd`. Se trata de un derivado "abliterated" o "uncensored": se ha modificado el comportamiento del modelo base para reducir los mecanismos de rechazo en las respuestas, manteniendo la arquitectura y el entrenamiento original de Gemma 4 orientado a instrucciones.

El modelo se distribuye en formato MLX de Apple, lo que lo hace directamente ejecutable en chips Apple Silicon (series M) mediante el framework MLX. Con un repositorio de 32,6 GB, la cuantización a 8 bits reduce sustancialmente el espacio necesario frente a los pesos en precisión completa, y permite su despliegue en equipos de sobremesa y portátiles con memoria unificada amplia.

Su relevancia radica en la combinación de tres factores: la familia Gemma 4 (modelo abierto de Google con capacidades de razonamiento e instrucción), la eliminación de rechazos para casos de uso que requieren respuestas sin filtrado corporativo, y un formato optimizado para hardware Apple. La licencia Apache 2.0 facilita el uso comercial, aunque hay que tener en cuenta el acceso restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallado en la información disponible; familia Gemma 4) |
| Parametros totales | 31B (según nombre; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un modelo de la familia Gemma 4 de Google orientado a instrucciones. La información proporcionada no detalla la arquitectura interna (si es transformer denso, MoE, híbrido con capas lineales o similar), el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o similares. La única referencia a paper es el identificador arXiv `2607.02770`, que aparece en los tags.

El derivado de `hletrd` aplica dos transformaciones claras: cuantización a 8 bits en formato MLX y una modificación de tipo "abliterated"/"uncensored" que remueve o atenúa los mecanismos de rechazo del modelo base. No se especifica la técnica exacta de abliteration (por ejemplo, si se aplicó una proyección de dirección de rechazo en las capas de atención o MLP). Tampoco se detalla si hubo reentrenamiento posterior o si solo se modificaron pesos.

## Capacidades

- Generación de texto conversacional en el estilo de Gemma 4 Instruct.
- Reducción de rechazos ante peticiones que el modelo base filtraría, gracias al proceso de abliteration.
- Capacidad de seguimiento de instrucciones heredada del modelo base `-it`.
- Ejecución nativa en Apple Silicon mediante el framework MLX.
- Cuantización a 8 bits que permite inferencia con menor uso de memoria unificada.
- No se dispone de información sobre tool calling, function calling, modo de razonamiento explícito, visión u otras capacidades específicas del modelo base.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX permite lanzar el modelo directamente sobre chips M-series con memoria unificada, sin necesidad de GPU dedicada ni de conversión previa.
- Prototipado de asistentes sin filtros en investigación: útil para estudiar el comportamiento de un modelo con los mecanismos de rechazo atenuados en tareas de redacción libre o generación creativa.
- Evaluación de robustez y seguridad: comparar las salidas del modelo abliterated frente a `google/gemma-4-31B-it` permite investigar cómo se comporta un modelo de 31B cuando se eliminan las capas de rechazo.
- Generación de contenido en entornos creativos y de ficción: reducción de respuestas evasivas en narrativa, guiones o diálogos que el modelo base rechazaría por temas sensibles.
- Herramientas de productividad personal en macOS: al integrarse con MLX, puede servir como backend local para aplicaciones de escritura, resumen o brainstorming que requieran privacidad de datos.
- Desarrollo de pipelines de generación de texto offline: latencia predecible y sin dependencia de APIs externas en flujos internos.
- Experimentación académica con cuantización: compara la calidad de las respuestas a 8 bits frente al modelo base en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de 32,6 GB en disco: requiere espacio libre equivalente para almacenar los pesos en formato MLX de 8 bits.
- Al ser un modelo de 31B en 8 bits, la inferencia necesita aproximadamente 32 GB de memoria para los pesos, más el overhead del runtime de MLX y la caché KV.
- Hardware objetivo principal: Apple Silicon con memoria unificada de 32 GB o superior (por ejemplo, MacBook Pro M3 Max 36/48 GB, Mac Studio M2/M3 Ultra con 64 GB o más). En configuraciones de 32 GB el margen es ajustado; se recomienda 48 GB o más para contexto extendido.
- No es un modelo pensado para GPUs consumer tipo RTX 4090, aunque podría convertirse a otro formato (por ejemplo, GGUF) para su uso en CUDA, lo que no está cubierto en la información proporcionada.
- Despliegue recomendado: framework MLX (librería `mlx` o `mlx-lm`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-MLX-8bit | 31B (no verificado) | No disponible | 8 bits MLX | apache-2.0 | Gated, Hugging Face |
| google/gemma-4-31B-it | 31B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otras variantes uncensored de Gemma | Hasta 31B | No disponible | Variable | Variable (según derivado) | Hugging Face |

El modelo base `google/gemma-4-31B-it` es la referencia directa: comparte tamaño y entrenamiento, pero incluye los filtros de seguridad originales. Las variantes "uncensored" de otras familias (por ejemplo, Llama o Mistral) no son comparables en tamaño exacto ni en formato MLX, por lo que no se ofrece comparación numérica.

## Limitaciones y advertencias

- Al haberse aplicado un proceso de abliteration, la calidad de las respuestas puede degradarse en tareas que requieren matiz ético o rechazo justificado.
- Riesgo de alucinación: se desconoce si la modificación altera la calibración del modelo; en modelos abliterated se observa a menudo mayor probabilidad de respuestas erróneas o inventadas.
- Idiomas y contexto no documentados: no hay datos oficiales sobre el contexto máximo real ni sobre la cobertura multilingüe tras la cuantización y modificación.
- Licencia Apache 2.0 declarada, pero el acceso al repositorio en Hugging Face es restringido (gated): requiere aceptar condiciones específicas, que pueden imponer obligaciones adicionales diferentes a la licencia.
- Cumplimiento normativo: al tratarse de un modelo sin filtros, su uso en producción en la UE requiere evaluación de riesgos según el Reglamento de IA (AI Act) y la normativa de protección de datos, especialmente en atención al cliente o contenido generado para terceros.
- Cuantización a 8 bits MLX: puede introducir pequeñas pérdidas de precisión frente al modelo base en tareas de razonamiento complejo o código.
- No hay información sobre sesgos inherentes al modelo base; se recomienda auditarlo antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Referencia arXiv en tags: https://arxiv.org/abs/2607.02770
- Framework MLX: https://github.com/ml-explore/mlx
