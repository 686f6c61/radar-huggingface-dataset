# militresearch/Molmo3-4B

## Resumen

Molmo3-4B es un modelo de visión-lenguaje (VLM) de código abierto desarrollado por el Allen Institute for AI (Ai2), distribuido en el Hub bajo el espacio `militresearch/Molmo3-4B`. Forma parte de la familia Molmo3 y está orientado específicamente a la comprensión espacial y 3D: percepción geométrica, grounding 2D y 3D, razonamiento espacial y razonamiento encarnado (embodied reasoning), manteniendo además las capacidades generales de imagen, vídeo y multi-imagen de Molmo2.

El modelo combina un backbone de lenguaje `Qwen/Qwen3-4B-Instruct-2507` con un codificador visual `google/siglip2-so400m-patch14-384`, y suma cabezales dedicados para apuntado (pointing) y segmentación que emiten identificadores de localización en lugar de coordenadas como texto. El total de pesos ronda los 4.876 millones de parámetros (4,88 B), lo que lo sitúa en la gama de modelos compactos desplegables en una sola GPU.

Su relevancia actual radica en que ofrece percepción espacial y 3D de alta granularidad con una licencia Apache 2.0 permisiva, entrenado sobre conjuntos de datos públicos de terceros y nuevos datasets que Ai2 ha anunciado que publicará. Existe también una variante de 8B (`allenai/Molmo3-8B`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto-a-texto (vision-language) con backbone de lenguaje Qwen3-4B-Instruct-2507 y codificador visual SigLIP2-so400m-patch14-384; cabezales dedicados de pointing y segmentación |
| Parámetros totales | 4.876.182.016 (≈4,88 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el uso de cuantizaciones GGUF/AWQ no está documentado en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repo 19,5 GB) |

## Arquitectura y entrenamiento

Molmo3-4B es un VLM de arquitectura transformer que acopla un codificador visual SigLIP2 (variante `so400m-patch14-384`) a un modelo de lenguaje Qwen3-4B-Instruct-2507. A diferencia de los enfoques que serializan coordenadas como texto, Molmo3 emplea cabezales separados para pointing y segmentación: la generación devuelve, junto a los tokens, la salida de esos cabezales en `out.grounding`, que el procesador (`processor.post_process_grounding`) combina con las entradas para decodificar puntos en píxeles y máscaras de segmentación. Esta separación permite grounding de alta precisión y salidas estructuradas verificables.

El entrenamiento se realizó sobre conjuntos de datos públicos de terceros más un conjunto de nuevos datasets que Ai2 ha indicado que publicará. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos figuran como no disponibles. El modelo se soporta de forma nativa en Transformers 5.26 o superior (con revisiones anteriores disponibles mediante `trust_remote_code=True`) y cuenta con integración vLLM (`allenai/molmo3-vllm`).

## Capacidades

- Estimación de propiedades 3D de bajo nivel: campo de visión de cámara, profundidad métrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, máscaras de segmentación, puntos con profundidad o normal de superficie y cajas delimitadoras 3D, a partir de expresiones referenciales en lenguaje libre.
- Razonamiento espacial y sobre acciones: apuntado de affordances, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Comprensión de imágenes, vídeos y múltiples imágenes: QA, captioning, conteo, pointing y tracking en vídeo.
- Conversación multimodal multi-turno con salidas de grounding estructuradas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Robótica y manipulación: el modelo puede localizar affordances (asas, superficies agarrables) y generar puntos y direcciones de movimiento (DoPoints) a partir de instrucciones en lenguaje natural, lo que permite a un brazo robótico planificar agarres sin ingeniería de percepción ad hoc.
- Realidad aumentada y reconstrucción 3D: la estimación de profundidad métrica, normales de superficie y puntos correspondientes entre vistas facilita la alineación de objetos virtuales con escenas reales y la generación de mallas o nubes de puntos a partir de una o varias imágenes.
- Análisis de vídeo con tracking: el soporte de pointing y tracking en vídeo permite seguir objetos referidos por descripción ("el ciclista de la camiseta roja") a lo largo de fotogramas, útil en vigilancia, deporte o análisis de tráfico.
- Segmentación guiada por lenguaje en pipelines de visión: las máscaras de segmentación generadas a partir de referencias en lenguaje libre pueden alimentar flujos de anotación automática, control de calidad industrial o edición de imagen por regiones.
- Asistentes para personas con discapacidad visual: el modelo puede describir escenas, contar objetos y responder preguntas espaciales ("¿qué hay a mi izquierda?") con coordenadas en píxeles que se traducen a indicaciones direccionales.
- Inspección y mantenimiento industrial: con grounding 3D y cajas delimitadoras, el modelo puede señalar componentes concretos en fotografías de equipos y responder preguntas sobre su posición relativa, apoyando tareas de diagnóstico remoto.
- QA encarnado y planificación de tareas: el razonamiento espacial y las instrucciones paso a paso ancladas en puntos permiten generar planes de navegación o manipulación para agentes situados en entornos físicos simulados o reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ≈4,88 B de parámetros en bfloat16 se requieren del orden de 10-12 GB solo para pesos, más el coste de activaciones y del codificador visual; en cuantización de 8 bits o 4 bits el requisito baja sustancialmente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con lotes y contexto amplio; RTX 4090 (24 GB) es adecuada para inferencia en bfloat16 de una sola petición.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bfloat16; en GPUs de 8-12 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: Transformers 5.26+ (nativo), vLLM mediante `allenai/molmo3-vllm`; no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B | ≈4,88 B | No disponible | VLM espacial y 3D con cabezales de grounding | Apache 2.0 | Hugging Face (`militresearch/Molmo3-4B`) |
| Molmo3-8B | No disponible | No disponible | Variante mayor de la misma familia | Apache 2.0 | Hugging Face (`allenai/Molmo3-8B`) |
| Molmo2 | No disponible | No disponible | VLM generalista predecesor | No disponible | Hugging Face (colección `allenai/molmo2`) |

La comparación con alternativas de otros desarrolladores (por ejemplo, VLMs compactos de 4-8 B con grounding) no está respaldada por datos en la información proporcionada, por lo que se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre datos públicos de terceros, es esperable heredar sesgos de esos corpus.
- Riesgo de alucinación: como todo VLM generativo, puede producir descripciones o localizaciones incorrectas; las salidas de grounding estructuradas mitigan parcialmente este riesgo al ser verificables en píxeles.
- Limitaciones de idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar escenarios de contexto largo con garantías.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso adicionales conocidas.
- Caveats para producción: el repositorio analizado pertenece al espacio `militresearch` y no al espacio oficial `allenai`; conviene verificar procedencia e integridad de los pesos antes de desplegar. La integración vLLM y Transformers 5.26+ son requisitos de versión que pueden no estar disponibles en entornos heredados. El tamaño del repo (19,5 GB) indica pesos en precisión completa, no cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/militresearch/Molmo3-4B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Código: https://github.com/allenai/molmo3
- Integración vLLM: https://github.com/allenai/molmo3-vllm
- Demo (Ai2 Playground): https://playground.allenai.org/?model=molmo3-8b
- Colección de modelos Molmo3: https://huggingface.co/collections/allenai/molmo3
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Colección Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
