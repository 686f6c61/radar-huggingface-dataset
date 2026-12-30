# LokkenJP/LTX-2.5-22B-Distilled_optimized_learned

## Resumen

LTX-2.5-22B-Distilled_optimized_learned es un checkpoint cuantizado del modelo de vídeo Lightricks/LTX-2.5, publicado por el usuario LokkenJP. Se trata de una variante con cuantización consciente de activaciones (activation-aware) del modelo base de 22 000 millones de parámetros, con variantes de precisión descritas en las etiquetas como W3A8, W4A8, W5A8, W6A8 e INT8, orientadas a reducir el espacio en memoria y acelerar la inferencia en pipelines de generación de vídeo.

El modelo resuelve el problema del coste de inferencia del modelo original: LTX-2.5 en precisión completa es demasiado grande para GPUs de consumo y difícil de encajar con el resto de componentes (codificadores de texto, VAE de vídeo, módulos de atención) en configuraciones de 24 GB o 48 GB. La variante cuantizada mantiene el comportamiento del base gracias a la cuantización de pesos y activaciones, y está empaquetada para su uso en ComfyUI, con pipelines de text-to-video e image-to-video declarados.

Es relevante ahora porque acaba de publicarse (27 de diciembre de 2026), pertenece a una familia de modelos de vídeo de nueva generación y su acceso está restringido: requiere aceptar la licencia comunitaria de LTX antes de descargar. El repositorio ocupa 70,9 GB, lo que indica que incluye varios formatos de cuantización junto con los componentes auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (herencia del modelo base LTX-2.5); detalles internos no disponibles |
| Parametros totales | 22 B (22 000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; no aplica contexto textual) |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8; activación consciente con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | safetensors (cuantizaciones; no se indica GGUF) |

## Arquitectura y entrenamiento

Es un checkpoint derivado del modelo de difusión de vídeo Lightricks/LTX-2.5, con 22 000 millones de parámetros. La innovación principal respecto al base es el proceso de cuantización: las etiquetas indican cuantización activation-aware con ConvRot, con esquemas de pesos y activaciones en 3, 4, 5 y 6 bits para los pesos y 8 bits para las activaciones, además de INT8. El nombre Distilled_optimized_learned sugiere que la cuantización se obtuvo mediante un procedimiento de optimización o reentrenamiento parcial sobre las capas cuantizadas, aunque no se documenta el número de pasos, la composición del dataset ni si hubo ajuste fino con datos reales.

No hay información sobre el entrenamiento del modelo base en los datos aportados: no se conocen tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO. Tampoco se proporciona el mecanismo de atención, el número de bloques ni la resolución nativa del vídeo. Lo que sí se observa es un repositorio de 70,9 GB, coherente con incluir varios formatos de cuantización junto con el resto de componentes del pipeline (VAE de vídeo, codificador de texto y posibles extractores de activación).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video).
- Integración nativa con ComfyUI mediante los nodos de la familia LTX.
- Ejecución con menores requisitos de VRAM que el modelo base gracias a las cuantizaciones W3A8 a W6A8 e INT8.
- Selección de precisión por capas: permite mezclar cuantizaciones según la memoria disponible.
- Generación de vídeo con el modelo destilado, pensado para producir con menos pasos de muestreo que el modelo base.
- Idiomas y capacidades multimodales adicionales: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado rápido de vídeo en ComfyUI: cargando una de las variantes W4A8 o W6A8 se puede generar un clip a partir de un prompt o una imagen en una GPU de 24 GB, sin tener que recurrir a un servidor de más memoria.
- Producción de clips cortos para redes sociales: el modelo image-to-video permite animar una fotografía o un fotograma clave manteniendo la composición inicial.
- Generación de storyboards animados en equipos de diseño: se puede emprender una previsualización de secuencias con prompts de texto e imagen sin depender de un modelo de vídeo en la nube.
- Inferencia local en estación de trabajo con una RTX 4090 o RTX 5090: la cuantización reduce el peso del modelo y permite mantener el pipeline completo en memoria, con el coste de una ligera pérdida de fidelidad frente al base.
- Despliegue en servidores con varias GPUs de 48 GB (A6000, L40s): combinando variantes de mayor precisión (W6A8 o INT8) se obtiene una calidad más cercana a la del modelo original para servicios de generación por lotes.
- Investigación sobre cuantización de modelos de difusión: el repositorio agrupa varios esquemas de cuantización sobre el mismo modelo, lo que permite comparar directamente el impacto de W3A8 frente a W6A8 en métricas de calidad de vídeo.
- Integración en pipelines con control de acceso: al requerir aceptación de licencia, encaja en organizaciones que exigen aprobar términos antes de descargar pesos y que quieren restringir el uso de modelos de vídeo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad (FVD, VBench u otras), ni comparativa de latencia o uso de memoria entre variantes.

## Requisitos de hardware

- VRAM estimada: con 22 B de parámetros, el modelo en peso completo (fp16/bf16) ocuparía en torno a 44 GB solo en pesos, antes de contar activaciones y los componentes auxiliares (VAE, codificador de texto). Con cuantización INT8 rondaría los 22 GB en pesos, y con W4A8 se situaría cerca de 11–12 GB en pesos, aunque el consumo total dependerá del tamaño de los vídeos generados. No se especifica la VRAM real medida.
- GPU recomendadas: no disponible en la ficha. Por tamaño, encajaría en GPUs de 24 GB (RTX 4090) solo con las cuantizaciones más agresivas (W3A8/W4A8) y número de píxeles moderado; para las variantes de mayor precisión (W6A8, INT8) sería necesario ir a 48 GB (A6000, L40s) o a una GPU H100 de 80 GB.
- GPU de consumo: posible en RTX 4090 (24 GB) y RTX 5090 (32 GB) con las cuantizaciones más bajas. Con tarjetas de 12–16 GB no hay datos que confirmen viabilidad.
- Opciones de despliegue: ComfyUI (el uso declarado en las etiquetas). No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp, ni GGUF.
- Latencia y throughput: no disponibles. Al tratarse de un modelo destilado se espera menor número de pasos de muestreo, pero no hay datos de segundos por clip ni de frames por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LokkenJP/LTX-2.5-22B-Distilled_optimized_learned | 22 B (cuantizado) | no aplica | sin benchmarks disponibles | ltx-2.x-community-license-agreement | Hugging Face, gated |
| Lightricks/LTX-2.5 (base) | 22 B | no aplica | no disponible en la información | ltx-2.x-community-license-agreement | Hugging Face |
| Otros modelos de vídeo de la familia LTX | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: las variantes W3A8 y W4A8 introducen pérdida de fidelidad frente al modelo base. No se aportan métricas que cuantifiquen esa pérdida.
- No hay benchmarks publicados, por lo que la calidad real de los vídeos no está verificada.
- El acceso está restringido: hay que aceptar la licencia ltx-2.x-community-license-agreement en Hugging Face antes de descargar. Las condiciones comerciales (incluidos límites de facturación o de usuarios) no están resumidas en la ficha y deben revisarse en el texto de la licencia.
- Al ser una publicación no oficial (autor LokkenJP, no Lightricks), no hay garantía de soporte, actualizaciones ni corrección de errores.
- El nombre Distilled_optimized_learned no viene acompañado de documentación sobre el procedimiento de cuantización, lo que dificulta reproducir los resultados.
- No se declaran idiomas ni capacidades multimodales adicionales; los prompts y el funcionamiento en distintos idiomas no están verificados.
- Riesgo de alucinación visual: los modelos de difusión de vídeo pueden generar contenido incoherente en primer plano, anatomía y física. No se documentan salvaguardas sobre prompts dañinos.
- No se ofrece información sobre sesgos del modelo base ni sobre la composición del dataset de entrenamiento.
- El repositorio ocupa 70,9 GB, por lo que el espacio en disco puede ser un cuello de botella antes que la VRAM.
- La inferencia en GPUs de consumo con cuantizaciones bajas puede requerir reducir la resolución o la duración del vídeo; no hay datos de latencia para dimensionar despliegues en producción.

## Enlaces

- Repositorio: https://huggingface.co/LokkenJP/LTX-2.5-22B-Distilled_optimized_learned
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia: ltx-2.x-community-license-agreement (referenciada en la ficha de Hugging Face; sin URL directa en los datos proporcionados)
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
