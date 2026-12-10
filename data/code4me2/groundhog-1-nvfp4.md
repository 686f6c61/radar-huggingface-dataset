# Code4me2/groundhog-1-NVFP4

## Resumen

Groundhog-1 NVFP4 es una cuantización de precisión FP4 (W4A4) del modelo baselabs/groundhog-1, un modelo de decisión basado en una arquitectura Gemma 4 de tipo mixture-of-experts con 26B de parámetros totales y 4B activos (26B-A4B). El modelo no es un generador de texto ni un chatbot convencional: dada una pregunta y un conjunto de opciones, asigna probabilidades a cada opción, lo que lo convierte en una herramienta especializada para clasificación, decisión binaria y puntuación ordenada.

La relevancia de esta variante concreta radica en la compresión: al aplicar NVFP4 a las proyecciones de los expertos enrutados y del MLP de texto compartido, el archivo de pesos pasa de 53,09 GB en BF16 a 18,02 GB, una reducción de aproximadamente 2,95 veces, con una pérdida de precisión medida de solo 0,85 puntos porcentuales en una evaluación de 1.536 tareas de clasificación en inglés. Esto permite desplegar un modelo multimodal de 26B en una sola GPU de 96 GB con vLLM, manteniendo más del 97% de coincidencia de respuesta respecto al checkpoint BF16 original.

El modelo está pensado para entornos de producción donde se necesita clasificar o decidir sobre opciones cerradas con contexto largo (hasta 131K tokens en su configuración nativa, aunque el adaptador incluido limita la entrada a 2.048 tokens). No debe confundirse con un modelo de chat: requiere un adaptador de runtime específico que implementa su formato de pregunta/opciones y sus mecanismos de atención particulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture-of-experts (MoE) multimodal, transformer con atención bidireccional por bloques y sliding attention causal |
| Parametros totales | 25.805.936.206 (aproximadamente 26B) |
| Parametros activos | 4B (26B-A4B) |
| Longitud de contexto | 131K nativo; adaptador incluido limitado a 2.048 tokens completos |
| Tipos de cuantizacion | NVFP4 W4A4 en proyecciones de expertos enrutados y MLP de texto compartido; BF16 en atención, routers, embeddings, normas, encoder de visión y proyectores |
| Idiomas soportados | no disponible (evaluación realizada únicamente en inglés) |
| Licencia | other, con componentes MIT y Apache 2.0 (mit-and-apache-2.0) |
| Formato de pesos | safetensors empaquetado NVFP4 con compressed-tensors; 18.019.341.068 bytes (18,02 GB / 16,78 GiB) |

## Arquitectura y entrenamiento

Groundhog-1 se construye sobre una arquitectura Gemma 4 de tipo mixture-of-experts con 26B de parámetros totales y 4B activos, e incluye un encoder de visión y proyectores que lo hacen multimodal (texto e imagen). La innovación clave de esta variante NVFP4 es la cuantización de las 11.610 proyecciones de expertos enrutados y del MLP de texto compartido a FP4 tanto en pesos como en activaciones (W4A4), con escalado por bloques de 16 elementos usando escalas FP8 E4M3 y escalas globales FP32. Las activaciones emplean cuantización local dinámica FP4 con escalas globales calibradas. El resto de parámetros permanece en BF16.

El proceso de cuantización se realizó con llmcompressor 0.13.0 y compressed-tensors 0.18.0, usando el esquema NVFP4 estándar. La calibración empleó 256 grupos de documentos e imágenes y 640 ramas completas de pregunta (5.465.846 tokens en total, con la rama más larga de 124.186 tokens), sin truncamiento. Las fuentes de calibración incluyeron LexGLUE, Banking77, arXiv Summarization, PG19, CNN/DailyMail, Hermes function calling, QA de derecho fiscal estadounidense y Beans. Todos los tokens de calibración se suministraron a todas las proyecciones cuantizadas (calibración all-expert), cubriendo 3.838 de 3.840 pares capa/experto visitados de forma natural, con calibración forzada para los dos pares restantes. Los metadatos de etiquetas doradas se excluyeron de las entradas del modelo.

El modelo base incorpora mecanismos de atención específicos: atención completa bidireccional por bloques y atención deslizante causal con excepciones para la misma imagen, además de un readout FP32 de token seleccionado con temperatura 1 y softcap de logit final de 30. Estos mecanismos están implementados en el adaptador de runtime incluido y no se reproducen con una plantilla de chat Gemma genérica ni con un endpoint de generación causal estándar.

## Capacidades

- Asignación de probabilidades a opciones suministradas: dado un contexto y una pregunta, el modelo puntúa cada opción disponible.
- Soporte de tres tipos de pregunta: `choice` (elección entre opciones), `noul` (decisión binaria) y `score` (puntuación ordenada).
- Procesamiento multimodal: acepta texto e imágenes gracias al encoder de visión y los proyectores incluidos.
- Clasificación de intenciones y cláusulas: evaluado en Banking77 (intenciones bancarias) y LEDGAR (cláusulas legales).
- Manejo de contexto largo: configuración nativa de hasta 131K tokens, aunque el adaptador incluido limita a 2.048 tokens.
- No es un modelo de chat ni de generación libre de texto: no soporta conversación multi-turno convencional ni tool calling en el sentido habitual de los LLM generativos.
- No se han documentado capacidades de agentes, razonamiento multi-paso ni thinking mode en la información disponible.

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo asigna probabilidades a un conjunto cerrado de intenciones (por ejemplo, las 77 de Banking77) dado el mensaje del usuario, con una precisión medida del 90,23% en la variante NVFP4. Adecuado por su formato de decisión cerrada y su bajo coste de inferencia al activar solo 4B parámetros.
- Clasificación de cláusulas legales: dado un contrato y una lista de tipos de cláusula (LEDGAR), el modelo puntúa cada opción con un 80,34% de precisión medida. Útil para pipelines de revisión documental donde se necesita etiquetado consistente sobre categorías predefinidas.
- Enrutamiento de tickets y solicitudes: con un contexto de hasta 2.048 tokens en el adaptador incluido, el modelo puede decidir a qué departamento o cola pertenece una solicitud, usando preguntas de tipo `choice` con las colas como opciones.
- Moderación y decisión binaria: las preguntas de tipo `noul` permiten decisiones sí/no (por ejemplo, si un contenido cumple una política), con la ventaja de que el modelo devuelve probabilidades calibradas en lugar de texto libre.
- Puntuación ordenada de candidatos: el tipo `score` permite ordenar un conjunto de respuestas o elementos según criterios definidos, útil en ranking de resultados o priorización de casos.
- Clasificación multimodal de documentos con imagen: al incluir encoder de visión, el modelo puede procesar pares texto-imagen (por ejemplo, formularios escaneados con texto asociado) y decidir sobre opciones cerradas, aunque la evaluación publicada se limita a texto en inglés.
- Extracción de decisiones en pipelines de automatización: integrado mediante el adaptador de runtime y vLLM, el modelo puede servir como componente de decisión dentro de un sistema mayor, devolviendo distribuciones de probabilidad sobre opciones en lugar de generaciones abiertas.

## Benchmarks y rendimiento

Los datos disponibles comparan el checkpoint BF16 original (ejecutado en Transformers) con esta variante NVFP4 (ejecutada en vLLM con kernels NVFP4 reales, no simulación descomprimida):

| Dataset | Tareas | Precisión BF16 | Precisión NVFP4 | Cambio | Misma respuesta que BF16 |
|---|---:|---:|---:|---:|---:|
| Banking77 — clasificación de intenciones | 768 | 91,28% | 90,23% | −1,04 pp | 97,40% |
| LEDGAR — clasificación de cláusulas legales | 768 | 80,99% | 80,34% | −0,65 pp | 96,74% |
| Media ponderada equitativa | 1.536 | 86,13% | 85,29% | −0,85 pp | 97,07% |

El cambio estimado de precisión es de −0,85 puntos porcentuales, con un intervalo de confianza pareado del 95% de [−1,69, −0,07] puntos. Hubo 1.323 predicciones correctas en BF16 y 1.310 en NVFP4. El intervalo se calculó con 10.000 remuestreos bootstrap pareados dentro de cada dataset. Estas son muestras específicas de tarea, no puntuaciones oficiales completas de benchmark, y el cambio incluye tanto la cuantización como diferencias de ejecución entre Transformers y vLLM.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos empaquetado ocupa 18,02 GB, pero esto no es un requisito mínimo de VRAM; el benchmark nativo se ejecutó en una GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la configuración medida; no se han evaluado otras familias de GPU.
- Cabe en GPU de consumo: no hay datos que confirmen su funcionamiento en GPU de consumo; el adaptador y los kernels CUTLASS FP4 requieren hardware Blackwell según la configuración probada.
- Opciones de despliegue: vLLM 0.28.0 con kernels CUTLASS FP4 para lineal/MoE y `TRITON_ATTN`, con cómputo circundante en BF16, ejecución eager, sin chunked prefill, sin prefix caching y sin CUDA graphs. El backend Transformers descomprimido usa compressed-tensors 0.18.0 y llmcompressor 0.13.0, y requiere un entorno separado.
- Versiones de software medidas: Python 3.13.15, PyTorch 2.13.0+cu132, Transformers 5.14.1, vLLM 0.28.0, compressed-tensors 0.17.0.
- Latencia y throughput: no disponibles; solo se documenta que se procesa una rama completa a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Groundhog-1 NVFP4 (este) | 26B totales / 4B activos | 131K nativo; 2.048 en adaptador | 85,29% media en 1.536 tareas | other (MIT y Apache 2.0) | Hugging Face, vLLM |
| Groundhog-1 BF16 (base) | 26B totales / 4B activos | 131K | 86,13% media en las mismas tareas | other (MIT y Apache 2.0) | Hugging Face |
| Modelos de clasificación especializados (p. ej. DeBERTa, BERT) | 0,1B–0,4B | 512 típicamente | no disponible en esta comparación | variable | Hugging Face |

La comparación con modelos de clasificación pequeños es cualitativa: Groundhog-1 ofrece multimodalidad y contexto mucho mayor a costa de un tamaño y unos requisitos de hardware muy superiores. No se dispone de datos de benchmarks comparables con otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: usar una plantilla de chat Gemma genérica o un endpoint causal estándar no reproduce su cómputo de decisión; es obligatorio el adaptador de runtime incluido.
- El adaptador incluido limita la entrada a 2.048 tokens completos; el funcionamiento nativo a 131K no ha sido evaluado.
- La evaluación se realizó únicamente en inglés (Banking77 y LEDGAR); no hay datos de rendimiento en otros idiomas.
- La cuantización NVFP4 introduce una pérdida media de 0,85 puntos porcentuales, con un intervalo de confianza que llega hasta −1,69 puntos; en tareas sensibles debe validarse el impacto concreto.
- El intervalo de confianza asume independencia entre grupos, pero los identificadores originales de clientes y contratos no están disponibles; el grado de exposición del modelo a los datos de entrenamiento es desconocido.
- Solo se ha evaluado en una GPU RTX PRO 6000 Blackwell con versiones de software muy específicas; otras GPU y versiones de librerías no han sido probadas.
- La licencia es "other" con componentes MIT y Apache 2.0; deben revisarse los términos concretos del archivo LICENSE antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero al tratarse de un modelo de decisión sobre opciones cerradas, el riesgo se manifiesta como asignación errónea de probabilidades más que como texto inventado.
- El KV cache no está cuantizado en la configuración nativa probada, lo que afecta al consumo de memoria con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Code4me2/groundhog-1-NVFP4
- Modelo base: https://huggingface.co/baselabs/groundhog-1
- Documentación de evaluación: EVALUATION.md (incluido en el repositorio)
- Receta de cuantización: recipe.yaml (incluido en el repositorio)
- Resumen de cuantización: quantization-summary.json (incluido en el repositorio)
- Resumen de evaluación: evaluation-summary.json (incluido en el repositorio)
- Adaptador de runtime: runtime/README.md (incluido en el repositorio)
