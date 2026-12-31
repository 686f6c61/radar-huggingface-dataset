# ambitionmagician/drbrentallenjensen-petrology

## Resumen

`ambitionmagician/drbrentallenjensen-petrology` es un modelo especializado en petrología (rocas ígneas, metamórficas y sedimentarias) publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un ajuste fino (adapter fusionado) sobre `HuggingFaceTB/SmolLM3-3B`, un transformer de 3.075.098.624 parámetros, distribuido únicamente en formato GGUF cuantizado en Q4_K_M (aproximadamente 1,9 GB).

El modelo está pensado para consultas de texto en inglés sobre formación de rocas, descripción de láminas delgadas y comparación de familias petrográficas, ejecutándose de forma totalmente local y sin conexión. Su relevancia práctica reside en el despliegue en equipos de consumo y en escenarios de campo sin internet: el autor lo describe como el «free demo» de un conjunto mayor (Pro kit) que añade una biblioteca de referencia offline.

La ficha se basa exclusivamente en la información pública disponible en el Hub el 31 de diciembre de 2026: 437 descargas, 0 likes, licencia Apache-2.0 y etiqueta de idioma `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; no se detalla variante concreta en la información disponible) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en la información disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer de tipo decoder-only, y aplica un adapter de especialización en petrología que el autor indica haber fusionado (merged) en los pesos base antes de cuantizar a GGUF Q4_K_M. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del ajuste.

El único dato cuantitativo de entrenamiento facilitado es el «sealed exam receipt» del autor: un incremento de +0,7335 en F1 medio sobre conjuntos de tokens (token-set F1) frente al modelo base en un examen de petrología propio de evaluación held-out (ejercicios templados in-distribution). El propio autor advierte que una puntuación en drills no constituye una garantía de rendimiento en campo. No hay innovaciones técnicas adicionales documentadas (no se mencionan decodificación especulativa, atención lineal ni modos de razonamiento extendido).

## Capacidades

- Generación de texto en inglés orientada a petrología: formación de rocas ígneas, metamórficas y sedimentarias.
- Explicaciones didácticas de conceptos, comparación entre familias de rocas y recorridos guiados por ejemplos resueltos.
- Interpretación y discusión de descripciones de láminas delgadas en formato texto.
- Generación de preguntas de estudio y simulación de exámenes («quiz me before an exam»).
- Conversación multi-turno de tipo asistente (etiqueta `conversational` y `endpoints_compatible`).
- Ejecución offline mediante llama.cpp/Ollama, sin registro de usuario ni conexión a internet.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Estudio universitario de petrología: el modelo actúa como compañero de estudio que explica la génesis de una roca, compara dos familias y plantea preguntas de repaso, aprovechando su tamaño de 3B para correr en portátil sin GPU dedicada.
- Trabajo de campo sin cobertura: al ejecutarse offline con Ollama, permite consultar terminología petrográfica y criterios de clasificación en zonas remotas donde no hay red.
- Preparación de exámenes: generación de baterías de preguntas y corrección orientativa sobre contenidos de petrología, útil para autoevaluación previa a pruebas.
- Apoyo a la redacción de descripciones de láminas delgadas: el modelo puede proponer vocabulario técnico y estructura para descripciones, que el geólogo debe validar contra observación microscópica y fuentes primarias.
- Primer filtro en consultas de clasificación: dada una descripción textual de textura y mineralogía, el modelo sugiere posibles familias de rocas como punto de partida, siempre con verificación posterior.
- Docencia y material didáctico: generación de borradores de explicaciones simplificadas o de preguntas para talleres, con revisión humana obligatoria por riesgo de alucinación.
- Prototipado de asistentes especializados: al estar en GGUF y ser compatible con endpoints, sirve como base para integrar en herramientas locales de consulta sobre geología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato reportado por el autor es el siguiente, medido en su propio conjunto de evaluación:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Examen de petrologia held-out (drills in-distribution) | Incremento de token-set F1 frente a SmolLM3-3B | +0,7335 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 a 3 GB con la cuantización Q4_K_M publicada (archivo de ~1,9 GB) más overhead de contexto.
- GPU recomendadas: no se especifica; por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). Modelos de datacenter como A100 o H100 no son necesarios.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petrology`) y cualquier runner compatible con llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estándar de texto.
- Latencia y throughput estimados: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-petrology | 3,08B | No disponible | Petrologia (adapter fusionado) | Apache-2.0 | GGUF, Ollama, Hub |
| SmolLM3-3B (base) | 3,08B | No disponible en la informacion | Proposito general | Apache-2.0 | Hub |
| Otros especialistas de dominio de ~3B | No disponible | No disponible | Variable | Variable | No disponible |

La comparación más directa es con su modelo base `HuggingFaceTB/SmolLM3-3B`: comparten tamaño y licencia, pero el modelo especializado añade el ajuste en petrología (delta reportado de +0,7335 de token-set F1 en el examen del autor) a cambio de un enfoque más estrecho y de un único formato cuantizado publicado. No se han identificado en la información disponible otros modelos comparables de petrología del mismo tamaño.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeño de demostración que «puede ser fluido y equivocado»; el riesgo de alucinación en datos técnicos de petrología es relevante.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de campo.
- Idiomas: solo inglés; no hay soporte documentado de español ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones o documentos extensos.
- No se documentan tool calling, function calling ni capacidades multimodales.
- La única métrica de calidad es un examen propio del autor con ejercicios in-distribution, no benchmarks independientes.
- Licencia Apache-2.0: permisiva para uso comercial con atribución y avisos correspondientes, pero el modelo base y el cuantizado deben cumplir las condiciones de la licencia.
- La model card incluye direcciones de criptodonación y enlaces a un «Pro kit» de pago en Gumroad; conviene tratarlos como información comercial del autor, no como requisito técnico.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petrology
- Modelo base (SmolLM3-3B): https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/zgkaj
