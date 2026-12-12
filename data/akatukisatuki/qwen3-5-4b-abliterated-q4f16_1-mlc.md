# Akatukisatuki/Qwen3.5-4B-abliterated-q4f16_1-MLC

## Resumen

Qwen3.5-4B-abliterated-q4f16_1-MLC es una conversión al formato MLC-LLM del modelo Huihui-Qwen3.5-4B-abliterated, publicada por el usuario Akatukisatuki. Se trata de una cuantización q4f16_1 (pesos de 4 bits con activaciones en float16) empaquetada para su uso con MLC-LLM y WebLLM, lo que permite ejecutar el modelo en el navegador o en hardware de consumo mediante la pila de compilación de TVM. El modelo base es una variante "abliterated" del Qwen3.5-4B, es decir, una versión a la que se le ha aplicado una técnica de ablación de direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo a responder determinadas peticiones.

La relevancia de esta ficha es fundamentalmente práctica: no aporta innovaciones arquitectónicas propias, sino que empaqueta un modelo de 4.000 millones de parámetros en un formato listo para inferencia web y local con MLC-LLM. El repositorio ocupa 2,4 GB, coherente con una cuantización de 4 bits de un modelo de ese tamaño. La model card es extremadamente escueta, está redactada en japonés y no incluye información sobre licencia, idiomas, benchmarks ni detalles de entrenamiento.

Conviene señalar que la información disponible es muy limitada: no se publican resultados de evaluación, no se especifica la licencia efectiva del modelo derivado y no hay documentación sobre el proceso de abliteración aplicado. Todo lo que se detalla a continuación se deriva de los metadatos del repositorio y de las convenciones conocidas de la familia Qwen3.5 y de la técnica de abliteración, marcando explícitamente lo que no está confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | Aproximadamente 4.000 millones (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (pesos 4 bits, activaciones float16) para MLC-LLM |
| Idiomas soportados | No disponibles (el modelo base Qwen3.5 es multilingüe, pero no se confirma en esta ficha) |
| Licencia | No disponible (la model card indica "seguir la licencia del modelo original", sin especificarla) |
| Formato de pesos | MLC-LLM (compilado para TVM/WebLLM; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. Sobre esa base, el usuario huihui-ai publicó una variante "abliterated", que consiste en identificar y restar las direcciones de activación asociadas al comportamiento de rechazo, de modo que el modelo pierde parte de su tendencia a declinar peticiones. Esta técnica no reentrena el modelo desde cero ni aplica RLHF adicional: modifica los pesos o las activaciones de forma quirúrgica.

La conversión de Akatukisatuki aplica la cuantización q4f16_1 mediante MLC-LLM, reutilizando la configuración y el tokenizador de mlc-ai/Qwen3.5-4B-q4f16_1-MLC y sustituyendo únicamente los pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documenta el método exacto de abliteración empleado (por ejemplo, si se usó un conjunto de direcciones de rechazo calculado con prompts contrastivos).

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-4B.
- Generación de código y resolución de problemas matemáticos, presumiblemente conservadas tras la cuantización, aunque no hay evaluación publicada.
- Capacidad multilingüe probable (la familia Qwen3.5 lo es), pero no confirmada en esta ficha.
- Reducción del comportamiento de rechazo gracias a la abliteración, lo que amplía el rango de peticiones que el modelo acepta responder.
- Soporte de tool calling y function calling: no confirmado para esta conversión concreta.
- Modo de razonamiento extendido (thinking): no confirmado; si el modelo base lo incorpora, podría requerir etiquetas think, pero no se documenta.
- Ejecución en navegador mediante WebLLM y en local mediante MLC-LLM.

## Casos de uso

- Inferencia en navegador sin servidor: gracias al formato MLC-LLM y a WebLLM, el modelo puede ejecutarse íntegramente en el cliente usando WebGPU, lo que permite aplicaciones de chat o asistentes que no envían datos a un backend.
- Prototipado rápido de aplicaciones LLM en el navegador: útil para demos interactivas, cuadernos educativos o herramientas internas donde no se quiere desplegar infraestructura de GPU.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de rechazo y la alineación pueden usar esta variante abliterated para comparar respuestas frente al modelo original.
- Generación de texto creativo y role-play: la reducción de rechazos facilita escenarios narrativos o de ficción que el modelo base podría declinar.
- Asistente personal local en hardware de consumo: al ocupar 2,4 GB en disco y caber en GPUs de gama media, sirve para tareas de resumen, redacción o respuesta a preguntas en un portátil.
- Evaluación de pipelines de cuantización: sirve como caso de estudio para medir la degradación de calidad entre el modelo original, la variante abliterated y la conversión q4f16_1.
- Educación y divulgación: permite mostrar en un taller cómo se ejecuta un LLM de 4B parámetros directamente en el navegador sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB, por lo que se espera un uso de VRAM en torno a 2,5-3,5 GB incluyendo el contexto y el runtime de MLC-LLM (estimación, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte WebGPU y al menos 4 GB de VRAM para la ejecución en navegador; en local, GPUs de gama media como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 4 GB o más de VRAM, incluidas muchas iGPU modernas con WebGPU.
- Opciones de despliegue: MLC-LLM (CLI y servidor REST), WebLLM (navegador), y potencialmente mlc_llm serve para exponer una API compatible con OpenAI.
- Latencia y throughput: no disponibles; dependerán del backend (WebGPU frente a CUDA) y del hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-q4f16_1-MLC (este) | ~4B | No disponible | MLC-LLM | No disponible | Hugging Face |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | ~4B | No disponible | Safetensors (presumible) | No disponible | Hugging Face |
| mlc-ai/Qwen3.5-4B-q4f16_1-MLC | ~4B | No disponible | MLC-LLM | Según Qwen3.5 | Hugging Face |
| Qwen3.5-4B (original) | ~4B | No disponible | Safetensors | Según Qwen3.5 | Hugging Face |

La comparativa se limita a las variantes directas del mismo modelo base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes. La diferencia principal entre ellas es el grado de modificación (abliteración) y el formato de empaquetado (MLC-LLM frente a safetensors).

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio; la model card remite a la licencia del modelo original, que no se detalla. Antes de un uso comercial es imprescindible verificar la licencia de Qwen3.5-4B y de la variante abliterated.
- La abliteración elimina parte de los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin las salvaguardas habituales.
- No hay evaluación publicada de la calidad tras la cuantización q4f16_1; es esperable cierta degradación respecto al modelo en precisión completa, pero su magnitud se desconoce.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de validación por parte de la comunidad.
- La model card está en japonés y es muy breve; no documenta el proceso de abliteración, los idiomas soportados ni el contexto máximo.
- Riesgo de alucinación inherente a los modelos de 4B parámetros, potencialmente agravado por la cuantización de 4 bits.
- El formato MLC-LLM no es directamente interoperable con vLLM, llama.cpp u Ollama; requiere la pila de MLC-LLM o WebLLM.
- No se confirma el soporte de tool calling ni de modo de razonamiento extendido en esta conversión concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Akatukisatuki/Qwen3.5-4B-abliterated-q4f16_1-MLC
- Modelo base (variante abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Conversión de referencia de MLC-LLM: https://huggingface.co/mlc-ai/Qwen3.5-4B-q4f16_1-MLC
- MLC-LLM (repositorio): https://github.com/mlc-ai/mlc-llm
- WebLLM (repositorio): https://github.com/mlc-ai/web-llm
