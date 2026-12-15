# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit

## Resumen

LFM3-1.7B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. Se trata de una variante "uncensored" (etiquetada como abliterix) en la que se han modificado los comportamientos de rechazo del modelo base, orientada al despliegue en dispositivos Apple Silicon mediante el framework MLX. El modelo base pertenece a la familia LFM3 de LiquidAI, con 1.700 millones de parámetros y una ventana de contexto no especificada en la información disponible.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo pequeño (1.7B) pensado para edge deployment, una cuantización de 8 bits específica para MLX (no GGUF ni safetensors estándar), y una modificación del comportamiento de seguridad que conviene evaluar con cautela en entornos de producción. El repositorio ocupa 1.9 GB y contiene un único archivo de pesos junto con los ficheros de configuración necesarios para cargar la carpeta en un runtime con soporte explícito para LFM3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; arquitectura concreta no detallada en la información proporcionada) |
| Parámetros totales | 1.7B (según el nombre del modelo y el modelo base) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX (safetensors), un único archivo de pesos, ~1.728 GiB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la información proporcionada. El modelo se distribuye como una cuantización de 8 bits en formato MLX, lo que implica que los pesos originales en BF16 han sido convertidos para su ejecución en el framework MLX de Apple. La model card indica que la evaluación de origen cubre el modelo BF16 original, no esta exportación cuantizada, por lo que el rendimiento real de la versión 8 bits debe verificarse en las tareas concretas de cada usuario.

La modificación "uncensored" (abliterix) consiste en alterar el comportamiento de rechazo del modelo base, lo que según la propia model card "puede debilitar las salvaguardas". No se proporcionan detalles sobre el método exacto de abliteración, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Comportamiento de rechazo modificado (uncensored): el modelo tiende a no negarse a peticiones que el modelo base rechazaría, lo que puede ser útil para investigación sobre alineación o para tareas creativas sin restricciones, pero también incrementa el riesgo de contenido inapropiado.
- Despliegue en edge devices con Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.
- El pipeline declarado es text-generation y el uso es conversacional.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un modelo pequeño cuando se eliminan los mecanismos de rechazo, comparándolo con el modelo base LiquidAI/LFM3-1.7B en el mismo conjunto de prompts.
- Generación creativa sin filtros: escritura de ficción, guiones o diálogos donde el autor necesita que el modelo no se niegue a tratar temas sensibles, ejecutado localmente en un Mac con Apple Silicon gracias al formato MLX.
- Prototipado rápido en local: al ocupar ~1.9 GB en disco y ejecutarse con MLX, permite probar ideas de aplicaciones conversacionales en un portátil Apple sin depender de la nube.
- Evaluación de cuantizaciones: sirve como caso de estudio para medir la degradación de calidad entre el BF16 original y la versión 8 bits en MLX en tareas de generación de texto en inglés y chino.
- Chatbot interno de bajo coste: para equipos que trabajan en inglés o chino y necesitan un asistente conversacional local con requisitos de privacidad, siempre que se acepte el riesgo de contenido no filtrado.
- Benchmarking de runtimes MLX: útil para comparar el rendimiento de distintos backends compatibles con MLX (por ejemplo, oMLX) en hardware Apple, ya que la model card advierte que no todos los runtimes soportan LFM3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.7-2.5 GB para los pesos en 8 bits, más overhead de runtime (no cuantificado en la información disponible). En Apple Silicon la memoria unificada se comparte entre CPU y GPU.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con soporte MLX. No se documenta compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada de 8 GB o superior; no aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: MLX y runtimes con soporte explícito para LFM3 (la model card menciona oMLX como ejemplo y advierte que no todos los backends pueden ejecutarlo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-8bit (este) | 1.7B | no disponible | MLX 8-bit | lfm-open-license-v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | BF16 (safetensors) | lfm-open-license-v1.0 | Hugging Face |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX | 1.7B | no disponible | MLX (BF16) | lfm-open-license-v1.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia presentes en la información proporcionada. No se dispone de datos de benchmarks ni de modelos alternativos de otros autores para comparar rendimiento.

## Limitaciones y advertencias

- La modificación "uncensored" debilita las salvaguardas del modelo base; la propia model card advierte de que se revisen la calidad y la seguridad de las salidas para cada tarea.
- Riesgo elevado de generar contenido inapropiado o dañino; no debe usarse para causar daño ni incumplir la ley.
- La evaluación de origen corresponde al modelo BF16, no a esta cuantización de 8 bits; el rendimiento real de la versión MLX 8-bit no está verificado.
- Solo se declaran los idiomas chino e inglés; no hay soporte documentado para español ni otros idiomas.
- La licencia lfm-open-license-v1.0 es una licencia "other" con términos específicos; es necesario revisar el archivo LICENSE antes de cualquier uso comercial o redistribución, y conservar los avisos de licencia, copyright y atribución.
- El formato MLX restringe el despliegue a hardware Apple Silicon y a runtimes con soporte explícito para LFM3; la model card advierte de que una descarga correcta no garantiza que un backend pueda ejecutar el modelo.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no es adecuado para pipelines que dependan de esas funciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guía original (variante MLX BF16): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente de la variante MLX: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
