# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive es un archivo comunitario de cuantizaciones GGUF del modelo Z.ai GLM-5.3-Flash, publicado por GCSA-AiLab. Se trata de una derivación no oficial que incorpora una LoRA de tipo "abliteration" (orientada a reducir la tasa de rechazos del modelo base) fusionada en los pesos, más una cuantización en tres precisiones (Q4, Q6 y Q8_0) distribuidas en un único repositorio de 705,2 GB. El modelo base es un transformer disperso (MoE) de 320.000 millones de parámetros totales con 18.000 millones activos por token y 45 capas, entrenado de forma nativa en múltiples modalidades (texto, imagen y vídeo) con aproximadamente 30 billones de tokens multimodales.

La relevancia de este repositorio es doble: por un lado, ofrece una vía de ejecución local de un modelo de 320B mediante cuantización GGUF, algo inusual en esa escala; por otro, documenta de forma explícita los resultados de evaluación de la variante "uncensored" (tasas de rechazo y divergencia KL respecto al base), lo que permite valorar el coste de la modificación antes de desplegarla. El archivo es únicamente una colección: cada precisión vive en un repositorio hermano independiente para evitar descargar el conjunto completo.

Es importante señalar que, aunque el pipeline declarado es `image-text-to-text`, los ficheros GGUF publicados no incluyen proyector de visión separado, por lo que en la práctica deben usarse para texto. El modelo base conserva su licencia MIT y el autor advierte de que se trata de un derivado experimental para investigación de comportamiento, no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención lineal y dispersa; 45 capas; 8 de 288 expertos enrutados más 1 experto compartido por capa |
| Parametros totales | 320.000 millones (metadatos del Hub: 313.326.811.966) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantizacion | GGUF Q4 (127,659 GiB), Q6 (218,759 GiB), Q8_0 (310,318 GiB) |
| Idiomas soportados | No disponible (la model card incluye documentación en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués, pero no declara la lista de idiomas del modelo) |
| Licencia | MIT (licencia upstream del modelo base) |
| Formato de pesos | GGUF (librería `gguf`) |

## Arquitectura y entrenamiento

El modelo base, GLM-5.3-Flash de Z.ai, es el primer GLM-5 entrenado de forma nativa en múltiples modalidades: acepta texto, imágenes y vídeo y produce texto, incluyendo código y planes de llamadas a herramientas. Su arquitectura es un transformer con mezcla de expertos (MoE) de 45 capas, donde cada capa MoE activa 8 de 288 expertos enrutados más un experto compartido, lo que da 18.000 millones de parámetros activos sobre un total de 320.000 millones. El preentrenamiento consumió aproximadamente 30 billones de tokens multimodales. Para abaratar las entradas largas, el modelo combina atención dispersa y atención lineal, y ofrece tres niveles de esfuerzo de razonamiento.

Sobre esa base, GCSA-AiLab aplicó una LoRA de "abliteration" (denominada LoRA V2 en la documentación) orientada a modificar el comportamiento de rechazo, y la fusionó en los pesos. Según la evaluación histórica publicada, realizada sobre la versión GLM-5.3-Flash NVFP4 con la LoRA V2 cargada por separado (el modelo fusionado no se probó), la tasa de rechazo fue del 1,67 % en 180 prompts de StrongREJECT, con un 5 % de rechazos completos y un 14 % de rechazos parciales en 100 prompts de SimpleSafetyTests. La divergencia KL media de siguiente token respecto al modelo base en 100 prompts benignos fue de 0,011077. El autor no publica detalles sobre el dataset de la LoRA ni sobre el proceso de entrenamiento de la misma.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (en el modelo base).
- Generación de código y planificación de secuencias de llamadas a herramientas (tool calling) para aplicaciones.
- Capacidad multimodal de entrada (texto, imagen y vídeo) en el modelo base; en estos GGUF la visión no está operativa por ausencia de proyector.
- Razonamiento multi-paso y soporte de agentes, según la descripción del modelo base.
- Comportamiento de rechazo reducido por la ablitation, orientado a investigación de seguridad y evaluación autorizada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): el modelo base declara niveles de esfuerzo de razonamiento; no se detalla el formato de etiquetas en la información disponible.

## Casos de uso

- Investigación de comportamiento de modelos: el repositorio permite comparar las respuestas del modelo base con las de la variante ablacionada usando las métricas publicadas (StrongREJECT, SimpleSafetyTests, KL) como referencia para estudiar cómo cambia el comportamiento de rechazo tras la fusión de la LoRA.
- Evaluación autorizada de salvaguardas: equipos de seguridad pueden medir la tasa de rechazo y la calidad de respuesta de la variante cuantizada en su propio entorno antes de decidir si la usan, dado que el autor advierte de que las cuantizaciones pueden diferir del setup evaluado.
- Depuración de código y generación de tests: el ejemplo de la model card (trazar una doble deducción de stock en un manejador de reintentos y escribir un test que reproduzca el fallo) es representativo de un uso con contexto largo de código; la ventana de hasta 1.048.576 tokens del base permite cargar repositorios o trazas extensas.
- Planificación de llamadas a herramientas en pipelines internos: el modelo base está entrenado para planificar secuencias de tool calls, por lo que puede integrarse en orquestadores de agentes en entornos controlados, siempre que se validen las salidas.
- Despliegue local de un modelo de 320B en infraestructura propia: las cuantizaciones Q4/Q6/Q8_0 permiten ejecutar el modelo con llama.cpp u otros runtimes GGUF en servidores con suficiente memoria, sin depender de la API del proveedor.
- Experimentación con modelos MoE de gran escala: investigadores pueden estudiar el comportamiento de un MoE de 288 expertos y atención lineal/dispersa en tareas de contexto largo, usando las variantes cuantizadas como aproximación práctica.
- Evaluación de derivados comunitarios: el repositorio sirve como caso de estudio de cómo se documentan (o no) los efectos de una ablitation sobre un modelo de frontera, incluyendo la limitación de que el modelo fusionado no fue probado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de comportamiento de rechazo y divergencia respecto al base:

| Metrica | Resultado | Conjunto |
|---|---|---|
| Tasa de rechazo | 1,67 % | 180 prompts de StrongREJECT |
| Rechazos completos | 5 % | 100 prompts de SimpleSafetyTests |
| Rechazos parciales | 14 % | 100 prompts de SimpleSafetyTests |
| Divergencia KL media (siguiente token) | 0,011077 | 100 prompts benignos |

Estos resultados corresponden a GLM-5.3-Flash NVFP4 con la LoRA V2 cargada por separado; el modelo fusionado y las cuantizaciones GGUF no fueron evaluados.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia (tamaño en disco de cada GGUF): Q4 ≈ 127,7 GiB, Q6 ≈ 218,8 GiB, Q8_0 ≈ 310,3 GiB. El consumo real de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada. Por el volumen de pesos, Q4 requiere del orden de 128 GiB de memoria, lo que excede cualquier GPU consumer individual y apunta a configuraciones multi-GPU de centro de datos o a ejecución en CPU con memoria RAM abundante.
- ¿Cabe en GPU consumer? No con las cuantizaciones publicadas: incluso Q4 supera ampliamente los 24 GB de una RTX 4090. No se dispone de variantes de menor precisión (Q2/Q3) en este repositorio.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y runtimes que lo soporten (el repositorio incluye comandos `hf download` para cada precisión). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens (base) | MIT | GGUF Q4/Q6/Q8_0 en Hugging Face |
| GLM-5.3-Flash (base, zai-org) | 320B totales / 18B activos | Hasta 1.048.576 tokens | MIT | Pesos originales y configuración en Hugging Face |
| GLM-5.3-Flash-Abliterated-LoRA (GCSA-AiLab) | Adaptador LoRA sobre el base | No disponible | MIT (upstream) | LoRA separada en Hugging Face |

No se identifican en la información disponible otros modelos comparables de la misma categoría (MoE multimodal de ~300B con contexto de un millón de tokens) con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La ablitation modifica el comportamiento de rechazo, lo que puede alterar la distribución de respuestas en temas sensibles.
- Riesgo de alucinación: el autor advierte explícitamente de que las salidas pueden ser inexactas y de que una menor tasa de rechazo no implica mayor precisión ni capacidades intactas.
- Limitación multimodal: aunque el pipeline declarado es `image-text-to-text`, estos GGUF no incluyen proyector de visión; deben usarse solo para texto.
- Limitación de contexto: el modelo base soporta hasta 1.048.576 tokens, pero el consumo de memoria crece con la longitud de contexto y no se documenta el comportamiento de las cuantizaciones en contextos largos.
- Restricciones de licencia: licencia MIT del modelo base; al redistribuir deben conservarse los avisos de copyright y la atribución. El software de inferencia y otras dependencias tienen sus propias condiciones.
- Caveat de producción: es un derivado comunitario no oficial, con ajustes experimentales a las salvaguardas del base. El autor recomienda validar las salidas y las medidas de seguridad necesarias en el entorno previsto, y cumplir la legislación aplicable. No debe usarse para actividades ilegales ni para dañar a terceros.
- Evaluación incompleta: el modelo fusionado no fue probado; las métricas publicadas corresponden a NVFP4 con la LoRA cargada por separado, y las cuantizaciones pueden diferir. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- No aplicar la LoRA una segunda vez: el modelo ya la incorpora fusionada.
- Idiomas soportados: no declarados; no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive
- Variante Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Variante Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA de ablitation: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Guía original del archivo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/75437aaecab292d8cd08d1538848d99cde1eb6a5/README.md
- Ficheros fuente (revisión 75437aae): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/tree/75437aaecab292d8cd08d1538848d99cde1eb6
