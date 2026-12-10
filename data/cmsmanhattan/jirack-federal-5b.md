# CMSManhattan/JiRack-Federal-5B

## Resumen

JiRack-Federal-5B es un modelo multimodal de tipo image-text-to-text publicado por el usuario CMSManhattan bajo el identificador `CMSManhattan/JiRack-Federal-5B`. Está etiquetado en Hugging Face como un modelo orientado a robótica (pipeline `robotics`) y construido sobre la familia de arquitecturas Gemma 4, según el tag `gemma4` de su repositorio. Con 5.578.465.603 parámetros totales (aproximadamente 5,6 mil millones), se sitúa en la franja de modelos compactos capaces de ejecutarse en hardware de gama alta de consumo, y su nombre ("Federal") y el tag `jirack-federal` sugieren una especialización o ajuste orientado a un dominio concreto no documentado públicamente.

El modelo declara capacidades de conversación, tool calling y procesamiento conjunto de imagen y texto, lo que lo posiciona como un candidato para pipelines de agentes robóticos que necesitan interpretar entradas visuales, razonar sobre ellas y emitir llamadas a herramientas o acciones estructuradas. El repositorio incluye pesos en formato safetensors y también en GGUF, lo que facilita su despliegue tanto en entornos de servidor con transformers como en inferencia local con llama.cpp u Ollama.

La información pública disponible es muy limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, el acceso está restringido (gated) y no se ha publicado model card con detalles de entrenamiento, licencia ni benchmarks. Esta ficha se redacta exclusivamente a partir de los metadatos del repositorio y de las características inferibles de la arquitectura Gemma 4, marcando explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en la familia Gemma 4, segun el tag `gemma4`; detalles internos no disponibles |
| Parametros totales | 5.578.465.603 (5,58 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio incluye pesos GGUF, lo que implica cuantizaciones compatibles con llama.cpp |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Pipeline declarado | robotics |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 20,3 GB |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer multimodal de tipo image-text-to-text construido sobre la arquitectura Gemma 4, según el tag oficial del repositorio. Esto implica un codificador visual acoplado a un decodificador de lenguaje, con proyección de las representaciones visuales al espacio de embeddings del modelo lingüístico, un esquema habitual en la familia Gemma multimodal. El tamaño de 5,58 mil millones de parámetros corresponde probablemente al conjunto del modelo (visión más lenguaje), aunque no se especifica el desglose entre componentes.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. El nombre "Federal" y los tags `jirack` y `jirack-federal` apuntan a un ajuste fino sobre un dominio propietario o interno del autor, pero no hay documentación que lo confirme. Tampoco se detalla si el modelo ha sido destilado, podado o cuantizado durante el entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Procesamiento conjunto de imagen y texto (image-text-to-text): el modelo acepta entradas visuales y genera respuestas textuales.
- Tool calling / function calling, según el tag explícito `tool-calling`, lo que permite emitir llamadas estructuradas a herramientas externas.
- Orientación a robótica: el pipeline declarado es `robotics`, lo que sugiere uso previsto en control de agentes físicos o planificación de acciones.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- No se documentan capacidades de audio, thinking mode explícito ni otros modos especiales.

## Casos de uso

- Agentes robóticos con percepción visual: el modelo puede recibir imágenes de cámaras y texto de instrucciones para generar comandos o llamadas a herramientas de control, aprovechando su pipeline `robotics` y su soporte de tool calling.
- Automatización de tareas de inspección visual: dado su carácter image-text-to-text, puede describir el estado de un entorno a partir de imágenes y emitir alertas estructuradas mediante function calling.
- Asistentes conversacionales con contexto visual: integrable en interfaces donde el usuario adjunta imágenes y espera respuestas en inglés, con la ventaja de un tamaño de 5,6 B que permite despliegue en una sola GPU.
- Orquestación de pipelines de agentes: el tag `tool-calling` permite usarlo como planificador que decide qué herramienta invocar en flujos multi-paso, aunque la ausencia de benchmarks obliga a validación propia.
- Prototipado en investigación de robótica: su formato GGUF y su tamaño moderado facilitan experimentos en estaciones de trabajo con GPU de consumo antes de escalar a modelos mayores.
- Despliegue en Inference Endpoints: el tag `endpoints_compatible` permite publicarlo como servicio gestionado para pruebas internas, siempre que se acepten las condiciones de acceso restringido.
- Evaluación comparativa de modelos Gemma 4 ajustados: útil como referencia en estudios internos sobre ajuste fino multimodal, dado que comparte base arquitectónica con la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 11-12 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 16-20 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 6-7 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 3,5-4,5 GB para pesos, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 o H100 para despliegue en producción con FP16 y lotes grandes; RTX 4090 (24 GB) o RTX 3090 para FP16 en una sola tarjeta; RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, especialmente en formato GGUF con cuantización Q4 o Q5 en tarjetas de 8 GB o más.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp y Ollama (gracias a los pesos GGUF), vLLM y TGI si el modelo es compatible con sus kernels multimodales (no confirmado), y Hugging Face Inference Endpoints por el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, que tampoco se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRack-Federal-5B | 5,58 B | no disponible | image-text-to-text | no disponible | gated en Hugging Face |
| Gemma 3 4B (referencia de familia) | 4 B aprox. | 128 K (según model card pública de Gemma 3) | text e image-text-to-text en variantes multimodales | Gemma Terms of Use | pública |
| Qwen2.5-VL 3B | 3 B aprox. | 32 K o superior según variante | image-text-to-text | Apache 2.0 en la mayoría de variantes | pública |
| Phi-3.5-vision | 4,2 B aprox. | 128 K | image-text-to-text | MIT | pública |

La comparación con Gemma 3 se ofrece solo como referencia de familia arquitectónica, ya que JiRack-Federal-5B declara basarse en Gemma 4 y no se dispone de datos verificables de contexto ni de rendimiento. No hay benchmarks publicados que permitan comparar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- No se ha publicado model card ni documentación técnica: se desconocen los datos de entrenamiento, el proceso de alineación y los sesgos potenciales.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; el acceso restringido añade una capa adicional de condiciones que deben revisarse antes de cualquier despliegue en producción.
- Idiomas limitados al inglés: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto desconocida: no es posible planificar aplicaciones que dependan de ventanas largas sin validación empírica.
- Riesgo de alucinación no cuantificado: al no haber benchmarks, no puede estimarse la fiabilidad en tareas de razonamiento o tool calling.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso comunitario ni validación externa.
- El tag `gemma4` puede referirse a una arquitectura no publicada oficialmente o a una convención interna del autor; conviene verificar la compatibilidad real con herramientas de la familia Gemma.
- El nombre "Federal" y los tags `jirack` sugieren un dominio de aplicación específico no documentado; el comportamiento fuera de ese dominio es incierto.
- Al estar restringido, el acceso puede revocarse o modificarse sin previo aviso, lo que introduce riesgo operativo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-5B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
