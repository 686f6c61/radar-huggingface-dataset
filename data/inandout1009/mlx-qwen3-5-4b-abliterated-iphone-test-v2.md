# InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2

## Resumen

MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2 es una exportación en formato MLX con cuantización de 4 bits del modelo huihui-ai/Huihui-Qwen3.5-4B-abliterated, publicada por el usuario InAndOut1009. Se trata de un checkpoint multimodal (pipeline image-text-to-text) derivado de la familia Qwen3.5 de 4.000 millones de parámetros, al que se ha aplicado la técnica de "abliteration" para eliminar los mecanismos de rechazo del modelo base.

El propósito declarado del repositorio es servir como prueba de despliegue en dispositivos iPhone mediante la aplicación Atomic Chat, que ofrece el modelo desde su catálogo si lo considera compatible. El checkpoint incluye pesos, tokenizador, configuración del procesador, plantilla de chat y un manifiesto de despliegue con estimaciones de memoria para iPhone.

Su relevancia es limitada y experimental: se trata de una adaptación personal con 0 descargas y 1 like en el momento de la consulta, orientada a validar la inferencia local de un modelo multimodal cuantizado en hardware móvil de Apple, no a un uso general en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, multimodal image-text-to-text) |
| Parámetros totales | no disponible (el nombre indica 4B; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint MLX; no es GGUF) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base pertenece a la familia Qwen3.5, con 4.000 millones de parámetros según la nomenclatura del repositorio, y es multimodal: acepta imagen y texto como entrada y genera texto (pipeline image-text-to-text). El checkpoint se ha exportado con MLX-VLM, la librería de Apple para modelos de visión-lenguaje en MLX, aplicando cuantización afín de 4 bits con tamaño de grupo 64.

El modelo deriva de huihui-ai/Huihui-Qwen3.5-4B-abliterated, una versión "abliterated" del Qwen3.5-4B original. La abliteración es una técnica de edición de pesos que identifica la dirección de activación asociada al rechazo y la proyecta fuera de las matrices de pesos, de modo que el modelo pierde la tendencia a negarse a responder. No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y texto combinados (image-text-to-text), según el pipeline declarado.
- Conversación multi-turno mediante plantilla de chat incluida en el repositorio.
- Capacidades de razonamiento, código y matemáticas: no disponibles de forma explícita en la documentación; se heredan presumiblemente del modelo base, pero no se detallan.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: limitado al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales: el checkpoint está orientado a inferencia local en iPhone mediante Atomic Chat; no se documentan modos de pensamiento, audio ni otras modalidades adicionales.

## Casos de uso

- Pruebas de inferencia multimodal en iPhone: el repositorio se publica específicamente para validar la ejecución de un modelo visión-lenguaje cuantizado a 4 bits en hardware móvil de Apple mediante Atomic Chat, con un manifiesto que incluye estimaciones de memoria del dispositivo.
- Prototipado de asistentes de imagen en local: un desarrollador puede cargar el checkpoint en MLX-VLM en un Mac con Apple Silicon para experimentar con descripción de imágenes y preguntas sobre imágenes sin depender de servicios en la nube.
- Investigación sobre abliteration: el modelo permite estudiar el efecto de la eliminación de la dirección de rechazo en un modelo de 4B multimodal, comparando respuestas frente al Qwen3.5-4B original.
- Evaluación de cuantización 4-bit en MLX: sirve para medir la pérdida de calidad de la cuantización afín de 4 bits con grupo 64 en tareas de visión-lenguaje, comparando con el checkpoint de precisión completa.
- Demostraciones educativas de despliegue móvil: útil en talleres o artículos sobre cómo empaquetar un modelo multimodal para Atomic Chat, dado que el repositorio incluye plantilla de chat y manifiesto de despliegue.
- Experimentos de conversación multimodal en inglés: para tareas de pregunta-respuesta sobre imágenes en inglés en entornos locales con memoria limitada, aprovechando el tamaño reducido del checkpoint (3,2 GB en el repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 3,2 GB, lo que da una cota superior aproximada del espacio de pesos en disco; la memoria en tiempo de ejecución dependerá de la longitud de contexto y de las imágenes procesadas.
- GPU recomendadas: no disponibles. Al ser un checkpoint MLX, está pensado para Apple Silicon (serie M) y para iPhone mediante Atomic Chat; no es ejecutable directamente en GPU NVIDIA sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el tamaño del repo, 3,2 GB, sugiere que cabe en configuraciones de 8 GB o más, aunque no hay cifras oficiales). En GPU NVIDIA de consumo requeriría reconvertir el checkpoint a otro formato.
- Opciones de despliegue: MLX / MLX-VLM en macOS con Apple Silicon; Atomic Chat en iPhone (si la app lo lista como compatible). No es compatible con llama.cpp, Ollama, vLLM ni TGI en su formato actual, al no ser GGUF ni safetensors estándar de PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2 | 4B (según nombre, sin verificar) | no disponible | imagen-texto | no disponible | MLX safetensors 4-bit |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated (modelo base) | 4B (según nombre) | no disponible | imagen-texto | no disponible | safetensors (precisión original) |
| Qwen3.5-4B (modelo original de Qwen) | 4B (según nombre) | no disponible | imagen-texto | no disponible | safetensors |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia principal frente al modelo base es la cuantización 4-bit en formato MLX y el empaquetado para Atomic Chat en iPhone; frente al Qwen3.5-4B original, la eliminación de los mecanismos de rechazo mediante abliteration.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: inherente a los modelos de 4B parámetros, especialmente en tareas de razonamiento complejo y descripción de imágenes; no hay evaluaciones publicadas que lo cuantifiquen.
- Idioma: el repositorio declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Licencia: no disponible en el repositorio, lo que impide determinar si se permite uso comercial; debe consultarse la licencia del modelo base huihui-ai/Huihui-Qwen3.5-4B-abliterated y del Qwen3.5-4B original antes de cualquier uso en producción.
- Formato restringido: al ser un checkpoint MLX, no es directamente utilizable en ecosistemas NVIDIA, llama.cpp, Ollama, vLLM o TGI; requiere conversión.
- Estado experimental: 0 descargas y 1 like en el momento de la consulta, con nombre que indica "Iphone-Test-v2"; no hay evidencia de validación por parte de la comunidad.
- Compatibilidad en iPhone: la propia model card advierte de que la compatibilidad y el rendimiento reales dependen del dispositivo y de la versión de Atomic Chat; las estimaciones de memoria del manifiesto no garantizan el funcionamiento.
- Recuento de parámetros sin verificar: el tamaño "4B" proviene del nombre del repositorio, no de un recuento confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
