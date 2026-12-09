# HughieHu/DR-Pixel-Trained

## Resumen

DR Pixel Trained es un modelo vision-lenguaje especializado en investigación profunda sobre documentos científicos. Lo desarrolla HughieHu (Tiansheng Hu y colaboradores) como parte del trabajo *DR Pixel: Page-Native Deep Research with Vision-Language Models*, y se construye como un fine-tuning del modelo base Qwen/Qwen3.6-27B. Su tarea principal es responder preguntas sobre artículos científicos navegando y leyendo sus páginas renderizadas como imágenes, en lugar de depender de texto extraído o de un índice de pasajes.

El modelo resuelve un problema concreto de los sistemas de deep research: la pérdida de información al trocear documentos en fragmentos de texto. Al operar sobre páginas completas renderizadas, puede razonar sobre maquetación, figuras, tablas y referencias cruzadas que un pipeline de extracción de texto suele destruir. Se entrena con trayectorias generadas por GPT-5.4 y una técnica de reponderación de crédito contrafactual que asigna peso a cada paso de la trayectoria según su contribución al acierto final.

Con 27.356.728.560 parámetros (unos 27,4 mil millones) en precisión bf16, contexto de 131.072 tokens y licencia Apache 2.0, se posiciona como una alternativa abierta para pipelines de recuperación agéntica sobre literatura científica. Su relevancia actual radica en que combina recuperación multimodal a nivel de página con razonamiento multi-paso, un patrón que está emergiendo como estándar en sistemas de investigación automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.6-27B) con adaptador LoRA fusionado; entrada image-text-to-text |
| Parametros totales | 27.356.728.560 (27,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 12 shards) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer decoder-only de unos 27,4 mil millones de parámetros, y se adapta mediante LoRA aplicado a todas las capas lineales del modelo de lenguaje (rango 32, alpha 64). El repositorio publica dos artefactos: los pesos completos con el adaptador fusionado, que se sirven como cualquier checkpoint de Qwen3.6-27B, y el adaptador aislado para cargarlo con PEFT sobre el modelo base o continuar el entrenamiento.

El entrenamiento consistió en una época con tasa de aprendizaje 1e-4, tamaño de lote efectivo de 16 y longitud máxima de 131.072 tokens, sobre las 2.496 trayectorias de GPT-5.4 del directorio `train/` del dataset HughieHu/drpixel-bench. La innovación principal es la reponderación de crédito contrafactual: cada paso de la trayectoria recibe un peso de pérdida calculado a partir de su contribución contrafactual al resultado, con un peso constante de 1,5 sobre la respuesta final. Esto evita que pasos de recuperación irrelevantes o redundantes dominen el gradiente y concentra el aprendizaje en las decisiones de búsqueda y lectura que realmente determinan el acierto.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de investigación.
- Recuperación agéntica: el modelo decide cuándo buscar, qué consulta emitir y qué páginas leer antes de responder.
- Recuperación visual de documentos: procesa páginas renderizadas como imágenes, incluyendo maquetación, figuras, tablas y ecuaciones.
- Lectura de artículos científicos y respuesta a preguntas de comprensión sobre ellos.
- Soporte de tool calling mediante un servidor compatible con la API de OpenAI (búsqueda de páginas vía endpoint externo).
- Capacidad conversacional multi-turno.
- Modo de evaluación con parámetros de muestreo configurables (temperatura 0,6, top-p 0,95, top-k 20, presencia 1,0).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistente de revisión bibliográfica: el modelo recibe las páginas renderizadas de un conjunto de artículos y responde preguntas comparativas sobre metodología, resultados y limitaciones, aprovechando su contexto de 131.072 tokens para mantener varios documentos en memoria.
- Extracción estructurada de tablas y figuras: al operar sobre la página completa, puede localizar y transcribir datos de tablas de resultados que un extractor de texto perdería por el orden de lectura.
- Pipeline de deep research automatizado: integrado con un endpoint de búsqueda de páginas, el modelo planifica consultas, recupera páginas candidatas y sintetiza una respuesta con trazabilidad de las fuentes leídas.
- Verificación de afirmaciones científicas: dado un enunciado y acceso a la literatura, el modelo busca evidencia en las páginas y emite un veredicto con la página y sección de respaldo.
- Generación de resúmenes ejecutivos de literatura: a partir de un lote de artículos renderizados, produce un informe con hallazgos clave, útil para boletines internos de I+D.
- Agente de soporte a revisores: asiste en la comprobación de referencias cruzadas y consistencia numérica entre cuerpo del texto, tablas y apéndices de un manuscrito.
- Evaluación reproducible en DRPixelBench: sirve como referencia para medir sistemas de recuperación visual de documentos con el harness oficial del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper *DR Pixel: Page-Native Deep Research with Vision-Language Models* y al harness `eval/` del repositorio para reproducir las evaluaciones sobre DRPixelBench, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 80 GB para contexto largo.
- Con cuantización a 8 bits, los pesos bajarían a unos 28 GB; a 4 bits, unos 14 GB, aunque no se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 con contexto completo de 131.072 tokens; configuraciones multi-GPU con tensor parallelism para servir a varios usuarios.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar los pesos en bf16; requeriría cuantización agresiva y reduciría el contexto efectivo, por lo que no es una opción recomendada para el flujo completo.
- Despliegue: la model card indica servidores compatibles con la API de OpenAI, citando vLLM y SGLang; también es viable TGI. El adaptador LoRA puede cargarse con PEFT sobre Qwen/Qwen3.6-27B.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de páginas recuperadas por consulta y de la longitud de las trayectorias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR Pixel Trained | 27,4 B | 131.072 | Recuperación visual de páginas + deep research | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27,4 B | no disponible | LLM generalista multimodal | Apache 2.0 | Hugging Face |
| Alternativas de deep research abiertas de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros sistemas de deep research abiertos no está disponible en la información proporcionada. Frente a su modelo base, DR Pixel añade el comportamiento agéntico de búsqueda y lectura de páginas, a costa de especializarse en el dominio científico y el idioma inglés.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en castellano u otros idiomas no está caracterizado.
- Dominio restringido a literatura científica y documentos renderizados; no se ha validado en otros tipos de documento (contratos, informes financieros, formularios).
- Riesgo de alucinación en la síntesis final, especialmente si la recuperación devuelve páginas parcialmente relevantes; conviene exigir citas de página y verificar en producción.
- Dependencia de un servicio externo de búsqueda de páginas (endpoint de Modal en la configuración de referencia); sin él, el modelo no puede ejecutar el bucle de recuperación.
- Los datos de entrenamiento son trayectorias generadas por GPT-5.4 y quedan sujetos a los términos de ese modelo, lo que puede afectar a la redistribución o al uso comercial de los datos derivados aunque los pesos sean Apache 2.0.
- El adaptador LoRA se aplicó solo a las capas lineales del modelo de lenguaje; no se detalla si el codificador visual fue ajustado, por lo que la adaptación visual podría ser limitada.
- El contexto de 131.072 tokens debe configurarse explícitamente en el servidor de inferencia; servirlo con una ventana menor degradará el rendimiento en tareas con muchas páginas.
- No se han publicado cifras de benchmarks en la información disponible, lo que impide una comparación cuantitativa con alternativas.
- El repositorio tiene un número muy bajo de descargas (32) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HughieHu/DR-Pixel-Trained
- Paper: https://huggingface.co/papers/2611.03097
- Repositorio de código: https://github.com/StarTrail-org/DRPixel
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/HughieHu/drpixel-bench
- Receta de entrenamiento: https://github.com/StarTrail-org/DRPixel/blob/main/train/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
