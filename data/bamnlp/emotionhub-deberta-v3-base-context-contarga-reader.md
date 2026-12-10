# bamnlp/emotionhub-deberta-v3-base-context-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-context-contarga-reader` es un clasificador de emociones multietiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, publicado en Hugging Face bajo el identificador `bamnlp`. Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v3 con 184 millones de parámetros, especializado en predecir las emociones y valoraciones de un receptor de argumentos en un marco textual fijo.

El modelo forma parte de la familia EmotionHub y está entrenado específicamente sobre el corpus Context-ContArgA (reader), derivado del trabajo de Greschner, Weber y Klinger (2026) sobre el marco de valoración contextual de argumentos. A diferencia de un clasificador de emociones genérico, este modelo solo debe aplicarse a textos que sigan una plantilla concreta que describe un hablante, un tema, la postura del receptor y su familiaridad con el tema, seguido del argumento propiamente dicho.

La relevancia de este modelo radica en su enfoque de nicho: permite modelar la respuesta emocional de un receptor ante un argumento en contextos de persuasión y análisis del discurso, con etiquetas que incluyen emociones básicas y complejas como `shame_guilt` o `trust`. Su licencia CC BY 4.0 y su reducido tamaño (0,4 GB) lo hacen accesible para investigación y prototipado, aunque su rendimiento medido (macro-F1 de 0,284 en validación) indica que se trata de un modelo experimental más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, tipo deberta-v2 en transformers) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con truncación a 256 tokens en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `microsoft/deberta-v3-base`, un transformer encoder con atención desacoplada mejorada (disentangled attention) y embeddings relativos de posición, adaptado aquí como cabeza de clasificación de secuencias multietiqueta. La salida es un vector de logits de 8 dimensiones (una por emoción: `anger`, `disgust`, `fear`, `joy`, `sadness`, `surprise`, `shame_guilt`, `trust`), sobre el que se aplica una sigmoid para obtener probabilidades independientes por etiqueta.

El ajuste fino se realizó sobre el corpus Context-ContArgA (reader) con semilla 13, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación). La innovación principal no es arquitectónica sino metodológica: el uso de un marco textual fijo que condiciona la entrada y la definición de umbrales de decisión ajustados por etiqueta (por ejemplo, 0,15 para `surprise` y 0,50 para `shame_guilt`), lo que permite calibrar la sensibilidad del clasificador por clase.

## Capacidades

- Clasificación multietiqueta de emociones en textos en inglés: predice simultáneamente presencia de `anger`, `disgust`, `fear`, `joy`, `sadness`, `surprise`, `shame_guilt` y `trust`.
- Modelado de la respuesta emocional de un receptor ante un argumento, condicionado por la postura y familiaridad del receptor con el tema.
- Aplicación sobre textos en un marco fijo predefinido (hablante, tema, postura, familiaridad, argumento).
- Salida de probabilidades calibradas por etiqueta con umbrales ajustados por clase.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un encoder de clasificación, no un modelo generativo).
- Capacidad monolingüe: solo inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Análisis de persuasión en investigación del discurso: el modelo permite estimar qué emociones experimenta un receptor ante un argumento concreto, útil para estudiar cómo la postura previa y la familiaridad con el tema modulan la respuesta emocional en corpus argumentativos.
- Evaluación de mensajes en estudios de comunicación política: dado un argumento sobre un tema polémico, se puede predecir la respuesta emocional de distintos perfiles de receptor (por ejemplo, "un hombre mayor" que "está muy en desacuerdo" con el tema) para analizar el impacto emocional diferencial.
- Generación de datos sintéticos etiquetados para entrenamiento: el modelo puede anotar automáticamente corpus en el marco ContArgA con etiquetas emocionales, sirviendo como etiquetador débil o de preanotación para revisión humana.
- Investigación en psicología social computacional: permite cuantificar la presencia de emociones como `trust` o `shame_guilt` en respuestas a argumentos, facilitando análisis a escala de dinámicas de confianza y culpabilidad en el discurso.
- Prototipado de sistemas de análisis de opinión argumentativa: en un pipeline de análisis de debates o foros, el modelo puede clasificar la carga emocional esperada de los argumentos según el perfil del receptor descrito.
- Docencia y experimentación con modelos de clasificación emocional: su reducido tamaño (0,4 GB) y licencia permisiva lo hacen adecuado para prácticas de ajuste fino, evaluación de calibración y estudio de umbrales por etiqueta en cursos de PLN.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.284 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento proporcionado por el autor es el macro-F1 de validación de 0,284, que debe interpretarse con cautela dado el desbalance probable entre etiquetas y el carácter experimental del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (pesos del repositorio), alrededor de 0,8 GB en float32, más memoria para activaciones y batch (típicamente menos de 2 GB en total para lotes pequeños).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, T4, L4, A10, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el modelo está marcado como compatible con endpoints), y exportación a ONNX para inferencia optimizada. No se indica soporte nativo de vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 184M de parámetros con entradas truncadas a 256 tokens, se espera una latencia de milisegundos por muestra en GPU moderna, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-context-contarga-reader | 184M | no disponible (truncado a 256 en ejemplo) | Clasificación emocional multietiqueta en marco ContArgA | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184M | 512 tokens | Modelo base de propósito general (encoder) | MIT | Hugging Face |
| Modelos de clasificación emocional tipo GoEmotions (p. ej., RoBERTa-base ajustado) | ~125M | 512 tokens | Clasificación emocional multietiqueta genérica (28 etiquetas) | variable (MIT/Apache) | Hugging Face |

La comparación directa con otros clasificadores emocionales es limitada porque este modelo está entrenado sobre un corpus y un marco de entrada muy específicos (ContArgA), lo que restringe su aplicabilidad fuera de ese formato. Frente a `microsoft/deberta-v3-base`, la diferencia principal es la cabeza de clasificación y el ajuste fino; frente a clasificadores genéricos como los basados en GoEmotions, este modelo predice emociones del receptor de un argumento, no del autor del texto, y utiliza 8 etiquetas en lugar de 28.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validación de 0,284 es bajo para estándares de producción, lo que sugiere alta confusión entre clases y posible desbalance en el corpus de entrenamiento.
- Restricción de formato: el modelo solo debe aplicarse a textos que sigan el marco fijo definido (hablante, tema, postura, familiaridad, argumento); usarlo con texto libre producirá predicciones poco fiables.
- Idioma: únicamente inglés; no se ha validado su comportamiento en otros idiomas.
- Sesgos: al entrenarse sobre un corpus específico de argumentación, puede reflejar sesgos de los anotadores y del dominio (temas, perfiles de hablante y receptor presentes en el corpus). No se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de predicciones espurias cuando la entrada se desvía del marco esperado.
- Licencia: CC BY 4.0 permite uso comercial con atribución, pero el autor solicita citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- Caveat para producción: el modelo requiere cargar `card.json` para obtener las etiquetas y los umbrales ajustados; ignorar estos umbrales y usar un corte fijo de 0,5 alterará el comportamiento previsto.
- Fecha de creación futura (2026) y muy pocas descargas (18) y likes (0): indica un modelo reciente y con escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-context-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de referencia (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Sitio del grupo de investigación: https://www.emotionanalysis.de/
