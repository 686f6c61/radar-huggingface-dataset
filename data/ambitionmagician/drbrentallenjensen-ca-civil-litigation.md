# ambitionmagician/drbrentallenjensen-ca-civil-litigation

## Resumen
Modelo especialista en litigio civil de California, publicado por el usuario ambitionmagician bajo la identidad del investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). No es un modelo entrenado desde cero: es un ajuste especializado (adapter fusionado) sobre SmolLM3-3B de Hugging Face TB, cuantizado a GGUF Q4_K_M para ejecución local con llama.cpp u Ollama. Su propósito declarado es servir como herramienta de investigación sobre procedimiento civil de California: demanda, excepciones (demurrer), discovery, mociones y transición desde la presentación de la demanda hasta la vista.

Con 3.075.098.624 parámetros según los metadatos del Hub y un repositorio de 1,9 GB en cuantización Q4_K_M, el modelo está diseñado para funcionar completamente en local, sin nube ni cuentas, en hardware convencional. Los tags del Hub lo sitúan como modelo de generación de texto conversacional, con ventana de contexto y capacidades heredadas del modelo base no detalladas en la información disponible.

Su relevancia actual es acotada pero clara: ilustra una estrategia de especialización de bajo coste (un tema por modelo) sobre una base pequeña y de licencia permisiva Apache-2.0, con un protocolo de evaluación "sellado" documentado (delta de +0,6368 en F1 de conjuntos de tokens sobre un examen sintético de litigio civil de California). Conviene leer ese dato con cautela: el propio autor advierte que el entrenamiento es sintético y con plantillas, de modo que la ganancia demuestra aprendizaje en esa distribución, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de SmolLM3-3B (transformer); detalles de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B y aplica un adapter especializado en litigio civil de California que posteriormente se fusiona en los pesos base; el resultado se cuantiza a GGUF Q4_K_M. La model card no detalla la arquitectura interna del modelo base, el número de capas, la atención, ni hiperparámetros de entrenamiento (tasa de aprendizaje, épocas, tamaño del adapter, datos exactos). Tampoco se documenta uso de RLHF, DPO o preferencias; no hay información al respecto en el material disponible.

El único dato de entrenamiento concreto es la evaluación "sellado" descrita por el autor: un examen sintético de litigio civil de California, congelado antes del entrenamiento, donde el modelo obtiene un delta de +0,6368 en F1 medio de conjuntos de tokens frente al umbral exigido de delta >= +0,05. El autor indica que los datos de entrenamiento son sintéticos y generados con plantillas, y que esta métrica demuestra aprendizaje sobre esa distribución sintética, no dominio del mundo real. No se indica formación en tool calling, ni decodificación especulativa, ni optimizaciones de atención.

## Capacidades
- Generación de texto conversacional en inglés, orientada a preguntas y respuestas sobre procedimiento civil de California.
- Explicación de conceptos procesales concretos: qué debe alegar una demanda para sobrevivir a un demurrer, diferencias entre demurrer y moción de sentencia sumaria, o cuándo termina realmente un caso.
- Planificación de discovery y explicación de las reglas de meet-and-confer y cómo condicionan las disputas de discovery.
- Seguimiento de un caso desde la presentación de la demanda hasta la fijación de la vista (trial setting).
- Ejecución completamente offline en hardware convencional, sin nube ni cuenta, pensada para investigación.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio, modo de razonamiento ni etiquetas think en la información disponible.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.

## Casos de uso
- Apoyo a la preparación de cuestionarios de discovery: el modelo puede ayudar a estructurar peticiones de interrogatorios, admisiones y producción documental y a explicar cómo las reglas de meet-and-confer afectan a cada disputa, siempre como borrador sujeto a revisión humana.
- Formación y repaso de estudiantes de Derecho o paralegales: permite conversaciones multi-turno sobre la secuencia demanda, respuesta, demurrer, respuesta reforzada, moción de sentencia sumaria y vista, con preguntas de dificultad creciente y sin conexión a internet.
- Análisis conceptual de excepciones y mociones: utilizable para explicar por qué una demanda concreta podría o no resistir un demurrer según lo que entiende el modelo, como primera pasada para detectar elementos que faltan antes de consultar fuentes primarias.
- Gestión de plazos y cronograma procesal: ayuda a que el equipo liste las etapas típicas del caso y los momentos en que los plazos de discovery y de mociones condicionan la estrategia, por su orientación explícita a la secuencia "filing to trial setting".
- Revisión de borradores internos de memorandos: permite contrastar conceptos y terminología de un borrador contra las explicaciones del modelo como comprobación rápida de cobertura temática, con verificación posterior obligatoria en códigos y textos oficiales.
- Despliegue en entornos aislados: al ser un GGUF Q4_K_M de 1,9 GB ejecutable con llama.cpp u Ollama sin conexión, encaja en máquinas sin acceso a servicios en la nube donde se quiera consultar terminología procesal de California sin exponer datos.
- Prototipado de asistentes de investigación legal: sirve como componente base para probar pipelines de recolección de preguntas sobre el tema y para generar conjuntos de preguntas de evaluación en un dominio concreto sin coste de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El único dato de evaluación es el indicado por el autor:

| Metrica | Valor | Notas |
|---|---|---|
| Delta en F1 medio de conjuntos de tokens | +0,6368 | Sobre un examen sintetico "sellado" de litigio civil de California, congelado antes del entrenamiento; umbral de aceptacion delta >= +0,05 |
| Comparativa con modelos de referencia | No disponible | La model card no publica resultados absolutos ni comparaciones frente al modelo base |

Advertencia del autor recogida en la información: la métrica procede de una distribución sintética con plantillas y no debe interpretarse como dominio de la materia en el mundo real.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa aproximadamente 1,9 GB; la VRAM necesaria es del orden de 2 a 3 GB incluyendo contexto y buffers de ejecución (estimación a partir del tamaño de los pesos, no facilitada por el autor).
- GPU recomendadas: no se especifican. Por tamaño, cabrá en cualquier GPU con 4 GB o más de VRAM; se puede ejecutar en CPU mediante llama.cpp.
- Cabe en GPU de consumo: sí, con el tamaño de pesos indicado; la información no detalla marcas ni modelos concretos.
- Opciones de despliegue: llama.cpp y Ollama (comando documentado: ollama run ambitionmagician/drbrentallenjensen-ca-civil-litigation); el autor indica compatibilidad con cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Sistema de ejecución: completamente offline, sin nube ni cuenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-ca-civil-litigation | 3.075.098.624 (fuente: metadatos del Hub) | No disponible | Delta +0,6368 en F1 de conjuntos de tokens sobre examen sintetico propio; sin benchmarks estandar | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada (el modelo especialista declara Apache-2.0) | No disponible en la informacion proporcionada |
| Otros modelos especialistas de 3B para dereito de California | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: la información disponible solo permite comparar con el modelo base declarado; no se han encontrado en el material otros modelos comparables de la misma categoría o tarea.

## Limitaciones y advertencias
- El autor advierte explícitamente que el modelo "puede ser fluido y equivocado" (fluent and wrong): riesgo elevado de alucinación en materia procesal, donde un error de plazo o de requisito tiene consecuencias graves.
- Entrenamiento sintético con plantillas: la ganancia medida demuestra aprendizaje sobre esa distribución artificial, no dominio real de la práctica procesal de California.
- Herramienta de investigación únicamente; no constituye asesoramiento legal. Para asuntos concretos debe consultarse a un abogado admitido en California.
- Solo inglés: no apto para consultas o documentación en castellano ni en otros idiomas.
- Longitud de contexto desconocida en la información disponible; no puede asumirse capacidad para documentos largos de descubrimiento o escritos extensos.
- Descargas y likes en el Hub: 0 y 0 respectivamente en el momento de la captura; proyecto recién creado (26 de diciembre de 2026), sin validación independiente de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero el autor restringe conceptualmente su uso a investigación y exige verificar cualquier elemento crítico contra fuentes primarias.
- No se documentan salvaguardas específicas, filtros de contenido ni evaluación de sesgos.
- Un tema por modelo: cualquier pregunta fuera de litigio civil de California queda fuera del alcance declarado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ca-civil-litigation
- Modelo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ca-civil-litigation
- Página del autor con guías "Pro kits": https://drbrentallenjensen.gumroad.com
- Modelo base: HuggingFaceTB/SmolLM3-3B (referenciado en los metadatos del Hub)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
