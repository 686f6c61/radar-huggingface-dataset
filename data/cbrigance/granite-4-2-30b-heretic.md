# cbrigance/granite-4.2-30b-heretic

## Resumen

Granite-4.2-30b-heretic es una variante "abliterated" (también etiquetada como heretic) del modelo IBM Granite 4.2 de 30 mil millones de parámetros, publicada por el usuario cbrigance en Hugging Face. El término "abliterated" designa una familia de intervenciones sobre los pesos que buscan eliminar o atenuar los mecanismos de rechazo y alineación de seguridad del modelo base, de modo que responda a peticiones que el modelo original declinaría. La ficha se centra en un modelo derivado de Granite 4.2, la generación de modelos densos de IBM presentada como base para tareas conversacionales y de generación de texto en inglés.

El modelo conserva la arquitectura del Granite 4.2 de IBM, un transformer denso con aproximadamente 29.280 millones de parámetros almacenados en safetensors, y se distribuye bajo licencia Apache 2.0. Está pensado para generación de texto y conversación, con etiquetas que indican compatibilidad con transformers y con endpoints, y con el idioma inglés como único idioma declarado en la model card.

Su relevancia es acotada y específica: se trata de un experimento de comunidad con muy poca tracción (4 descargas y 0 likes en el momento de la consulta), acceso restringido mediante gating y una advertencia explícita de contenido no apto para todas las audiencias. No es un modelo recomendado para producción general, sino un objeto de estudio para quienes investigan el efecto de las intervenciones de abliteration sobre el comportamiento de un modelo base de IBM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de IBM Granite 4.2) |
| Parametros totales | 29.276.770.304 (≈29,28 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de ibm-granite/granite-4.2-30b, un transformer denso de aproximadamente 29,28 mil millones de parámetros. La model card del derivado no documenta detalles propios de arquitectura más allá de la herencia del modelo base, y no se especifican en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. La etiqueta arxiv:2406.11717 apunta al paper de referencia asociado al modelo base, no a un artículo específico de esta variante.

El proceso de creación es una intervención de abliteration sobre los pesos del modelo base, no un entrenamiento desde cero ni un fine-tuning supervisado convencional. No se documentan en la información proporcionada el volumen de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se detallan innovaciones técnicas propias como decodificación especulativa o atención lineal; cualquier capacidad de este tipo provendría del modelo base de IBM y no está confirmada en la ficha del derivado.

## Capacidades

- Generación de texto y conversación en inglés, heredadas del modelo base Granite 4.2.
- Respuesta a peticiones que el modelo base rechazaría, como consecuencia de la intervención de abliteration (comportamiento declarado por la etiqueta "abliterated").
- Soporte de tool calling y function calling: no confirmado explícitamente para esta variante en la información disponible.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente para esta variante.
- Capacidades multilingües: limitadas al inglés según la model card; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con la librería transformers.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la abliteration altera la tasa de rechazo y la distribución de respuestas frente a un mismo conjunto de prompts, comparándolo con el Granite 4.2 original.
- Evaluación de robustez de filtros: sirve para probar clasificadores de contenido y guardrails de producción frente a un modelo deliberadamente menos restrictivo, midiendo falsos negativos.
- Análisis de sesgos y toxicidad: al eliminar mecanismos de rechazo, expone con más claridad las respuestas latentes del modelo base, lo que facilita auditar sesgos que la alineación podía enmascarar.
- Estudio de degradación de capacidades: permite medir si la intervención sobre los pesos afecta al rendimiento en tareas estándar (comprensión, generación) respecto al modelo base, usando el mismo harness de evaluación.
- Experimentos de destilación o ajuste posterior: como punto de partida para fine-tuning con DPO o RLHF en entornos controlados de laboratorio, donde se quiere partir de una base menos alineada.
- Docencia y formación técnica: ilustrar en cursos de seguridad de IA qué es la abliteration, cómo se implementa y qué efectos observables tiene, siempre en un entorno de acceso restringido y controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 58-60 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere múltiples GPU o una GPU de 80 GB con cuantización parcial.
- Cuantización a 8 bits: alrededor de 30 GB de VRAM, viable en una A100 40 GB o H100.
- Cuantización a 4 bits: alrededor de 15-16 GB de VRAM, potencialmente viable en una RTX 4090 (24 GB) con margen limitado para contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2× RTX 4090/A6000) para precisión completa.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización de 4 bits; en 8 bits requiere GPUs profesionales.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI (compatibles con arquitecturas Granite, aunque no confirmado explícitamente para esta variante), llama.cpp/Ollama solo si se generan conversiones GGUF, que no se listan en el repo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la cuantización y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cbrigance/granite-4.2-30b-heretic | ≈29,28 B (denso) | No disponible | Apache 2.0 | Gated en HF | Variante abliterated, solo inglés, 4 descargas |
| ibm-granite/granite-4.2-30b | ≈29,28 B (denso) | No disponible en esta ficha | Apache 2.0 | Público en HF | Modelo base alineado de IBM |
| Otras variantes abliterated de modelos ~30B | Variable | Variable | Variable | Variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo: el modelo puede generar contenido dañino, ofensivo o ilegal. La etiqueta not-for-all-audiences lo advierte explícitamente.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Riesgo elevado de alucinación y de respuestas no verificadas, sin la salvaguarda de los filtros del modelo base.
- Idiomas: únicamente inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada para esta variante: no debe asumirse la del modelo base sin verificarla.
- Tracción mínima (4 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas; la responsabilidad recae en el desplegador.
- No apto para aplicaciones orientadas al usuario final sin moderación adicional y revisión legal.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/granite-4.2-30b-heretic
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Paper de referencia (etiqueta arxiv): https://arxiv.org/abs/2406.11717
