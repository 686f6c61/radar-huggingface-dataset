# kjarni-ai/distilbert-NER

## Resumen

distilbert-NER es un modelo de reconocimiento de entidades nombradas (NER) para inglés, publicado por kjarni-ai como reempaquetado del modelo original dslim/distilbert-NER. Se trata de un DistilBERT de 66 millones de parámetros afinado sobre CoNLL-2003, un corpus de artículos de Reuters etiquetado con cuatro categorías de entidad: personas (PER), organizaciones (ORG), localizaciones (LOC) y miscelánea (MISC). El modelo resuelve la tarea de token classification, es decir, identificar y clasificar fragmentos de texto que designan entidades dentro de una frase.

La relevancia de esta ficha concreta no está en el modelo en sí, cuyos pesos son idénticos byte a byte a los del original, sino en el ecosistema de despliegue que propone kjarni-ai: una librería nativa (Rust, con bindings para Python, C#, C++, Go y CLI) que ejecuta el modelo localmente sin runtime de Python, sin PyTorch y sin ONNX Runtime. Esto reduce la huella operativa a un binario y unos 260 MB de pesos, lo que facilita su integración en aplicaciones de escritorio, servicios embebidos o pipelines con requisitos estrictos de latencia y privacidad.

El modelo mantiene la licencia Apache 2.0 del original y está pensado exclusivamente para texto en inglés. Su ventana de contexto es de 512 tokens, suficiente para párrafos y documentos cortos, pero no para documentos largos sin troceado previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 65.197.833 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es una versión destilada de BERT-base: conserva la mitad de las capas (6 frente a 12) y aproximadamente el 66 % de los parámetros, manteniendo la arquitectura transformer encoder con atención multi-cabeza bidireccional. El proceso de destilación original de Sanh et al. (2019) entrena el modelo pequeño para reproducir las distribuciones de salida del profesor, lo que permite retener cerca del 97 % del rendimiento de BERT en tareas de comprensión del lenguaje con un coste de inferencia notablemente menor.

El afinamiento para NER lo realizó dslim sobre CoNLL-2003, un conjunto de artículos periodísticos de Reuters anotados con las cuatro categorías mencionadas (PER, ORG, LOC, MISC). El autor original reporta un F1 de 0,92 en la evaluación de CoNLL-2003. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de CoNLL-2003, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de token classification). La model card de kjarni-ai indica explícitamente que no ha modificado nada del modelo: pesos, configuración y tokenizer son idénticos al original en la revisión `dfa2838a127384aabb82ed7719e16dab84c42a2a`.

La innovación relevante de este reempaquetado es el motor de inferencia: la librería Kjarni implementa la agregación de tokens en entidades con la misma estrategia `aggregation_strategy="first"` que el pipeline `ner` de transformers 5.16, y según el autor produce offsets y puntuaciones idénticos a tres decimales en el ejemplo de la model card. Esto permite sustituir un stack Python/PyTorch por una librería nativa sin cambiar el comportamiento observable del modelo.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con cuatro etiquetas: PER (personas), ORG (organizaciones), LOC (localizaciones) y MISC (miscelánea).
- Token classification a nivel de palabra, con agrupación de subtokens en entidades y offsets de inicio y fin para cada entidad detectada.
- Puntuación de confianza por entidad (score), útil para filtrar detecciones de baja certeza.
- Ejecución totalmente offline y local, sin llamadas a servicios externos ni runtime de Python.
- API multi-lenguaje: CLI, Python, Rust, C#, C++ (vía API C) y Go.
- Estrategias de agregación configurables (la de por defecto equivale a `first` de transformers; el autor menciona que las demás son opcionales).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo exclusivamente discriminativo de etiquetado de tokens.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado para otros idiomas.

## Casos de uso

- Extracción de entidades en pipelines de noticias: procesar titulares y cuerpos de artículos en inglés para poblar bases de datos de personas, organizaciones y lugares mencionados, con offsets que permiten resaltar las entidades en el texto original.
- Anonimización y seudonimización de documentos: detectar nombres de personas y organizaciones en textos antes de almacenarlos o compartirlos, sustituyéndolos por marcadores; la puntuación por entidad permite aplicar umbrales de confianza para reducir falsos positivos.
- Enriquecimiento de CRM y atención al cliente: extraer nombres de empresas, personas y ubicaciones de correos y transcripciones en inglés para etiquetar tickets y enrutarlos automáticamente, ejecutando el modelo localmente sin enviar datos sensibles a la nube.
- Preprocesado para sistemas RAG: identificar entidades en documentos antes de indexarlos y usar esas entidades como metadatos para filtrado y búsqueda híbrida, aprovechando los offsets para construir índices sobre el texto original.
- Aplicaciones de escritorio y herramientas de línea de comandos: integrar el modelo mediante el binario de Kjarni o los bindings de C#/C++/Go en editores, gestores documentales o utilidades de extracción, sin dependencia de Python ni de servidores.
- Monitorización de medios y análisis de reputación: rastrear menciones de organizaciones y personas en corpus de prensa en inglés, agregando detecciones por fuente y fecha; el contexto de 512 tokens obliga a trocear artículos largos en fragmentos.
- Cumplimiento y revisión de contratos: localizar partes, entidades jurídicas y jurisdicciones en documentos en inglés como paso previo a la revisión humana, con la ventaja de que el procesamiento es local y no requiere GPU.

## Benchmarks y rendimiento

La información proporcionada solo incluye el F1 reportado por el autor original para CoNLL-2003. No se han publicado en la información disponible resultados desglosados por tipo de entidad ni comparativas numéricas con otros modelos.

| Benchmark | Resultado | Fuente |
|---|---|---|
| CoNLL-2003 (F1) | 0,92 | model card de dslim/distilbert-NER, citada por kjarni-ai |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 65,2 M de parámetros; en fp32 ocupa aproximadamente 260 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o más de VRAM. En fp16 el peso se reduce a unos 130 MB.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se pueden usar A100, H100, L4 o RTX 4090, aunque el modelo está claramente limitado por CPU en la mayoría de despliegues.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Ejecución en CPU: perfectamente viable; el modelo está diseñado para ejecutarse en CPU y el ecosistema Kjarni está orientado a despliegue nativo sin GPU.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go); al ser pesos estándar de transformers, también se puede servir con vLLM (aunque no es su caso óptimo por ser token classification), TGI, o cargar directamente con transformers y PyTorch. No se menciona soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño del modelo y la ventana de 512 tokens sugieren latencias de milisegundos por frase en CPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kjarni-ai/distilbert-NER | 65,2 M | 512 | en | Apache 2.0 | safetensors | Reempaquetado de dslim/distilbert-NER con runtime nativo Kjarni |
| dslim/distilbert-NER | 65,2 M | 512 | en | Apache 2.0 | safetensors, ONNX | Modelo original; mismos pesos, ecosistema transformers/PyTorch |
| dslim/bert-base-NER | 108 M | 512 | en | Apache 2.0 | safetensors | BERT-base afinado en CoNLL-2003; más parámetros y mayor coste, rendimiento similar o superior |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 | en | MIT (según repo) | safetensors | RoBERTa-large afinado en CoNLL-2003; mayor precisión potencial a costa de mucho más cómputo |

La comparativa se limita a modelos de la misma categoría (NER en inglés sobre CoNLL-2003). No se dispone en la información proporcionada de resultados de benchmarks comparativos entre estas alternativas, por lo que la tabla recoge solo parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas; su uso en textos multilingües producirá detecciones poco fiables.
- Ventana de 512 tokens: los documentos más largos deben trocearse, lo que puede partir entidades en los límites de fragmento y perder contexto entre trozos.
- Sesgos del corpus: CoNLL-2003 son noticias de Reuters, con la distribución demográfica, geográfica y temática de esa fuente; el modelo puede infrarrepresentar entidades de dominios científicos, técnicos o de otras regiones.
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto libre, pero puede asignar etiquetas erróneas con alta confianza (falsos positivos), especialmente en MISC, la categoría más heterogénea.
- Dependencia del tokenizer y de la estrategia de agregación: los offsets y las puntuaciones pueden variar si se cambia la estrategia de agregación o la versión del tokenizer; el autor solo garantiza equivalencia con transformers 5.16 usando `aggregation_strategy="first"`.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y no implica endorsement; kjarni-ai aclara que no está afiliado a dslim.
- El modelo no es un sistema de extracción de relaciones ni de resolución de entidades (entity linking); solo etiqueta menciones, no las vincula a identificadores únicos.
- Para producción, conviene calibrar umbrales de confianza sobre datos propios: la model card muestra ejemplos con scores de 0,773 para una organización, lo que indica que no todas las detecciones son igual de fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/distilbert-NER
- Modelo original: https://huggingface.co/dslim/distilbert-NER
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (binarios y headers C/C++): https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
- Paper de DistilBERT (Sanh et al., 2019): no disponible en la información proporcionada
- Paper de CoNLL-2003 (Tjong Kim Sang y De Meulder, 2003): no disponible en la información proporcionada
