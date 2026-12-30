# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit

## Resumen

GLM-5.3-Flash-Uncensored-MLX-8bit es una derivación comunitaria no oficial de zai-org/GLM-5.3-Flash, publicada por GCSA-AiLab. Se trata del modelo base convertido a formato MLX en cuantización de 8 bits, con un LoRA de tipo v2 ya fusionado (lora-merged) y un proceso de abliteration que reduce los rechazos del modelo original. El pipeline declarado es image-text-to-text, aunque la propia model card advierte de que los ficheros publicados no incluyen un proyector de visión separado en el caso de las variantes GGUF, por lo que el uso práctico queda orientado a texto.

El modelo subyacente es un MoE multimodal de Z.ai de 320B parámetros totales y 18B activos por token, con 45 capas, ventana de contexto de hasta 1.048.576 tokens y entrenamiento sobre aproximadamente 30 billones de tokens multimodales. La versión publicada pesa unos 309,855 GiB repartidos en 62 ficheros de pesos y requiere MLX sobre Apple Silicon. Su interés radica en disponer de una variante con salvaguardas atenuadas y cuantizada para equipos de investigación de comportamiento de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer GLM5-Next, con atención dispersa y lineal (GLM5-Next) |
| Parámetros totales | 320B (según ficha del modelo base) |
| Parámetros activos | 18B por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original; el contexto usable depende del runtime y la memoria |
| Tipos de cuantización | 8 bits (8bit) en formato MLX |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia upstream aplicable; retener avisos de copyright y atribución) |
| Formato de pesos | safetensors (MLX), 62 ficheros, ~309,855 GiB |

Capas: 45. Cada capa MoE emplea 8 de 288 expertos enrutados más un experto compartido. Modelo base: zai-org/GLM-5.3-Flash. Biblioteca: mlx.

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos (MoE) con 45 capas, 320B parámetros totales y 18B activos por token; cada capa MoE activa 8 de 288 expertos enrutados más un experto compartido. El modelo base incorpora atención dispersa y atención lineal para reducir el coste computacional en entradas largas, y dispone de tres niveles de esfuerzo de razonamiento. El pretraining se realizó de forma nativa sobre múltiples modalidades con aproximadamente 30 billones de tokens multimodales, con capacidad de interpretar texto, imágenes y vídeo para generar código o planificar secuencias de llamadas a herramientas.

Sobre el modelo base, el autor ha aplicado un LoRA v2 (lora-v2) fusionado y ya incorporado en los pesos, junto con una técnica de abliteration orientada a modificar el comportamiento de rechazo. La evaluación reportada por el autor (sobre la versión GLM-5.3-Flash NVFP4 con LoRA V2 cargado por separado, no sobre el modelo fusionado) muestra una tasa de rechazo del 1,67% en 180 prompts StrongREJECT, y un 5% de rechazos completos y un 14% de rechazos parciales en 100 prompts SimpleSafetyTests. En 100 prompts benignos, la divergencia KL media del siguiente token entre base y adaptado fue de 0,011077.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo de razonamiento disponibles en el modelo base.
- Generación de código y planificación de secuencias de llamadas a herramientas (tool calling)heredadas del modelo base.
- Capacidad multimodal en origen: entrada de texto, imágenes y vídeo y salida de texto. En esta versión MLX, la model card advierte de que la variante GGUF carece de proyector de visión separado; el uso práctico queda orientado a texto.
- Contexto largo de hasta 1.048.576 tokens en la configuración original, aunque el contexto utilizable depende del runtime y la memoria disponible.
- Comportamiento de rechazo reducido respecto al modelo base, orientado a investigación de comportamiento de modelos.
- Idiomas soportados: no disponibles (no se declara la lista de idiomas).

## Casos de uso

- Investigación de comportamiento de modelos y abliteration: análisis de cómo el ajuste de rechazo y el LoRA fusionado alteran las respuestas, usando las métricas de refusals y KL reportadas como punto de partida.
- Evaluación autorizada de seguridad: pruebas de robustez sobre prompts StrongREJECT o SimpleSafetyTests para medir tasas de rechazo en un entorno controlado.
- Análisis de código y depuración con contexto largo: el ejemplo de la model card (rastrear una doble deducción de stock en un gestor de pedidos con log de fallos y proponer un test) se aprovecha de su ventana de contexto de más de un millón de tokens.
- Planificación de llamadas a herramientas: el modelo base puede planificar secuencias de tool calls para aplicaciones, útil en prototipos de agentes con orquestación de herramientas.
- Experimentos de despliegue en Apple Silicon con MLX: comparar rendimiento en 8 bits frente a otras cuantizaciones o frente a la versión NVFP4 de referencia.
- Estudio de divergencia de modelo: cuantificar cuánto cambia el comportamiento respecto al modelo base usando divergencia KL sobre prompts benignos, como hace el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se publican métricas de comportamiento del ajuste (no de calidad de tarea): tasa de rechazo del 1,67% en 180 prompts StrongREJECT, 5% de rechazos completos y 14% de rechazos parciales en 100 prompts SimpleSafetyTests, y divergencia KL media de 0,011077 sobre 100 prompts benignos. Estas cifras corresponden a la versión NVFP4 con LoRA V2 cargado por separado; el modelo fusionado no fue evaluado según el autor.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa unos 309,855 GiB (62 ficheros de 8 bits); el uso de memoria depende del runtime y de la longitud de contexto. No se infiere un valor de VRAM a partir del recuento de parámetros sin verificar.
- Aceleración: requiere MLX, orientado a Apple Silicon (Mac con memoria unificada). No es un formato directamente desplegable en GPU CUDA con vLLM, TGI o llama.cpp.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible; la dependencia de MLX implica Apple Silicon, no GPUs NVIDIA consumer.
- Opciones de despliegue: biblioteca MLX; el autor indica usar los ficheros de la carpeta que contiene config.json y descargar los 62 pesos con `hf download`. Otros runtimes no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX-8bit (este) | 320B totales, 18B activos | Hasta 1.048.576 (configuración original) | MIT | MLX 8 bits, safetensors | Hugging Face, 342 descargas |
| zai-org/GLM-5.3-Flash (base) | 320B totales, 18B activos | Hasta 1.048.576 | MIT | Original | Hugging Face |
| GLM-5.3-Flash NVFP4 con LoRA V2 (versión evaluada) | 320B totales, 18B activos | Hasta 1.048.576 | MIT | NVFP4 + LoRA | Publicada por el autor |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | Adaptador LoRA | Depende del base | MIT | LoRA v2 | Hugging Face |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido por la abliteration: puede generar contenido sensible, controvertido o inapropiado. No es apto para audiencias generales ni para aplicaciones con requisitos altos de seguridad.
- El modelo incluye el LoRA v2 ya fusionado; no debe aplicarse el adaptador una segunda vez.
- La versión publicada es imagen-texto en origen, pero la model card advierte de que los ficheros GGUF no incluyen proyector de visión separado; el uso práctico queda en texto.
- Los resultados de evaluación corresponden a la versión NVFP4 con LoRA V2 cargado por separado; el modelo fusionado no fue el evaluado. Las variantes cuantizadas pueden diferir.
- Riesgo de alucinación: el autor advierte de que las salidas pueden ser inexactas y que reducir los rechazos no implica mayor precisión ni capacidades sin cambios.
- Licencia MIT aplicable, pero es una derivación comunitaria no oficial; no es un lanzamiento oficial de Z.ai. Retener avisos de copyright y atribución al redistribuir.
- Los ficheros se proporcionan AS IS; el software de inferencia y otras dependencias tienen sus propios términos.
- Uso recomendado por el propio autor para investigación de comportamiento, evaluación autorizada y experimentos de despliegue compatibles; el usuario asume la responsabilidad legal y ética de los resultados generados.
- Idiomas soportados y datos de cuantización por capa: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Evaluación técnica del autor: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366/README.md
- Fichero de licencia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
- Ficheros de origen: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366
