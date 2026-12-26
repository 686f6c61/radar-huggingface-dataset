# freddutra/QwenContrabandoLegislativo

## Resumen

QwenContrabandoLegislativo es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-3B, publicado por el usuario freddutra el 22 de diciembre de 2026 y etiquetado en el Hub con el pipeline de clasificación de texto. Se trata de una variante experimental orientada hipoteticamente a la detección o clasificación de contrabando legislativo (según el nombre del repositorio y las etiquetas declaradas, "no se dispone de documentación que defina las clases objetivo)."

El modelo se distribuye en formato safetensors en un repositorio de unos 0,1 GB y declara licencia MIT y soporte exclusivo para portugués. No se han publicado métricas, datos de entrenamiento ni una descripción técnica propia en la model card, por lo que solo podemos documentar con rigor la información heredada del modelo base Qwen2.5-3B y las etiquetas del Hub.

Dado que cuenta con 0 descargas y 0 likes en el momento de la consulta y carece de documentación de evaluación, debe tratarse como un artefacto de uso interno o experimental, no como un modelo listo para producción sin una validación propia previa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador autoregresivo), heredada de Qwen2.5-3B |
| Parametros totales | ~3,1 mil millones (según el modelo base Qwen2.5-3B; no confirmado en la ficha) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | Hasta 32 768 tokens en el modelo base Qwen2.5-3B; no se indica si el ajuste la modifica |
| Tipos de cuantizacion | No disponible en el repositorio (los pesos se publican en safetensors; no se incluyen GGUF ni cuantizaciones precomputadas) |
| Idiomas soportados | Portugués (pt), según la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, tag "pt") |

## Arquitectura y entrenamiento

No se ha publicado información sobre el proceso de entrenamiento: no constan el número de tokens utilizados, la composición del dataset, las técnicas de ajuste (SFT, DPO, RLHF) ni los hiperparámetros. La arquitectura subyacente corresponde a Qwen2.5-3B, un transformer causal con RoPE y atención de longitud completa, pero no hay indicación de si se ha modificado la cabeza de clasificación (por ejemplo, sustituyendo el LM head por una capa de clasificación) ni qué etiquetas se predicen en la tarea de `text-classification` declarada en el Hub.

El tamaño del repositorio (0,1 GB) sugiere una cuantización o recorte del checkpoint original (que en bfloat16 ocuparía aproximadamente 6 GB), pero la model card no documenta el formato ni el método empleado, por lo que no es posible confirmar la precisión de los pesos efectivamente almacenados.

## Capacidades

- Clasificación de texto en portugués, según la etiqueta `pipeline_tag: text-classification`.
- Hereda las capacidades lingüísticas del modelo base Qwen2.5-3B: generación de texto, razonamiento, matemáticas y código, aunque la head ajustada limita el uso efectivo a la tarea de clasificación.
- Capacidad multilingüe limitada a portugués por declaración expresa de la model card, aunque el modelo base soporta más idiomas (no verificado tras el ajuste).
- No hay evidencia de soporte de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think) tras el ajuste.
- No se documenta capacidad multimodal (visión, audio) ni el uso de decodificación especulativa.

## Casos de uso

- Clasificación de propuestas y borradores legislativos: el modelo puede etiquetar automáticamente documentos parlamentarios en portugués según su posible vinculación con contrabando legislativo o enmiendas sospechosas, integrándose en un pipeline de revisión previa.
- Filtrado de enmiendas en plataformas cívicas: en proyectos que permiten sugerencias ciudadanas a leyes, el modelo puede priorizar o marcar automáticamente las propuestas que requieren revisión humana, reduciendo la carga del equipo jurídico.
- Monitorización de registros parlamentarios: para analizar grandes volúmenes de textos legislativos publicados, el modelo puede clasificar en lotes las proposiciones y generar alertas sobre patrones anómalos.
- Apoyo a periodismo de investigación: con un corpus de enmiendas y textos de ley en portugués, el modelo permite clasificar y priorizar documentos para una revisión manual posterior.
- Integración en sistemas de moderación documental: en gabinetes jurídicos o administraciones que gestionan flujos de enmiendas, el modelo puede clasificar la documentación entrante en función de categorías predefinidas.
- Prototipado de investigación NLP sobre detección de anomalías legislativas: al ser un ajuste de Qwen2.5-3B con licencia MIT, sirve como base reentrenable para experimentos académicos que quieran añadir clases propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas (precisión, F1, recall, ROC-AUC) de la tarea de clasificación declarada, ni evaluaciones comparativas contra modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: la información del repositorio no permite calcularla con precisión, dado que se desconoce la cuantización. Como orientación para el tamaño del modelo base Qwen2.5-3B en bfloat16 se requieren ~6–7 GB de VRAM, en 8 bits ~3,5–4 GB y en 4 bits ~2 GB.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o más para el modelo base en bf16; A100, H100, L40S o RTX 4090 para uso intensivo.
- Cabe en GPU de consumo: sí, si el checkpoint se almacena en cuantización de 8 o 4 bits; en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 en bf16.
- Opciones de despliegue: el repositorio usa safetensors con `pipeline_tag: text-classification`; puede servirse con la librería `transformers` o con TGI, y exportarse a GGUF con `llama.cpp` para uso en Ollama si se desea, aunque no se publican cuantizaciones precomputadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables específicos de la tarea declarada (clasificación de contrabando legislativo). Como referencia estructural frente al modelo base:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| QwenContrabandoLegislativo (este) | ~3,1 B (heredado) | 32 768 tokens (base) | MIT | Ajuste de Qwen2.5-3B, sin documentación técnica ni métricas |
| Qwen/Qwen2.5-3B | ~3,1 B | 32 768 tokens | Apache 2.0 | Modelo base original con evaluación pública |
| Modelos BERTimbau / BERT Portuguese | 110 M–335 M | 512 tokens | MIT o Apache (según variante) | Clasificadores en portugués con contexto más corto pero menor huella de memoria |

## Limitaciones y advertencias

- Ausencia total de documentación: no se especifican datos de entrenamiento, hiperparámetros, etiquetas objetivo ni métricas, lo que impide validar su comportamiento antes de desplegarlo.
- Riesgo de alucinación y clasificación errática: sin evaluación publicada, cualquier uso en producción debe ir precedido de una validación exhaustiva con datos propios.
- Idioma: declarado solo para portugués; el rendimiento en castellano o en otros idiomas no está garantizado.
- Sesgos desconocidos: al no publicarse la composición del dataset, no se pueden identificar sesgos sistemáticos en la tarea.
- Licencia MIT: en principio permite uso comercial y modificación, pero conviene verificar la procedencia del dataset de entrenamiento y las obligaciones derivadas del modelo base Qwen2.5-3B (Apache 2.0 en el modelo original, según su documentación).
- Tamaño del repositorio (0,1 GB) incompatible con el tamaño esperado del modelo en bf16: hay que comprobar si se trata de un checkpoint cuantizado o de un recorte antes de descargarlo.
- Descargas y likes cero en el momento de la consulta: indica un uso esencialmente experimental por parte del autor, sin comunidad que lo haya contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/freddutra/QwenContrabandoLegislativo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
