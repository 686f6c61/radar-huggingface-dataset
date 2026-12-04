# GossetWorks/Inkling-2-Mini-Gosset-3.65BPW

## Resumen

Inkling-2-Mini-Gosset-3.65BPW es una cuantizacion del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. Se trata de una versión comprimida a 3,65 bits por peso (BPW) publicada por GossetWorks, orientada a reducir los requisitos de VRAM hasta unos 12-16 GB para permitir la inferencia en GPUs de consumo. El modelo base es un transformer con arquitectura de mezcla de expertos (looped-MoE) y capacidades de imagen-texto a texto, es decir, acepta entradas multimodales y genera respuestas conversacionales.

El modelo cuenta con 3.778.399.530 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños dentro del ecosistema multimodal. La cuantización a 3,65 BPW reduce el peso del repositorio a 11,3 GB, un tamaño manejable para equipos con GPUs consumer de gama alta. La arquitectura looped-MoE, característica de la familia Inkling de Thinking Machines, implica que los expertos se reutilizan en múltiples pasadas del bloque transformer, lo que permite aumentar la capacidad efectiva sin disparar el número de parámetros.

La relevancia de esta ficha radica en que permite evaluar un modelo multimodal de Thinking Machines en hardware asequible, algo poco habitual en modelos de esta categoría. No obstante, la licencia "gosset-evaluation-license" y el acceso restringido (gated) condicionan su uso, y la ausencia de datos publicados sobre benchmarks, idiomas o composición del entrenamiento limita la evaluación rigurosa. Esta ficha recoge únicamente la información disponible en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (mezcla de expertos con reutilización de expertos en bucle), multimodal image-text-to-text |
| Parametros totales | 3.778.399.530 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,65 BPW (cuantizacion de pesos del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gosset-evaluation-license (acceso restringido, gated) |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 11,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos en configuración "looped-MoE", según los tags del repositorio. En este esquema, los bloques de expertos se aplican de forma iterativa o en bucle, lo que permite reutilizar parámetros y aumentar la profundidad efectiva sin incrementar linealmente el número de pesos. El modelo es multimodal: procesa entradas de imagen y texto y genera texto, tal como indica el pipeline image-text-to-text. El número total de parámetros es de aproximadamente 3.778 millones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detalla la innovación técnica concreta del bucle de expertos (número de iteraciones, mecanismo de enrutamiento, etc.). La cuantización a 3,65 BPW la realiza GossetWorks sobre el modelo base de Thinking Machines; no se especifica el algoritmo de cuantización empleado (GPTQ, AWQ, bitsandbytes u otro). Toda esta información figura como no disponible en la documentación accesible.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational".
- Procesamiento de imágenes combinadas con texto (image-text-to-text): el modelo acepta entradas visuales y genera respuestas textuales.
- Razonamiento multimodal: al ser un modelo de la familia Inkling con tag "thinking-machines", se infiere capacidad de razonamiento, aunque no se detalla el mecanismo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas en la model card.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede mantener diálogos multi-turno en los que el usuario adjunta imágenes (capturas, diagramas, fotografías) y recibe respuestas textuales, gracias a su pipeline image-text-to-text.
- Descripción y análisis de imágenes en local: al caber en 12-16 GB de VRAM, permite desplegar análisis de imágenes en estaciones de trabajo sin depender de la nube, útil para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de visión-lenguaje: investigadores pueden experimentar con un modelo de 3.778 millones de parámetros en GPUs consumer para validar pipelines de VQA (visual question answering) antes de escalar a modelos mayores.
- Extracción de información de documentos escaneados: combinando OCR previo con la entrada de imagen, el modelo puede resumir o responder preguntas sobre facturas, formularios o capturas de pantalla.
- Evaluación comparativa de cuantizaciones: el formato 3,65 BPW permite a desarrolladores medir la pérdida de calidad frente al modelo base completo en tareas multimodales concretas.
- Docencia y experimentación académica: al ser un modelo pequeño y con requisitos de hardware moderados, sirve para demostrar arquitecturas looped-MoE y flujos de cuantización en cursos o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-16 GB según los tags del repositorio ("12gb-vram", "16gb-vram"), coherente con un repositorio de 11,3 GB en safetensors.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB); en el rango de 12 GB, RTX 4070 o RTX 3060 de 12 GB.
- Cabe en GPU consumer: sí, según los tags del repositorio.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors, requiere un runtime compatible con el formato (por ejemplo, transformers con soporte del modelo base). No se confirma compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Gosset-3.65BPW | 3.778 M | no disponible | gosset-evaluation-license (gated) | Hugging Face, acceso restringido |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización a 3,65 BPW puede degradar la calidad de las respuestas respecto al modelo base completo; no se han publicado evaluaciones de la pérdida de rendimiento.
- Licencia "gosset-evaluation-license": el nombre sugiere un uso orientado a evaluación, por lo que conviene revisar los términos antes de cualquier uso comercial o en producción.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que puede limitar la reproducibilidad y la integración automatizada.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar el modelo.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se confirma compatibilidad con runtimes de inferencia populares (vLLM, llama.cpp, Ollama), lo que puede complicar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/GossetWorks/Inkling-2-Mini-Gosset-3.65BPW
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
