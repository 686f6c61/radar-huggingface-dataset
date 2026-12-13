# laiarodrigo/portuguese-variant-t5gemma2

## Resumen

Portuguese-variant-t5gemma2 es una colección de 36 modelos derivados de T5Gemma 2, publicada por el autor laiarodrigo, orientada a dos tareas concretas sobre portugués: la identificación de la variedad lingüística (europea frente a brasileña) y la reescritura bidireccional entre ambas variantes. El repositorio no contiene un único modelo, sino un conjunto de adaptadores PEFT LoRA y modelos completamente ajustados, cada uno almacenado en una carpeta propia junto con su configuración de entrenamiento, tokenizer y metadatos de artefacto.

El interés del proyecto es doble. Por un lado, aborda un problema poco cubierto por los modelos multilingües generalistas: la normalización controlada entre portugués de Portugal y portugués de Brasil, una tarea relevante para localización, edición y sistemas de atención al cliente en el espacio lusófono. Por otro, lo hace con una matriz experimental amplia que varía el punto de control (encoder frente a decoder), el tipo de supervisión, el rango del adaptador LoRA y la presencia o ausencia de etapas intermedias de entrenamiento.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face. No se dispone de datos sobre el número exacto de parámetros del modelo base, la longitud de contexto efectiva, los resultados de benchmarks ni las condiciones completas de entrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5Gemma 2 (encoder-decoder derivado de Gemma 2), con adaptadores PEFT LoRA o ajuste completo |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugués (variedades europea y brasileña) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptadores PEFT LoRA y modelos completos) |
| Tamaño del repositorio | 36,4 GB |
| Pipeline declarado | translation |
| Librería | transformers |
| Número de artefactos | 36 (34 del lanzamiento de tesis más 2 modelos de reescritura con decoder controlado) |

## Arquitectura y entrenamiento

El modelo base es T5Gemma 2, una arquitectura encoder-decoder construida a partir de Gemma 2, que combina un encoder y un decoder transformer con atención completa. Sobre esta base, el autor entrena dos familias de artefactos: adaptadores PEFT LoRA (con rangos r8, r16, r32 y r48) y modelos completamente ajustados (marcados como `full_model`). Cada carpeta del repositorio incluye la configuración exacta de entrenamiento, los ficheros del tokenizer, metadatos del artefacto con el SHA-256 del fichero de pesos y el adaptador o modelo resultante.

La matriz experimental distingue varias dimensiones. La etapa B y la etapa C separan fases del protocolo de entrenamiento, con la etapa C asociada a una variante `main_reward` que sugiere optimización guiada por recompensa. El control puede situarse en el encoder (`E`) o en el decoder (`D`), lo que determina si la tarea se plantea como clasificación de variedad o como generación de la reescritura. La supervisión varía entre `gpt_wikipedia` y `gpt_wikipedia_frmt` (con formato), y existen variantes `rewriting_only`, `no_equal_rewriting`, `no_stage_a`, `task_balanced_batches` y `added_tokens` que aíslan el efecto de cada decisión de diseño. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO más allá de la señal de recompensa implícita en la etapa C.

## Capacidades

- Identificación de la variedad de portugués (europea o brasileña) a partir de un texto de entrada, mediante los modelos con control en encoder y salida de clasificación.
- Reescritura bidireccional entre portugués europeo y portugués brasileño, con control en decoder.
- Generación texto a texto (`text2text-generation`) para producir la versión reescrita del fragmento original.
- Modo de reescritura exclusiva (`rewriting-only`), pensado para aplicar la transformación sin tareas auxiliares.
- Variantes sin reescritura de segmentos iguales (`no_equal_rewriting`), que evitan modificar fragmentos que no requieren cambio de variedad.
- Soporte de formato específico en la supervisión (`gpt_wikipedia_frmt`), orientado a salidas estructuradas.
- Capacidades multilingües limitadas al portugués; no se documenta soporte de otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Localización editorial entre mercados lusófonos: el modelo permite adaptar un texto redactado en portugués de Brasil para su publicación en Portugal (o a la inversa) manteniendo el contenido y ajustando léxico, ortografía y construcciones. Los modelos con control en decoder y supervisión `gpt_wikipedia_frmt` son los más adecuados para esta tarea.
- Atención al cliente en el espacio lusófono: un sistema puede detectar automáticamente si un mensaje está en variedad europea o brasileña y reescribirlo a la variante del cliente antes de responder, usando los modelos de clasificación en encoder y los de reescritura en decoder en cascada.
- Normalización de corpus para entrenamiento: antes de mezclar textos de Portugal y Brasil en un dataset, el modelo permite unificar la variedad y reducir la heterogeneidad ortográfica y léxica, lo que facilita el entrenamiento de modelos downstream.
- Control de calidad en traducción automática: tras traducir al portugués, el modelo puede verificar la variedad del resultado y reescribirlo si no coincide con la variante objetivo del proyecto.
- Herramientas de edición asistida: integración en editores de texto o correctores para sugerir cambios de variedad en documentos académicos, jurídicos o periodísticos, con la variante `no_equal_rewriting` para no alterar fragmentos ya correctos.
- Investigación en variación lingüística: la matriz de 36 artefactos permite comparar el efecto del rango LoRA, el punto de control y el tipo de supervisión sobre la calidad de la reescritura, sirviendo como base reproducible para experimentos académicos.
- Generación de datos sintéticos de variedad: el modelo puede producir pares paralelos europeo-brasileño a partir de textos existentes, útiles para aumentar datasets de evaluación o entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas de resultados del repositorio de tesis (https://github.com/laiarodrigo/Thesis), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 36,4 GB e incluye tanto adaptadores LoRA como modelos completamente ajustados, pero no se detalla el tamaño del modelo base ni el de cada artefacto.
- GPU recomendadas: no disponible. Al derivar de T5Gemma 2, el requisito dependerá del tamaño del modelo base, que no se especifica.
- Compatibilidad con GPU de consumo: no disponible. Los adaptadores LoRA son ligeros, pero requieren cargar el modelo base completo, cuyo tamaño no se documenta.
- Opciones de despliegue: transformers es la librería declarada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| laiarodrigo/portuguese-variant-t5gemma2 | Identificación y reescritura de variedad del portugués sobre T5Gemma 2 | pt (PT/BR) | Gemma | Hugging Face, 36 artefactos |
| Modelos multilingües generalistas (p. ej. familia Gemma 2) | Generación y traducción general | múltiples | Gemma | Hugging Face |
| Traductores automáticos PT-PT / PT-BR especializados | Traducción entre variantes | pt | variable | variable |

No se dispone de datos de rendimiento de este modelo ni de comparaciones directas publicadas con alternativas, por lo que la comparativa cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- No se publican métricas de evaluación en la información disponible, lo que impide estimar la calidad de la reescritura o de la clasificación.
- El alcance lingüístico se limita al portugués; no se documenta comportamiento en otras lenguas ni en registros muy alejados del corpus de entrenamiento (Wikipedia y datos generados con GPT).
- La supervisión basada en `gpt_wikipedia` puede introducir sesgos de estilo enciclopédico y no reflejar bien registros coloquiales, técnicos o jurídicos.
- Riesgo de alucinación y de cambios semánticos no deseados en la reescritura, especialmente en fragmentos con terminología regional o expresiones idiomáticas.
- La licencia Gemma impone condiciones de uso, obligaciones de atribución y restricciones que deben revisarse antes de un despliegue comercial.
- El repositorio mezcla adaptadores LoRA y modelos completos; es necesario cargar el modelo base correcto y aplicar el adaptador adecuado, lo que añade complejidad operativa.
- No se documentan longitudes máximas de entrada ni el comportamiento con textos largos.
- El proyecto tiene origen académico (tesis) y no se indica soporte ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laiarodrigo/portuguese-variant-t5gemma2
- Repositorio de tesis con código, configuraciones y resultados: https://github.com/laiarodrigo/Thesis
- Carpeta de ejemplo B4-D-G-PTBR: https://huggingface.co/laiarodrigo/portuguese-variant-t5gemma2/tree/main/B4-D-G-PTBR
- Carpeta de ejemplo C4-D-G-PTBR: https://huggingface.co/laiarodrigo/portuguese-variant-t5gemma2/tree/main/C4-D-G-PTBR
- Carpeta de ejemplo F270-D-G-PTBR: https://huggingface.co/laiarodrigo/portuguese-variant-t5gemma2/tree/main/F270-D-G-PTBR
