# Bathys/Bathys-9B

## Resumen

Bathys-9B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Bathys y publicado en Hugging Face bajo licencia Apache 2.0. Con 9.409.813.744 parámetros totales (aproximadamente 9.400 millones), el modelo hereda la arquitectura Qwen3.5 y está etiquetado para tareas de generación de texto, razonamiento multi-paso, agentes, uso de herramientas (tool use), búsqueda web y "deep search", además de capacidades de imagen-a-texto (image-text-to-text).

El modelo se orienta a flujos agenticos: soporta tool calling, integración con motores de búsqueda y razonamiento encadenado, lo que lo hace adecuado para asistentes de investigación, pipelines de recuperación aumentada y automatización de tareas que requieren consultar fuentes externas. Su ventana de contexto, aunque no se detalla en la información disponible, se corresponde con la del modelo base Qwen3.5-9B.

Es relevante ahora porque combina un tamaño de 9B —desplegable en hardware relativamente asequible— con capacidades agenticas y multimodales de entrada, en un momento en que los flujos de "deep research" y agentes con acceso a herramientas son un patrón de despliegue habitual. El acceso es restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.400 millones de parámetros, y se distribuye como un finetune sobre dicha base. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF, DPO o SFT específicas. Tampoco se especifican innovaciones arquitectónicas propias: las capacidades de razonamiento y agenticas provienen de la base Qwen3.5 y del ajuste posterior.

Las etiquetas del repositorio indican soporte de tool use, agente, búsqueda web y deep search, lo que sugiere que el finetune se orientó a enseñar al modelo a invocar herramientas, planificar consultas y sintetizar resultados de búsqueda. La modalidad de entrada incluye imagen y texto (image-text-to-text), aunque no se detalla el codificador visual empleado. El repositorio incluye una referencia arXiv (2611.32660) que presumiblemente documenta el trabajo, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y descomposición de tareas complejas.
- Uso de herramientas (tool calling / function calling).
- Comportamiento agentico: planificación, ejecución de pasos y agregación de resultados.
- Búsqueda web integrada y flujos de "deep search" (investigación iterativa con fuentes externas).
- Entrada multimodal imagen-texto (image-text-to-text), según las etiquetas del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Capacidades multilingües limitadas a inglés y chino según los metadatos; el resto de idiomas no está declarado.

## Casos de uso

- Asistentes de investigación profunda: el modelo puede orquestar búsquedas web iterativas, leer resultados, formular consultas de seguimiento y sintetizar un informe final, aprovechando sus capacidades de deep search y razonamiento multi-paso.
- Automatización de atención al cliente con acceso a herramientas: integrado con APIs internas (gestión de pedidos, estado de cuenta) mediante tool calling, puede resolver consultas que requieren consultar sistemas externos en lugar de responder solo con conocimiento paramétrico.
- Pipelines de recuperación aumentada (RAG) con agentes: actúa como planificador que decide cuándo recuperar documentos, cuándo buscar en web y cuándo responder directamente, adecuado para bases de conocimiento corporativas.
- Extracción y análisis de documentos con imágenes: gracias a la entrada imagen-texto, puede procesar capturas, formularios escaneados o gráficos junto con texto para generar resúmenes estructurados.
- Monitorización y resumen de fuentes en tiempo real: agentes que consultan fuentes periódicamente (noticias, repositorios, alertas) y generan informes en inglés o chino.
- Automatización de tareas de back-office con múltiples pasos: workflows donde el modelo encadena llamadas a herramientas (consulta de bases de datos, envío de correos, actualización de registros) con verificación intermedia.
- Asistencia bilingüe inglés-chino: traducción asistida, resumen y generación de contenido para equipos que operan en ambos idiomas, con la cautela de que no hay soporte declarado para castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,8 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 10 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque no se listan cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) viable en bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables en cuantización 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en bf16 y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints, y previsiblemente vLLM, TGI o llama.cpp si se generan cuantizaciones (no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Bathys-9B | 9,4B | No disponible | Apache 2.0 | Agentes, deep search, tool use, imagen-texto |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Segun modelo base (no confirmado) | Generacion general |
| Modelos agenticos de ~7-9B de la familia Qwen/Llama | 7-9B | Variable | Apache 2.0 / licencias propias | Tool use y agentes |

La comparación cuantitativa con alternativas no es posible porque no se han publicado benchmarks del modelo en la información disponible. Frente a su base Qwen3.5-9B, Bathys-9B añade especialización en flujos agenticos y búsqueda, a costa de un soporte de idiomas declarado más reducido (solo en y zh).

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de despliegues.
- Idiomas declarados limitados a inglés y chino; no hay soporte declarado de castellano, por lo que su uso en español no está garantizado.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de investigación donde puede citar fuentes inexistentes si no se valida la salida.
- Sesgos potenciales heredados del corpus de entrenamiento de Qwen3.5 y del dataset de ajuste, no documentados en la información disponible.
- Longitud de contexto no especificada: debe verificarse en la model card o el paper antes de diseñar flujos que dependan de ventanas largas.
- Sin benchmarks publicados en la información disponible: el rendimiento real frente a la base o a alternativas no está cuantificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B y del acceso gated para uso comercial en producción.
- El número de descargas (9) y likes (10) es muy bajo, lo que indica escasa validación comunitaria; no se recomienda para producción crítica sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Bathys/Bathys-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper referenciado (arXiv): https://arxiv.org/abs/2611.32660
