# alibayram/magibu-melez-mlx-4bit

## Resumen

Magibu-melez MLX 4-bit es una cuantización en 4 bits del modelo multimodal alibayram/magibu-melez, publicada por el mismo autor (alibayram) en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer híbrido de tipo Mamba-3 (arquitectura de espacio de estados) combinado con componentes de atención, diseñado para tareas de image-text-to-text y conversación, con soporte para turco e inglés. Con aproximadamente 34.290 millones de parámetros totales, se posiciona en la gama de modelos de tamaño medio-grande, aunque la cuantización a 4 bits reduce el peso del repositorio a unos 20,1 GB.

La relevancia de esta ficha radica en su doble particularidad: por un lado, emplea una arquitectura híbrida Mamba-3 poco habitual en el ecosistema abierto, que promete eficiencia en contextos largos frente a los transformers densos tradicionales; por otro, está empaquetado específicamente para MLX, el framework de Apple, lo que lo hace directamente ejecutable en Macs con chip M-series sin necesidad de conversión. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La información pública disponible es limitada: no se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, ni resultados de benchmarks en la información proporcionada. Esta ficha refleja exclusivamente los datos verificables del repositorio y de la model card, marcando como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mamba-3 (state space model) y atención; etiquetado como "hybrid", "mamba", "mamba-3" |
| Parametros totales | 34.294.245.932 (≈34,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |
| Libreria | MLX (mlx-vlm) |
| Tamano del repositorio | 20,1 GB |
| Modalidad | Multimodal image-text-to-text, conversacional |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | alibayram/magibu-melez |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de espacio de estados Mamba-3 con mecanismos de atención, según indican las etiquetas del repositorio ("mamba", "mamba-3", "hybrid"). Este diseño busca combinar la eficiencia computacional y de memoria de los SSM en secuencias largas con la capacidad de modelado selectivo de la atención. La variante aquí descrita es una cuantización a 4 bits realizada con MLX, orientada a inferencia en hardware Apple Silicon a través de la librería mlx-vlm, que añade capacidades de visión y procesamiento image-text-to-text sobre el modelo de lenguaje.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones específicas de decodificación (como decodificación especulativa) ni la longitud de contexto nativa. Todos estos datos deben considerarse "no disponibles" a partir de la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada y genera respuestas textuales (pipeline declarado en Hugging Face).
- Razonamiento y respuesta a instrucciones en el marco de un modelo conversacional.
- Capacidades multilingües limitadas a turco e inglés según las etiquetas del repositorio.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-vlm, con pesos ya cuantizados a 4 bits.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking explícito, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: al estar empaquetado en MLX 4-bit, puede ejecutarse en un Mac con chip M-series para mantener conversaciones multi-turno sin conexión, aprovechando la eficiencia de la arquitectura híbrida Mamba-3.
- Descripción y análisis de imágenes en turco: el pipeline image-text-to-text permite generar descripciones, responder preguntas sobre imágenes o extraer información visual, con salida en turco o inglés.
- Prototipado de aplicaciones multimodales en Apple Silicon: investigadores que desarrollan con MLX pueden integrar el modelo en cuadernos o scripts sin convertir pesos, acelerando la experimentación.
- Traducción y asistencia bilingüe turco-inglés: el soporte declarado para ambos idiomas lo hace adecuado para tareas de traducción asistida o atención al cliente en entornos turco-parlantes.
- Procesamiento de documentos con imagen y texto: al aceptar entradas visuales y textuales, puede emplearse para resumir o extraer datos de capturas, formularios o figuras en flujos locales.
- Evaluación comparativa de arquitecturas SSM híbridas: sirve como banco de pruebas para estudiar el comportamiento de Mamba-3 frente a transformers densos en tareas de razonamiento y visión, dado su carácter poco común en el ecosistema abierto.
- Inferencia en entornos con recursos limitados: la cuantización 4-bit reduce el peso a ~20 GB, permitiendo desplegar un modelo de 34B en hardware de consumo Apple con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 20,1 GB en 4-bit; se recomienda al menos 24 GB de memoria unificada para cargar el modelo con margen para el contexto y las activaciones.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con memoria unificada de 24 GB o superior. No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en Macs con chip M-series y 24 GB o más de memoria unificada; no en GPUs de consumo convencionales por incompatibilidad de formato.
- Opciones de despliegue: librería MLX y mlx-vlm (formato nativo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. A continuación se ofrece una comparación estructural limitada a los datos verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| alibayram/magibu-melez-mlx-4bit | 34,3B | no disponible | Apache 2.0 | MLX 4-bit | Híbrido Mamba-3, multimodal, tr/en |
| alibayram/magibu-melez (base) | 34,3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables verificables en la información disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas limitados: solo turco e inglés declarados; el rendimiento en otros idiomas no está garantizado.
- Sin datos de benchmarks: no hay evidencia pública de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento o visión.
- Sesgos: no se documentan sesgos conocidos, pero al no publicarse detalles del dataset de entrenamiento no es posible evaluar su composición ni sus sesgos potenciales.
- Formato específico: los pesos MLX 4-bit no son directamente utilizables en GPUs NVIDIA/AMD ni en frameworks como vLLM o llama.cpp sin conversión.
- Contexto desconocido: se desconoce la longitud máxima de contexto, lo que limita la planificación de despliegues con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y los términos del modelo base.
- Cuantización 4-bit: puede degradar la precisión respecto al modelo base en tareas sensibles, sin que se hayan publicado métricas comparativas.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/alibayram/magibu-melez-mlx-4bit
- Modelo base: https://huggingface.co/alibayram/magibu-melez
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
