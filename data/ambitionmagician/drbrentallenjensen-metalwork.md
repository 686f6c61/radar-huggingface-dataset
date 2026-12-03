# ambitionmagician/drbrentallenjensen-metalwork

## Resumen

drbrentallenjensen-metalwork es un modelo de lenguaje especializado en herrería y metalurgia histórica, desarrollado por el Dr. Brent Allen Jensen dentro de su línea de investigación "Radical Blueprinting Research" y su colección "Deep Archives". Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, entrenado exclusivamente con seis libros de herrería verificados de dominio público que suman 283.344 palabras de literatura de forja de época. El objetivo es responder preguntas sobre técnicas tradicionales de forja, soldadura, temple y revenido, fabricación de herramientas y herraje de caballos empleando la terminología histórica de los propios herreros.

El modelo no pretende ser un asistente generalista, sino un especialista de nicho que recupera y estructura conocimiento artesanal histórico. Su principal innovación declarada es el estilo de respuesta: según la model card, la longitud media de respuesta cae de aproximadamente 510 caracteres en el modelo base a unos 135 en el ajustado, priorizando la concisión. El entrenamiento consistió en 185 actualizaciones sobre el corpus mencionado, y el autor reporta una mejora en precisión sobre un examen sellado de 50 preguntas (de 0,137 a 0,264).

Es relevante ahora porque ejemplifica una tendencia de ajustes finos de bajo coste sobre modelos pequeños (1.500 millones de parámetros) para dominios muy concretos, distribuidos en formato GGUF y ejecutables localmente con Ollama. Su licencia Apache 2.0 y su tamaño reducido lo hacen accesible para experimentación en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), ajuste fino LoRA (q/v, r8, alpha 16) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de aproximadamente 1.540 millones de parámetros. Sobre esa base se aplicó un ajuste fino LoRA con adaptadores en las proyecciones de query y value (rango 8, alpha 16), ejecutado durante 185 actualizaciones sobre un corpus de 283.344 palabras extraídas de seis libros de herrería de dominio público. No se reporta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la temática (soldadura de forja, temple y revenido, aceros para herramientas, toberas y fraguas, herraje y forja rural).

La metodología de evaluación declarada es destacable: el autor reservó el último 15% de cada libro fuente antes de iniciar el entrenamiento, de modo que el conjunto de examen de 50 preguntas no contiene respuestas vistas durante el ajuste. El autor afirma verificación de cero filtraciones. No se mencionan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal; el proceso descrito es un ajuste supervisado estándar sobre instrucciones.

## Capacidades

- Generación de texto conversacional en inglés sobre herrería y metalurgia histórica.
- Respuesta a preguntas sobre soldadura de forja, temple y revenido, aceros para herramientas, toberas, fraguas y herraje.
- Empleo de terminología histórica y nombres de época de procesos y herramientas.
- Estilo de respuesta conciso (longitud media aproximada de 135 caracteres en el conjunto de examen, frente a unos 510 del modelo base).
- Conversación multi-turno heredada del modelo base instruct.
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (el base Qwen2.5-Instruct lo soporta, pero no se confirma para este ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Consulta de referencia para herreros aficionados y profesionales: el modelo responde preguntas sobre temple, revenido y soldadura de forja empleando la terminología histórica, útil como apoyo documental en talleres que trabajan con técnicas tradicionales.
- Investigación histórica de oficios: permite interrogar en lenguaje natural el contenido de literatura de forja de época, acelerando la localización de pasajes sobre prácticas concretas sin leer los seis volúmenes completos.
- Docencia y divulgación de oficios tradicionales: sirve para generar explicaciones breves y directas sobre procesos de forja, adecuadas para materiales didácticos de talleres o museos etnográficos.
- Reconstrucción y arqueología experimental: ayuda a interpretar descripciones de herramientas, toberas y fraguas históricas al planificar réplicas o experimentos de forja.
- Asistencia en herraje y forja rural: responde sobre técnicas de herraje de caballos y fabricación de aperos tal como se describían en los manuales de época.
- Base para ajustes de nicho adicionales: al ser un modelo pequeño (1.500 millones de parámetros) con licencia Apache 2.0 y formato GGUF, puede servir como punto de partida o referencia metodológica para otros proyectos de especialización sobre corpus de dominio público.
- Despliegue local en hardware modesto: su tamaño permite ejecutarlo en portátiles o equipos sin GPU dedicada mediante Ollama, útil para consultas offline en talleres o archivos sin conexión.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del examen sellado de 50 preguntas descrito en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | Modelo ajustado |
|---|---|---|
| Precision en examen sellado (50 preguntas) | 0,137 | 0,264 |
| Comparación directa cara a cara | 40 victorias del ajustado de 50 (5 derrotas, 5 empates) | — |
| Categoría de proceso (precisión) | 0,183 | 0,372 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB en cuantización Q4_K_M para un modelo de 1.500 millones de parámetros; aproximadamente 3 GB en FP16. Las cuantizaciones concretas publicadas no se detallan en la información disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece holgura. GPU de datacenter (A100, H100) innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: Ollama (comando documentado: `ollama run ambitionmagician/drbrentallenjensen-metalwork`), llama.cpp y otros runtime compatibles con GGUF. vLLM y TGI requerirían conversión a otros formatos, no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en tiempo real en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en herrería histórica. Se compara con el modelo base y con alternativas generalistas de tamaño similar.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-metalwork | 1.540 M | no disponible | Herrería y metalurgia histórica | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1.540 M | 32.768 tokens (según Qwen) | Generalista | Apache 2.0 | safetensors, GGUF |
| Otros modelos de la línea Deep Archives (woodwork, chocolate, etc.) | ~1.540 M (presumiblemente) | no disponible | Otros oficios y recetas históricas | Apache 2.0 (presumiblemente) | GGUF |

## Limitaciones y advertencias

- El modelo solo responde con fiabilidad en inglés; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: al ser un ajuste fino sobre un corpus pequeño (283.344 palabras) y un modelo de 1.500 millones de parámetros, puede generar detalles plausibles pero incorrectos sobre procesos, temperaturas o materiales.
- Precisión limitada incluso en su dominio: la exactitud en el examen sellado es de 0,264, es decir, aproximadamente una de cada cuatro preguntas correctas. No es adecuado como fuente única de referencia técnica.
- Advertencia de seguridad explícita del autor: los libros fuente son anteriores a la seguridad moderna en talleres (fraguas abiertas, temple en caliente, cementación con prusiato de potasa, soldaduras con plomo, maquinaria sin protecciones). El contenido debe tratarse como registro histórico, nunca como consejo de trabajo actual.
- Sesgos: el corpus refleja la visión y las prácticas de autores históricos de habla inglesa; puede reproducir terminología y perspectivas de época sin contextualización crítica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sobre prácticas peligrosas traslada al usuario la responsabilidad de verificar y advertir.
- Contexto: no se confirma la longitud de contexto efectiva del ajuste; para documentos largos conviene trocear las consultas.
- Trazabilidad limitada: no se detallan las cuantizaciones publicadas ni los parámetros exactos de generación recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-metalwork
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-metalwork`
- Modelos relacionados de la línea Deep Archives (citados en la model card): drbrentallenjensen-woodwork, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite (búsqueda por nombre en Hugging Face)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
