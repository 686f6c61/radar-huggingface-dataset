# madrisight/madrimed1.5-OWQ-3bit

## Resumen

madrimed1.5-OWQ-3bit es una cuantización de 3 bits del modelo multimodal madrimed1.5, publicada por el usuario madrisight en Hugging Face. El identificador interno del repositorio apunta a la familia Qwen3-VL, por lo que se trata de un modelo de lenguaje con capacidades de visión construido sobre la arquitectura transformer de Qwen3-VL, aunque el autor no documenta en la model card el modelo base exacto ni los detalles del proceso de cuantización más allá de la etiqueta OWQ (Optimal Weight Quantization) y la precisión de 3 bits.

El dato objetivo disponible es el número de parámetros almacenados en los pesos safetensors: 1.589.948.416 parámetros, es decir, aproximadamente 1,59 mil millones. El repositorio ocupa 2,7 GB, un tamaño coherente con una cuantización de 3 bits de un modelo de ese orden, que en precisión completa rondaría los 3,2 GB en bf16. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card se reduce a la línea de licencia, sin descripción, sin datos de entrenamiento, sin benchmarks y sin indicación de idiomas. Cualquier evaluación de capacidades debe hacerse por tanto de forma empírica por parte del usuario, tomando como referencia el comportamiento esperado de la familia Qwen3-VL en su variante de ~1,5-2B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_vl en Hugging Face) |
| Parametros totales | 1.589.948.416 (~1,59 B) |
| Parametros activos | No aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (OWQ, Optimal Weight Quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única información estructural fiable es la etiqueta `qwen3_vl`, que sitúa el modelo dentro de la familia Qwen3-VL de Alibaba: un transformer decoder-only con un codificador visual acoplado para tareas de imagen y texto. El repositorio es una cuantización de 3 bits mediante OWQ, una técnica de cuantización de pesos que busca preservar los canales o elementos más sensibles del modelo asignándoles mayor precisión, lo que suele permitir reducir el tamaño a costa de una degradación controlada de la perplejidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas del modelo base. Tampoco se documenta el proceso exacto de cuantización aplicado (grupos, calibración, tratamiento de las capas visuales). Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3-VL.
- Procesamiento de imágenes: la etiqueta qwen3_vl implica soporte de entrada visual junto con texto, aunque el autor no lo detalla.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen3, sin confirmación documentada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: los idiomas no están declarados en el repositorio.
- Modo de razonamiento explícito (etiquetas think): no confirmado para esta variante.

## Casos de uso

- Inferencia en hardware de gama baja: con ~1,59 B parámetros en 3 bits y un repositorio de 2,7 GB, el modelo puede cargarse en GPUs de consumo con 4-6 GB de VRAM, lo que permite desplegarlo en portátiles con GPU discreta o en equipos de escritorio modestos.
- Prototipado de aplicaciones multimodales: la combinación de texto e imagen permite construir demos de descripción de imágenes o extracción de información de documentos sin infraestructura dedicada.
- Pruebas de cuantización agresiva: útil para investigadores que quieran medir la degradación de un modelo Qwen3-VL de ~1,5B al pasar a 3 bits con OWQ frente a otras técnicas.
- Procesamiento por lotes en CPU o GPU integrada: el tamaño reducido permite ejecutar tareas de clasificación o resumen de texto en entornos sin acelerador dedicado, aunque con latencia mayor.
- Evaluación comparativa de familias Qwen3-VL: sirve como punto de referencia de la variante pequeña frente a los modelos de 7B o 30B de la misma familia.
- Entornos con restricciones de memoria: en despliegues edge o contenedores con límites estrictos de RAM, la huella de 2,7 GB facilita la integración frente a versiones en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3,5 GB para los pesos en 3 bits, más overhead de activaciones y KV cache (dependiente de la longitud de contexto, no documentada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100 o H100; cualquier GPU con al menos 6 GB de VRAM debería ser suficiente para contextos moderados.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM; también es viable en CPU con suficiente RAM.
- Opciones de despliegue: al estar en safetensors y no en GGUF, requiere frameworks que soporten cuantización de 3 bits en ese formato (por ejemplo, variantes de vLLM o transformers con kernels compatibles); no se garantiza compatibilidad directa con llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| madrimed1.5-OWQ-3bit | ~1,59 B | No disponible | Apache 2.0 | safetensors (3 bits) | Cuantización OWQ, etiqueta qwen3_vl |
| Qwen3-VL (variante pequeña) | ~1,5-2 B (no confirmado) | No disponible | Apache 2.0 (habitual en Qwen) | safetensors bf16 | Modelo base de referencia |
| Otras cuantizaciones de Qwen3-VL | ~1,59 B | No disponible | Apache 2.0 | GGUF / AWQ / GPTQ | Alternativas de cuantización con distinta compatibilidad de despliegue |

La comparación cuantitativa con benchmarks no es posible porque no hay datos publicados para esta variante.

## Limitaciones y advertencias

- Información mínima: la model card no describe el modelo, el proceso de cuantización ni los datos de entrenamiento, lo que dificulta evaluar su fiabilidad en producción.
- Degradación por cuantización: 3 bits es una precisión agresiva; es esperable cierta pérdida de calidad frente al modelo base en tareas de razonamiento o generación de código, aunque no está cuantificada.
- Sesgos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en los datos de entrenamiento de Qwen3-VL.
- Riesgo de alucinación: no evaluado; en modelos pequeños y cuantizados el riesgo suele ser mayor.
- Idiomas: no declarados; no se puede garantizar un rendimiento adecuado en castellano sin pruebas empíricas.
- Contexto: longitud no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL y de la técnica OWQ.
- Compatibilidad: al no ofrecerse en GGUF, la integración con herramientas como llama.cpp u Ollama puede requerir conversión manual.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- https://huggingface.co/madrisight/madrimed1.5-OWQ-3bit
