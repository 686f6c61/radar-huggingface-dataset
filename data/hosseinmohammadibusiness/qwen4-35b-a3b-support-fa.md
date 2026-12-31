# hosseinmohammadibusiness/qwen4-35b-a3b-support-fa

## Resumen

`qwen4-35b-a3b-support-fa` es un ajuste fino (fine-tune) en formato LoRA del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario hosseinmohammadibusiness en Hugging Face. Por el identificador y las etiquetas del repositorio (`customer-support`, `fa`), el modelo está orientado a generación de texto en persa (farsi) para tareas de atención al cliente, construido sobre la arquitectura MoE de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token según la nomenclatura del modelo base.

El repositorio se publicó el 31 de diciembre de 2026 con licencia no disponible, 0 descargas y 0 likes, y requiere aceptar condiciones de acceso (gated) en Hugging Face para su descarga. El tamaño del repositorio es de 149,1 GB, lo que sugiere que incluye los pesos del modelo base en safetensors junto con los adaptadores LoRA y posiblemente artefactos adicionales de entrenamiento.

Su relevancia actual es limitada pero concreta: es uno de los primeros ajustes finos disponibles en persa sobre la arquitectura Qwen4 MoE, un caso de uso poco cubierto por los modelos abiertos habituales, que suelen concentrar su capacidad multilingüe en inglés, chino y lenguas europeas. La ausencia de licencia declarada y de evaluación pública lo convierte en un artefacto experimental más que en una opción lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura del modelo base Qwen4) |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | persa (fa) declarado; el multilingüismo heredado del modelo base no está documentado en la ficha |
| Licencia | no disponible |
| Formato de pesos | safetensors (con LoRA sobre el modelo base) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID del repositorio | hosseinmohammadibusiness/qwen4-35b-a3b-support-fa |
| Autor | hosseinmohammadibusiness |
| Pipeline | text-generation |
| Etiquetas | safetensors, qwen4, lora, dflash2, customer-support, text-generation, fa |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 149,1 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-31 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `Qwen/Qwen4-35B-A3B`: un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La etiqueta `dflash2` y la naturaleza MoE son compatibles con mecanismos de decodificación especulativa del tipo MTP (multi-token prediction) presentes en modelos Qwen recientes, aunque la ficha no detalla si el ajuste conserva o modifica esas cabeceras.

La técnica de adaptación declarada es LoRA (`lora` en las etiquetas), por lo que el repositorio contiene adaptadores de bajo rango aplicados sobre el modelo base en lugar de un ajuste completo. No se documenta el número de tokens de entrenamiento, la composición del dataset, el ranking de los adaptadores, la tasa de aprendizaje ni si se aplicó RLHF o DPO. Tampoco se especifica qué proporción del entrenamiento se dedicó a conversaciones de soporte al cliente y cuál al idioma persa en general, ni si se usaron datos sintéticos o conversaciones reales. La ficha tampoco indica la ventana de contexto empleada durante el ajuste.

El hecho de que el repositorio ocupe 149,1 GB indica que probablemente incluye los pesos completos del modelo base en safetensors además de los adaptadores, y no solo el delta LoRA (un fino LoRA de 3B activos sobre 35B sería de pocos cientos de megabytes). Esta acumulación de pesos hace que el modelo sea difícil de servir en configuraciones habituales sin filtrar primero los adaptadores.

## Capacidades

- Generación de texto en persa (farsi), con el foco declarado en tareas de atención al cliente.
- Ajuste específico para `customer-support` según las etiquetas del repositorio, lo que sugiere respuestas a consultas de usuario, preguntas frecuentes y seguimiento de conversaciones de soporte.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (razonamiento, código, matemáticas, tool calling) **no documentadas explícitamente** en la ficha del repositorio; debe verificarse su preservación tras el ajuste.
- Idiomas: el único idioma declarado es el persa; no hay evidencia en la ficha de que el modelo mantenga las capacidades multilingües del base.
- Tool calling / function calling: no disponible en la información del repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información del repositorio.
- Modos especiales (thinking, visión, audio): no disponible.

## Casos de uso

- Atención al cliente en persa: el modelo está etiquetado específicamente para `customer-support` y en idioma `fa`, por lo que el uso principal previsto es gestionar conversaciones de usuario en persa, como respuestas a preguntas frecuentes, seguimiento de incidencias y reasignación de tickets. Requiere validar previamente el comportamiento real, ya que no hay evaluación pública.
- Chatbot de soporte en centros de contacto iraníes o persófonos: integración como motor de generación en una plataforma de ticketing donde el operador humano supervise las respuestas generadas.
- Clasificación y enrutado de consultas: uso en modo zero-shot para categorizar mensajes de usuario por tipo de incidencia (facturación, incidencias técnicas, solicitudes) y dirigirlos al área adecuada.
- Automatización de correos y respuestas plantilla: generación de borradores de respuesta en persa a partir de historiales de tickets, con revisión posterior del agente.
- Análisis de sentimiento y resumen de conversaciones: resumir hilos de soporte en persa o detectar escalada de tono en interacciones previas.
- Búsqueda semántica en bases de conocimiento en persa: generar embeddings o reformulaciones de consultas de usuario para recuperación de artículos de ayuda existentes.
- Prototipado de agentes conversacionales en persa: experimentación con la arquitectura MoE de Qwen4 en un caso de uso concreto, dado que el modelo base tiene 35B totales y solo 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso de igual tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni evaluaciones específicas en persa), ni comparaciones con otros modelos en la tarea de soporte al cliente. Cualquier afirmación sobre su rendimiento sería especulativa.

## Requisitos de hardware

- Inferencia en precisión completa (BF16): un modelo MoE de 35B totales requiere aproximadamente 70 GB de VRAM solo para pesos, además de la caché KV; no cabe en GPUs consumer.
- Inferencia con cuantización (no documentada en el repositorio): con cuantizaciones 8 bits o 4 bits típicas de modelos de este tamaño se reduciría a aproximadamente 35-40 GB o 18-20 GB, respectivamente, aunque el autor no publica los ficheros cuantizados.
- Con LoRA aplicado sobre el modelo base: al tratarse de un adaptador LoRA, el requisito real es cargar `Qwen/Qwen4-35B-A3B` más el adaptador; el espacio de disco de 149,1 GB del repositorio incluye presumiblemente los pesos base, lo que es redundante si ya se dispone de ellos.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en BF16; configuraciones multi-GPU para servidores de producción. En consumer GPU, solo sería viable con cuantizaciones extremas no publicadas y con riesgo de degradación en persa.
- Opciones de despliegue: vLLM y TGI son las vías naturales para un MoE Qwen4, siempre que se cargue el adaptador sobre el base o se fusionen los pesos. llama.cpp / Ollama quedarían condicionados a la existencia de una versión GGUF que el repositorio no proporciona.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos reduce el coste por token frente a un denso de 35B, pero la ficha no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hosseinmohammadibusiness/qwen4-35b-a3b-support-fa | 35B / 3B (MoE, heredado) | no disponible | Fine-tune LoRA en persa para soporte al cliente | no disponible | Gated, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (MoE) | no disponible en la ficha | Modelo generalista multilingüe | no disponible en la ficha | Público en Hugging Face (según referencia del autor) |
| Otros modelos en persa (Llama, Mistral, Gemma ajustados por la comunidad) | variable | no disponible | Fine-tune generalista en persa | variable | amplia en la comunidad |

No se dispone en la información proporcionada de benchmarks que permitan comparar el rendimiento de este ajuste con el modelo base ni con otros ajustes en persa. La comparativa se limita, por tanto, a parámetros y disponibilidad. En la categoría de modelos MoE de ~35B con foco en lenguas de baja cobertura, no se identifican alternativas concretas con datos verificables en la ficha.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia explícita, el uso comercial no está autorizado de forma clara y requiere contactar con el autor para aclarar condiciones. La licencia del modelo base Qwen4 tampoco se detalla en la ficha; conviene revisarla antes de cualquier uso en producción.
- Acceso restringido (gated): la descarga exige aceptar condiciones en Hugging Face, lo que añade fricción para automatizar despliegues.
- Sin evaluación publicada: no hay benchmarks que acrediten la calidad del ajuste ni la preservación de capacidades del base. Es imprescindible evaluar en una muestra propia antes de confiar en el modelo.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasa de alucinación. Los fine-tunes LoRA de bajo rango sobre modelos grandes suelen perder capacidades del base cuando el ajuste se concentra en un dominio; la ficha no indica si se congelaron o no las capas originales.
- Dominio limitado: el modelo está entrenado para `customer-support` en persa; fuera de ese dominio y de ese idioma el comportamiento es una incógnita y, en la práctica, probablemente inferior al del base.
- Multilingüismo no verificado: aunque Qwen4 es multilingüe, este ajuste solo declara `fa`; es un error habitual asumir que preserva los idiomas del base.
- Tamaño desproporcionado del repositorio (149,1 GB): indica que se subieron pesos base junto con los adaptadores, lo que complica la descarga y el despliegue cluster y aumenta el coste de almacenamiento.
- Última actualización a los tres minutos de la creación: el repositorio parece un experimento recién publicado sin revisión posterior; la probabilidad de errores en la configuración o en la documentación es alta.
- Contexto no documentado: se desconoce si el ajuste respeta la ventana del base o si fue entrenado con una ventana reducida, un detalle crítico en aplicaciones de atención al cliente con historiales largos.
- Etiqueta `dflash2` no explicada: si el ajuste depende de variantes específicas de cuantización o de decodificación especulativa del base, podría no ser portable a otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hosseinmohammadibusiness/qwen4-35b-a3b-support-fa
- Perfil del autor: https://huggingface.co/hosseinmohammadibusiness
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B

No se han encontrado otros enlaces (papers, blogs, demos ni repositorios de código) en la información disponible.
