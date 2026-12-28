# alibayram/magibu-melez

## Resumen
Magibu Melez es un modelo multimodal de tipo híbrido (Mamba-3 + partes tipo transformer) distribuido en Hugging Face bajo el identificador `alibayram/magibu-melez`. Lo desarrolla el usuario alibayram y está orientado a generación de texto y a tareas image-text-to-text, con soporte declarado de tool calling y conversación. Su relevancia actual reside en que combina una arquitectura de espacio de estados (Mamba-3) con componentes de atención, un patrón que busca escalar la longitud de contexto manteniendo coste computacional lineal en lugar del cuadrático típico de los transformers clásicos.

Los metadatos del Hub indican 34.294.245.932 parámetros totales y un repositorio de 68,6 GB en formato safetensors, con pipeline `image-text-to-text`. El modelo está etiquetado como multilingüe en turco (tr) e inglés (en), con licencia Apache 2.0 y acceso restringido (gated), de modo que cualquier descarga requiere aceptar previamente las condiciones en la página de Hugging Face.

La información pública disponible es escasa: no se documentan en los datos proporcionados la longitud de contexto, el número de tokens de entrenamiento ni resultados de benchmarks, por lo que esas filas se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 (Mamba-3 + componentes de atención/transformer); código personalizado (`custom_code`) |
| Parámetros totales | 34.294.245.932 |
| Parámetros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en safetensors; sin GGUF publicado en los datos) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Pipeline | image-text-to-text (multimodal) |
| Tipo de tarea | text-generation, conversational, tool-calling |
| Biblioteca | transformers |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura híbrida basada en Mamba-3, combinada con capas de atención, según las etiquetas del repositorio (`mamba`, `mamba-3`, `hybrid`). Los modelos Mamba son modelos de espacio de estados (SSM) selectivos que procesan secuencias con coste lineal en la longitud, y su hibridación con atención es una estrategia habitual para recuperar capacidades de recall asociativo a longitudes largas sin incurrir en el coste cuadrático completo de un transformer denso.

El modelo es multimodal, con soporte de entrada imagen-texto (etiquetas `multimodal`, `image-text-to-text`) y de tool calling. No hay en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o alguna etapa de ajuste por refuerzo. Tampoco se documenta ninguna innovación técnica específica más allá de la propia hibridación Mamba-3. El repositorio incluye pesos en safetensors y requiere `custom_code`, lo que implica cargar código propio del repositorio con `trust_remote_code=True`.

## Capacidades
- Generación de texto y conversación multi-turno (etiquetas `conversational`, `text-generation`).
- Razonamiento multimodal imagen-texto: entrada de imágenes junto con texto y salida de texto (`image-text-to-text`).
- Soporte de tool calling / function calling.
- Capacidades multilingües limitadas a turco e inglés.
- Integración con la biblioteca `transformers` y pipeline multimodal.
- Arquitectura de espacio de estados (Mamba-3) que ofrece coste lineal por token en las capas SSM.
- No se documentan modo "thinking" explícito, entrada de audio ni decodificación especulativa.

## Casos de uso
- Atención multilingüe turco-inglés: el modelo puede gestionar diálogos conversacionales en ambos idiomas, adecuado para productos orientados a mercados turco y angloparlante con un único modelo.
- Descripción y análisis de imágenes: al ser image-text-to-text, permite generar descripciones, responder preguntas sobre imagen o extraer texto, útil en herramientas de accesibilidad o clasificación visual conversacional.
- Asistentes dentro de la aplicación con herramientas: su soporte de tool calling permite conectar el modelo a APIs (consulta de bases de datos, búsqueda, acciones) mediante function calling.
- Prototipado de investigación en SSM: sirve para estudiar el comportamiento de arquitecturas híbridas Mamba-3 + atención en tareas de generación y multimodalidad, comparando frente a transformers equivalentes.
- Generación de texto para documentación y resúmenes en inglés y turco, con peticiones por lotes en entornos de baja latencia.
- Pipelines de análisis de imagen y texto combinados en investigación: por ejemplo, análisis de capturas o ilustraciones junto con contextos de texto en entornos experimentales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: con 34.294 millones de parámetros, en FP16/BF16 serían necesarios aproximadamente 68 GB solo de pesos, lo que exige al menos una GPU con 80 GB (A100/H100) o varias GPUs en paralelo. En cuantización de 8 bits, unos 34-40 GB; en 4 bits, unos 18-22 GB, más overhead de activaciones y caché de estado.
- GPU recomendadas: A100 80GB o H100 80GB para BF16; configuraciones multi-GPU para mayor throughput. En consumer, solo viable con cuantización agresiva (4 bits) en GPUs de 24 GB (RTX 3090/4090) con margen ajustado.
- No se garantiza que quepa en GPUs consumer sin cuantizar.
- Opciones de despliegue: al ser Mamba-3 híbrido y con `custom_code`, el soporte en vLLM/TGI puede ser limitado; la vía más segura es `transformers` con `trust_remote_code=True`. No se indica disponibilidad de GGUF ni recetas para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 68,6 GB; el espacio en disco y de red para descarga debe preverse en consecuencia.
- Acceso gated: es necesario autenticarse con un token de Hugging Face que haya aceptado las condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Acceso |
|---|---|---|---|---|---|
| Magibu Melez | 34,29B | No disponible | Híbrida Mamba-3 + atención, multimodal | Apache 2.0 | Gated |
| Alternativas Mamba híbridas de ~30B | No disponible en los datos | No disponible | SSM/atención | Variable | Público en muchos casos |
| Transformers densos de ~34B | ~34B | Depende del modelo | Atención completa | Variable | Público |

No se dispone de información detallada de modelos comparables concretos en los datos proporcionados, por lo que la comparación cuantitativa queda como no disponible. En términos generales, frente a un transformer denso de tamaño similar, la arquitectura híbrida Mamba-3 busca reducir el coste de atención a longitudes largas; sin benchmarks publicados no es posible verificar la ganancia práctica.

## Limitaciones y advertencias
- No hay benchmarks publicados: no es posible validar su calidad frente a modelos equivalentes; se recomienda evaluación propia antes de producción.
- Riesgo de alucinación propio de modelos generativos de texto; sin datos de ajuste (RLHF/DPO) no documentados, este riesgo es difícil de acotar.
- Idiomas limitados a turco e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Requiere `trust_remote_code=True` por el uso de `custom_code`; conviene revisar el código del repositorio antes de ejecutarlo por implicaciones de seguridad.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face y usar un token autenticado.
- Licencia Apache 2.0: permite uso comercial con obligaciones habituales (incluir aviso de licencia y cambios); aun así, conviene verificar los términos específicos del repositorio.
- El tamaño (68,6 GB) y los 34B parámetros implican infraestructura de GPU de gama alta; no es un modelo desplegable directamente en estaciones de trabajo sin cuantizar.
- Posible limitación de soporte en motores de inferencia populares (vLLM, TGI, llama.cpp) por la arquitectura Mamba-3 personalizada.

## Enlaces
- Hugging Face: https://huggingface.co/alibayram/magibu-melez
- Repositorio de código / pesos: https://huggingface.co/alibayram/magibu-melez/tree/main
- Datasets o demos asociados: no disponibles en la información proporcionada.
- Paper o blog: no disponibles en la información proporcionada.
