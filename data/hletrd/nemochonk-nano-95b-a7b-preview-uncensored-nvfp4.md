# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantización en formato NVFP4 del modelo mixto de expertos (MoE) mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hletrd el 18 de diciembre de 2026. El modelo base pertenece a la familia Mistral 5 y adopta una arquitectura de mezcla de expertos con 95 000 millones de parámetros totales y 7 000 millones activos por token, lo que permite una inferencia eficiente pese al tamaño del repositorio. El autor ha aplicado un proceso de "abliteración" para eliminar los mecanismos de rechazo del modelo base, etiquetándolo como "uncensored", y ha comprimido los pesos a FP4 de punto flotante NVIDIA (NVFP4) usando la librería compressed-tensors.

La relevancia de esta ficha radica en que combina tres tendencias del ecosistema open-weight: modelos MoE de gran escala con bajo coste activo, cuantización agresiva a 4 bits para reducir requisitos de VRAM y modificación de alineación para usos donde las respuestas del modelo base son demasiado restrictivas. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y se distribuye bajo la licencia Mistral 5 Ecosystem Open Weight License con acceso restringido (gated) en Hugging Face. El repositorio pesa 65,7 GB, coherente con pesos en FP4 de 95 000 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Mistral 5 |
| Parámetros totales | 95 000 millones |
| Parámetros activos | 7 000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (float de 4 bits NVIDIA), empaquetado con compressed-tensors |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | compressed-tensors (NVFP4) |

Datos adicionales: el repositorio ocupa 65,7 GB; el pipeline declarado es image-text-to-text; el acceso es restringido (requiere aceptar condiciones en Hugging Face); cuenta con 71 descargas y 3 likes en el momento de la ficha.

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Mistral 5 con 95 000 millones de parámetros totales y 7 000 millones activos por token. La arquitectura MoE permite que cada token active solo una fracción de los expertos, de modo que el coste compute por token se acerca al de un modelo denso de 7 000 millones mientras la capacidad representacional corresponde a 95 000 millones. La variante aquí descrita conserva esa topología y ha sido cuantizada a NVFP4 mediante compressed-tensors, un formato de float de 4 bits que reduce el tamaño de los pesos aproximadamente a la cuarta parte respecto a FP16.

El autor ha aplicado una abliteración sobre el modelo base, es decir, elimina direcciones de activación asociadas con el rechazo para reducir la alineación restrictiva. Esta modificación se realizó antes o durante la cuantización, por lo que los pesos cuantizados ya incorporan el comportamiento "uncensored". No se dispone de información detallada sobre el dataset de entrenamiento del modelo base, el número de tokens consumidos, la composición del corpus ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se documenta en la información disponible si la cuantización NVFP4 se realizó con calibración basada en datos o con métodos de cuantización post-entrenamiento sin calibración.

## Capacidades

- Generación de texto y razonamiento en el marco de un modelo MoE de gran capacidad representacional.
- Procesamiento de imágenes y texto (pipeline image-text-to-text), lo que permite tareas de visión-lenguaje como descripción de imágenes o respuesta a preguntas visuales.
- Capacidad de código y matemáticas inherente a la familia Mistral 5, aunque no se han publicado benchmarks específicos de esta versión.
- Comportamiento "uncensored" por abliteración, orientado a reducir rechazos en prompts legítimos que el modelo base filtraría.
- Compatibilidad con el ecosistema compressed-tensors, lo que facilita la carga en motores que soportan ese formato.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible explícitamente; depende de las capacidades del modelo base.

## Casos de uso

- Atención al cliente automatizada: un MoE de 95 000 millones con 7 000 millones activos puede gestionar conversaciones multi-turno con un coste compute similar a un modelo denso de 7 000 millones, lo que reduce el coste por sesión en producción.
- Generación de código en pipelines internos: la capacidad de la familia Mistral 5 en tareas de programación permite integrar el modelo en revisión de código o generación de tests; la cuantización NVFP4 reduce el coste de servir el modelo en GPUs con poca memoria.
- Análisis de imágenes en aplicaciones de accesibilidad: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre capturas de pantalla para usuarios con discapacidad visual.
- Procesamiento de documentos con contenido visual: extracción de información de capturas, gráficos y formularios combinando texto e imagen en un único modelo.
- Investigación en alineación y seguridad: la versión abliterada sirve para estudiar cómo cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparándolo con el modelo base.
- Despliegue en entornos con restricciones de memoria: NVFP4 reduce el tamaño del repositorio a 65,7 GB, lo que permite cargar el modelo en configuraciones de GPU que no podrían albergar los pesos en FP16.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de precisión introducida por NVFP4 frente al modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de otras evaluaciones para esta versión cuantizada y abliterada, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 65,7 GB en NVFP4, de modo que se necesita al menos esa cantidad de VRAM más la memoria de activaciones y caché KV; con contexto largo, la VRAM total puede superar con holgura los 80 GB.
- GPUs recomendadas: NVIDIA H100 (80 GB) o A100 (80 GB) para carga con holgura; GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell) ofrecen mejor rendimiento; con múltiples GPUs de 48 GB se puede servir mediante particionado tensor.
- Compatibilidad con consumer GPU: improbable en una sola tarjeta de consumo; la RTX 4090 (24 GB) no puede albergar los 65,7 GB de pesos, por lo que requeriría offload a RAM o cuantizaciones adicionales a 2-3 bits no documentadas.
- Opciones de despliegue: no disponible oficialmente en la información proporcionada; el formato compressed-tensors con NVFP4 es compatible con motores como vLLM o TensorRT-LLM en versiones que soporten ese formato, aunque no se confirma en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95B / 7B | No disponible | Mistral 5 Ecosystem Open Weight | Gated en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B / 7B | No disponible | Mistral 5 Ecosystem Open Weight | Disponible en Hugging Face |
| Otras variantes cuantizadas de la familia Mistral 5 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre el modelo base y esta versión NVFP4 abliterada.

## Limitaciones y advertencias

- La abliteración puede degradar la calidad de las respuestas y aumentar la probabilidad de contenido dañino, ya que se eliminan mecanismos de rechazo; no se han publicado evaluaciones de seguridad de esta versión.
- La cuantización NVFP4 introduce pérdida de precisión frente a los pesos originales; no se documenta la degradación medida en tareas de texto o visión.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en entornos corporativos.
- La licencia Mistral 5 Ecosystem Open Weight License impone condiciones específicas para uso comercial; es necesario revisar los términos antes de desplegar el modelo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no hay datos de mitigación específicos para esta versión.
- No se documentan los idiomas soportados, por lo que el rendimiento en castellano o en idiomas distintos del inglés no está garantizado.
- La longitud de contexto no está disponible, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- El tamaño del repositorio (65,7 GB) exige infraestructura de GPU de gama alta; no es adecuado para entornos de desarrollo con GPUs de consumo.
- Al ser una versión de "preview" del modelo base, puede contener comportamientos no finales o cambios respecto a versiones estables.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors (referencia del formato; no confirmado en la información proporcionada)
