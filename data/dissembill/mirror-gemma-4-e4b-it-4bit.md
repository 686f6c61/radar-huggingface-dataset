# dissembill/mirror-gemma-4-e4b-it-4bit

## Resumen

Mirror-gemma-4-e4b-it-4bit es una conversión al framework MLX del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario dissembill. Se trata de una cuantización de 4 bits pensada específicamente para ejecutar el modelo en hardware Apple silicon (chips M-series), empleando la librería mlx-vlm para tareas de image-text-to-text. El modelo base es la variante E4B de la familia Gemma 4 de Google, orientada a instrucciones (sufijo -it) y con capacidad de procesar imágenes y texto de forma conjunta.

El repositorio contiene pesos en formato safetensors con un total de 7.941.100.874 parámetros reales según los metadatos, y ocupa 12,0 GB en disco. Es relevante para desarrolladores que trabajan en macOS y necesitan desplegar un modelo multimodal conversacional sin depender de CUDA ni de GPUs dedicadas, aprovechando la memoria unificada de los chips Apple. La licencia es la Gemma License de Google, que impone condiciones específicas de uso.

La información pública disponible sobre esta conversión concreta es escasa: la model card se limita a indicar el origen, la revisión del modelo base y el comando de uso con mlx-vlm. Los detalles sobre arquitectura interna, datos de entrenamiento, idiomas o benchmarks deben atribuirse al modelo base google/gemma-4-E4B-it, y en esta ficha se marcan como no disponibles cuando no se han podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) para el modelo base; conversión MLX. Detalle interno no disponible |
| Parametros totales | 7.941.100.874 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (variante publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma License (Google) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un modelo multimodal de la familia Gemma 4 de Google que procesa entradas de imagen y texto y genera texto conversacional. La conversión aquí descrita mantiene la arquitectura del modelo original pero transforma los pesos al formato MLX mediante `mlx_vlm.convert`, una herramienta del ecosistema mlx-vlm que adapta tensores y capas para su ejecución eficiente en Apple silicon. La cuantización a 4 bits reduce el peso en memoria a aproximadamente 12 GB en disco, lo que permite cargar el modelo en equipos con memoria unificada de 16 GB o más.

No se dispone de información confirmada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo base. Cualquier afirmación al respecto requeriría consultar la model card oficial de google/gemma-4-E4B-it, que no forma parte de la información disponible en esta búsqueda.

## Capacidades

- Generación de texto conversacional en modo instrucciones (variante -it).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual y diálogo multimodal.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Ejecución nativa en Apple silicon mediante MLX y mlx-vlm.
- Capacidades de tool calling, function calling y agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el repositorio no declara lista de idiomas).
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Descripción y análisis de imágenes en local: un desarrollador en macOS puede cargar el modelo con mlx-vlm y generar descripciones de fotografías o capturas sin enviar datos a servicios en la nube, útil para prototipos de accesibilidad o catalogación de imágenes.
- Asistentes conversacionales multimodales en escritorio: integración en aplicaciones nativas de macOS que reciben una imagen del usuario (por ejemplo, un diagrama o una factura) y responden con texto explicativo, aprovechando la memoria unificada del chip Apple.
- Prototipado rápido de pipelines VLM: investigadores que necesitan validar ideas de visión-lenguaje en un portátil con chip M-series antes de escalar a infraestructura con GPU, usando la cuantización 4-bit para ajustar el consumo de memoria.
- Extracción de información de documentos escaneados: el modelo puede recibir una imagen de un documento y generar texto estructurado o respuestas sobre su contenido, en flujos de trabajo donde la privacidad impide usar APIs externas.
- Educación y demos interactivas: aplicaciones de demostración que combinan imagen y texto para explicar conceptos visuales, ejecutables en un Mac sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: servir como punto de referencia 4-bit para medir la pérdida de calidad frente al modelo base en tareas de imagen-texto, dentro de un banco de pruebas en Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 12,0 GB en disco; en memoria unificada se requiere un equipo con al menos 16 GB para cargar la cuantización 4-bit con margen para el contexto y las activaciones.
- GPU recomendadas: no aplica GPU dedicada; el destino es Apple silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se soporta CUDA de forma nativa con este formato.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo mediante este repositorio; sí en Mac con memoria unificada suficiente.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), ecosistema MLX de Apple. vLLM, llama.cpp, Ollama o TGI no son compatibles directamente con estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dissembill/mirror-gemma-4-e4b-it-4bit | 7.941.100.874 | no disponible | safetensors MLX 4-bit | Gemma | Hugging Face (92 descargas) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | safetensors | Gemma | Hugging Face |
| Otras conversiones MLX de Gemma 4 | no disponible | no disponible | MLX | Gemma | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta sesgos, tasas de alucinación ni evaluación de calidad de la cuantización 4-bit frente al modelo base.
- La cuantización a 4 bits puede degradar la precisión en tareas de razonamiento o de percepción visual fina; no se han publicado métricas que cuantifiquen esa pérdida.
- El repositorio es un mirror de un tercero (dissembill) sobre una conversión de mlx-community; no hay garantía de mantenimiento, actualización ni soporte oficial de Google.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de desplegar en producción.
- Los pesos MLX solo son utilizables en Apple silicon; no hay portabilidad directa a CUDA, ROCm ni CPUs convencionales sin reconversión.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no está garantizado.
- El número de descargas (92) y la ausencia de likes sugieren una adopción muy limitada; conviene validar el modelo en el caso de uso concreto antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dissembill/mirror-gemma-4-e4b-it-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conversión de referencia citada en la model card: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX de Apple: https://github.com/ml-explore/mlx
