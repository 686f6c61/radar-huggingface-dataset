# mi11ion/aperture-galaxus-apertus

## Resumen

Aperture-galaxus-apertus es un adaptador LoRA y un conjunto de cabezas de clasificación entrenados sobre el modelo de lenguaje suizo `swiss-ai/Apertus-v1.5-8B` (revisión `1519de0a`). Lo desarrolla el usuario mi11ion en el marco del hackathon Hack Apertus Zurich, en la categoría del reto planteado por Galaxus. El objetivo es clasificar imágenes de producto a lo largo de seis dimensiones simultáneamente en un único forward pass, sustituyendo la entrada visual nativa del modelo (tokens de imagen VQ) por las características de un codificador SigLIP2 so400m de 400 millones de parámetros, proyectadas mediante un proyector entrenado.

El resultado es un sistema multimodal de clasificación de producto que reutiliza la torre de lenguaje de Apertus v1.5 8B como extractor de representaciones y añade cabezas de clasificación específicas. El repositorio pesa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su reutilización comercial. No se trata de un modelo generativo autónomo, sino de un artefacto de clasificación que requiere el modelo base para funcionar.

Es relevante ahora porque demuestra una vía económica de adaptar un LLM abierto de 8B a una tarea de visión concreta sin reentrenar la torre de lenguaje completa: basta con un adaptador LoRA, un proyector visual y cabezas de clasificación. La información pública disponible es escasa (cero descargas, un like en el momento de la consulta), por lo que muchos datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Apertus v1.5 8B) + adaptador LoRA + proyector visual + cabezas de clasificación; codificador de imagen SigLIP2 so400m |
| Parametros totales | no disponible (modelo base de 8B; tamano del adaptador y cabezas no especificado) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter/`, `heads.pt`, `visual_projector.pt`, `run_config.json`) |

## Arquitectura y entrenamiento

El sistema parte de `swiss-ai/Apertus-v1.5-8B`, un LLM transformer de 8.000 millones de parámetros. Sobre él se añaden tres componentes: un adaptador LoRA en el directorio `adapter/`, un proyector visual entrenado (`visual_projector.pt`) que traduce las características de SigLIP2 so400m a tokens blandos compatibles con el espacio de embeddings del LLM, y cabezas de clasificación (`heads.pt`) que producen las predicciones de las seis dimensiones de producto. La entrada de imagen se procesa con SigLIP2 so400m a 512 píxeles con padding, generando 257 tokens blandos que se inyectan en el modelo en lugar de los tokens de imagen VQ nativos de Apertus.

El pipeline es de clasificación de imagen, no de generación: el modelo recibe una imagen de producto y devuelve etiquetas en seis dimensiones mediante un único forward pass. No hay información pública sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el número de épocas, la tasa de aprendizaje ni la estrategia de congelación de capas. El autor remite al informe técnico del proyecto (sección 6) para dependencias, configuraciones y semillas, pero dicho informe no se incluye en la información disponible.

## Capacidades

- Clasificación de imágenes de producto en seis dimensiones simultáneas en un único forward pass.
- Procesamiento de imagen mediante codificador SigLIP2 so400m a 512 píxeles (257 tokens blandos).
- Adaptación LoRA sobre la torre de lenguaje de Apertus v1.5 8B.
- Integración con el modelo base `swiss-ai/Apertus-v1.5-8B` mediante el script `src/predict.py` del repositorio del proyecto.
- Soporte de múltiples carpetas de modelos en una misma ejecución de inferencia (argumento `--run` acepta varias).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general ni audio en la información disponible.

## Casos de uso

- Catalogación automática de productos en un marketplace: el sistema clasifica cada imagen en seis dimensiones de producto en un solo paso, lo que permite poblar fichas de catálogo de forma masiva sin intervención manual.
- Moderación y control de calidad de listados: al clasificar imágenes de producto, se pueden detectar listados que no corresponden a la categoría declarada o que incumplen políticas de contenido visual.
- Enriquecimiento de metadatos para motores de búsqueda: las seis dimensiones predichas se pueden indexar como facetas de búsqueda y filtrado en tiendas en línea.
- Automatización de flujos de onboarding de vendedores: al subir una imagen, el sistema sugiere categoría y atributos, reduciendo el esfuerzo del vendedor y los errores de clasificación.
- Análisis de surtido y competencia: procesar catálogos de terceros para agrupar productos por dimensiones y comparar precios o disponibilidad por segmento.
- Investigación en adaptación multimodal eficiente: sirve como referencia para estudiar cómo sustituir tokens visuales nativos por características de un codificador externo con un proyector entrenado y LoRA, sin reentrenar el LLM completo.
- Prototipado en el ámbito del hackathon: el repositorio incluye configuraciones y semillas que permiten reproducir el pipeline en una sola GPU (por ejemplo, L40S) para experimentación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base es de 8B parámetros, por lo que en FP16 requiere aproximadamente 16 GB solo para los pesos del LLM, más el codificador SigLIP2 so400m y las cabezas. En cuantización de 8 bits cabría en torno a 8-10 GB, y en 4 bits en torno a 5-6 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: el autor menciona una sola GPU tipo L40S para la inferencia. También serían adecuadas A100, H100 o RTX 4090 por capacidad de memoria.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 4090 (24 GB) en FP16 o cuantizado; en GPUs de 8-12 GB requeriría cuantización agresiva, sin datos confirmados.
- Opciones de despliegue: el autor proporciona un script propio (`src/predict.py`) que requiere el modelo base Apertus v1.5 8B y las carpetas del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado que es un adaptador LoRA con cabezas de clasificación y proyector visual, el despliegue estándar de LLM no es directamente aplicable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aperture-galaxus-apertus | 8B (base) + LoRA + SigLIP2 so400m | no disponible | Clasificación de imagen de producto (6 dimensiones) | Apache 2.0 | Hugging Face, 0 descargas |
| swiss-ai/Apertus-v1.5-8B | 8B | no disponible | LLM generativo multimodal | no disponible en la información | Hugging Face |
| CLIP / SigLIP2 so400m | 400M (encoder) | no aplica | Clasificación y alineación imagen-texto | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- Información pública muy escasa: cero descargas y un like en el momento de la consulta, sin informe técnico accesible en la información proporcionada.
- El modelo no es generativo: es un clasificador de imágenes de producto con seis dimensiones fijas; no sirve para otras tareas sin reentrenamiento.
- Depende del modelo base `swiss-ai/Apertus-v1.5-8B` en una revisión concreta (`1519de0a`); cambios en el modelo base pueden romper la compatibilidad.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado sobre un dataset no descrito, existe riesgo de sesgo en las categorías y en la representación de productos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en categorías poco representadas.
- No se especifican los idiomas soportados ni la cobertura lingüística de las etiquetas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Apertus v1.5 8B tiene su propia licencia que debe verificarse por separado.
- No hay datos de latencia, throughput ni requisitos de VRAM confirmados; las estimaciones de hardware son orientativas.
- El pipeline de inferencia requiere scripts propios del proyecto (`src/predict.py`) y no se integra con servidores de inferencia estándar como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/mi11ion/aperture-galaxus-apertus
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Repositorio del proyecto (referenciado en la model card como "project repository", sin URL explícita en la información disponible): no disponible
- Informe técnico del proyecto (sección 6, referenciado sin URL): no disponible
