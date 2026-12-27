# bbarn4/medgemma-2-E4B-it-GPTQ-W4A16

## Resumen

bbarn4/medgemma-2-E4B-it-GPTQ-W4A16 es una cuantización GPTQ en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) del modelo google/medgemma-2-E4B-it, un modelo médico multimodal de la familia MedGemma 2 orientado a tareas de salud. Lo publica el usuario bbarn4 bajo la librería transformers y el formato compressed-tensors, compatible con vLLM y con endpoints de inferencia.

El modelo base es un modelo any-to-any (procesa imagen y texto y genera texto), con arquitectura de la familia gemma4 y una nomenclatura "E4B" que indica una variante de aproximadamente 4 mil millones de parámetros efectivos, aunque no se dispone de desglose verificado de parámetros totales y activos. La cuantización W4A16 reduce el peso del repositorio a 10,0 GB, lo que facilita su despliegue en GPU de gama alta consumer y en servidores con vLLM.

Su relevancia radica en que permite ejecutar un modelo médico multimodal de última generación con requisitos de memoria notablemente inferiores al modelo base en precisión completa, manteniendo el soporte de entrada de imagen y texto. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones de la licencia health-ai-developer-foundations.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (multimodal image-text-to-text, any-to-any) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits), compressed-tensors |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (otra, acceso restringido) |
| Formato de pesos | safetensors (compressed-tensors), 10,0 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-E4B-it pertenece a la familia MedGemma 2, derivada de la arquitectura Gemma 4 de Google. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imágenes y texto como entrada y produce texto como salida. La nomenclatura "E4B" sugiere una variante optimizada para computación efectiva de aproximadamente 4B, pero no se ha publicado en la información disponible el detalle de parámetros totales, parámetros activos ni si emplea mezcla de expertos.

Esta ficha corresponde a la versión cuantizada por bbarn4 mediante GPTQ con esquema W4A16: los pesos se comprimen a 4 bits mientras que las activaciones permanecen en 16 bits, lo que reduce la huella de memoria sin recurrir a cuantización de activaciones. El resultado se empaqueta en formato compressed-tensors, compatible con vLLM y con la librería transformers. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas concretas más allá de la propia cuantización.

## Capacidades

- Generación de texto en inglés con entrada multimodal de imagen y texto (image-text-to-text).
- Procesamiento de imágenes médicas como entrada para tareas de descripción, interpretación y respuesta a preguntas.
- Razonamiento sobre contenido textual y visual combinado (pipeline any-to-any).
- Compatibilidad con vLLM y con endpoints de inferencia estándar de Hugging Face.
- Soporte de cuantización W4A16 con compressed-tensors, orientado a despliegues con menor huella de VRAM.
- Capacidad de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Asistencia en triaje de imágenes médicas: el modelo acepta imágenes y texto y puede generar descripciones preliminares de radiografías o fotografías clínicas en inglés, facilitando una primera lectura en herramientas de apoyo a profesionales sanitarios.
- Preguntas y respuestas clínicas sobre documentación médica: al ser un modelo especializado en salud y con entrada de texto e imagen, permite consultar protocolos con referencias visuales de apoyo.
- Extracción estructurada de información de informes médicos: el modelo puede reescribir o resumir contenido de informes en inglés, integrándose en pipelines de digitalización documental hospitalaria.
- Generación de material formativo sanitario: redacción de explicaciones y resúmenes sobre patologías a partir de imágenes de apoyo, para uso en plataformas educativas médicas en inglés.
- Despliegue en servidores con recursos limitados: la cuantización W4A16 y el formato compressed-tensors permiten servirlo con vLLM en GPU de 24 GB o inferiores, reduciendo costes de infraestructura frente al modelo base en precisión completa.
- Integración en asistentes multimodal de consulta en inglés: al ser compatible con endpoints y transformers, puede conectarse a aplicaciones de chat médico que reciben imagen y texto del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 10,0 GB en safetensors con cuantización W4A16; la VRAM necesaria para inferencia debe ser superior a esta cifra para incluir activaciones, caché KV y overhead del runtime, aunque el valor exacto no está disponible.
- GPU recomendadas: por el tamaño de pesos cuantizados, cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) y en GPU profesionales (A100, H100) con holgura; no está disponible una VRAM mínima verificada.
- Opciones de despliegue: vLLM (soporte de compressed-tensors) y transformers; llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bbarn4/medgemma-2-E4B-it-GPTQ-W4A16 | no disponible (variante E4B) | no disponible | image-text-to-text (médico) | health-ai-developer-foundations | gated |
| google/medgemma-2-E4B-it (base) | no disponible (variante E4B) | no disponible | image-text-to-text (médico) | health-ai-developer-foundations | gated |
| Otros modelos médicos multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación directa posible es con google/medgemma-2-E4B-it, del que esta versión es una cuantización W4A16 con menor peso en disco (10,0 GB) y soporte específico para vLLM mediante compressed-tensors.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia health-ai-developer-foundations en Hugging Face para descargar el modelo.
- La licencia limita el uso comercial a los términos de health-ai-developer-foundations; conviene revisar sus condiciones antes de integrarlo en productos sanitarios.
- Modelo médico: no sustituye el criterio clínico; cualquier salida debe ser validada por profesionales sanitarios.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en contextos médicos donde los errores tienen consecuencias graves.
- Idioma: soporta únicamente inglés según los metadatos; no está pensado para español.
- La cuantización W4A16 puede degradar la precisión respecto al modelo base, aunque no se han publicado evaluaciones al respecto.
- No hay datos verificados sobre longitud de contexto, parámetros totales ni activos, por lo que no se puede estimar con rigor el rendimiento en secuencias largas.
- El recuento de descargas y likes es 0, lo que indica una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/bbarn4/medgemma-2-E4B-it-GPTQ-W4A16)
- Modelo base: [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)
