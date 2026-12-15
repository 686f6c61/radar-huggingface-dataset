# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8

## Resumen
Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 es una cuantización en formato MLX (fp8-mxfp8) del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto y salida de texto conversacional. La variante "Uncensored" aplica una modificación del comportamiento de rechazo (etiquetada como "abliterix"), lo que altera las respuestas ante peticiones que el modelo base podría rechazar.

La ficha resulta relevante para desarrolladores que trabajan en el ecosistema Apple Silicon (MLX) y necesitan ejecutar un modelo multimodal MoE cuantizado en fp8-mxfp8 con un tamaño de repositorio de 18,0 GB (unos 16,791 GiB de pesos). El modelo deriva de thinkingmachines/Inkling-2-Mini y conserva la licencia Apache-2.0, aunque con una política de uso aceptable asociada al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, familia inkling2 / inkling2_loop |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8-mxfp8 (etiquetado como 4-bit); expertos en NVFP4 en capas 0-19 y MXFP8 en capas 20-23 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 archivos de pesos, ~16,791 GiB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE multimodal de la familia inkling2 (tag `inkling2_loop`), diseñada para entrada image-text-to-text y conversación. La cuantización fp8-mxfp8 afecta a las capas de texto no expertas elegibles, mientras que los expertos mantienen NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23. Esta mezcla de precisiones busca reducir el tamaño en disco y memoria manteniendo la fidelidad en las capas expertas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "Uncensored" incorpora una modificación del comportamiento de rechazo (abliterix) respecto al modelo base thinkingmachines/Inkling-2-Mini; no se detalla la metodología exacta de esa modificación.

## Capacidades
- Generación de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Capacidad de arquitectura MoE con enrutamiento a expertos.
- Comportamiento de rechazo modificado (variante "Uncensored"), lo que amplía el rango de respuestas ante peticiones que el modelo base podría declinar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think), visión, audio: no disponible en la información proporcionada.

## Casos de uso
- Análisis de imágenes en local en Apple Silicon: el modelo puede recibir una imagen y una pregunta en texto y devolver una descripción o respuesta conversacional, aprovechando el runtime MLX-VLM compatible con Inkling 2.
- Asistentes conversacionales multimodales en dispositivos Apple: integración en aplicaciones de escritorio o móviles con MLX para conversaciones que combinan capturas de pantalla, fotos o diagramas con preguntas en texto.
- Prototipado de pipelines image-text-to-text: uso en entornos de investigación para validar flujos de extracción de información de imágenes antes de escalar a modelos mayores.
- Evaluación de comportamiento sin filtros de rechazo: escenarios de investigación sobre seguridad y alineación donde se necesita medir cómo responde un modelo con salvaguardas debilitadas.
- Generación de descripciones y etiquetado de imágenes a escala moderada: procesamiento por lotes de imágenes con prompts de texto para generar metadatos o descripciones.
- Experimentación con cuantización fp8-mxfp8 en MLX: banco de pruebas para comparar calidad y rendimiento frente a otras cuantizaciones del mismo modelo base.
- Integración en flujos de trabajo de visión por computador con salida en lenguaje natural: por ejemplo, resúmenes de documentos escaneados o de gráficos acompañados de preguntas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos ocupan ~16,791 GiB (18,0 GB de repositorio); el consumo en tiempo de ejecución será superior y no está cuantificado en la información disponible.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips M-series); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el runtime requerido es MLX-VLM compatible con Inkling 2, propio de Apple Silicon.
- Opciones de despliegue: runtime MLX-VLM compatible con Inkling 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 | no disponible | no disponible | Apache-2.0 | Hugging Face (MLX, fp8-mxfp8) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Inkling-2-Mini-Uncensored-MLX (variante sin fp8-mxfp8) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- La modificación del comportamiento de rechazo ("Uncensored") puede debilitar las salvaguardas; la propia model card advierte de revisar la calidad y seguridad de las salidas para la tarea concreta.
- No debe utilizarse como filtro de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a modelos generativos multimodales.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse la política de uso aceptable del modelo base (Thinking Machines) y las leyes aplicables; conservar avisos de licencia, copyright y atribución al redistribuir.
- El tamaño en disco excluye la memoria de ejecución; una descarga correcta no garantiza que el modelo se ejecute en un backend concreto.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Requiere un runtime MLX-VLM específicamente compatible con Inkling 2.

## Enlaces
- Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MLX sin fp8-mxfp8: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
